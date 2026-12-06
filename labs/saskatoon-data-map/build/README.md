# Saskatoon Data Map (build)

A free interactive map of Saskatoon: what homes are assessed at, how that compares with what they sold for, what is being built, the land the City sells, affordable housing projects and where zoning already allows four homes on a lot. Made by Franklin Kinetics. Sister to the Regina Data Map (`franklinkinetics/regina-data-map`).

**Status:** working build, not public. It lives here in the Labs repo until Brandon creates its own public GitHub repository (see `QUEUE.md`). The weekly-refresh workflow in `.github/workflows/` only runs once it has that repo.

## Run it

```
pip install -r requirements.txt
python -m scraper.run          # download and check (about 2 minutes; the first run reads 140+ PDFs)
python -m scripts.build_map    # writes out/saskatoon-data-map.html, out/latest-v1.json, out/product-facts.json
```

Open `out/saskatoon-data-map.html` in any browser. It is one self-contained file and works offline.

## What is on it, and how it differs from Regina

| Regina Data Map | Saskatoon Data Map |
|---|---|
| Every building permit as a dot (City open data, one row per permit) | **Not available:** Saskatoon publishes permits only as monthly totals (PDF). Read from every Monthly Building Permit Report since January 2015 (142 months), so the permit *history* is longer than Regina's, but it is charted, not mapped. |
| Zoning districts | Not mapped in v1 (78,893 parcels is too heavy for one file). Instead: lots where zoning already allows four units (11,793) and multiple-unit buildings (2,297), counted per neighbourhood, plus the proposed corridor growth area. |
| Rezonings spotted week to week; proposed development notices | Not yet: Saskatoon's land use application reports are PDFs that stop at December 2024. |
| 2021 Census income and home value by community association | Replaced by something better: **the City's own property assessments**, 76,373 properties, summarised by neighbourhood. |
| Population, components of change (StatCan), rent and vacancy (CMHC) | Same tables, pointed at Saskatoon. |
| Property tax rates typed from the yearly bylaw | Mill rates and factors 2018 to 2026 typed from the City's mill rate history PDF (`config/tax-rates.json`); the build checks them against the City's published 2026 tax rates. |
| (none) | **New:** assessed vs. sold, by neighbourhood (13,007 sales). **New:** City land sales since 2004 (3,578 lots) and lots for sale now. **New:** affordable housing projects (109). |

## Checks (a failed check stops the refresh; the last good map stays live)

- Every monthly permit report must add up: its building classes must sum to its own printed totals.
- No source may drop more than 20% from last week; minimum counts for every layer.
- At least 90% of assessed properties must match a neighbourhood on the map.
- The typed 2026 mill rate times its factor must equal the City's published 2026 tax rate.
- Every `{number}` in `config/lab-content.json` must be one the build knows.

## Privacy (guardrail 11)

- Assessments and sale prices are read per property and saved **only** as neighbourhood medians and totals; a median needs at least 5 homes or sales.
- City lots in the "Tax Title" class (land taken for unpaid tax) are counted, never shown.
- No owner, buyer, applicant or company names. Affordable housing projects are shown without the organisation's name.

## Words on the map

`config/lab-content.json` holds the opening message, six stories and the "Did you know?" facts, with live `{numbers}` filled in from the data (`out/product-facts.json` lists every number and its current value). Same rules as the Regina map's `CONTENT-GUIDE.md`.

## Licence

Code: MIT (`LICENSE`). Data: City of Saskatoon information used under the City's open data terms of use (no formal open licence yet; see `../brief.md`), Statistics Canada Open Licence, CMHC terms. Keep the attribution the map shows.
