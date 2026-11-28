# Page draft · Satellite Train Counter (Fenn, 2026-11-28)

Status: **draft for Vera's clearance**, then G1. Built to the eight-point checklist in `wiki/loops/lab-release.md`; the numbers in brackets are for Vera. Revised 2026-11-28 for the monthly count. Every figure on the page comes from `build/worked-example-g3-pasqua.md` (including its 12-month update) or `build/data/g3-pasqua-passes-12-months.csv`; car floors come from `build/data/g3-pasqua-passes-2026-05-28_to_11-28.csv`.

---

**[1] How many trains load at that terminal each month? We count them from space.**
**An estimated 3 to 8 trains a month** at the G3 Pasqua grain terminal over the past year (1.5 to 13 at the outside), from free satellite images read by AI. Railways publish network totals. We found no public count for a single site.

![Two satellite photos of the G3 Pasqua grain terminal near Moose Jaw, two days apart. On the left, 4 November: the oval loop track is pale and empty, and a dark line of cars sits on the main line along the bottom. On the right, 6 November: a dark string of railcars covers almost the whole loop.](build/images/optical-nov4-nov6.png)

*4 Nov: the loop is empty. The train on the main line beside the switch is not counted. 6 Nov: a train covers most of the loop.*

**[3] What you're looking at (one minute)**
This is G3 Pasqua, a grain terminal east of Moose Jaw on CPKC's Indian Head subdivision. It opened in 2016 with a loop track that holds 134 cars ([World Grain](https://world-grain.com/articles/6615-g3-opens-two-new-grain-terminals)). The pictures are free Sentinel-2 images, 10 m to a pixel. One car is not visible at that size. A full train on that loop, about 2.45 km long, is.

When cloud hides the ground, radar still sees it. Sentinel-1 radar passes over every few days, through cloud and in the dark, and steel railcars light up:

![Two radar images of the same terminal. On the left, 9 November: speckled grey with the loop barely visible. On the right, 14 November: the entire oval loop shows as a bright white ring, a full train.](build/images/radar-nov9-nov14.png)

*9 Nov: loop empty. 14 Nov: the whole loop lights up. A full train.*

**What a year of looking found** (28 Nov 2025 to 28 Nov 2026)

| | Looks | Usable | Train on the loop | Unsure |
|---|---|---|---|---|
| Radar | 83 | 78 | 7 | 6 |
| Photo (clear days only) | 44 | 44 | 1 | 0 |
| **Both** | **127** | **122** | **8** | **6** |

**A train was on the loop at 8 of 122 usable looks**, and maybe at 6 more. Trains on 6 Dec, 21 Mar, 11 May, 12 Jun, 24 Jul, 3 Sep, 6 Nov and 14 Nov.

