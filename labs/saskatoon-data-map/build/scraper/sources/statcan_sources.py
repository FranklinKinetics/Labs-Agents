"""Statistics Canada (WDS API) and CMHC series for Saskatoon.

Same tables as the Regina Data Map, pointed at Saskatoon:
- Population estimates, July 1: Table 17-10-0155-01, Saskatoon (CY), member 2954.
- Components of population change: Table 17-10-0149-01, Saskatoon (CMA), member 35.
- CMHC Rental Market Survey summary: Saskatoon (CY), census subdivision 4711066.
"""
import requests
from bs4 import BeautifulSoup

from scraper.sources.statcan import post_wds

POP_PID, POP_COORD = 17100155, "2954.0.0.0.0.0.0.0.0.0"
MIG_PID, MIG_GEO = 17100149, 35
MIG_COMPONENTS = {1: "Births", 2: "Deaths", 3: "Immigrants", 8: "Net Interprovincial Migration", 9: "Net Intraprovincial Migration"}
CMHC_URL = "https://www03.cmhc-schl.gc.ca/hmip-pimh/en/TableMapChart/TableMatchingCriteria"
CMHC_PARAMS = {"GeographyType": "CensusSubDivision", "GeographyId": "4711066", "CategoryLevel1": "Primary Rental Market",
               "CategoryLevel2": "Summary Statistics", "RowField": "TIMESERIES"}
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; saskatoon-data-map/0.1)"}


def fetch_population() -> list[dict]:
    p = post_wds([{"productId": POP_PID, "coordinate": POP_COORD, "latestN": 15}])[0]
    if p["status"] != "SUCCESS":
        raise RuntimeError(f"StatCan population request failed: {p}")
    return [{"Year": int(x["refPerRaw"][:4]), "Population": int(x["value"])} for x in p["object"]["vectorDataPoint"]]


def fetch_migration() -> list[dict]:
    res = post_wds([{"productId": MIG_PID, "coordinate": f"{MIG_GEO}.{c}.1.1.0.0.0.0.0.0", "latestN": 15} for c in MIG_COMPONENTS])
    by_year: dict[int, dict] = {}
    for e in res:
        if e["status"] != "SUCCESS":
            raise RuntimeError(f"StatCan migration request failed: {e}")
        field = MIG_COMPONENTS[int(e["object"]["coordinate"].split(".")[1])]  # replies can come back out of order
        for x in e["object"]["vectorDataPoint"]:
            y = int(x["refPerRaw"][:4])
            by_year.setdefault(y, {"Year": y})[field] = int(x["value"])
    return [by_year[y] for y in sorted(by_year)]


def _n(t: str):
    t = t.replace(",", "").strip()
    try:
        return float(t)
    except ValueError:
        return None


def fetch_rental_market() -> list[dict]:
    resp = requests.get(CMHC_URL, params=CMHC_PARAMS, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    table = BeautifulSoup(resp.text, "html.parser").find("table")
    rows = []
    for tr in table.find_all("tr") if table else []:
        c = [x.get_text(strip=True) for x in tr.find_all(["th", "td"])]
        if c and "October" in c[0]:
            rows.append({"Year": int(c[0].split()[0]), "Vacancy Rate": _n(c[1]), "Average Rent": _n(c[5]), "Units": _n(c[11])})
    return rows
