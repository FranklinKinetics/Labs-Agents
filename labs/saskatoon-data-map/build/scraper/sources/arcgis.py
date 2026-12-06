"""Read a City of Saskatoon ArcGIS layer (FeatureServer or MapServer) in pages.

Every Saskatoon layer used here is public and read through the ArcGIS REST
query endpoint the City's own web maps use. Each layer caps a reply at its
maxRecordCount, so this pages by resultOffset until a short page comes back.
"""
import time

import requests

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; saskatoon-data-map/0.1; +https://franklinkinetics.com)"}
RETRY_WAITS = (10, 30)


def _get(url: str, params: dict) -> dict:
    for wait in (*RETRY_WAITS, None):
        try:
            resp = requests.get(url, params=params, headers=HEADERS, timeout=120)
            resp.raise_for_status()
            d = resp.json()
            if "error" in d:
                raise RuntimeError(f"{url}: {d['error']}")
            return d
        except (requests.ConnectionError, requests.Timeout) as e:
            if wait is None:
                raise
            print(f"  {type(e).__name__} on {url}; retrying in {wait}s")
            time.sleep(wait)


def count(layer_url: str, where: str = "1=1") -> int:
    return _get(layer_url + "/query", {"where": where, "returnCountOnly": "true", "f": "json"})["count"]


def fetch(layer_url: str, fields: str = "*", where: str = "1=1", geometry: bool = True,
          page: int | None = None, simplify_m: float | None = None) -> list[dict]:
    """Return GeoJSON-like features [{"properties": {...}, "geometry": {...} | None}] in WGS84."""
    info = _get(layer_url, {"f": "json"})
    page = page or info.get("maxRecordCount") or 1000
    oid = info.get("objectIdField") or next((f["name"] for f in info.get("fields", []) if f.get("type") == "esriFieldTypeOID"), "OBJECTID")
    out, offset = [], 0
    while True:
        params = {"where": where, "outFields": fields, "returnGeometry": "true" if geometry else "false",
                  "outSR": "4326", "f": "geojson", "resultOffset": offset, "resultRecordCount": page,
                  "orderByFields": oid}
        if simplify_m:
            params["maxAllowableOffset"] = simplify_m / 111_000  # metres to degrees, roughly
        batch = _get(layer_url + "/query", params).get("features", [])
        out += [{"properties": f.get("properties") or {}, "geometry": f.get("geometry")} for f in batch]
        if len(batch) < page:
            break
        offset += len(batch)
    return out
