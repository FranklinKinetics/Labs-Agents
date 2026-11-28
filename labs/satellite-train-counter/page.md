# Page draft · Satellite Train Counter (Fenn, 2026-11-28)

Status: **draft for Vera's clearance**, then G1. Built to the eight-point checklist in `wiki/loops/lab-release.md`; the numbers in brackets are for Vera. Every figure on the page comes from `build/worked-example-g3-pasqua.md` or `build/data/g3-pasqua-passes-2026-05-28_to_11-28.csv`.

---

**[1] Was there a train at the terminal? We check from space, about twice a week.**
Free satellite images of a rail terminal, read by AI and logged by date. Railways publish network totals. We found no public count for a single site.

![Two satellite photos of the G3 Pasqua grain terminal near Moose Jaw, two days apart. On the left, 4 November: the oval loop track is pale and empty, and a dark line of cars sits on the main line along the bottom. On the right, 6 November: a dark string of railcars covers almost the whole loop.](build/images/optical-nov4-nov6.png)

*4 Nov: the loop is empty. The train on the main line beside the switch is not counted. 6 Nov: a train covers most of the loop.*

**[3] What you're looking at (one minute)**
This is G3 Pasqua, a grain terminal east of Moose Jaw on CPKC's Indian Head subdivision. It opened in 2016 with a loop track that holds 134 cars ([World Grain](https://world-grain.com/articles/6615-g3-opens-two-new-grain-terminals)). The pictures are free Sentinel-2 images, 10 m to a pixel. One car is not visible at that size. A full train on that loop, about 2.45 km long, is.

When cloud hides the ground, radar still sees it. Sentinel-1 radar passes over in the evening, after dark in winter, and steel railcars light up:

![Two radar images of the same terminal. On the left, 9 November: speckled grey with the loop barely visible. On the right, 14 November: the entire oval loop shows as a bright white ring, a full train.](build/images/radar-nov9-nov14.png)

*9 Nov: loop empty. 14 Nov: the whole loop lights up. A full train.*

**What six months of looking found** (28 May to 28 Nov 2026)

| | Looks | Usable | Train on the loop | Unsure |
|---|---|---|---|---|
| Radar | 29 | 28 | 4 | 3 |
| Photo (clear days only) | 27 | 27 | 1 | 0 |
| **Both** | **56** | **55** | **5** | **3** |

That's about two looks a week. **A train was on the loop at 5 of 55 usable looks (9%).** Trains on 12 Jun, 24 Jul, 3 Sep, 6 Nov and 14 Nov. Estimated cars, from the length of track lit on radar: at least 97, at least 97, at least 55, not measured, at least 116.

*Dates are UTC, as the satellites log them. A radar pass dated 14 Nov fell at about 6:50 pm on 13 Nov in Saskatchewan.*

**How it works, in plain words**
1. **Trace the track once.** On one clear image, draw the loop by hand: 13 points, 2.89 km of track. That fits 134 cars at about 18.3 m each, plus run-in track, a check that the trace is right.
2. **Pull every pass.** Every radar pass, and every photo pass with under 5% cloud or shadow over the site. Both archives are free; no account was needed for this run.
3. **Score each pass.** Radar: is the track brighter than on other passes and than the field inside the loop? Photo: is the track darker than in nearby weeks?
4. **Read what's flagged.** The AI looks at each flagged image and makes the call: train, empty, unsure or unusable, with a one-line reason.
5. **Log it.** One row per pass, with the limits printed beside the result.

**What it can't tell you**
- **Not how many trains a month.** A look every 3 or 4 days catches a train only if it's sitting there at that moment. This is a dated sample: *was there a train when we looked?*
- **Car numbers are floors.** They come from the length radar lights up, and radar lights only part of a train.
- **The automatic score is a first pass, not the answer.** Haze, harvest and wet fields fooled it. The AI read every flagged image, and that read is the final call.
- **Clouds and gaps.** Cloud hides photo passes, and trains that come and go between looks are missed.
- **Main-line trains are left out.** Only the loop is traced.
- **Big sites only.** A small siding needs paid high-resolution imagery. That isn't in this version.

*Independent work, from public satellite imagery only. G3 has not seen or endorsed it, and we don't know their volumes.*

**[2] Have it set up on your sites: CAD $[PRICE], once** [Buy]
<!-- Price: Brandon decides at G1. Crew recommends CAD $2,400 (price-read.md). No "was" price, no countdown. -->
- **We run the counter for you** on up to 3 rail sites you name.
- **A 12-month baseline** for each site, read from the imagery archive.
- **The log sheet:** one row per pass, with date, train or not, estimated cars, confidence and cloud, and the limits printed on it.
- **A 20-minute handover call with Brandon**, in the evening, to walk through your sites.
- **The method and code** we used, with instructions, so a technical person can rerun it. It needs Python and nothing paid.

It's a one-time read. We don't keep updating your log after delivery.

You send the names or locations of your sites by email. We only watch company rail sites, use your site list only for this work, and delete it 30 days after delivery. If we can't see trains at a site you name (too small, too cloudy), we say so before starting and refund in full.

**[4] Built with AI.** The worked example above took about 1.5 hours of crew time in one session, from no site to the table. Brandon's time: 0.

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
- **Dates:** the CSV logs UTC. All radar passes (00:48 to 00:56 UTC) were the evening before in local time; the page says so once rather than shifting dates away from the CSV and image labels.
- **lab.yaml free layer** still says "12 weeks"; the worked example is 6 months. The page uses 6 months. Ines to correct the card (offer wording, not a decision).
- **Guardrail 11:** G3 Pasqua is named only as a facility, with cited public facts (opened 2016, 134-car loop). No volumes, no people, no endorsement implied.
- [6] describes a routine; no result, saving or automation price.
