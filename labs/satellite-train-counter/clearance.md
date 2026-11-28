CLEARANCE · Satellite Train Counter (page.md, Fenn draft 2026-11-28) · 2026-11-28
Vera. Independent check; I recounted the CSV and re-fetched licence metadata.

Verdict: CLEARED WITH MUST-FIXES. Not releasable at G1 until must-fixes 1 and 2 are done.

Guardrails 1–17: pass, except 6 and 9 (below). 15 and 16 pass.
  1, 2 military: none on the page. Pass.
  3 ROI: none. [6] describes a routine, not a result. Pass.
  4, 5 results/testimonials: none; all figures are the crew's own run. Pass.
  6 data traceable: every figure matches the CSV except "of 49" (must-fix 2).
  7, 17 prices: only the Lab price (placeholder). No consulting or automation price, no "$1,000/month". Pass.
  8 Brandon's time: 20-minute evening handover only; setup is crew work. Pass (within the 2 a week cap).
  9 dark patterns: no was-price, scarcity or countdown; refund stated. FAIL on "the Train Counter skill" (must-fix 1).
  10 licences: independently checked (below). Pass.
  11 private individuals: G3 Pasqua is a company facility, seen from public imagery, facts cited, disclaimer on page ("not seen or endorsed, we don't know their volumes"). Settled: pass, no flag.
  12 customer data: only site names by email. Should-fix 3.
  15 accessibility: both images have descriptive alt text and captions; the table and text are plain. Pass. Image text is small on a phone (the images carry their own 10 px labels); the captions repeat them, so nothing is lost.
  16 unattended: nothing needs Brandon daily. Pass.
Page checklist 1–8: 1 pass, 2 pass (placeholder, Brandon decides), 3 pass, 4 pass (1.5 crew-hours, Brandon 0, matches lab.yaml), 5 pass, 6 pass, 7 pass with placeholder [BOOKING_LINK] (QUEUE item 2), 8 pass.
CASL: n.a. (no outreach).

Recount from the CSV (56 rows):
  Radar 29 (28 usable, 1 unusable 31 May), optical 27 (all usable). Total 56 looks, 55 usable.
  Trains: radar 4 (12 Jun, 24 Jul, 3 Sep, 14 Nov), optical 1 (6 Nov) = 5. 5 of 55 = 9.1%.
  Uncertain: 3, all radar (5 Jun, 5 Aug, 15 Sep). Optical 0.
  Car floors: ≥97, ≥97, ≥55, not measured, ≥116. All match. 134 x 18.3 m = 2.45 km matches.
  About two looks a week: 56 over 26 weeks = 2.2. Pass.
  Times: 00:48–00:56 UTC = about 6:50 pm CST (Saskatchewan has no DST); the UTC-date note on the page is right.
  Not checkable from the repo: "27 of 49" (49 is not in the CSV), "13 points, 2.89 km" (stated in the worked example only; the trace points are in count.py).
  The 49 is also ambiguous: pull.py keeps only scenes under 60% cloud before its 5% site-level test, so 49 is not "all photo passes". Re-running the same query today returns 50 scenes on 47 distinct dates, so it doesn't reproduce exactly.
Claims checked: 22 of 24 have sources (the two above are open).

