# Thursday 3 December 2026 — The World in One Day (v5)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/azkamahvin88/news-image-20261203-v5/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/azkamahvin88/news-image-20261203-v5/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up Thursday 3 December 2026: **31 stories, 12 regions,
13 drawn scenes** (3 heroes + 10 medium panels), a UTC timeline strip, a
six-number strip, a world map with 13 big numbered pins, an ALSO list of
18 more stories, a red DATE CHECK box, and a footer strip naming earlier
news that is *not* shown as 3 December.

## What changed vs v4 (which fell to #2,753)

- **Lead is the freshest story, not the overnight one:** hero 1 is the
  **daytime Kyiv mall strike** — a burning shopping centre in warm
  daylight, a red fire engine, black smoke — instead of the overnight
  strikes.
- **Warm palette:** the 2°C chart hero sits on bright cream, not dark
  navy; the train hero is an orange sunset. Nothing murky at thumbnail
  size.
- **13 scenes, not 14:** the TONIGHT box is gone (the window already
  covers the whole day — the Clipper flyby at 20:14 UTC is written as
  done, not forecast), so every medium scene is taller and layered.
- **Full-day news window, verified to ~23:00 UTC:** the evening results
  are in — Rajya Sabha **passed 177–65**, Chess Game 8 **drawn** (Sindarov
  leads 5–3), Huang **grilled 3 hours** by the Senate, the Dow **closed
  −100.45**, Sri Lanka's flood toll **355 dead, 366 missing**.
- **Map pins spread out** instead of clumping over Europe; the DATE CHECK
  is a red box, not a two-column strip.

## The image

`entry.png` — 1024×1024, drawn entirely in code (gradients, layered
scenes, soft shading, deterministic geometry).

- **Hero 1 — Kyiv mall strike, daytime:** at least 4 killed in the mall,
  25 killed overnight across Ukraine (AP · Reuters · BBC).
- **Hero 2 — Kim's train home:** first state visit to China since 1982
  (Yonhap).
- **Hero 3 — Climate:** November is the first month above 2°C, +2.05°C
  vs pre-industrial (Copernicus · AFP).
- **10 medium panels:** 224 dead off Mauritania · Houthi debris hits a
  Riyadh tower · storm floods 20,000+ Gaza tents · Nepal declares 3,915
  missing dead · Huang grilled by the Senate · Sri Lanka flood toll 355 ·
  Europa Clipper's 20:14 UTC flyby · Rajya Sabha passes 177–65 · Dow ends
  its 7-day run · Pope condemns West Bank church attacks.
- **Framing:** every story carries its source and a HOW SURE badge
  (OFFICIAL / CONFIRMED / REPORTED / CLAIM / FORECAST); the DATE CHECK box
  and the footer strip explicitly exclude 19 Nov – 2 Dec news so nothing
  is misdated.

## How it is built

`draw.py` (Python 3 + PIL, no network, no clock, no randomness) draws the
whole page from the story data in the file. Run it locally:

```sh
python3 draw.py entry.png
```

Two runs produce a byte-identical file (verified: same sha256).

`main.ts` (Node 22) only copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (or `/output` when unset). It deletes nothing.

## Verification

- `python3 draw.py entry.png` → 1024×1024, ≤ 1 MiB
- two runs → identical sha256
- `node cli/makefun.mjs check` (kit) → pass

## Sources

Reuters · AP · BBC · AFP · Yonhap · France 24 · Copernicus · NASA/JPL ·
SPA · UN News · FIDE · DMC · CNBC — one source line per story on the page.
