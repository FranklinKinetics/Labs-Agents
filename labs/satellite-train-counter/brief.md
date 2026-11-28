# Brief · Satellite Train Counter (Ines + Mack, 2026-11-28)

**Brandon, 2026-11-28:** "Package the satellite train counter into a product. Make it fairly expensive. It's more a product that's not designed to be purchased but shows proof of capabilities. I don't have the satellite fidelity to completely hone it right now, but we know enough to package the skill."

## Why it's back (it was parked 2026-11-26)
It was parked for "no clear Call Path to a firm's own work". Brandon's framing fixes that: the product isn't the point, **the proof is**. The price says "serious capability"; the page's job is the call.

```
Lab page: a real train count, read from orbit
        │
        ▼
"If they can read a grain terminal from space,
 what's sitting unread in our own data?"
        │
        ▼
Book a 20-minute call  ──►  State Map Diagnostic  ──►  data-watch / reporting automation
        │
        └─ (rarely) buys the kit: skill + setup on 3 sites + 12-month baseline
```

## What we know enough to package (from the Rotor wiki, `railcar-tracking`)
| Known | Limit (said plainly on the page) |
|---|---|
| Unit trains (100+ cars, ~2 km) show up in free 10 m Sentinel-2 imagery | Individual cars don't. Car count is **estimated from train length** (one hopper ≈ 18 m), not counted |
| Grain terminals are the easy target | Small sidings (e.g. the Regina crusher plant) need paid high-res imagery; out of scope for v1 |
| Every site has free history back to about 2017 | Clouds hide passes; a pass every few days means trains that come and go between passes are missed. **It's a sample, not a census** |
| Railways publish only network totals; site-level counts don't exist publicly | We can't verify counts against the railway; spot-checks only |

That honesty is the Craft proof: showing exactly where the tool stops is what makes the capability believable.

## Infrared and radar (Brandon asked, 2026-11-28)
- **Infrared doesn't see through cloud.** Sentinel-2's near- and shortwave-infrared bands (10 m and 20 m) are blocked by cloud just like visible light. They do help on clear days: steel cars stand out against grass, gravel and snow, so v1 reads every clear pass in visible + infrared.
- **Thermal infrared (Landsat) is too coarse**: about 100 m per pixel, so a train is invisible. Not used.
- **Radar does see through cloud, day or night.** Sentinel-1 is free, about 10 m pixels, and steel railcars reflect radar brightly. Over Regina, 5 Sep to 28 Nov 2026: **14 radar passes (Sentinel-1C), all usable**, against 7 clear optical days (Earth Search query, 2026-11-28).
- **Design change:** v1 reads both. Radar for the steady count, optical + infrared to confirm and to measure train length. Roughly two looks a week instead of one every week or two.
- **Access:** the AWS copy of Sentinel-1 charges the downloader a few cents per scene (that would be spend, so G2), so pulls go through Copernicus Data Space, which is free but needs a free account. Licence wording to verify, as for Sentinel-2.
- **Limit to state on the page:** radar shows bright lines, not pictures; telling a train from a row of parked cars or a building edge needs the track polygon and a before/after comparison. Car estimates still come from length.

## What's in "the skill" (v1)
1. **Site setup**: name a site, get its coordinates and the track polygon to watch.
2. **Pull passes**: every Sentinel-1 radar pass, plus clear-sky Sentinel-2 passes (cloud threshold), for a date range.
3. **Read each pass**: AI marks trains on the track, measures length, estimates cars, scores confidence.
4. **Log**: one row per pass (date, train yes/no, length, est. cars, confidence, cloud %), and a weekly trend chart.
5. **Limits block**: misses, cloud gaps and confidence printed on every report.

## Must happen before G1 (Vera will check)
- **One real worked example.** No invented counts, ever (guardrails 5, 6). Mack runs the skill on one Regina-area grain terminal (Brandon's choice, 2026-11-28) over 6 to 12 months and we publish what it actually found, misses included.
- ~~Imagery access~~: **works from crew sessions** (tested 2026-11-28): Copernicus Data Space and the free Sentinel-2 archive on AWS (Earth Search) both answer, no account needed for the AWS copy.
- **Fewer clear looks than hoped.** Over Regina, 5 Sep to 28 Nov 2026: 22 passes (Sentinel-2A, 2B and 2C), only **7 under 20% cloud** for the whole scene (Earth Search query, 2026-11-28). A site can be clear on a cloudy scene, so the real number is somewhat higher, but plan on roughly one usable look a week or two in autumn. The free example should cover **6 to 12 months**, not 12 weeks, to show a trend honestly.
- **Licence check** on Sentinel-2 terms and attribution (Mack records, Vera checks).
- **Setup fits guardrail 8**: crew does the 3-site setup and baseline; Brandon gives only the 20-minute handover. If a site needs more than that, it's consulting.
- **No dark patterns (guardrail 9)**: "not designed to be purchased" stays internal. If someone buys, they get everything the page says.
- Public entities only (guardrail 11): terminals and plants, never people.

## Rotor Lesson (Fenn to finish)
Draft idea: *"The signal you need is usually already being recorded. Nobody is reading it."*

## Open questions for Brandon (via the queue, one at a time)
- The price (see `price-read.md`).
- ~~First example~~: **a grain terminal** (Brandon, 2026-11-28).