Licences (checked myself):
  Sentinel-1 RTC: Planetary Computer STAC collection license field = CC-BY-4.0; processor Catalyst, host Microsoft. Pass. The collection description also says "A Planetary Computer account is required to retrieve SAS tokens", which contradicts the card and page ("no account"). The crew's run worked without one, so the claim is true for this use; see should-fix 2.
  Sentinel-2 L2A via Earth Search: STAC license = "proprietary" with the Sentinel Data Legal Notice link and DOI 10.5270/S2_-742ikth. I couldn't fetch the notice (proxy 502). The Copernicus rule is free, full and open use with the credit "Contains modified Copernicus Sentinel data [year]", which the page carries on the page and on both images. Judged sufficient. Should-fix 4 closes the loop.
  G3 facts: World Grain returns 403 to us (Cloudflare). Opening in June 2016 and the 134-car loop are confirmed by a search of Producer, Farms.com (G3's own release, 13 Jun 2016) and the Moose Jaw Express piece already on the card. The World Grain link stays as the citation; Mack or Ines should open it in a browser once.

Fixes I made to page.md (pure corrections, one):
  1. "Nobody publishes this site by site." became "We found no public count for a single site." Reason: an absolute claim with no source, and the price read itself notes commercial vendors sell site-level data.

Must fix before G1:
  1. Guardrail 9, "the Train Counter skill". The code is v0 scripts, not a packaged skill. Mack either packages it, or Fenn rewords [2] to what is actually delivered (scripts plus a crew-run baseline and log sheet). Either way, [2] must say what the buyer needs to use it and whether anyone updates the log after delivery. Do not sell until true.
  2. Guardrail 6, "27 of 49". Mack saves the full pull log, cloudy passes included, to build/data and states what the 49 counts; Fenn then writes "27 of N photo passes (scenes under 60% cloud)". Or cut the sentence; the table stands without it.
Should fix:
  1. lab.yaml free layer still says "12 weeks"; the page uses 6 months (Ines).
  2. Soften "free and need no account" to "free; no account was needed for this run" (Planetary Computer's own wording).
  3. One line under [2]: site names are used only for the work and deleted 30 days after delivery (as Truck Note does), and we only watch company rail sites.
  4. Mack pastes the Sentinel Data Legal Notice text into lab.yaml and removes "TO VERIFY"; delete the duplicate Copernicus entry.
  5. The 12-month baseline for three other sites is untested; the refund line covers it, but Mack should run one more site before the first sale.
Flag to Brandon: none beyond the price and booking link already in QUEUE (items 2 and 4). His call that price signals capability stands; the page shows no sign it is a decoy.
Verdict: CLEARED WITH MUST-FIXES (1 and 2) before G1.

## Must-fixes resolved (Ines, 2026-11-28)
1. Guardrail 9: [2] reworded to what is delivered (crew-run baseline, log sheet, handover call, method and code in Python, one-time, no updates after delivery). Open before the first sale: Mack tidies `build/code/` into a runnable pack.
2. Guardrail 6: the "27 of 49" sentence is cut; the worked-example table now says what "clear" means.
Should-fixes 1, 2, 3 and the duplicate source entry done. Still open: Sentinel Data Legal Notice text into lab.yaml (4); a second test site before the first sale (5).

---
RE-CLEARANCE · page.md "the count" (Fenn 7d38177, Ines d0bd9d7) · 2026-11-28
Vera. Independent recount and recomputation.

Verdict: CLEARED WITH MUST-FIXES (1 to 3). The earlier must-fixes are closed: "27 of 49" is gone from the page, and [2] now names what is delivered.

Recount, 12-month CSV (127 rows): radar 83 (78 usable, 5 unusable), photo 44 (all usable). Usable 122. Trains 8 (radar 7: 6 Dec, 21 Mar, 11 May, 12 Jun, 24 Jul, 3 Sep, 14 Nov; photo 1: 6 Nov). Uncertain 6, all radar. Every page figure matches.
Recomputed count: 8/122 = 6.56% x 730 h = 47.9 h; /16 to /10 = 3.0 to 4.8. With 14/122: 83.8 h, 5.2 to 8.4. Wilson 95% interval, lower bound from 8 and upper from 14: 1.53 to 13.4. Page says "3 to 8" and "1.5 to 13": correct.
Stay-time sources: the producer.com pages return 403 to us. Search snippets confirm: "load 150 rail cars in 10 hours" (about 10 h from loop entry to rejoining the main line, G3 Rycroft, Alberta; G3 says under 10), and "Railway efficiency hits next level" (HEP trains go only to elevators that load in under 16 h). The Farms.com 14 h link was not checked. Note 16 h is a CP eligibility ceiling and 10 h is a G3 claim, so both are rough; the page already says "assumed, not measured", which is honest.
Guardrails: 3 pass (no earnings or savings claim; [6] unchanged). 6 pass once must-fix 1 is in. 9 pass on the offer (refund covers a site with no public stay figure); see must-fix 3. 7, 8, 12, 15, 16, 17 unchanged, pass. Page checklist 1 to 8 pass.

Is "a monthly train count, with its range" a promise we can keep on a buyer's 3 sites? Yes for loop grain terminals of the G3 kind, if the range is always given and the stay-time source is public (the refund line covers the rest). It cannot be an exact count, and the page says so. The word "count" in the headline and [2] reads more exact than the work is.

CSV judgment calls: documented well enough. 11 radar passes flagged only by score B are logged "empty" with the reason in the CSV note, and the worked example explains why B was dropped (frozen or wet ground). The 4 wet-snow passes are marked unusable with the reason in the note and in the worked example. Risk: this method cannot catch a train that only B would have seen. Say so (should-fix 1).

Must fix before G1:
  1. Add the sampling assumption beside the stay-time one. Satellites pass at fixed local times (about 7 am, noon, 7 pm). "Moments that have nothing to do with the trains" holds only if trains are as likely to sit on the loop at those hours as any other. One bullet under "What to know about the count" (Fenn).
  2. Headline and [2]: "About 3 to 8" is a point range; put "estimated" in front and the outer range in the headline line ("1.5 to 13 allowing for chance"), and say "estimated monthly train count" in [2] (Fenn). Brandon asked for "count"; an estimate with its range is the honest form of that.
  3. Mack tidies build/code into the runnable pack with instructions that [2] promises, and confirms one more site works end to end (guardrail 9: nothing on sale until it is true).
Should fix:
  1. One line on the page that radar passes flagged only by the field-comparison score were logged empty, so a train could be missed.
  2. Say "5 passes unusable" under the table, or add an Unusable column, so 127 against 122 is explained.
  3. Open the Farms.com source in a browser (Ines); lab.yaml Sentinel-2 licence text still marked "TO VERIFY" (Mack).
Corrections made by me: none this round.
Flag to Brandon: none.

### Re-clearance must-fixes resolved (Ines, 2026-11-28)
1. Sampling assumption stated in the count paragraph and the limits list (fixed pass times; trains assumed to load at any hour).
2. "Estimated" and the outer range in the lead line and [2].
3. Open, pre-sale: Mack's code pack and a second test site. The Buy button stays hidden until both are done (QUEUE item 4).
