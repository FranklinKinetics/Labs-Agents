"""City of Saskatoon Monthly Building Permit Reports (PDF, one per month since 2015).

Saskatoon does not publish permit-by-permit open data the way Regina does. It does
publish a monthly summary: permits, new homes and declared value, by building class,
for the month and the year to date. This reads every report linked from the City's
"Permit Data & Reports" page and keeps the month's own figures.

Source quirks handled here (observed in the real files):
- File names change over the years (monthly_report_apr_2015.pdf,
  monthly_building_permit_report_-_oct_2020.pdf, monthlybuildingpermitreport_june_2026.pdf),
  so the month comes from the "As of Date" printed inside the report, not the file name.
- Values are in thousands of dollars ("Value ($,000)").
- Class labels wrap onto a second line with a description in brackets; only lines that
  carry numbers are read, and the "New"/"Impr" marker on the line decides the kind.
"""
import io
import re
from datetime import date
from urllib.parse import urljoin

import requests
import pdfplumber

PAGE_URL = "https://www.saskatoon.ca/services-residents/homebuilding-renovations-improvements/building-property-information/permit-data-reports"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; saskatoon-data-map/0.1; +https://franklinkinetics.com)"}

# Report row label -> short key. Order matters: longer labels first.
CLASSES = [
    ("Residential Detached Garages", "garage"),
    ("Residential Miscellaneous", "res-misc"),
    ("Single Family Dwelling", "single"),
    ("Two Family Dwelling", "two-unit"),
    ("Row Housing", "row"),
    ("Apartments", "apartment"),
    ("Assembly", "assembly"),
    ("Commercial", "commercial"),
    ("Industrial", "industrial"),
    ("Institutional", "institutional"),
    ("Misc/Temp", "misc"),
    ("Misc / Temp", "misc"),
]
TOTALS = [
    ("Total Residential and Non-Residential", "total"),
    ("Total Non-Residential", "total-nonres"),
    ("Total Residential", "total-res"),
    ("Demolitions", "demolition"),
]
NUM = r"-?[\d,]+"
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def list_reports() -> list[str]:
    resp = requests.get(PAGE_URL, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    links = re.findall(r'href="([^"]+\.pdf)"', resp.text, flags=re.I)
    keep = [urljoin(PAGE_URL, l) for l in links if re.search(r"monthly.?(building.?permit.?)?report", l, re.I)]
    return sorted(set(keep))


def _nums(text: str) -> list[int]:
    return [int(x.replace(",", "")) for x in re.findall(r"(?<![\w.])" + NUM + r"(?![\w.])", text)]


def parse_report(pdf_bytes: bytes) -> dict:
    """Return {"month": "YYYY-MM", "rows": {key: {"permits", "units", "value"}}} for the month's own columns."""
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        text = "\n".join(p.extract_text() or "" for p in pdf.pages)
    m = re.search(r"As of Date:\s*(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        month = f"{int(m.group(3)):04d}-{int(m.group(1)):02d}"
    else:  # older reports: "THIS YEAR - 2017" and "This Month - APRIL"
        y = re.search(r"THIS YEAR\s*-\s*(\d{4})", text)
        mo = re.search(r"This Month\s*-\s*([A-Za-z]+)", text)
        if not (y and mo) or mo.group(1)[:3].upper() not in MONTHS:
            raise ValueError("no report month found")
        month = f"{int(y.group(1)):04d}-{MONTHS.index(mo.group(1)[:3].upper()) + 1:02d}"

    rows: dict[str, dict] = {}
    current = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        label = next(((k, key) for k, key in TOTALS if line.startswith(k)), None)
        if label is None:
            cls = next(((k, key) for k, key in CLASSES if line.startswith(k)), None)
            if cls:
                current = cls[1]
        # Kind marker: "New", "Impr" or "Demo" standing alone on the line.
        kind = re.search(r"(New|Impr|Demo)\s+-?\d", line)  # the PDF sometimes glues the marker to the word before it
        if label:
            key, rest = label[1], line[len(label[0]):]
        elif kind and current:
            key, rest = f"{current}:{kind.group(1).lower()}", line[kind.end(1):]
        else:
            continue
        n = _nums(rest)
        if len(n) < 3:
            continue
        if key in rows:
            continue  # first match wins (descriptions can repeat words)
        rows[key] = {"permits": n[0], "units": n[1], "value": n[2] * 1000}
    return {"month": month, "rows": rows}


def check_report(rep: dict) -> None:
    """The report must add up: the classes sum to the printed totals."""
    r = rep["rows"]
    if "total" not in r:
        raise ValueError(f"{rep['month']}: no grand total row")
    cls = [k for k in r if ":" in k and not k.startswith("demolition")]
    for f in ("permits", "value"):
        s = sum(r[k][f] for k in cls)
        t = r["total"][f]
        tol = 2 if f == "permits" else max(5000 * len(cls), 0.002 * t)  # rounding to $,000 per row
        if abs(s - t) > tol:
            raise ValueError(f"{rep['month']}: classes add to {s} {f}, report says {t}")


def fetch_permit_reports(cache: dict | None = None) -> tuple[list[dict], dict]:
    """Every month the City has published. `cache` maps URL -> parsed report so old
    PDFs are not re-downloaded each week. Returns (months sorted, meta)."""
    cache = dict(cache or {})
    urls = list_reports()
    out, skipped = {}, []
    for url in urls:
        rep = cache.get(url)
        if rep is None:
            resp = requests.get(url, headers=HEADERS, timeout=120)
            if resp.status_code == 404:
                skipped.append({"url": url, "why": "404"})
                continue
            resp.raise_for_status()
            try:
                rep = parse_report(resp.content)
                check_report(rep)
            except ValueError as e:
                skipped.append({"url": url, "why": str(e)})
                continue
            cache[url] = rep
        out.setdefault(rep["month"], rep)  # a month linked twice keeps the first copy
    months = [dict(month=k, **{kk: vv for kk, vv in v.items() if kk != "month"}) for k, v in sorted(out.items())]
    return months, {"reports_linked": len(urls), "months": len(months), "skipped": skipped, "cache": cache}
