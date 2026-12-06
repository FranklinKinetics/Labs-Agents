"""One full refresh of the Saskatoon Data Map's data: fetch, check, save.

    python -m scraper.run

Writes verified files under data/. Exits non-zero if a check fails, so a
scheduled run shows as failed and the last good data stays live.

Privacy, on purpose (guardrail 11):
- Property assessments and sale prices are read per property but saved ONLY as
  neighbourhood totals and medians. No address, value or sale price of any one
  property is saved. A neighbourhood needs at least MIN_GROUP properties (or sales)
  before a median is shown.
- City land lots in the "Tax Title" class (land the City took for unpaid tax) are
  never shown by address; they are counted only.
- Affordable housing projects are shown without the organisation's name, matching
  the Regina map's "no company names" rule.
"""
import json
import statistics
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

from scraper.sources import arcgis
from scraper.sources.permit_reports import fetch_permit_reports
from scraper.sources.statcan_sources import fetch_migration, fetch_population, fetch_rental_market

DATA = Path(__file__).resolve().parent.parent / "data"
MIN_GROUP = 5

LAND = "https://gisext.saskatoon.ca/arcgisod/rest/services/OD/LandSurface/MapServer"
ROADS = "https://gisext.saskatoon.ca/arcgis/rest/services/OD/Transportation/MapServer/0"
AGOL = "https://services2.arcgis.com/eJz9754Ox6TaFSC2/arcgis/rest/services"
ASSESS = AGOL + "/PropertyAssessmentPRD/FeatureServer/9"
AFFORD = AGOL + "/Affordable_Housing_shp/FeatureServer/0"
CORRIDOR = AGOL + "/Corridor_Boundary_Proposed/FeatureServer/0"
MULTI = AGOL + "/Multiple_unit_dwellings_currently_permitted/FeatureServer/0"
FOURPLEX = AGOL + "/Modified_development_standards/FeatureServer/0"


class CheckFailed(Exception):
    pass


def check(ok: bool, msg: str) -> None:
    if not ok:
        raise CheckFailed(msg)


def load(name: str):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def save(name: str, obj) -> None:
    (DATA / name).write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def not_a_big_drop(name: str, new_n: int, old_n: int | None, floor: float = 0.8) -> None:
    if old_n:
        check(new_n >= old_n * floor, f"{name}: {new_n} records, down from {old_n} last run (more than {round((1 - floor) * 100)}% fewer)")


def _round_coords(geom, nd=5):
    if geom is None:
        return None
    def r(c):
        return [r(x) for x in c] if isinstance(c[0], list) else [round(c[0], nd), round(c[1], nd)]
    return {"type": geom["type"], "coordinates": r(geom["coordinates"])}


def money(s) -> float | None:
    if s in (None, "", "N/A"):
        return None
    try:
        return float(str(s).replace("$", "").replace(",", ""))
    except ValueError:
        return None


# ---------------------------------------------------------------- sources

def run_neighbourhoods(stats: dict) -> dict:
    feats = arcgis.fetch(LAND + "/0", fields="NeighbourhoodId,NeighbourhoodName", simplify_m=8)
    check(len(feats) >= 60, f"only {len(feats)} neighbourhoods")
    hoods = {"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {"id": f["properties"]["NeighbourhoodId"], "name": f["properties"]["NeighbourhoodName"]},
         "geometry": _round_coords(f["geometry"])} for f in feats if f["geometry"]]}
    save("neighbourhoods.geojson", hoods)
    stats["neighbourhoods"] = len(hoods["features"])
    return {f["properties"]["id"]: f["properties"]["name"] for f in hoods["features"]}


