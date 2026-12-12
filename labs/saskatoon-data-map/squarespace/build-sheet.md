# Release sheet · Saskatoon Data Map · about 15 minutes, on a computer

G1 passed 2026-12-12 ("I want to get this lab up on the website"). The crew can't do steps A–C from a cloud session: GitHub visibility, Pages and Squarespace need Brandon's login. Menu names may differ slightly.

The result matches Regina: the live map at **saskatoon-map.franklinkinetics.com**, and a free product at **franklinkinetics.com/labs/p/saskatoon-data-map** with the map embedded and a one-file copy to download.

## A · Squarespace: point the address at the map (2 min)
Settings → Domains → franklinkinetics.com → DNS → Add record:
- Type **CNAME**, Host **saskatoon-map**, Data **franklinkinetics.github.io**

(Same as the existing `regina-build-map` record.)

## B · GitHub: make it public and turn on publishing (5 min)
In `github.com/FranklinKinetics/saskatoon-data-map`:
1. Settings → General → Danger Zone → **Change visibility → Public**.
2. Settings → Pages → Source: **GitHub Actions**. Custom domain: **saskatoon-map.franklinkinetics.com** → Save. Tick **Enforce HTTPS** when it lets you (it can take up to an hour).
3. Settings → Secrets and variables → Actions → Variables → New repository variable: **PUBLISH_PAGES** = **true**.
4. Actions → Refresh Saskatoon Data Map → **Run workflow**. Green in about 5 minutes; then the address works.

## C · Squarespace: the Lab product (8 min)
Commerce → Products → Labs → **Regina Data Map → ⋯ → Duplicate**, then in the copy:
- **Name:** Saskatoon Data Map. **URL slug:** saskatoon-data-map. **Price:** 0. **Category:** Information.
- **Download file:** replace with `saskatoon-data-map.html` (sent in chat; or download it from the latest green Actions run).
- **Image:** a phone screenshot of the map (or keep Regina's until the crew makes one).
- **Short description** (the box under the price):

  > **What is your Saskatoon neighbourhood worth? Open the map.**
  > Home values, what's being built and the land the City sells, from the City's own numbers. One map, rebuilt every Friday. Use it below, or download a one-file copy that works offline.
  > Free. No sign-up.

- **Embed block** (where Regina's map sits): change the address to `https://saskatoon-map.franklinkinetics.com`.
- **Long description** (replace Regina's text):

  > **What you can do in two minutes, on your phone**
  > Tap your neighbourhood. You get the typical assessed home value, how assessments compare with what homes actually sold for, and how many lots there already allow four homes. Or tap a story: what a typical home is worth, assessed vs. sold, the City as a land developer, City lots for sale now, affordable housing projects, and where four homes fit on one lot.
  >
  > A few things it shows today:
  > • The typical single-unit home in Saskatoon is assessed at **$402,100**.
  > • Across **13,007** sales the City lists, assessments land at **101%** of the sale price. Pleasant Hill is at **110%**; Kelsey-Woodlawn at **96%**.
  > • From January to October 2026, Saskatoon permitted **4,207** new homes, suites included, against **3,383** by the same point in 2025.
  > • The City has sold **3,582** lots of its own land since 2004.
  >
  > No single home's value or sale price is on the map; everything is a neighbourhood median.
  >
  > **Built with AI** in one crew session, with 0 hours of Brandon's time.
  >
  > **The lesson:** The numbers you need are usually already published. What's missing is someone whose job it is to read them every week.
  >
  > **If you run a firm of 20–200 people**
  > This map has read all 142 of the City's monthly PDF permit reports since 2015, checked that each one adds up to its own totals, and reads each new one as it appears. Every Friday it rebuilds itself. Nobody touches it. Your firm has reports like that too: the job costing export, the aged receivables, the supplier statements, the timesheets that arrive as PDFs. Picture them read on Monday morning, checked against each other, and landing as one screen your managers actually open: what changed, what doesn't add up, what needs a person. That's the kind of routine we build, on the tools you already use.
  >
  > **[Start a conversation](https://www.franklinkinetics.com/contact?ref=saskatoon-data-map)**, or reply with a question; I read every one.
  >
  > *Made by Franklin Kinetics. Contains information from the City of Saskatoon, used under the City's open data terms. Adapted from Statistics Canada; this does not constitute an endorsement by Statistics Canada of this product. Rental data: CMHC. Not affiliated with the City of Saskatoon.*

- **Visible** → Save. Reply "live".

## After
- When the booking link exists (QUEUE item 2), swap the call-to-action line for **Book a 20-minute call** → `[BOOKING_LINK]?ref=saskatoon-data-map`.
- The crew records the URL and date on the lab card and starts counting signals.
