# Worked example · G3 Pasqua grain terminal · 28 May to 28 Nov 2026

Mack (crew), 2026-11-28. First real run of the Satellite Train Counter. Every number here comes from `data/g3-pasqua-passes-2026-05-28_to_11-28.csv`; the code is in `code/`.

## The site
G3 Pasqua, east of Moose Jaw on CPKC's Indian Head subdivision. Opened June 2016 with a **134-car loop track** that loads unit trains in continuous motion; CP ran its first 8,500-foot High Efficiency Product train there in December 2018 and named it an Elevator of the Year (2018–19, 2020–21). Sources: [World Grain](https://world-grain.com/articles/6615-g3-opens-two-new-grain-terminals), [CP via Newswire](https://www.newswire.ca/news-releases/cp-awards-2020-2021-elevators-of-the-year-to-g3-pasqua-and-chs-northland-grain-hazel-897025915.html), [Moose Jaw Express](https://www.pressreader.com/canada/moose-jaw-express-com/20181212/281590946652514).

The loop we traced measures **2.89 km** of centreline (330 m beside the elevator is left out, because the buildings drown the radar). That fits 134 cars (about 2.45 km) plus run-in track: a sanity check the trace is right.

## What we got
| | Passes | Usable | Train on the loop | Uncertain |
|---|---|---|---|---|
| Radar (Sentinel-1, ~6:50 pm local) | 29 | 28 | **4** (12 Jun, 24 Jul, 3 Sep, 14 Nov) | 3 (5 Jun, 5 Aug, 15 Sep) |
| Optical (Sentinel-2, ~noon local, clear sky only) | 27 clear (< 5% cloud or shadow over the site) | 27 | **1** (6 Nov) | 0 |
| **Both** | **56 looks, about 2 a week** | 55 | **5** | 3 |

**A train was on the loop at 5 of 55 usable looks (9%), with 3 more uncertain.** Car estimates from the length lit on radar: at least 97 (12 Jun), 97 (24 Jul), 55 (3 Sep), 116 (14 Nov). Radar only lights part of a train, so these are floors, not counts.

Two moments worth showing:
- `images/optical-nov4-nov6.png`: on **4 Nov** the loop is empty and a train sits on the main line beside the switch (not counted). On **6 Nov** a string of cars covers most of the loop.
- `images/radar-nov9-nov14.png`: on **14 Nov**, at night and regardless of cloud, the whole loop lights up: a full train.

## What it can't tell you (goes on the page)
- **Not a count of trains per month.** A look every 3–4 days catches a train only if it's on the loop at that moment. Without knowing how long a train sits (loading is fast at a loop like this), visits can't be backed out honestly. What it gives is a dated sample: *was there a train when we looked?*
- **Car numbers are floors** from lit length (one hopper ≈ 18.3 m), not counts.
- **The automatic score is a first pass, not the answer.** It was fooled by haze (25 Jul), harvest (19 Aug), wet or crop-bright fields on radar (5 Jun, 5 Aug, 15 Sep) and by having no comparable passes (28 May). Every flagged pass was checked by eye (the AI reading the image), and that read is the final call in the CSV, with the reason.
- **Main-line trains are excluded** by tracing the loop only; a train on the main line beside the switch (4 Nov) is not a train at the terminal.
- One radar pass (31 May) had a different footprint and is marked unusable.

## How it was done (what the skill will do)
1. **Trace the track once.** A clear optical image; the loop's centreline drawn by hand as 13 points. An automatic mask spilled onto the yard and the ditch, so tracing is a deliberate step.
2. **Pull every pass.** Sentinel-2 from Earth Search on AWS (free, no account), keeping only passes with < 5% cloud or shadow over the site; Sentinel-1 RTC from Microsoft Planetary Computer (free, no account).
3. **Score each pass.** Radar: brightness along the traced track, against (A) the same spot on other passes from the same orbit and (B) the open field inside the loop on the same pass. Optical: darkening of the track against passes within 30 days (the season flips the contrast: ballast is brighter than summer crop and darker than autumn stubble).
4. **Read the flagged passes.** The AI looks at each image and makes the call: train, empty, uncertain or unusable, with a one-line reason.
5. **Log.** One row per pass; floors on car numbers; limits printed with the result.

## Hours
About 1.5 crew-hours in one session, from no site to this table. Brandon: 0.

## Credits
Contains modified Copernicus Sentinel data 2026. Sentinel-1 RTC processed by Catalyst, distributed by Microsoft Planetary Computer (CC BY 4.0). Sentinel-2 L2A via Earth Search (Element 84) on the Registry of Open Data on AWS.

---

## Update, same day: a full year, and a monthly train count
Brandon (2026-11-28): "We can get it to count trains for sure… bigger promise." So the example now covers **28 Nov 2025 to 28 Nov 2026**, and turns sightings into trains per month. Data: `data/g3-pasqua-passes-12-months.csv`; code: `code/pull_early.py`, `code/year.py`.

**A year of looks.** 127 passes (83 radar, 44 clear photo); 122 usable. Over the winter a third radar orbit (about 7 am local) adds morning looks. **A train was on the loop at 8 looks** (6 Dec, 21 Mar, 11 May, 12 Jun, 24 Jul, 3 Sep, 6 Nov, 14 Nov) and **uncertain at 6**.

What changed in the method: score B (track against the field) breaks on frozen or wet ground, where empty rails stand out, so radar is flagged by score A (each spot against the same spot on the same orbit) and every flag is read by eye. Passes flagged only by B are logged as empty, with that reason. Four winter radar passes washed out by wet snow are unusable. In winter photos, dark marks by the elevator are long shadows, not cars.

**From sightings to a count.** If a look lands at a random moment, the share of looks that find a train equals the share of the month a train is on the loop. Divide that time by how long one train stays, and you have trains per month.
- Share of looks with a train: 8 of 122 (6.6%), or 14 of 122 (11.5%) if every uncertain look was a train.
- How long a train stays: CP sends its long trains only to elevators that load them **in under 16 hours** ([Western Producer](https://www.producer.com/news/railway-efficiency-hits-next-level)); G3's own loop sites load a 150-car train in **about 10 hours** ([Western Producer](https://www.producer.com/crops/load-150-rail-cars-in-10-hours/)), and a comparable 134-car loop in under 14 ([Farms.com](https://www.farms.com/ag-industry-news/sask-terminal-fills-cp-s-largest-grain-train-093.aspx)). We use 10 to 16.
- **Result: about 3 to 8 trains a month** (3.0 to 4.8 on confirmed looks, 5.2 to 8.4 counting the uncertain ones). With the sampling error on 122 looks (95% Wilson interval), the outer range is **1.5 to 13**.

**What would make it exact.** The two soft spots are the stay time (assumed, not measured) and the uncertain looks. Free fixes: catch the same train on same-day looks (7 am radar, noon photo, 7 pm radar) to measure the stay directly, and add years of archive. A count of every single train needs daily imagery, which is paid (G2).

**Hours for the update:** about 1 crew-hour (pull, scoring, reads, count). Running total about 2.5 crew-hours; Brandon 0.
