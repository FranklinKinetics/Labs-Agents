# Page draft · Saskatoon Data Map (Fenn, 2026-12-06)

Status: **G1 passed 2026-12-12**; release copy is in `squarespace/build-sheet.md` (figures refreshed 2026-12-12). Built to the eight-point checklist in `wiki/loops/lab-release.md`; the numbers in brackets are for Vera. Every number below comes from `out/product-facts.json`, written by each build of the map's repo; Fenn re-reads them on release day.

---

**[1] What is your Saskatoon neighbourhood worth? Open the map.**
Home values, what's being built and the land the City sells, from the City's own numbers. One map, rebuilt every Friday.

**[2] Free.** No sign-up.

**[3] What you can do in two minutes, on your phone**
1. **Open the map:** [Open the Saskatoon Data Map] *(live URL after G1)*
2. Tap your neighbourhood. You get the typical assessed home value, how assessments compare with what homes actually sold for, and how many lots there already allow four homes.
3. Tap a story: *What is a typical home worth?*, *Assessed vs. what homes sold for*, *The City is a land developer*, *City lots for sale now*, *Affordable housing projects*, *Where four homes fit on one lot*.

A few things it shows today:
- The typical single-unit home in Saskatoon is assessed at **$402,100**.
- Across **13,007** sales the City lists, assessments land at **101%** of the sale price. Pleasant Hill is at **110%**; Kelsey-Woodlawn at **96%**.
- From January to October 2026, Saskatoon permitted **4,207** new homes, suites included, against **3,383** by the same point in 2025.
- The City has sold **3,582** lots of its own land since 2004.

No single home's value or sale price is on the map; everything is a neighbourhood median.

**[4] Built with AI** in one crew session, with 0 hours of Brandon's time. *(refreshed from the lab card at release)*

**[5] The lesson:** The numbers you need are usually already published. What's missing is someone whose job it is to read them every week.

**[6] If you run a firm of 20–200 people**
This map has read all 142 of the City's monthly PDF permit reports since 2015, checked that each one adds up to its own totals, and reads each new one as it appears. Every Friday it rebuilds itself. Nobody touches it. Your firm has reports like that too: the job costing export, the aged receivables, the supplier statements, the timesheets that arrive as PDFs. Picture them read on Monday morning, checked against each other, and landing as one screen your managers actually open: what changed, what doesn't add up, what needs a person. That's the kind of routine we build, on the tools you already use.

**[7] Book a 20-minute call** → [BOOKING_LINK]?ref=saskatoon-data-map
or reply with a question; I read every one.

---

*Made by Franklin Kinetics. Contains information from the City of Saskatoon, used under the City's open data terms. Adapted from Statistics Canada; this does not constitute an endorsement by Statistics Canada of this product. Rental data: CMHC. Not affiliated with the City of Saskatoon.*

## Notes for Vera
- [1] "worth" is answered with City assessments, labelled as assessments on the map and here; no market-value claim.
- [3] the four figures are from `product-facts.json` (build of 2026-12-06): `home_median_city`, `sales_used`, `ratio_city_pct`, `ratio_high_*`, `ratio_low_*`, `homes_ytd`, `homes_ytd_last`, `lots_sold`.
- [6] describes a routine; no saving, no hours saved, no price. "142 PDF reports" is the live count (Jan 2015 to Oct 2026) and will grow by one a month; Fenn updates it on release day.
- [7] needs the booking link from `QUEUE.md` item 2.
- The map itself (About tab) links to franklinkinetics.com with `?ref=saskatoon-data-map`. It has no call CTA of its own; the Regina map doesn't either. Open question for the Regina retrofit too: should the map carry the one CTA, or only the page?