def run_assessment(stats: dict, hood_names: set[str]) -> None:
    """Per-property values in, neighbourhood summaries out."""
    rows = [f["properties"] for f in arcgis.fetch(ASSESS, fields="Neighbourhood,Property_Type,Assessed_Value,Adjusted_Sales_Price,Is_Multi", geometry=False)]
    old = load("assessment_by_hood.json")
    not_a_big_drop("Property assessment", len(rows), old and old["meta"]["properties"])
    check(len(rows) > 50000, f"only {len(rows)} assessed properties")

    by = defaultdict(lambda: {"homes": [], "condos": [], "ratios": [], "total": 0.0, "nonres": 0.0, "n": 0, "vacant_res": 0, "types": Counter()})
    city = by["__city__"]
    for r in rows:
        av = money(r["Assessed_Value"])
        if av is None:
            continue
        sale = money(r["Adjusted_Sales_Price"])
        t = r["Property_Type"] or "Other"
        for g in (by[(r["Neighbourhood"] or "").strip()], city):
            g["n"] += 1
            g["total"] += av
            g["types"][t] += 1
            if t == "Residential" and not r["Is_Multi"]:
                g["homes"].append(av)
                if sale and sale > 0:
                    g["ratios"].append(av / sale)
            elif t == "Residential Condominium":
                g["condos"].append(av)
            elif t == "Vacant Residential Land":
                g["vacant_res"] += 1
            if not t.startswith("Residential") and t not in ("Vacant Residential Land", "Townhouse, Res-3 or more units (Multiple Titles)", "Multi-Residential"):
                g["nonres"] += av

    def summary(g):
        med = lambda a: round(statistics.median(a)) if len(a) >= MIN_GROUP else None
        return {
            "properties": g["n"], "total_value": round(g["total"]), "nonres_value": round(g["nonres"]),
            "homes": len(g["homes"]), "home_median": med(g["homes"]), "condo_median": med(g["condos"]),
            "sales": len(g["ratios"]), "ratio_median": round(statistics.median(g["ratios"]), 3) if len(g["ratios"]) >= MIN_GROUP else None,
            "vacant_res_lots": g["vacant_res"],
        }

    out = {k: summary(v) for k, v in by.items() if k and k != "__city__"}
    matched = sum(v["properties"] for k, v in out.items() if k in hood_names)
    check(matched / len(rows) > 0.9, f"only {matched}/{len(rows)} assessed properties match a neighbourhood name")
    save("assessment_by_hood.json", {"meta": {"properties": len(rows), "matched_to_neighbourhood": matched, "min_group": MIN_GROUP,
                                              "types": dict(city["types"].most_common())},
                                     "city": summary(city), "by_hood": out})
    stats["assessment"] = {"properties": len(rows), "matched": matched, "sales_used": len(city["ratios"])}


def run_city_lots(stats: dict) -> None:
    feats = arcgis.fetch(LAND + "/2", fields="Community,ProjectName,FullAddress,CurrentPrice,LotStatus,LotClass,Zone,ZoneDescription,Acres,SaleDate")
    old = load("city_lots.json")
    not_a_big_drop("City land lots", len(feats), old and old["meta"]["records"])
    lots, tax_title, by_year = [], Counter(), defaultdict(Counter)
    for f in feats:
        p = f["properties"]
        sold = (datetime.fromtimestamp(p["SaleDate"] / 1000, timezone.utc).date().isoformat() if p.get("SaleDate") else None)
        if p.get("LotClass") == "Tax Title and Infill":
            tax_title[p.get("LotStatus") or "unknown"] += 1  # counted only, never shown by address
            continue
        if sold:
            by_year[sold[:4]][p.get("LotClass") or "Other"] += 1
        if not f["geometry"]:
            continue
        lon, lat = f["geometry"]["coordinates"][:2]
        lots.append({"lon": round(lon, 5), "lat": round(lat, 5), "a": p.get("FullAddress"), "c": p.get("Community"),
                     "k": p.get("LotClass"), "s": p.get("LotStatus") or ("Sold" if sold else "Unknown"),
                     "p": round(p["CurrentPrice"]) if p.get("CurrentPrice") else None, "z": p.get("Zone"),
                     "ac": p.get("Acres"), "d": sold})
    check(len(lots) > 1000, f"only {len(lots)} City lots")
    save("city_lots.json", {"meta": {"records": len(feats), "shown": len(lots), "tax_title_counted_only": dict(tax_title)},
                            "lots": lots, "sold_by_year": {y: dict(c) for y, c in sorted(by_year.items())}})
    stats["city_lots"] = {"records": len(feats), "shown": len(lots), "tax_title": sum(tax_title.values())}


def run_affordable(stats: dict) -> None:
    feats = arcgis.fetch(AFFORD, fields="ProjectNam,Address,Status,TotalUnits,Affordable,FundingPro,Nhood,Ward,Completion,Bach,Bed1,Bed2,Bed3,Plus4Bed,Accessible")
    out = []
    for f in feats:
        p, g = f["properties"], f["geometry"]
        if not g:
            continue
        name = p.get("ProjectNam")
        out.append({"lon": round(g["coordinates"][0], 5), "lat": round(g["coordinates"][1], 5),
                    "name": None if not name or name.startswith("(no project") else name, "a": p.get("Address"),
                    "st": p.get("Status"), "units": p.get("TotalUnits"), "aff": p.get("Affordable"),
                    "fund": p.get("FundingPro"), "hood": p.get("Nhood"), "done": p.get("Completion")})
    check(len(out) >= 50, f"only {len(out)} affordable housing projects")
    save("affordable_housing.json", out)
    stats["affordable_housing"] = len(out)


