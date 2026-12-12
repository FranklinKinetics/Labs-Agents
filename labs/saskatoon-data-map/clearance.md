CLEARANCE · Saskatoon Data Map (map build and page draft) · 2026-12-06
Vera. Checked inline in the session that built it (as for Truck Note to Invoice); an independent re-read at G1 is welcome.

Guardrails 1–17: pass, after one fix made during clearance (below).
  1/2 military, course: none, on the page or the map.
  3 ROI: [6] describes a routine; no saving, speed or money claim.
  4/5 results, testimonials: none.
  6 traceable: all 4 figures on the page and every number on the map come from the build's `product-facts.json`, which is computed from saved source files. The typed tax rates are checked by the build against the City's published 2026 rates.
  7/17 prices: the map is free; no consulting or automation price anywhere.
  8 Brandon's time: none needed per user.
  9 dark patterns: none.
  10 licences: StatCan Open Licence and CMHC as for Regina. City of Saskatoon has no formal open licence. Its open data site grants "a broad license to use the currently published data ... for your own analysis and applications", with copyright kept by the City, no warranty, and credit appreciated but not required. A free public map is an application; credit is given on the map and the page. Raw data downloads are left out (unlike Regina) because republishing files is less clearly covered. The map's own data file (`latest-v1.json`) holds only what the map shows. Judged not close enough to flag: low risk, City credited, and the City invites applications.
  11 private individuals:
     - Assessments and sale prices: neighbourhood medians only, at least 5 behind each. Pass.
     - Tax Title lots: counted, never shown. Pass.
     - City lots sold: address, class and sale date, no buyer. Same standard as Regina's permits by address. Pass.
     - FIXED during clearance: 16 affordable housing projects list women and children fleeing domestic violence among the people they serve. The map showed their addresses (though not who they serve). They now have no pin, no address and no name; they count in neighbourhood totals only, and the map says so. Repo commit 6051461. Their addresses remain in the first commit of both repos (both private, and the City publishes them); no history rewrite needed.
  12 customer data: the map collects nothing. Google Fonts loads, as on Regina.
  13 Rotor Core: none.
  14 nudges: yes.
  15 accessibility: map has text labels, a table view (Places) and chart text alternatives; tested at phone width (390 px). Colour is never the only signal in the legend (labels on every band).
Page checklist 1–8:
  1 job in owner's words: pass. 2 price: "Free", pass. 3 two minutes on a phone: pass. 4 Speed: pass (refresh at release).
  5 Rotor Lesson: pass. 6 business-owner path: pass after fix (below). 7 one CTA: pass, booking link pending. 8 none of the banned items: pass.
Claims checked: 8 of 8 have sources (product-facts.json, build of 2026-12-06).
  FIXED during clearance: [6] said the map "reads 142 PDF reports every week". It reads each new report as it appears and keeps the earlier ones; reworded.

Must fix before G1: none open.
Must fix before release: [BOOKING_LINK] (QUEUE item 2); refresh the four figures and "142" on release day; make the repo public and turn on Pages (G1 itself).
Nice to fix: the page headline says "worth"; the map answers with City assessments, which the page names in [3]. Fine as is; Fenn may prefer "assessed at". The page viewport uses viewport-fit=cover without safe-area padding (cosmetic on iPhone notches).
Open question (not a flag): should the map itself carry the one call CTA, or only the page? Same question for the Regina retrofit. Ines to decide with the retrofit.
Flag to Brandon: none.
Verdict: CLEARED for G1.

2026-12-12 · release-day re-check (Vera): figures refreshed from the build of 2026-12-12 (lots sold 3,578 → 3,582; others unchanged; still 142 reports, latest October 2026). The booking link doesn't exist yet, so the one CTA is "Start a conversation" → franklinkinetics.com/contact?ref=saskatoon-data-map until QUEUE item 2 is done. Still one CTA, still tracked by ref: pass as a stand-in. No new flags.
