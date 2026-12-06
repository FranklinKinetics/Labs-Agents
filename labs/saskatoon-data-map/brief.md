# Brief: Saskatoon Data Map

Mack, 2026-12-06. Brandon asked for "another Regina data map but for Saskatoon", replicating as much of the data as possible, plus any new sources worth using. Build: `FranklinKinetics/saskatoon-data-map` (working, private until G1).

## Verdict
Buildable now, and in one way better than Regina: Saskatoon publishes **every property's assessment and the sale prices behind it**, which Regina's map had to estimate from the Census. The one big loss: **Saskatoon publishes no permit-by-permit data**, so there are no permit dots. Permits are charted from 142 monthly PDF reports instead (back to January 2015, longer than Regina's history).

## Regina's sources, matched

| Regina Data Map | Saskatoon | Status |
|---|---|---|
| Building permits, one row per permit (City open data) | Monthly Building Permit Reports, PDF, totals by class only, Jan 2015 to Oct 2026 | **Replicated as charts.** Every report is read and must add up to its own totals; all 142 do. No addresses, so no dots. |
| Zoning districts | Parcel layer with zone per parcel (78,893 parcels) | Not mapped in v1 (too heavy for one file). Used instead: lots allowing four units (11,793) and multiple-unit buildings (2,297), per neighbourhood. |
| Rezonings (spotted from zoning snapshots) | Same method possible on the parcel layer | Later: start saving weekly zone snapshots, then diff. |
| Proposed development notices | Land Use Application Reports, PDF, stop at Dec 2024 | **Gap.** Stale source. |
| Address points, streets | Parcel layer has full addresses; road network layer | Roads: replicated (major roads). |
| Community association boundaries | 97 neighbourhood polygons | Replicated. |
| Census income, shelter cost, home value | Replaced by the City's own assessments | **Better than Regina.** |
| StatCan population, components of change | Same tables (Saskatoon CY 2954; Saskatoon CMA 35) | Replicated. |
| CMHC rent and vacancy | Same table (CSD 4711066) | Replicated. |
| Property tax rates (typed from bylaws) | Mill rate history PDF 2018 to 2026, plus published 2026 tax rates | Replicated; the build checks typed rates against the published ones. |

## New sources used in v1 (Abundance)
1. **Property assessments with adjusted sale prices** (76,373 properties, 13,007 sales). Shown only as neighbourhood medians. Gives two new views: what a typical home is assessed at, and **assessed vs. what homes actually sold for** by neighbourhood (Pleasant Hill 110%, Kelsey-Woodlawn 96%, citywide 101%).
2. **City land inventory** (3,823 lots): the City is a land developer. 3,578 lots sold since 2004 (Aspen Ridge 1,233); 202 for sale, pending or on hold now, some with prices.
3. **Affordable housing projects** (109 projects, 1,411 affordable homes of 3,489), with status, funding program and expected finish.
4. **Zoning that already allows more homes**: four-unit lots and multiple-unit lots, and the proposed corridor growth area.
5. **Monthly permit reports since 2015**, split by type: houses, suites, semis, townhouses, apartments. Finding: 2026 is a record (4,207 homes through October vs 3,383 a year earlier); apartments are about half of new homes.

## Found, not used yet (ideas, ranked by Call Path strength)
1. **Non-Standard Procurement** (703 City contracts awarded without a full tender: department, vendor, amount, reason, 2022 on). Speaks straight to business owners who sell to the City. Company names are public entities, so guardrail 11 allows it. Could be its own small Lab ("What Saskatoon buys without a tender").
2. **Transit GTFS** (54 routes, 1,375 stops, 131,325 stop times): "homes within a 5-minute walk of a bus every 15 minutes", joined to the four-unit lots.
3. **Parcel zoning snapshots** → a rezoning tracker, as Regina has.
4. **Water main, sewer lining and road project layers** (several years): where streets will be dug up; useful to trades firms.
5. **Ward summaries** (new water/sewer connections, road lane-km by ward, 2023 to 2025).
6. **A two-city view**: the same StatCan, CMHC and tax tables now exist for Regina and Saskatoon. One "Regina vs Saskatoon" page is cheap.

## Licences (Vera to check independently)

| Source | Terms | Notes |
|---|---|---|
| City of Saskatoon (all layers and PDFs) | No formal open licence. The open data site says: "please treat this as a broad license to use the currently published data on the City of Saskatoon website ('Information') for your own analysis and applications", copyright stays with the City, no warranty, credit appreciated but not required. | **Flag for Vera:** "your own analysis and applications" covers a free public map; republishing raw data files is less clear, so v1 offers **no raw downloads** (Regina's map does). The assessment layer is the one behind the City's public assessment tool, not listed on the open data site's 19-item catalogue; all layers used are public and unauthenticated. |
| Statistics Canada | Statistics Canada Open Licence | Same attribution as Regina. |
| CMHC | CMHC terms, as used for Regina | Same as Regina. |

## Privacy (guardrail 11), decided in the build
- Assessments and sale prices are saved only as neighbourhood medians and totals, with at least 5 homes or sales per median. No property's value or sale price is on the map.
- "Tax Title" lots (land taken for unpaid tax, 42) are counted, never shown by address.
- No owner, buyer or company names. Affordable housing shows project names but not the organisation.

## Call Path (draft for Fenn)
The Hook is the same as Regina's: a map a business owner opens on a phone and recognises their city in. The Craft proof is stronger here: the City's own PDFs, 142 of them, read, checked to the dollar and charted every week with no one touching it. That is the automation pitch in miniature: **"your firm has reports like these too; we can make them read themselves and land on one page every Monday."** Leads to: automation (reporting/data pipelines) first, Rotor second.

## Next
1. Fenn: Lab page to the checklist (`wiki/loops/lab-release.md`), with the business-owner path.
2. Vera: clearance, including the City of Saskatoon terms above.
3. G1: Brandon makes the repo public and turns on Pages; the crew runs the first refresh.