def run_infill(stats: dict, hood_by_id: dict) -> None:
    """Where the zoning already allows more homes: counts by neighbourhood, no parcels saved."""
    res = {}
    for key, url, field in (("multi_unit_parcels", MULTI, "NGHD_ID"), ("four_unit_parcels", FOURPLEX, "NGHD_ID")):
        rows = arcgis.fetch(url, fields=field + (",Type" if key == "four_unit_parcels" else ""), geometry=False)
        rows = [r["properties"] for r in rows]
        c = Counter(hood_by_id.get(str(r[field]).zfill(3), "Unknown") for r in rows)
        res[key] = {"total": len(rows), "by_hood": dict(c)}
        if key == "four_unit_parcels":
            res[key]["types"] = dict(Counter(r.get("Type") for r in rows))
    corridor = arcgis.fetch(CORRIDOR, fields="Name", simplify_m=10)
    res["corridor"] = {"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {"name": f["properties"].get("Name")}, "geometry": _round_coords(f["geometry"])} for f in corridor if f["geometry"]]}
    save("infill.json", res)
    stats["infill"] = {k: v["total"] for k, v in res.items() if k != "corridor"}


def run_roads(stats: dict) -> None:
    """Major roads only (ROAD_TYPE under 30), as a visual reference."""
    feats = arcgis.fetch(ROADS, fields="ROAD_TYPE,ONLINE_STREET_NAME", where="ROAD_TYPE < 30", simplify_m=6)
    lines = [{"t": f["properties"]["ROAD_TYPE"], "n": f["properties"].get("ONLINE_STREET_NAME"), "g": _round_coords(f["geometry"])}
             for f in feats if f["geometry"]]
    check(len(lines) > 1000, f"only {len(lines)} road segments")
    save("roads.json", lines)
    stats["roads"] = len(lines)


def run_permits(stats: dict) -> None:
    old = load("permit_reports.json") or {}
    months, meta = fetch_permit_reports(old.get("cache"))
    old_n = len(old.get("months", []))
    check(len(months) >= old_n, f"permit reports: {len(months)} months, fewer than last run's {old_n}")
    check(len(months) >= 100, f"only {len(months)} monthly permit reports parsed")
    last = months[-1]["month"]
    today = date.today()
    age = (today.year - int(last[:4])) * 12 + today.month - int(last[5:7])
    if age > 3:
        print(f"::warning::newest monthly permit report is {last}, {age} months old")
    if meta["skipped"]:
        print(f"::warning::{len(meta['skipped'])} permit reports could not be read: {meta['skipped'][:3]}")
    save("permit_reports.json", {"months": months, "skipped": meta["skipped"], "cache": meta["cache"]})
    stats["permit_reports"] = {"months": len(months), "first": months[0]["month"], "last": last, "skipped": len(meta["skipped"])}


def run_series(stats: dict) -> None:
    for name, fn, key in (("population.json", fetch_population, "Population"), ("migration.json", fetch_migration, "Births"),
                          ("rental_market.json", fetch_rental_market, "Average Rent")):
        try:
            rows = fn()
        except Exception as e:  # StatCan or CMHC down: keep last week's file rather than fail the weekly refresh
            if load(name) is None:
                raise
            print(f"::warning::{name}: source unreachable ({type(e).__name__}); keeping last saved data")
            stats.setdefault("kept_saved", []).append(name)
            continue
        check(len(rows) >= 5 and all(r.get(key) for r in rows[-3:]), f"{name}: series looks empty")
        save(name, rows)
        stats[name] = {"years": len(rows), "last": rows[-1]["Year"]}


def main() -> int:
    DATA.mkdir(exist_ok=True)
    stats: dict = {}
    try:
        hood_by_id = run_neighbourhoods(stats)
        run_assessment(stats, set(hood_by_id.values()))
        run_city_lots(stats)
        run_affordable(stats)
        run_infill(stats, hood_by_id)
        run_roads(stats)
        run_permits(stats)
        run_series(stats)
    except CheckFailed as e:
        print(f"CHECK FAILED: {e}", file=sys.stderr)
        return 1
    with open(DATA / "run_log.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"run_at": datetime.now().isoformat(timespec="seconds"), **stats}) + "\n")
    print(json.dumps(stats, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
