"""Build the Saskatoon Data Map: one self-contained HTML file plus latest-v1.json.

    python -m scripts.build_map          (run `python -m scraper.run` first)

Writes out/saskatoon-data-map.html, out/latest-v1.json and out/product-facts.json.
Everything comes from the verified files under data/ and the words in config/.
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / os.environ.get("LAB_OUT_DIR", "out")
DATA = ROOT / "data"
CONFIG = ROOT / "config"
TEMPLATES = ROOT / "templates"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
OPEN_STATUSES = {"Inventory", "Pending", "Hold", "Pre-Inventory"}


def j(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def cfg(name):
    return json.loads((CONFIG / name).read_text(encoding="utf-8"))


def money(v):
    return f"${round(v):,}"


def big(v):
    if v >= 1e9:
        return f"${v / 1e9:.2f} billion"
    if v >= 1e6:
        return f"${v / 1e6:.1f} million"
    return money(v)


def pct(x):
    return f"{x:.0f}" if abs(x) >= 10 else f"{x:.1f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------------ permits

HOME_KINDS = [("houses", ["single:new"]), ("suites", ["single:impr", "two-unit:impr", "row:impr", "apartment:impr", "garage:new", "garage:impr", "res-misc:new", "res-misc:impr"]),
              ("semis", ["two-unit:new"]), ("townhouses", ["row:new"]), ("apartments", ["apartment:new"])]


def permit_series(months):
    out = []
    for m in months:
        r = m["rows"]
        u = lambda keys: sum(r.get(k, {}).get("units", 0) for k in keys)
        rec = {"m": m["month"], "permits": r["total"]["permits"], "value": r["total"]["value"], "units": r.get("total-res", {}).get("units", 0),
               "res_value": r.get("total-res", {}).get("value", 0), "nonres_value": r.get("total-nonres", {}).get("value", 0),
               "demos": r.get("demolition", {}).get("permits", 0)}
        for k, keys in HOME_KINDS:
            rec[k] = u(keys)
        out.append(rec)
    return out


def check_template_words(content, tokens):
    """Every {number} in the words must be one this build knows, so a typo stops the build with a message."""
    bad = []
    texts = [content["intro"]["title"], content["intro"]["body"], *content["facts"]]
    for s in content["stories"]:
        texts += [s["title"], s["sub"], s["caption"]["title"], s["caption"]["body"]]
        for l in (s.get("show") or {}).get("layers", []):
            if l not in {"lots-available", "lots-sold", "affordable", "corridor"}:
                bad.append(f"story {s['id']}: unknown layer {l}")
        if (s.get("show") or {}).get("shade", "none") not in {"homevalue", "ratio", "infill", "nonres", "none"}:
            bad.append(f"story {s['id']}: unknown shade")
    for t in texts:
        for name in re.findall(r"\{([a-z0-9_]+)\}", t):
            if name not in tokens:
                bad.append(f"unknown number {{{name}}} in: {t[:60]}")
    if bad:
        sys.exit("config/lab-content.json has problems:\n  " + "\n  ".join(bad))


def main():
    hoods = j("neighbourhoods.geojson")
    assess = j("assessment_by_hood.json")
    lots = j("city_lots.json")
    afford = j("affordable_housing.json")
    infill = j("infill.json")
    roads = j("roads.json")
    permits = permit_series(j("permit_reports.json")["months"])
    pop, mig, rent = j("population.json"), j("migration.json"), j("rental_market.json")
    tax = cfg("tax-rates.json")
    content = cfg("lab-content.json")
    site = cfg("site.json")

    # Typed mill rates must reproduce the City's published current-year rates.
    cur, last = tax["current"], tax["years"][-1]
    assert cur["year"] == last["year"], "tax-rates.json: 'current' year must match the last year in the list"
    for k, fac in (("rate_residential", "residential"), ("rate_commercial", "commercial")):
        got = round(last["city"] * last[fac] / 1000, 7)
        assert abs(got - cur[k]["city"]) < 2e-7, f"tax-rates.json: {last['year']} City mill rate x {fac} factor = {got}, but the City publishes {cur[k]['city']}"
    years = [y["year"] for y in tax["years"]]
    assert years == list(range(years[0], years[0] + len(years))), "tax-rates.json: years must follow one another"

    # ---- neighbourhood properties
    afford_by_hood = Counter()
    for a in afford:
        afford_by_hood[a["hood"]] += a["aff"] or 0
    sold_by_comm = Counter(l["c"] for l in lots["lots"] if l["s"] == "Sold")
    for f in hoods["features"]:
        n = f["properties"]["name"]
        a = assess["by_hood"].get(n, {})
        f["properties"].update({
            "homes": a.get("homes", 0), "home_median": a.get("home_median"), "ratio": a.get("ratio_median"), "sales": a.get("sales", 0),
            "total_value": a.get("total_value", 0), "nonres_value": a.get("nonres_value", 0), "vacant": a.get("vacant_res_lots", 0),
            "fourplex": infill["four_unit_parcels"]["by_hood"].get(n, 0), "multi": infill["multi_unit_parcels"]["by_hood"].get(n, 0),
            "afford": afford_by_hood.get(n, 0), "lots_sold": sold_by_comm.get(n, 0),
        })

    # ---- tokens
    city = assess["city"]
    rated = [f["properties"] for f in hoods["features"] if f["properties"]["home_median"] and f["properties"]["homes"] >= 50]
    top, low = max(rated, key=lambda p: p["home_median"]), min(rated, key=lambda p: p["home_median"])
    ratio_ok = [f["properties"] for f in hoods["features"] if f["properties"]["ratio"] and f["properties"]["sales"] >= 30]
    rhi, rlo = max(ratio_ok, key=lambda p: p["ratio"]), min(ratio_ok, key=lambda p: p["ratio"])

    latest = permits[-1]["m"]
    ly, lm = int(latest[:4]), int(latest[5:])
    ytd = [p for p in permits if p["m"][:4] == str(ly)]
    ytd_last = [p for p in permits if p["m"][:4] == str(ly - 1) and int(p["m"][5:]) <= lm]
    last12 = permits[-12:]
    by_year = defaultdict(int)
    for p in permits:
        by_year[p["m"][:4]] += p["units"]
    full_years = {y: v for y, v in by_year.items() if sum(1 for p in permits if p["m"][:4] == y) == 12}
    best = max(full_years.items(), key=lambda kv: kv[1])
    if sum(p["units"] for p in ytd) > best[1]:
        best = (str(ly) + " (so far)", sum(p["units"] for p in ytd))
    units12 = sum(p["units"] for p in last12)

    sold = [l for l in lots["lots"] if l["s"] == "Sold" and l["d"]]
    comm = Counter(l["c"] for l in sold if l["c"] and l["c"] != "N/A").most_common(1)[0]
    avail = [l for l in lots["lots"] if l["s"] in OPEN_STATUSES]
    avail_top = Counter(l["c"] for l in avail if l["c"] and l["c"] != "N/A").most_common(1)
    this_year = str(date.today().year)

    fx = infill["four_unit_parcels"]["by_hood"]
    fx_top = max(((k, v) for k, v in fx.items() if k != "Unknown"), key=lambda kv: kv[1])
    mi = mig[-1]
    net = mi.get("Net Interprovincial Migration", 0)
    rate_res = cur["rate_residential"]["city"] + cur["rate_residential"]["library"]
    rate_com = cur["rate_commercial"]["city"] + cur["rate_commercial"]["library"]
    res100k, com100k = 100000 * cur["pov_residential"] * rate_res, 100000 * cur["pov_commercial"] * rate_com
    m0, m1 = tax["years"][0], tax["years"][-1]
    rent_rows = [r for r in rent if r["Average Rent"]]

    tokens = {
        "home_median_city": money(city["home_median"]), "homes_city": f"{city['homes']:,}",
        "value_top_hood": top["name"], "value_top": money(top["home_median"]), "value_low_hood": low["name"], "value_low": money(low["home_median"]),
        "sales_used": f"{city['sales']:,}", "ratio_city_pct": pct(city["ratio_median"] * 100),
        "ratio_high_hood": rhi["name"], "ratio_high_pct": pct(rhi["ratio"] * 100), "ratio_low_hood": rlo["name"], "ratio_low_pct": pct(rlo["ratio"] * 100),
        "lots_sold": f"{len(sold):,}", "lots_first_year": min(l["d"] for l in sold)[:4], "lots_top_community": comm[0], "lots_top_community_n": f"{comm[1]:,}",
        "lots_this_year": f"{sum(1 for l in sold if l['d'][:4] == this_year):,}", "this_year": this_year,
        "lots_available": f"{len(avail):,}",
        "afford_projects": str(len(afford)), "afford_units": f"{sum(a['units'] or 0 for a in afford):,}", "afford_affordable": f"{sum(a['aff'] or 0 for a in afford):,}",
        "afford_building_n": str(sum(1 for a in afford if (a["st"] or "").lower().startswith("under"))),
        "fourplex_parcels": f"{infill['four_unit_parcels']['total']:,}", "multi_parcels": f"{infill['multi_unit_parcels']['total']:,}",
        "fourplex_top_hood": fx_top[0], "fourplex_top_hood_n": f"{fx_top[1]:,}",
        "homes_ytd": f"{sum(p['units'] for p in ytd):,}", "homes_ytd_last": f"{sum(p['units'] for p in ytd_last):,}", "this_permit_year": str(ly),
        "latest_month_name": f"{MONTHS[lm - 1]} {ly}", "permit_first_year": permits[0]["m"][:4], "best_homes_year": best[0], "best_homes_n": f"{best[1]:,}",
        "permits_12m": f"{sum(p['permits'] for p in last12):,}", "value_12m": big(sum(p["value"] for p in last12)),
        "apt_share_12m": pct(100 * sum(p["apartments"] for p in last12) / units12) if units12 else None,
        "tax_year": str(cur["year"]), "tax_home_median": money(city["home_median"] * cur["pov_residential"] * rate_res),
        "tax_res_100k": money(res100k), "tax_com_100k": money(com100k), "tax_com_more_pct": pct(100 * (com100k / res100k - 1)),
        "mill_first": f"{m0['city'] + m0['library']:.4f}", "mill_first_year": str(m0["year"]), "mill_last": f"{m1['city'] + m1['library']:.4f}", "mill_last_year": str(m1["year"]),
        "pop_first": f"{pop[0]['Population']:,}", "pop_first_year": str(pop[0]["Year"]), "pop_last": f"{pop[-1]['Population']:,}", "pop_last_year": str(pop[-1]["Year"]),
        "pop_growth_pct": pct(100 * (pop[-1]["Population"] / pop[0]["Population"] - 1)),
        "mig_year": str(mi["Year"]), "immigrants": f"{mi['Immigrants']:,}", "net_interprov_abs": f"{abs(net):,}",
        "net_interprov_dir": "moved to" if net < 0 else "moved here from",
        "rent_last": money(rent_rows[-1]["Average Rent"]), "rent_last_year": str(rent_rows[-1]["Year"]),
        "rent_first": money(rent_rows[-11]["Average Rent"]) if len(rent_rows) > 11 else money(rent_rows[0]["Average Rent"]),
        "rent_first_year": str(rent_rows[-11]["Year"] if len(rent_rows) > 11 else rent_rows[0]["Year"]),
        "vacancy_last": f"{rent_rows[-1]['Vacancy Rate']}%",
        "total_value_city": big(city["total_value"]), "nonres_share": pct(100 * city["nonres_value"] / city["total_value"]),
    }
    if avail_top:
        tokens.update({"lots_avail_top": avail_top[0][0], "lots_avail_top_n": str(avail_top[0][1])})
    tokens = {k: v for k, v in tokens.items() if v is not None}
    # Numbers that can be missing on a given week; the page skips the words that use them.
    check_template_words(content, set(tokens) | {"lots_avail_top", "lots_avail_top_n", "apt_share_12m"})

    data = {
        "meta": {"schema": 1, "built": datetime.now(timezone.utc).isoformat(timespec="seconds"), "latest": latest,
                 "latest_label": tokens["latest_month_name"], "attribution": site["attribution"],
                 "assessed_properties": assess["meta"]["properties"], "min_group": assess["meta"]["min_group"]},
        "hoods": hoods,
        "lots": [[l["lon"], l["lat"], l["a"], l["c"], l["k"], l["s"], l["p"], l["z"], l["ac"], l["d"]] for l in lots["lots"]],
        "affordable": afford,
        "corridor": infill["corridor"],
        "roads": [[r["t"], r["n"], r["g"]["coordinates"] if r["g"]["type"] == "LineString" else r["g"]["coordinates"][0]] for r in roads if r["g"]],
        "series": {"permits": permits, "lots_by_year": lots["sold_by_year"], "population": pop, "migration": mig, "rent": rent, "tax": tax["years"]},
        "tokens": tokens,
        "content": content,
    }
    OUT.mkdir(exist_ok=True)
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    html = (TEMPLATES / "map.html").read_text(encoding="utf-8")
    html = html.replace("/*__LEAFLET_CSS__*/", (TEMPLATES / "vendor" / "leaflet.css").read_text(encoding="utf-8"))
    html = html.replace("/*__LEAFLET_JS__*/", (TEMPLATES / "vendor" / "leaflet.js").read_text(encoding="utf-8"))
    html = html.replace("/*__DATA_URL__*/", site.get("data_url", ""))
    html = html.replace("/*__DATA__*/", blob.replace("</", "<\\/"))
    (OUT / "saskatoon-data-map.html").write_text(html, encoding="utf-8")
    (OUT / "latest-v1.json").write_text(blob, encoding="utf-8")
    (OUT / "product-facts.json").write_text(json.dumps(tokens, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"built {OUT / 'saskatoon-data-map.html'} ({len(html) / 1e6:.1f} MB), data through {latest}")


if __name__ == "__main__":
    main()