**From sightings to a count.** The satellites pass at fixed times of day (about 7 am, noon and 7 pm). If trains load at any hour, the share of looks that find a train is the share of the month a train sits on the loop: 8 of 122 looks comes to about 48 hours a month. A train stays 10 to 16 hours (public figures: CP sends its long trains only to elevators that load them in under 16 hours, per the [Western Producer](https://www.producer.com/news/railway-efficiency-hits-next-level), and G3's own loop sites load a 150-car train in about 10, per the [Western Producer](https://www.producer.com/crops/load-150-rail-cars-in-10-hours/)), so that's 3 to 5 trains a month, or up to 8 if every unsure look was a train.

With only 122 looks, chance alone could move it: the outer range is **1.5 to 13 trains a month**.

*Dates are UTC, as the satellites log them. Evening radar passes fall at about 6:50 pm the day before, Saskatchewan time.*

**How it works, in plain words**
1. **Trace the track once.** On one clear image, draw the loop by hand: 13 points, 2.89 km of track. That fits 134 cars at about 18.3 m each, plus run-in track, a check that the trace is right.
2. **Pull every pass.** Every radar pass (evenings, plus mornings in winter), and every photo pass with under 5% cloud or shadow over the site. Both archives are free; no account was needed for this run.
3. **Score each pass.** Radar: is each spot on the track brighter than the same spot on other passes? Photo: is the track darker than in nearby weeks?
4. **Read what's flagged.** The AI looks at each flagged image and makes the call: train, empty, unsure or unusable, with a one-line reason.
5. **Log it.** One row per pass, with the limits printed beside the result.
6. **Count it.** Share of looks with a train, times the hours in a month, divided by how long a train stays.

**What to know about the count**
- **It's an estimate with a range.** About 3 to 8 a month, outer range 1.5 to 13. More looks and more years narrow it.
- **Timing is assumed to be random.** The satellites pass at fixed hours. If trains load mostly at certain times of day, the estimate shifts.
- **The stay time is assumed, not measured.** The 10 to 16 hours come from public figures. If trains stay longer, the count is lower; shorter, higher.
- **A count of every single train needs daily imagery,** which is paid and not in this version.
- **Car numbers are floors.** They come from the length radar lights up, and radar lights only part of a train. The 14 Nov train lit at least 116 cars.
- **The automatic score is a first pass, not the answer.** Haze, harvest, frozen and wet ground fooled it. The AI read every flagged image, and that read is the final call.
- **Main-line trains are left out.** Only the loop is traced. On 4 Nov, the train beside the switch wasn't counted.
- **Big sites only.** A small siding needs paid high-resolution imagery. That isn't in this version.

*Independent work, from public satellite imagery only. G3 has not seen or endorsed it, and we don't know their volumes.*

**[2] Have it set up on your sites: CAD $[PRICE], once** [Buy]
<!-- Price: Brandon decides at G1. Crew recommends CAD $2,400 (price-read.md). No "was" price, no countdown. -->
- **An estimated monthly train count for each site, with its range** (like the 1.5 to 13 above), for up to 3 rail sites you name, over a 12-month baseline read from the imagery archive. We run it for you.
- **The log sheet:** one row per pass, with date, train or not, estimated cars, confidence and cloud, and the limits printed on it.
- **A 20-minute handover call with Brandon**, in the evening, to walk through your sites.
- **The method and code** we used, with instructions, so a technical person can rerun it. It needs Python and nothing paid.

It's a one-time read. We don't keep updating your log after delivery.

You send the names or locations of your sites by email. We only watch company rail sites, use your site list only for this work, and delete it 30 days after delivery. If we can't see trains at a site you name (too small, too cloudy), or can't find a public figure for how long trains stay there, we say so before starting and refund in full.

**[4] Built with AI.** The worked example took about 1.5 hours of crew time for the first six months, and about 1 more hour for the full year and the count. Brandon's time: 0.

**[5] The lesson:** The signal you need is usually already being recorded; nobody has made a habit of reading it.

**[6] If you run a firm of 20–200 people**
You already record more than anyone reads: job notes, timesheets, the dispatch board, the phone log, the yard camera. A weekly routine works like the train counter. Each week, AI reads what was recorded, compares it with the weeks before, and flags what changed. It looks again at each flag, and says plainly what it couldn't read. Someone you name checks the short list. On Monday you see one screen: what moved, what's waiting, and what was missed. That's the kind of routine we build, on the records you already keep.

**[7] Book a 20-minute call** → [BOOKING_LINK]?ref=satellite-train-counter
or just reply with a question.

---

*Contains modified Copernicus Sentinel data 2026. Sentinel-1 RTC processed by Catalyst, distributed by Microsoft Planetary Computer (CC BY 4.0). Sentinel-2 L2A via Earth Search (Element 84) on the Registry of Open Data on AWS.*

*Made by Franklin Kinetics.*

## Notes for Vera
- **[2] Guardrail 9:** resolved 2026-11-28 (Ines): [2] now promises a crew-run baseline, the log sheet, the handover call and the method and code (Python, nothing paid), one-time, no updates after delivery. Mack must tidy `build/code/` into a runnable pack with instructions before the first sale.
- **[2] Guardrail 8:** setup is crew work; Brandon gives only the 20-minute handover. The refund line is lab.yaml `refund_terms`, word for word in substance.
- **Licences:** Sentinel-2 licence text is still marked "TO VERIFY" in lab.yaml. The credits line is copied from the worked example.
- **Dates:** the CSV logs UTC. Evening radar passes (00:48 to 00:56 UTC) were the evening before in local time; winter morning passes (about 13:07 to 13:15 UTC) are the same day. The page says so once rather than shifting dates away from the CSV and image labels.
- **The count (revision 2026-11-28):** 8/122 = 6.6% of ~730 h = ~48 h/month; ÷16 to ÷10 = 3.0 to 4.8; with uncertain, 14/122 = 5.2 to 8.4; outer 1.5 to 13 (Wilson 95%), all from the worked-example update. "About 10 hours" now cited (Western Producer, G3 loop sites; also Farms.com, a 134-car loop in under 14 hours) in the page and worked example. The 10 to 16 h stay is for loop grain terminals; for a buyer's site of another kind, the stay figure must come from public figures for that kind of site or the count can't be given (refund line added: no public stay figure, no sale).
- **Car floors** are from the 6-month CSV (the 12-month CSV has no car column).
- **lab.yaml offer:** aligned with the page (Ines, 2026-11-28).
- **Guardrail 11:** G3 Pasqua is named only as a facility, with cited public facts (opened 2016, 134-car loop). No volumes, no people, no endorsement implied.
- [6] describes a routine; no result, saving or automation price.
