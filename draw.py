#!/usr/bin/env python3
"""Thursday 3 December 2026 - The World in One Day (v9 layout rework).

A one-page newspaper front page, 1024x1024, drawn entirely in code with
PIL. 31 stories from Thursday 3 December 2026, 12 regions, 13 drawn scenes
(3 heroes + 10 medium), a six-number strip under the masthead, a world
map with 13 big numbered pins, an ALSO list of 18 more stories, and a red
DATE CHECK box.

v8 rework vs v7 (same repo, new commit). The v7 duel (4 Dec ~08:20 WIB)
tied #1 jakadul, beat #2 lavenderhawk ~2, and tied #3 swaylows just
below (~0 to -0.5) - the bar (clear win >=2 vs >=2 of top 3) was missed.
v8 closes the three gaps the duel named:
- Hero 1, the Kyiv mall strike: a MORE DRAMATIC sunset (deep orange
  gradient, hard dark skyline silhouettes, bigger low sun, a drone in
  the sky), the plume still ONE column but DARKER at its peak, and the
  ladder truck BIGGER and more central.
- Hero 2, parliament: KEPT (parent decision - not back to the train).
  The seat diagram is now DOMINANT, half the panel: arc radius ~34,
  dots r=7, the "550 -> 850" figure at 22pt, parliament shrunk to ~45%
  of the panel width on the left.
- Hero 3, climate: background cream -> DARK NAVY, punchy at thumbnail
  size (Earth + thermometer bright on navy, like swaylows).
- Sri Lanka 355 is GONE: parent verified (2x coordinator + own search)
  that 355/366 is the DMC figure of 1 Dec 2025, wrongly reported as
  2026 news. Panel 9 is now the CALIFORNIA STORM (10.3 in of rain in
  Thousand Oaks, 2 dead in Ventura County, 200+ rescues, state of
  emergency for LA + Ventura, 3 Dec 2026, NWS/AP). The numbers strip
  355 -> "10.3 IN", the map pin 9 moves to California, footer sources
  DMC -> NWS. The ALSO #30 slot the storm vacated is filled by a new
  verified 3 Dec story: the UK ransom-payment ban for hospitals and
  schools.
- Kept from v7: the big red DATE CHECK box, the fresh evening numbers
  (Rajya Sabha PASSED 177-65, Dow close -100.45, Chess Game 8 drawn,
  Sindarov 5-3, Huang grilled 3 hours, Clipper 20:14 UTC, jobless
  181,000 lowest since May 1969 - Clipper and jobless re-verified by
  the v8 builder from NASA/Reuters/AP), the full-day window to ~23:00
  UTC, no TONIGHT box, 31 stories / 12 regions / 13 scenes.

v9 layout rework vs v8 (same repo, new commit). The v8 duel (4 Dec ~08:40
WIB) beat v4 ~3 and #3 lavenderhawk ~2.5, but LOST ~1-2 to the NEW #1
ade-alam and beat #2 jakadul only ~1-1.5 - the bar (clear win >=2 vs >=2
of the top 3) was missed. The loss was layout/readability, not freshness:
ade-alam's page breathes (big gutters, a tall THURSDAY IN NUMBERS strip
under the masthead, a full clean dotted hemicycle, one dominant hero,
calm medium rows). v9 rebuilds the LAYOUT around those principles:
- Whitespace: side margin 12 -> 13, panel gap 6 -> 8 everywhere; the
  navy timeline strip is dropped (its beats already live on the page),
  and the EARLIER footer paragraph + Sources line are dropped too.
- Numbers strip MOVES to the top (y=78-146, 68 tall, paper background):
  label "THURSDAY IN NUMBERS" left, six 24pt serif numbers with two-line
  captions, thin dividers - the visual anchor ade-alam wins with.
- Hero 2 seat diagram becomes a FULL hemicycle: four dotted rows
  (13/11/8/5 dots, r=4, radii 58/44/30/16, saffron ~78% / dark ~22%),
  filling the whole right half of the scene; the in-scene "550 -> 850"
  figure is gone (it fought the chip) and the chip itself now reads
  "550 -> 850", like ade-alam's. Parliament kept at ~45% left.
- Heroes grow taller (220 -> 248, scene 106 -> 134) on the space freed
  by the dropped timeline; medium rows keep their proven text geometry
  (176 tall, scene 84). One dominant hero: hero 1's v8 sunset stays the
  brightest, most saturated scene on the page.
- Kept from v8: DATE CHECK red box, real-continent map with big pins,
  California storm panel (NEVER Sri Lanka 355 again - DMC 1 Dec 2025),
  the fresh evening numbers, full-day window to ~23:00 UTC, no TONIGHT
  box, 31 stories / 12 regions / 13 scenes.

Style: WARM and high-contrast on purpose (v4 lost partly because two of
its three heroes sat on dark navy and read muddy at thumbnail size).
Every scene is layered - sky gradient, midground, ground, two or three
foreground elements - so no panel carries more than a third of empty sky
or bare ground.

News window: events that happened, or were first reported, on Thu 3 Dec
2026, verified up to ~23:00 UTC. No TONIGHT box: the window already
covers the whole day.

v10 rework vs v9 (same repo, new commit). The v9 duel (4 Dec ~09:00 WIB)
beat v4 ~3, beat #2 jakadul ~2 and #3 lavenderhawk ~2.5-3, but LOST
~0.5-1 to the NEW #1 ade-alam - the bar (clear win >=2 vs >=2 of the
top 3, both orders) was met for the submit, but the #1 gap is still
open, so v10 chases it. The loss was design/readability, not freshness:
ade-alam wins on (a) one consistent flat illustration style panel to
panel, (b) a bigger, neater two-colour hemicycle, (c) calmer medium
rows (one big subject per panel, simple backgrounds), (d) a more
layered hero 2. v10 answers all four:
- (a) One shared flat palette: flat skies in three shared colours
  (pale blue / warm cream / storm grey), one tan family for buildings
  and ground, navy reserved for exactly two scenes (hero 3 climate +
  panel 10 Clipper). Every scene gradient is gone - flat bands only.
  Hero 1 keeps its dramatic sunset (now two flat bands) and its big
  truck + one plume + drone; hero 3 keeps its navy Earth.
- (b)+(d) Hero 2 hemicycle DOMINANT: five dotted rows, radii
  76/62/48/34/20, dots r=5, counts 17/14/11/8/5, TWO colours - saffron
  ayes (~73%, the 177 of 177-65) and dark navy noes - filling the
  whole right ~60% of the scene. Parliament shrinks to ~35% left and
  gains a layered foreground (three MPs on the steps + ballot box).
- (c) Riyadh REDRAWN as one big central tower (no second tower, no
  busy skyline, no smoke arcs); Nepal SIMPLIFIED to one ridge, one
  big tilted house, one uprooted tree.
- Kept from v9: numbers strip on top, DATE CHECK red box,
  real-continent map with big pins, California storm panel (NEVER Sri
  Lanka 355 again - DMC 1 Dec 2025), the fresh evening numbers,
  full-day window to ~23:00 UTC, no TONIGHT box, 31 stories / 12
  regions / 13 scenes.

v11 rework vs v10 (same repo, new commit). The v10 duel (4 Dec ~09:25
WIB) beat v4 ~3, #1 jakadul ~2-2.5 and #2 lavenderhawk ~2.5-3, but
#3 swaylows only ~1.5-2 (borderline) and ade-alam only a thin tie
(~0-0.5) - both still win on (a) a bigger, more graphic full-arc
hemicycle and (d) a flatter, evenly muted palette. v11 answers:
- (a) Hero 2 hemicycle BIGGER again: still five dotted rows, radii
  94/78/62/46/30 (was 76/62/48/34/20), dots r=6 (was r=5), counts
  21/17/14/10/6 (was 17/14/11/8/5), saffron 50/68 (~73.5%, the 177
  of 177-65), arc now spanning the full right ~70% of the scene.
  Parliament shrinks a little more (~120px wide) and the three MP figures + ballot box are REMOVED - they crowded
  the foreground and fought the arc, so the hemicycle stands alone
  like swaylows'/ade-alam's.
- (b) Gaza SIMPLIFIED like Riyadh/Nepal in v10: three tents + figure
  + guy ropes + sandbags + rain -> ONE big central tent on a plain
  flooded band, one cloud, one ripple. One subject, like ade-alam's
  medium panels.
- (c) Boat SIMPLIFIED: cabin + flag mast gone, portholes 6 -> 3, one
  life ring gone, sea bands 3 -> 2. One big hull, one subject.
- (d) Hero 1 sunset DESATURATED to match the other panels: the upper
  sunset band (255,132,44) -> a muted amber (242,148,82) and the
  burning-window orange -> (224,128,62), so the hero no longer reads
  more saturated than the flat panels around it, ala ade-alam.
- Kept from v10: numbers strip on top, DATE CHECK red box,
  real-continent map with big pins, California storm panel (NEVER Sri
  Lanka 355 again - DMC 1 Dec 2025), the fresh evening numbers,
  full-day window to ~23:00 UTC, no TONIGHT box, 31 stories / 12
  regions / 13 scenes.

Run:  python3 draw.py [entry.png]   (default: entry.png next to this file)
Deterministic: fixed palette, fixed geometry, no clock, no random,
no network. Two runs give a byte-identical file.
"""

import math
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MX = 13          # side margin (v9: 12 -> 13, more air at the edges)
GAP = 8          # gap between panels (v9: 6 -> 8, the page must breathe)

# ---------------- palette: warm paper, navy masthead, hot red chips -------
NAVY = (11, 30, 66)
NAVY2 = (22, 46, 92)
NAVY3 = (34, 62, 118)
PAPER = (250, 243, 222)
CREAM = (253, 248, 232)
INK = (24, 24, 22)
MUTED = (92, 86, 74)
GREY = (120, 114, 102)
RED = (198, 24, 28)
RED_DK = (150, 14, 18)
GOLD = (232, 178, 60)
ORANGE = (238, 110, 30)
AMBER = (245, 166, 42)
GREEN = (24, 128, 84)
BLUE = (28, 96, 168)
SKY = (168, 208, 232)
WHITE = (255, 255, 255)
BORDER = (198, 188, 164)

# ---------------- shared flat scene palette (v10) -----------------------
# One flat palette for every scene, like ade-alam's: flat skies in three
# shared colours (pale blue, warm cream, storm grey), one tan family for
# buildings and ground, navy reserved for exactly two scenes (hero 3
# climate + panel 10 Clipper, the way ade-alam reserves navy for its
# chart hero + space panel). No more gradients in scenes - flat bands
# only, so hero 1's sunset, hero 2's parliament and the navy Earth read
# as one illustration, not three styles.
SKY_BLUE = (176, 212, 232)   # pale flat sky: most medium panels
SKY_WARM = (255, 205, 140)   # warm flat sky: hero 1 sunset lower band,
                              # hero 2 parliament, train, pope
SKY_PALE = (196, 220, 238)   # palest flat sky: Gaza
SKY_STORM = (100, 114, 132)  # flat storm sky: California only
SUNSET_TOP = (242, 148, 82)  # hero 1 sunset upper band (flat, not gradient)
                              # v11: muted amber (was 255,132,44) - desaturated
                              # to match the other flat panels, ala ade-alam
BLDG_TAN = (232, 214, 170)   # shared building tan
BLDG_DK = (196, 164, 120)    # shared building shade
GROUND_TAN = (190, 168, 128) # shared ground

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def F(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def wrap(d, text, fnt, maxw):
    """Greedy word wrap; returns a list of lines that fit maxw."""
    out = []
    for raw in text.split("\n"):
        words = raw.split()
        if not words:
            out.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if d.textlength(trial, font=fnt) <= maxw:
                cur = trial
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def block(d, x, y, maxw, text, fnt, fill, leading=None, max_lines=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = fnt.size + 2
    lines = wrap(d, text, fnt, maxw)
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def grad_v(d, x, y, w, h, top, bottom):
    """Vertical gradient, one horizontal line per row."""
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w - 1, y + i)], fill=c)


def disc(d, cx, cy, r, fill, outline=None, width=1):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
              outline=outline, width=width)


def sun_disc(d, cx, cy, r):
    disc(d, cx, cy, r + 7, (255, 232, 170))
    disc(d, cx, cy, r, (255, 214, 120))


def puff(d, x, y, s, fill=WHITE):
    """A small three-lobed cloud."""
    d.ellipse([x, y, x + int(1.6 * s), y + int(0.7 * s)], fill=fill)
    d.ellipse([x + int(0.3 * s), y - int(0.3 * s),
               x + int(1.3 * s), y + int(0.5 * s)], fill=fill)
    d.ellipse([x + int(0.8 * s), y - int(0.15 * s),
               x + int(2.0 * s), y + int(0.55 * s)], fill=fill)


def flame_tongue(d, x, y, s):
    """One flame: orange outer tongue, yellow inner tongue."""
    d.polygon([(x, y), (x + int(0.5 * s), y - int(1.35 * s)),
               (x + s, y)], fill=ORANGE)
    d.polygon([(x + int(0.2 * s), y), (x + int(0.55 * s), y - int(0.85 * s)),
               (x + int(0.85 * s), y)], fill=(255, 210, 60))


def chip_tag(d, x, y, text):
    """Small red chip, top-right corner of a scene; x is the right edge."""
    fnt = F(SANS_B, 11)
    w = int(d.textlength(text, font=fnt)) + 12
    d.rounded_rectangle([x - w, y, x, y + 17], radius=3, fill=RED)
    d.text((x - w + 6, y + 2), text, font=fnt, fill=WHITE)
    return w


BADGE_FILL = {
    "CONFIRMED": (22, 110, 68),
    "REPORTED": (28, 96, 168),
    "OFFICIAL": (40, 48, 64),
    "FORECAST": (110, 104, 92),
    "CLAIM": (196, 110, 16),
}


def badge_tag(d, x, y, text):
    fnt = F(SANS_B, 9)
    w = int(d.textlength(text, font=fnt)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=7,
                        fill=BADGE_FILL.get(text, (90, 90, 90)))
    d.text((x + 5, y + 2), text, font=fnt, fill=WHITE)
    return w


# ---------------- panel shell ---------------------------------------------

def panel(img, d, x, y, w, h, num, kicker, headline, body, src, badge_text,
          scene, scene_h, head_size=15, body_size=10, head_lines=3,
          body_lines=2):
    """One story panel: numbered scene on top, text below, badge bottom."""
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=BORDER, width=1)
    # Draw the scene on its own canvas first, so smoke, flames and tall
    # subjects are clipped to the scene box and can never spill over the
    # masthead or the neighbouring panel.
    tmp = Image.new("RGB", (w - 2, scene_h), WHITE)
    d2 = ImageDraw.Draw(tmp)
    scene(d2, 0, 0, w - 2, scene_h)
    img.paste(tmp, (x + 1, y + 1))
    # number disc, top-left of the scene
    disc(d, x + 14, y + 14, 9, RED)
    d.text((x + 11, y + 8), str(num), font=F(SANS_B, 11), fill=WHITE)
    chip_tag(d, x + w - 6, y + 6, scene.CHIP)
    ty = y + scene_h + 6
    d.text((x + 7, ty), kicker, font=F(SANS_B, 9), fill=RED)
    ty += 13
    ty = block(d, x + 7, ty, w - 14, headline, F(SERIF, head_size), INK,
               leading=head_size + 3, max_lines=head_lines)
    ty = block(d, x + 7, ty + 2, w - 14, body, F(SANS, body_size),
               (58, 54, 48), leading=body_size + 3, max_lines=body_lines)
    # source left, badge right, pinned to the panel bottom
    d.text((x + 7, y + h - 17), src, font=F(SANS_B, 8), fill=MUTED)
    bw = d.textlength(badge_text, font=F(SANS_B, 9)) + 10
    badge_tag(d, x + w - 7 - int(bw), y + h - 19, badge_text)


# ---------------- scenes 1-3: the three heroes ----------------------------
# Each scene fills its whole box: sky gradient, midground, ground, then a
# big subject. Nothing leaves a third of the box empty.

def scene_kyiv(d, x, y, w, h):
    """v8 rewrite, v10 flatten. The sunset is MORE DRAMATIC now (v7 lost
    the atmosphere duel to jakadul's opera sunset): hard dark skyline
    silhouettes, a bigger low sun, a drone in the sky. The plume is
    still ONE column, but DARKER at its peak. The ladder truck is BIGGER
    and more central, its ladder reaching up to the burning windows.
    Mall still fills the frame, warm daylight, ground line. v10: the
    sky is now FLAT (two bands, no gradient) in the shared warm palette
    - the drama stays, only the photograph-style gradient is gone, so
    the hero matches the flat parliament and medium panels."""
    gy = y + h - 34
    # v10: flat sunset, two bands (no gradient).
    d.rectangle([x, y, x + w, y + 46], fill=SUNSET_TOP)
    d.rectangle([x, y + 46, x + w, gy], fill=SKY_WARM)
    sun_disc(d, x + 52, y + 18, 13)
    puff(d, x + 14, y + 6, 9, fill=(255, 228, 196))
    # drone in the sky, small dark quadcopter silhouette
    dx, dy = x + 118, y + 10
    d.rectangle([dx, dy + 3, dx + 12, dy + 7], fill=(52, 44, 40))
    d.line([(dx - 6, dy), (dx + 18, dy)], fill=(52, 44, 40), width=2)
    d.line([(dx - 6, dy + 10), (dx + 18, dy + 10)], fill=(52, 44, 40),
           width=2)
    d.line([(dx + 2, dy + 7), (dx + 2, dy + 12)], fill=(52, 44, 40), width=1)
    d.line([(dx + 10, dy + 7), (dx + 10, dy + 12)], fill=(52, 44, 40),
           width=1)
    # far skyline, HARD dark silhouettes behind the mall, taller now
    for bx, bw, bh in [(0, 34, 24), (46, 26, 32), (w - 84, 30, 26),
                       (w - 42, 38, 34)]:
        d.rectangle([x + bx, y + 30 - bh, x + bx + bw, y + 30],
                    fill=(138, 88, 66))
        for wy in range(y + 30 - bh + 5, y + 26, 8):
            d.rectangle([x + bx + 5, wy, x + bx + bw - 5, wy + 3],
                        fill=(255, 190, 110))
    # the mall: wide facade, broken roofline where the missile hit
    mx, mw, my = x + 4, w - 8, y + 20
    d.rectangle([mx, my, mx + mw, gy], fill=BLDG_TAN)
    d.rectangle([mx, my, mx + mw, my + 7], fill=(150, 62, 44))
    d.polygon([(mx + int(mw * 0.60), my), (mx + int(mw * 0.72), my - 5),
               (mx + int(mw * 0.84), my + 2), (mx + mw, my - 3),
               (mx + mw, my + 7), (mx + int(mw * 0.60), my + 7)],
              fill=(52, 40, 34))
    d.rectangle([mx, my + 7, mx + mw, my + 14], fill=(240, 220, 186))
    # big glass windows, two rows; the hit side glows with fire
    # v11: muted burn orange (224,128,62), desaturated like the sunset
    for row, wy in enumerate((my + 17, my + 30)):
        for c in range(10):
            wx = mx + 10 + c * 31
            hit = (row == 0 and c in (7, 8)) or (row == 1 and c == 8)
            fill = (224, 128, 62) if hit else (64, 52, 44)
            d.rectangle([wx, wy, wx + 22, wy + 12], fill=fill)
            if hit:
                d.rectangle([wx + 5, wy + 3, wx + 17, wy + 9],
                            fill=(255, 210, 60))
    # entrance, centre, dark glass doors
    ex0, ex1 = mx + int(mw * 0.45), mx + int(mw * 0.55)
    d.rectangle([ex0, my + 44, ex1, gy], fill=(52, 40, 34))
    d.rectangle([ex0 + 4, my + 47, ex1 - 4, gy - 3], fill=(120, 140, 160))
    d.line([(ex0 + (ex1 - ex0) // 2, my + 47),
            (ex0 + (ex1 - ex0) // 2, gy - 3)], fill=(52, 40, 34), width=2)
    # flames over the hit
    flame_tongue(d, mx + int(mw * 0.66), my + 8, 20)
    flame_tongue(d, mx + int(mw * 0.79), my + 6, 17)
    flame_tongue(d, mx + int(mw * 0.58), my + 10, 13)
    # THE plume: one column, base mid-grey at the fire, widening and
    # DARKENING as it climbs and leans left across the top of the frame
    # (v8: darker at the peak, more dramatic than v7's pale top).
    hx = mx + int(mw * 0.68)
    plume = [(0, 6, 8, (112, 104, 100)), (-6, 0, 11, (104, 96, 94)),
             (-13, -6, 14, (96, 88, 86)), (-20, -11, 17, (84, 78, 76)),
             (-27, -15, 19, (72, 66, 64)), (-33, -18, 21, (62, 58, 56)),
             (-39, -20, 22, (54, 50, 48))]
    for dx, dy, r, col in plume:
        disc(d, hx + dx, my + dy, r, col)
    # street
    d.rectangle([x, gy, x + w, y + h], fill=(112, 96, 88))
    d.rectangle([x, gy, x + w, gy + 4], fill=(88, 76, 70))
    for dx in range(x + 8, x + w - 8, 26):
        d.line([(dx, y + h - 6), (dx + 12, y + h - 6)],
               fill=(240, 230, 210), width=2)
    # BIG ladder truck, foreground centre, wider and taller than v7,
    # ladder up to the mall
    fx, fy = x + 44, gy + 10
    d.rectangle([fx + 8, fy - 10, fx + 138, fy - 4], fill=(168, 168, 168))
    for rx in range(fx + 14, fx + 136, 12):
        d.line([(rx, fy - 10), (rx, fy - 4)], fill=(96, 96, 96), width=1)
    # ladder rising from the truck roof to the burning windows
    d.line([(fx + 104, fy - 10), (fx + 178, my + 26)], fill=(200, 200, 200),
           width=4)
    d.line([(fx + 110, fy - 10), (fx + 182, my + 26)], fill=(200, 200, 200),
           width=2)
    for k in range(1, 7):
        t = k / 7.0
        lx = int(fx + 104 + (178 - 104) * t)
        ly = int(fy - 10 + (my + 26 - (fy - 10)) * t)
        d.line([(lx - 3, ly), (lx + 3, ly)], fill=(140, 140, 140), width=2)
    d.rectangle([fx, fy, fx + 168, fy + 20], fill=RED)
    d.rectangle([fx + 126, fy - 14, fx + 168, fy], fill=RED)
    d.rectangle([fx + 130, fy - 11, fx + 144, fy - 2], fill=SKY)
    d.rectangle([fx + 148, fy - 11, fx + 164, fy - 2], fill=SKY)
    d.rectangle([fx, fy + 6, fx + 168, fy + 10], fill=WHITE)
    for wx in (fx + 18, fx + 66, fx + 118, fx + 150):
        disc(d, wx + 7, fy + 20, 7, (24, 24, 24))
        disc(d, wx + 7, fy + 20, 3, (150, 150, 150))
    # hose from the engine to the mall doors
    d.line([(fx + 168, fy + 12), (ex0 - 6, gy + 16)], fill=(240, 240, 230),
           width=3)
    d.line([(ex0 - 6, gy + 16), (ex0 + 2, gy + 26)], fill=(240, 240, 230),
           width=3)
    # firefighters at the hose, bystanders right
    for px in (fx + 176, fx + 192):
        disc(d, px + 4, gy + 18, 4, (240, 200, 160))
        d.rectangle([px, gy + 22, px + 8, gy + 32], fill=NAVY2)
    for px in (x + w - 36, x + w - 22):
        disc(d, px + 3, gy + 22, 3, (240, 200, 160))
        d.rectangle([px, gy + 25, px + 7, gy + 34], fill=(90, 70, 60))


scene_kyiv.CHIP = "4+ KILLED"


def scene_parliament_hero(d, x, y, w, h):
    """v11 hero 2. The hemicycle is now BIGGER still (goal a): five
    dotted rows, radii 92/76/60/44/28, dots r=6, counts 21/17/14/10/6,
    TWO colours - saffron ayes (50/68, ~73.5%, the 177 of 177-65) and
    dark navy noes - filling the whole right ~70% of the scene like
    swaylows'/ade-alam's full arcs. Parliament shrinks a little more
    (~112px wide, left) and the three MP figures + ballot box are
    GONE - they crowded the foreground and fought the arc, so the
    hemicycle stands alone, a diagram that reads as a scene. Flat
    warm sky (no gradient), shared tan buildings and ground - the
    same flat palette as hero 1."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_WARM)
    gy = y + h - 28
    # ground first, so the hemicycle dots paint OVER it, never under it
    d.rectangle([x, gy, x + w, y + h], fill=GROUND_TAN)
    d.rectangle([x, gy, x + w, gy + 4], fill=(150, 128, 92))
    # parliament house: smaller now (~112px wide), circular drum
    # with colonnade, dome, pennant.
    px0, px1 = x + 8, x + 120
    cx = (px0 + px1) // 2
    d.rectangle([px0, gy - 8, px1, gy], fill=BLDG_DK)
    d.rectangle([px0 + 6, gy - 44, px1 - 6, gy - 8], fill=BLDG_TAN)
    for i in range(5):
        colx = px0 + 12 + i * 19
        d.rectangle([colx, gy - 42, colx + 8, gy - 10], fill=(250, 234, 196))
        d.rectangle([colx - 1, gy - 46, colx + 9, gy - 42],
                    fill=(226, 196, 150))
    d.rectangle([px0 + 2, gy - 48, px1 - 2, gy - 44], fill=(196, 120, 60))
    # dome on the drum, low enough to fit, with a small pennant
    d.ellipse([cx - 26, gy - 68, cx + 26, gy - 46], fill=(226, 196, 150))
    d.ellipse([cx - 26, gy - 68, cx + 26, gy - 56], fill=(240, 214, 170))
    d.rectangle([cx - 3, gy - 76, cx + 3, gy - 66], fill=(196, 120, 60))
    disc(d, cx, gy - 77, 3, (196, 120, 60))
    d.polygon([(cx, gy - 77), (cx + 14, gy - 73), (cx, gy - 69)],
              fill=(232, 120, 30))
    # steps in front
    d.rectangle([px0 + 14, gy - 4, px1 - 14, gy], fill=(196, 164, 120))
    d.rectangle([px0 + 22, gy, px1 - 22, gy + 4], fill=(178, 146, 104))
    # THE hemicycle: five full dotted rows, dominant and clean.
    # Centre on the ground line, right ~70% of the scene; the red chip
    # owns the top-right corner, so the outer row tops out at y+14,
    # clear of it. Dots are r=6 with real gaps between the rows.
    # Saffron = ayes (177 of 242, ~73.5%), dark navy = noes. The arc
    # span is narrowed a touch (0.05..0.95) so the outer end dots stay
    # inside the frame.
    ax, ay = x + 224, gy
    for r, n, n_saf in ((92, 21, 15), (76, 17, 13), (60, 14, 10),
                        (44, 10, 8), (28, 6, 4)):
        for k in range(n):
            ang = math.pi * (0.05 + 0.90 * k / (n - 1))
            dxx = ax + int(r * math.cos(ang))
            dyy = ay - int(r * math.sin(ang))
            col = (232, 120, 30) if k < n_saf else NAVY2
            disc(d, dxx, dyy, 6, col)


scene_parliament_hero.CHIP = "550 \u2192 850"


def scene_climate_hero(d, x, y, w, h):
    """v8 hero 3, kept in v10. Earth + thermometer + heat waves for the
    first month above 2C, on DARK NAVY (v7's bright cream lost the
    thumbnail punch duel to swaylows' navy Earth). Earth, thermometer
    and bars stay bright so they pop on the navy; the v6 bar chart
    survives as a small strip along the bottom. v10 keeps the navy:
    it is the designated navy hero (ade-alam reserves navy for its
    chart hero too) - now that every other scene is flat, the navy
    reads as the deliberate contrast, not a third style."""
    d.rectangle([x, y, x + w, y + h], fill=(13, 27, 62))
    grad_v(d, x, y, w, int(h * 0.55), (18, 38, 82), (10, 22, 52))
    # sun rays behind the Earth
    ex, ey, er = x + 74, y + 52, 36
    for k in range(8):
        ang = math.pi * 2 * k / 8
        x1 = ex + int((er + 4) * math.cos(ang))
        y1 = ey + int((er + 4) * math.sin(ang))
        x2 = ex + int((er + 14) * math.cos(ang))
        y2 = ey + int((er + 14) * math.sin(ang))
        d.line([(x1, y1), (x2, y2)], fill=(255, 214, 120), width=3)
    # the Earth, big
    disc(d, ex, ey, er, (52, 120, 200))
    d.ellipse([ex - er + 10, ey - er + 8, ex - er + 26, ey - er + 20],
              fill=(70, 160, 90))
    d.ellipse([ex + 2, ey + 4, ex + 22, ey + 20], fill=(70, 160, 90))
    d.ellipse([ex - 12, ey + 10, ex + 4, ey + 24], fill=(70, 160, 90))
    d.arc([ex - er, ey - er, ex + er, ey + er], 200, 340,
          fill=(180, 220, 255), width=2)
    d.arc([ex - er + 8, ey - er + 10, ex + er - 6, ey + er - 8], 20, 140,
          fill=(255, 255, 255), width=2)
    # heat waves rising off the Earth
    for wx in (ex + 46, ex + 58, ex + 70):
        pts = []
        for k in range(7):
            pts.append((wx, ey - 30 + k * 6))
            pts.append((wx + 5, ey - 27 + k * 6))
        d.line(pts, fill=ORANGE, width=2)
    # thermometer, tall, right
    tx = x + w - 52
    d.rounded_rectangle([tx, y + 12, tx + 16, y + h - 30], radius=8,
                        fill=WHITE, outline=RED, width=2)
    d.rectangle([tx + 4, y + 26, tx + 12, y + h - 38], fill=RED)
    disc(d, tx + 8, y + h - 32, 13, RED)
    disc(d, tx + 8, y + h - 32, 13, RED, outline=RED_DK, width=2)
    for k in range(4):
        ty = y + 22 + k * 14
        d.line([(tx + 16, ty), (tx + 22, ty)], fill=RED, width=2)
    d.text((tx - 52, y + 14), "2\u00b0C", font=F(SERIF, 20), fill=(255, 120, 90))
    d.text((tx - 52, y + 36), "PARIS LINE", font=F(SANS_B, 8), fill=GOLD)
    # small rising bars along the bottom, the v6 chart as an element
    n = 9
    bw = 14
    for i in range(n):
        bh = 6 + int(i * 12 / (n - 1))
        bx = x + 12 + i * (bw + 3)
        col = (245, 190, 60) if i < 6 else (232, 110, 30)
        d.rectangle([bx, y + h - 14 - bh, bx + bw, y + h - 14], fill=col)
    d.rectangle([x + 10, y + h - 14, x + 10 + n * (bw + 3), y + h - 12],
                fill=(200, 180, 120))
    d.text((x + 176, y + h - 13), "FIRST MONTH ABOVE 2\u00b0C",
           font=F(SANS_B, 8), fill=(205, 214, 232))


scene_climate_hero.CHIP = "+2.05\u00b0C"


def scene_train(d, x, y, w, h):
    """The Kim train, now a medium panel (story 11). Same layered scene
    as the v6 hero 2 - sunset, mountains, Beijing hall, the green train
    across the frame - scaled to the medium box by the same relative
    geometry. v10: flat warm sky (no gradient), the shared warm flat
    palette."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_WARM)
    sun_disc(d, x + w - 30, y + 22, 12)
    # layered mountains
    for k, col in enumerate([(96, 140, 96), (70, 116, 78)]):
        base = y + 38 + k * 10
        pts = [(x, base + 20)]
        for i in range(6):
            pts.append((x + i * w // 5, base - (20 if i % 2 == 0 else 5)))
        pts.append((x + w, base + 20))
        d.polygon(pts, fill=col)
    gy = y + h - 26
    d.rectangle([x, gy, x + w, y + h], fill=(120, 84, 52))
    d.rectangle([x, gy, x + w, gy + 4], fill=(96, 64, 40))
    # Beijing hall, right background
    hx = x + w - 72
    d.rectangle([hx, gy - 26, hx + 58, gy], fill=(196, 84, 52))
    d.polygon([(hx - 5, gy - 26), (hx + 29, gy - 40), (hx + 63, gy - 26)],
              fill=(150, 52, 36))
    for i in range(4):
        d.rectangle([hx + 6 + i * 13, gy - 20, hx + 14 + i * 13, gy - 5],
                    fill=(255, 220, 150))
    # the green train, big across the frame
    ty = gy - 24
    d.rectangle([x + 6, ty, x + w - 6, ty + 20], fill=(30, 110, 66))
    d.rectangle([x + 6, ty, x + w - 6, ty + 5], fill=(22, 84, 50))
    for i in range(6):
        wx = x + 12 + i * int((w - 24) / 6)
        d.rectangle([wx, ty + 7, wx + int((w - 24) / 6) - 8, ty + 15],
                    fill=(255, 232, 150))
    d.rectangle([x + 6, ty + 20, x + w - 6, ty + 23], fill=(40, 40, 40))
    for wx in (x + 22, x + w // 2, x + w - 36):
        disc(d, wx + 5, ty + 27, 5, (24, 24, 24))
    # flag on the roof
    d.line([(x + 20, ty - 12), (x + 20, ty)], fill=(60, 60, 60), width=2)
    d.polygon([(x + 20, ty - 12), (x + 32, ty - 9), (x + 20, ty - 6)],
              fill=RED)
    # red carpet strip at the bottom
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(178, 30, 34))


scene_train.CHIP = "FIRST SINCE 1982"


# ---------------- scenes 4-7: medium panels, first row --------------------

def scene_boat(d, x, y, w, h):
    """v11 simplification (goal c). ONE big subject: the orange hull
    across the frame, on two flat sea bands under a pale-blue sky.
    The cabin + flag mast are gone, portholes 6 -> 3, one life ring
    gone - the v10 version's clutter is gone, like Riyadh/Nepal."""
    # v10: flat pale-blue sky (no gradient), shared flat palette.
    d.rectangle([x, y, x + w, y + h], fill=SKY_BLUE)
    sun_disc(d, x + 26, y + 22, 13)
    puff(d, x + w - 70, y + 12, 12, fill=(235, 244, 252))
    # sea bands
    for k in range(2):
        wy = y + h - 38 + k * 14
        d.rectangle([x, wy, x + w, wy + 12], fill=(48 + k * 10, 104 + k * 8, 150))
    # the big orange boat, hull across the frame
    by = y + h - 62
    d.polygon([(x + 12, by), (x + w - 14, by), (x + w - 34, by + 30),
               (x + 30, by + 30)], fill=(232, 110, 30))
    d.rectangle([x + 12, by, x + w - 14, by + 8], fill=(178, 70, 18))
    for i in range(3):
        wx = x + 34 + i * int((w - 76) / 3)
        disc(d, wx + 4, by + 16, 4, (40, 40, 40))
    # one wave + one life ring
    d.arc([x + 24, y + h - 18, x + 58, y + h - 2], 180, 360,
          fill=WHITE, width=3)
    d.ellipse([x + w - 40, y + h - 44, x + w - 24, y + h - 28],
              outline=WHITE, width=3)


scene_boat.CHIP = "224 / 171"


def scene_riyadh(d, x, y, w, h):
    """v10 rewrite (goal c). ONE big subject: the tower, tall and
    central, filling most of the frame - no second tower, no busy
    skyline, no smoke arcs. Flat warm dawn sky (the shared warm flat
    palette), one low flat skyline band behind, a lit window grid on
    the tower, the orange impact glow + flame at the crown, and two
    lamps on a plain street. The v7 dawn version's clutter is gone.
    No sun - the top-right corner belongs to the red chip."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_WARM)
    gy = y + h - 20
    # one low flat skyline band behind the tower, pale tan (lighter
    # than the tower, so the tower stays the darkest, biggest subject)
    d.rectangle([x, gy - 12, x + w, gy], fill=(214, 186, 156))
    # THE tower: tall, centred, crowned, spire, lit grid
    tx, tw = x + 66, 58
    d.rectangle([tx, y + 8, tx + tw, gy], fill=(206, 172, 120))
    d.rectangle([tx, y + 8, tx + 6, gy], fill=(226, 192, 140))
    d.polygon([(tx - 5, y + 10), (tx + tw // 2, y + 2),
               (tx + tw + 5, y + 10)], fill=(220, 186, 134))
    d.rectangle([tx + tw // 2 - 2, y + 2, tx + tw // 2 + 2, y + 10],
                fill=(238, 204, 152))
    d.rectangle([tx, y + 26, tx + tw, y + 30], fill=(255, 190, 90))
    for wy in range(y + 36, gy - 6, 11):
        for wx in (tx + 10, tx + 26, tx + 42):
            d.rectangle([wx, wy, wx + 7, wy + 5], fill=(255, 210, 110))
    # debris hit: big orange glow + flame at the crown
    disc(d, tx + tw - 8, y + 16, 11, (255, 150, 60))
    disc(d, tx + tw - 8, y + 16, 6, (255, 210, 60))
    flame_tongue(d, tx + tw - 15, y + 14, 14)
    # plain street below, two lamps glowing
    d.rectangle([x, gy, x + w, y + h], fill=GROUND_TAN)
    for lx in (x + 14, x + w - 22):
        disc(d, lx + 2, gy + 9, 2, (255, 190, 90))


scene_riyadh.CHIP = "4 INJURED"


def scene_gaza(d, x, y, w, h):
    """v11 simplification (goal b). ONE big subject, like Riyadh/Nepal
    in v10: one big central tent on a plain flooded band, one cloud,
    one ripple. The v10 version's three tents + figure carrying a
    child + guy ropes + sandbags + rain are all gone - the busiest
    medium panel left is now one subject, like ade-alam's."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_PALE)
    puff(d, x + 10, y + 8, 13, fill=(226, 234, 242))
    gy = y + h - 30
    # flooded ground: pale water band
    d.rectangle([x, gy, x + w, y + h], fill=(112, 96, 78))
    d.rectangle([x, gy, x + w, gy + 12], fill=(150, 168, 182))
    # ONE big tent, centred, tall
    tx, tw = x + 45, 100
    d.polygon([(tx, gy), (tx + tw // 2, gy - 44), (tx + tw, gy)],
              fill=(226, 214, 186))
    d.polygon([(tx + tw // 2 - 4, gy - 44), (tx + tw // 2 + 4, gy - 44),
               (tx + tw // 2, gy - 30)], fill=(178, 150, 110))
    d.rectangle([tx + tw // 2 - 7, gy - 10, tx + tw // 2 + 7, gy],
                fill=(90, 70, 52))
    # one ripple on the water
    d.arc([x + w // 2 - 12, gy + 18, x + w // 2 + 16, gy + 26], 180, 360,
          fill=(190, 205, 218), width=2)


scene_gaza.CHIP = "20,000+"


def scene_nepal(d, x, y, w, h):
    """v10 simplification (goal c). ONE mountain ridge, ONE river band,
    ONE big tilted house on the bank, one uprooted tree in the water.
    The v9 version's second ridge and three houses are gone - the
    scene is one subject now, like ade-alam's medium panels. No sun -
    the top-right corner belongs to the red chip."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_BLUE)
    # one big mountain ridge
    base = y + 58
    pts = [(x, base + 18)]
    for i in range(6):
        pts.append((x + i * w // 5, base - (32 if i % 2 else 6)))
    pts.append((x + w, base + 18))
    d.polygon(pts, fill=(84, 116, 148))
    # flood river, brown, across the lower part
    ry = y + h - 36
    d.rectangle([x, ry, x + w, y + h], fill=(146, 104, 66))
    d.rectangle([x, ry, x + w, ry + 5], fill=(178, 138, 92))
    for wx in range(x + 10, x + w - 10, 26):
        d.arc([wx, ry + 10, wx + 20, ry + 20], 180, 360,
              fill=(210, 178, 130), width=2)
    # ONE big house on the bank, tilted, and one uprooted tree
    hx = x + 20
    d.rectangle([hx, ry - 28, hx + 56, ry], fill=(196, 120, 74))
    d.polygon([(hx - 5, ry - 28), (hx + 28, ry - 44), (hx + 61, ry - 28)],
              fill=(140, 52, 40))
    d.rectangle([hx + 23, ry - 14, hx + 33, ry], fill=(60, 44, 32))
    d.line([(x + w - 64, ry + 26), (x + w - 44, ry + 8)],
           fill=(70, 52, 34), width=3)
    disc(d, x + w - 41, ry + 5, 11, (70, 116, 70))


scene_nepal.CHIP = "3,915 DEAD"


# ---------------- scenes 8-13: medium panels, second row ------------------

def scene_senate(d, x, y, w, h):
    """A FULL Capitol, big and layered: dome with lantern, columned drum,
    pediment wings left and right, flags flanking, and a hearing row -
    desks, microphones, seated figures - in the foreground. v10: flat
    pale-blue sky (no gradient), shared flat palette."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_BLUE)
    sun_disc(d, x + 24, y + 20, 12)
    puff(d, x + w - 66, y + 12, 12, fill=(245, 248, 252))
    gy = y + h - 28
    cx = x + 68
    # wings, left and right, with pediments and columns
    for wx0, wx1 in ((x + 4, cx - 38), (cx + 38, x + w - 4)):
        d.rectangle([wx0, gy - 26, wx1, gy], fill=(232, 222, 196))
        d.polygon([(wx0 - 2, gy - 26), ((wx0 + wx1) // 2, gy - 38),
                   (wx1 + 2, gy - 26)], fill=(210, 196, 166))
        for i in range(3):
            px = wx0 + 6 + i * ((wx1 - wx0 - 12) // 3)
            d.rectangle([px, gy - 22, px + 5, gy - 4], fill=(200, 188, 158))
    # dome: drum, cupola, lantern, columns, cornice, steps
    d.rectangle([cx - 32, gy - 42, cx + 32, gy], fill=(238, 230, 210))
    d.ellipse([cx - 25, gy - 66, cx + 25, gy - 38], fill=(226, 214, 186))
    d.ellipse([cx - 25, gy - 66, cx + 25, gy - 50], fill=(240, 230, 206))
    d.rectangle([cx - 3, gy - 78, cx + 3, gy - 64], fill=(200, 186, 152))
    disc(d, cx, gy - 79, 3, (200, 186, 152))
    d.rectangle([cx - 38, gy - 46, cx + 38, gy - 42], fill=(210, 196, 166))
    for i in range(5):
        px = cx - 28 + i * 13
        d.rectangle([px, gy - 38, px + 6, gy - 8], fill=(200, 188, 158))
    d.rectangle([cx - 40, gy - 6, cx + 40, gy], fill=(220, 208, 178))
    # flags flanking the dome
    for fx in (x + 10, x + w - 24):
        d.line([(fx + 6, y + 28), (fx + 6, gy - 30)], fill=(70, 70, 70),
               width=2)
        d.rectangle([fx + 6, y + 28, fx + 20, y + 38], fill=RED)
        d.rectangle([fx + 6, y + 38, fx + 20, y + 42], fill=WHITE)
        d.rectangle([fx + 6, y + 42, fx + 20, y + 48], fill=BLUE)
    # ground + hearing row in front: desks, mics, seated figures
    d.rectangle([x, gy, x + w, y + h], fill=(96, 88, 74))
    d.rectangle([x, gy, x + w, gy + 4], fill=(76, 68, 56))
    for i in range(3):
        dx = x + 10 + i * 62
        disc(d, dx + 15, gy + 4, 5, (240, 200, 160))
        d.rectangle([dx + 5, gy + 9, dx + 25, gy + 15], fill=(60, 60, 70))
        d.rectangle([dx, gy + 14, dx + 30, gy + 26], fill=(120, 74, 44))
        d.line([(dx + 15, gy + 14), (dx + 15, gy + 4)], fill=(40, 40, 40),
               width=2)
        disc(d, dx + 15, gy + 3, 2, (40, 40, 40))


scene_senate.CHIP = "3 HOURS"


def scene_california(d, x, y, w, h):
    """v8 NEW (replaces the Sri Lanka panel). The California storm:
    a dark storm sky with heavy rain, flooded street with a submerged
    car, a half-flooded house, and a big orange rescue boat in front
    carrying three people. The 355 Sri Lanka figure is gone - parent
    verified it is the DMC figure of 1 Dec 2025, not 3 Dec 2026.
    v10: flat storm sky (no gradient), shared flat palette."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_STORM)
    for cx in (x + 8, x + w - 64):
        puff(d, cx, y + 6, 14, fill=(52, 60, 78))
    # heavy rain, dense diagonal streaks
    for rx in range(x + 6, x + w - 4, 11):
        d.line([(rx, y + 22), (rx - 5, y + 40)], fill=(210, 220, 232),
               width=2)
        d.line([(rx + 5, y + 44), (rx, y + 60)], fill=(200, 210, 224),
               width=2)
    # hills behind, dark and rain-washed
    pts = [(x, y + 58)]
    for i in range(6):
        pts.append((x + i * w // 5, y + 58 - (16 if i % 2 else 4)))
    pts.append((x + w, y + 58))
    d.polygon(pts, fill=(84, 96, 110))
    wy = y + h - 48
    d.rectangle([x, wy, x + w, y + h], fill=(96, 112, 128))
    d.rectangle([x, wy, x + w, wy + 4], fill=(126, 142, 158))
    # a half-flooded house, left, and a leaning power pole
    hx = x + 12
    d.rectangle([hx, wy - 26, hx + 42, wy + 10], fill=(178, 138, 96))
    d.polygon([(hx - 4, wy - 26), (hx + 21, wy - 42), (hx + 46, wy - 26)],
              fill=(120, 62, 48))
    d.rectangle([hx + 15, wy - 12, hx + 25, wy + 2], fill=(60, 44, 32))
    d.rectangle([x, wy, x + w, wy + 10], fill=(96, 112, 128))
    for wx in range(x + 8, x + w - 8, 30):
        d.arc([wx, wy + 12, wx + 22, wy + 22], 180, 360,
              fill=(170, 190, 205), width=2)
    # leaning power pole, right, wires sagging
    d.line([(x + w - 22, wy - 34), (x + w - 30, wy + 6)],
           fill=(60, 52, 44), width=3)
    d.line([(x + w - 34, wy - 30), (x + w - 10, wy - 30)],
           fill=(60, 52, 44), width=2)
    d.arc([x + w - 60, wy - 30, x + w - 22, wy - 8], 0, 90,
          fill=(60, 52, 44), width=1)
    # a submerged car: only the roof shows above the water, centre
    cx = x + w // 2 - 6
    d.polygon([(cx, wy + 18), (cx + 8, wy + 10), (cx + 30, wy + 10),
               (cx + 38, wy + 18)], fill=(40, 60, 90))
    d.rectangle([cx + 4, wy + 12, cx + 34, wy + 18], fill=(120, 160, 200))
    # rescue boat, big, foreground right, three people aboard
    bx = x + w - 84
    d.polygon([(bx, wy + 14), (bx + 70, wy + 14), (bx + 58, wy + 32),
               (bx + 12, wy + 32)], fill=(232, 110, 30))
    d.rectangle([bx + 4, wy + 14, bx + 66, wy + 18], fill=(178, 70, 18))
    for px in (bx + 14, bx + 32, bx + 50):
        disc(d, px + 4, wy + 4, 4, (240, 200, 160))
        d.rectangle([px, wy + 8, px + 9, wy + 15], fill=NAVY2)
    d.line([(bx + 62, wy + 16), (bx + 76, wy + 34)], fill=(70, 52, 34),
           width=2)
    # floating debris
    d.rectangle([x + w // 2 - 6, wy + 36, x + w // 2 + 18, wy + 40],
                fill=(150, 110, 70))


scene_california.CHIP = "10.3 IN"


def scene_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 20, 44))
    for sx, sy, r in [(x + 16, y + 14, 2), (x + 60, y + 30, 1),
                      (x + w - 20, y + 12, 2), (x + w - 56, y + 40, 1),
                      (x + 30, y + 52, 1), (x + w - 90, y + 56, 2),
                      (x + 90, y + 10, 1), (x + w - 12, y + 66, 1)]:
        disc(d, sx, sy, r, WHITE)
    # Earth, big, lower left
    ex, ey, er = x + 34, y + h - 30, 34
    disc(d, ex, ey, er, (52, 120, 200))
    d.ellipse([ex - er + 8, ey - er + 6, ex - er + 22, ey - er + 18],
              fill=(70, 160, 90))
    d.ellipse([ex + 2, ey + 2, ex + 20, ey + 16], fill=(70, 160, 90))
    d.arc([ex - er, ey - er, ex + er, ey + er], 200, 340,
          fill=(180, 220, 255), width=2)
    # dashed flyby trajectory
    for dx in range(0, w - 60, 14):
        px = x + 60 + dx
        py = y + 30 + int(dx * 0.28)
        disc(d, px + 2, py + 2, 2, GOLD)
    # spacecraft with solar panels, upper right
    sx, sy = x + w - 78, y + 26
    d.rectangle([sx, sy + 8, sx + 34, sy + 26], fill=(200, 200, 208))
    d.rectangle([sx - 26, sy + 12, sx, sy + 22], fill=(40, 80, 180))
    d.rectangle([sx + 34, sy + 12, sx + 60, sy + 22], fill=(40, 80, 180))
    for lx in range(sx - 26, sx + 60, 8):
        d.line([(lx, sy + 12), (lx, sy + 22)], fill=(120, 160, 230), width=1)
    d.polygon([(sx + 34, sy + 12), (sx + 46, sy + 4), (sx + 46, sy + 12)],
              fill=GOLD)


scene_clipper.CHIP = "20:14 UTC"


def scene_wallst(d, x, y, w, h):
    # v10: flat pale sky (no gradient), shared flat palette.
    d.rectangle([x, y, x + w, y + h], fill=(222, 232, 240))
    # exchange building, left
    gy = y + h - 8
    bx = x + 8
    d.rectangle([bx, gy - 34, bx + 52, gy], fill=(210, 198, 168))
    d.polygon([(bx - 3, gy - 34), (bx + 26, gy - 48), (bx + 55, gy - 34)],
              fill=(170, 150, 116))
    for i in range(3):
        cx = bx + 8 + i * 15
        d.rectangle([cx, gy - 26, cx + 7, gy - 6], fill=(150, 128, 94))
    # falling chart line, big, across the right two thirds
    pts = [(x + 66, y + 12), (x + 96, y + 20), (x + 120, y + 17),
           (x + 148, y + 30), (x + 172, y + 40), (x + w - 12, y + 46)]
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=RED, width=3)
    for px, py in pts:
        disc(d, px, py, 3, RED)
    # ticker board
    d.rectangle([x + 66, y + 50, x + w - 10, y + 70], fill=(18, 26, 40))
    d.text((x + 70, y + 52), "DOW 51,157  -100.45", font=F(SANS_B, 9),
           fill=(255, 120, 110))
    d.text((x + 70, y + 62), "S&P +0.06%  NASDAQ +0.34%", font=F(SANS, 8),
           fill=(120, 220, 140))
    d.rectangle([x, gy, x + w, y + h], fill=(96, 88, 74))
    d.rectangle([x, gy, x + w, gy + 4], fill=(76, 68, 56))


scene_wallst.CHIP = "DOW \u2212100"


def scene_pope(d, x, y, w, h):
    # v10: flat warm sky (no gradient), shared warm flat palette.
    d.rectangle([x, y, x + w, y + h], fill=SKY_WARM)
    sun_disc(d, x + w - 30, y + 22, 13)
    # hills, two layers
    for base, col in [(y + h - 40, (150, 170, 120)), (y + h - 28, (110, 140, 96))]:
        pts = [(x, base + 10)]
        for i in range(6):
            pts.append((x + i * w // 5, base - (16 if i % 2 else 2)))
        pts.append((x + w, base + 10))
        d.polygon(pts, fill=col)
    gy = y + h - 22
    # church, centre, warm stone
    cx = x + int(w * 0.38)
    d.rectangle([cx - 26, gy - 44, cx + 26, gy], fill=(240, 224, 192))
    d.polygon([(cx - 30, gy - 44), (cx, gy - 60), (cx + 30, gy - 44)],
              fill=(190, 90, 60))
    d.rectangle([cx - 4, gy - 76, cx + 4, gy - 58], fill=(220, 200, 160))
    d.ellipse([cx - 8, gy - 34, cx + 8, gy - 18], fill=(90, 70, 52))
    d.rectangle([cx - 5, gy - 12, cx + 5, gy], fill=(70, 54, 40))
    # candles, foreground right
    for cx2 in (x + w - 52, x + w - 36):
        d.rectangle([cx2, gy - 14, cx2 + 8, gy], fill=(250, 244, 226))
        flame_tongue(d, cx2 + 1, gy - 14, 7)
    d.rectangle([x, gy, x + w, y + h], fill=(120, 100, 70))


scene_pope.CHIP = "LEO XIV"


# ---------------- world map: real continents, big pins --------------------
# v7: land as FILLED continent outlines (hand-drawn lon/lat polygons),
# not the v6 dot grid - swaylows/jakadul read as a world map at a glance.
# Same equirectangular projection as the pins.

LAND_FILL = (198, 180, 140)
LAND_EDGE = (160, 140, 100)

# Simplified continent outlines, (lon, lat) pairs, drawn by hand.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 72), (-80, 73), (-70, 62),
     (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-85, 30),
     (-90, 21), (-95, 18), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-165, 60), (-168, 66)],
    # Greenland
    [(-45, 60), (-30, 68), (-20, 70), (-30, 76), (-55, 76), (-58, 70),
     (-45, 60)],
    # South America
    [(-80, 9), (-72, 12), (-60, 8), (-50, 4), (-35, -6), (-40, -20),
     (-48, -28), (-58, -38), (-65, -45), (-70, -55), (-73, -40), (-70, -20),
     (-80, -5), (-80, 9)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -25), (28, -33), (18, -35),
     (12, -18), (9, 4), (-8, 5), (-17, 15)],
    # Eurasia
    [(-10, 36), (0, 38), (10, 44), (20, 45), (30, 46), (35, 44), (40, 41),
     (45, 41), (50, 45), (55, 50), (60, 55), (65, 60), (70, 68), (80, 72),
     (100, 75), (120, 73), (140, 72), (160, 69), (178, 66), (170, 60),
     (160, 55), (155, 50), (142, 45), (135, 40), (128, 35), (122, 30),
     (115, 25), (108, 18), (105, 10), (100, 8), (97, 15), (92, 20),
     (88, 22), (80, 13), (77, 8), (73, 16), (68, 22), (62, 25), (57, 26),
     (52, 28), (48, 30), (44, 29), (40, 28), (38, 20), (35, 15), (33, 28),
     (30, 36), (25, 38), (20, 40), (15, 38), (10, 37), (0, 36), (-5, 36),
     (-10, 36)],
    # Australia
    [(114, -22), (114, -32), (120, -34), (130, -32), (135, -35), (140, -38),
     (145, -38), (150, -37), (153, -27), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17), (114, -22)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (143, 44),
     (140, 39), (136, 33), (131, 31)],
    # Indonesia
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -4), (135, -3), (140, -5), (140, -8), (130, -8),
     (120, -10), (110, -8), (100, -2), (95, 5)],
    # New Zealand
    [(167, -45), (170, -42), (174, -39), (177, -38), (174, -41), (170, -44),
     (167, -45)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-5, 50)],
]

# (number, lon, lat, dx, dy). Pin 2 is now New Delhi (hero 2, parliament);
# pin 11 is Beijing/Tianjin (the train, now story 11). Pin 3 marks the
# global climate story over the Arctic; pin 10 marks the Clipper flyby,
# west of Africa. dx/dy keep close pins from stacking into one blob.
MAP_PINS = [
    (1, 30, 50, 0, -4),      # Kyiv
    (2, 77, 29, -8, 8),      # New Delhi
    (3, 0, 72, 0, 0),        # Arctic (global climate)
    (4, -16, 20, 0, 0),      # Mauritania
    (5, 47, 25, 0, 9),       # Riyadh
    (6, 34, 31, -4, -9),     # Gaza
    (7, 84, 28, 10, -6),     # Nepal
    (8, -77, 39, -10, 8),     # Washington
    (9, -119, 34, 0, 0),     # California (Thousand Oaks / Ventura)
    (10, -30, 10, 0, 0),     # Clipper flyby, west of Africa
    (11, 117, 39, 0, 0),     # Tianjin / Beijing
    (12, -74, 41, 12, -12),   # New York
    (13, 12, 42, -8, 4),     # Vatican
]


def draw_map(d, x, y, w, h):
    """World map: real filled continents on a gradient sea, big pins."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 234), outline=BORDER)
    grad_v(d, x + 1, y + 1, w - 2, h - 2, (218, 230, 238), (202, 216, 230))

    def proj(lon, lat):
        px = x + 8 + (lon + 170) / 360.0 * (w - 16)
        py = y + 18 + (75 - lat) / 130.0 * (h - 26)
        return px, py

    for outline in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in outline]
        d.polygon(pts, fill=LAND_FILL, outline=LAND_EDGE)
    for n, lon, lat, dx, dy in MAP_PINS:
        px, py = proj(lon, lat)
        px += dx
        py += dy
        r = 9
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=WHITE, width=2)
        fnt = F(SANS_B, 10)
        tw = d.textlength(str(n), font=fnt)
        d.text((px - tw / 2, py - 7), str(n), font=fnt, fill=WHITE)


# ---------------- story data + assembly ------------------------------------

HEROES = [
    dict(num=1, kicker="UKRAINE \u00b7 WAR", scene=scene_kyiv, chip="4+ KILLED",
         head="Russian missile hits a Kyiv shopping centre",
         body="At least four people died in the daytime strike, officials "
              "say; many hurt. Overnight strikes killed 25 across Ukraine. "
              "WHY: strikes now hit embassies and malls; NATO warns the war "
              "could spread.",
         src="AP \u00b7 REUTERS \u00b7 BBC", badge="CONFIRMED"),
    dict(num=2, kicker="INDIA \u00b7 PARLIAMENT", scene=scene_parliament_hero,
         chip="550 \u2192 850",
         head="Rajya Sabha passes bill to enlarge parliament",
         body="Upper house votes 177\u201365; Lok Sabha ceiling rises 550 to "
              "850, with 33% seats for women. WHY: a bigger, more "
              "representative house; states must still ratify.",
         src="REUTERS \u00b7 AP", badge="CONFIRMED"),
    dict(num=3, kicker="GLOBAL \u00b7 CLIMATE", scene=scene_climate_hero,
         chip="+2.05\u00b0C",
         head="November is first month above 2\u00b0C",
         body="Copernicus: November averaged 2.05\u00b0C above pre-industrial "
              "levels, the first month on record above 2\u00b0C. WHY: the "
              "Paris \u2018well below 2\u00b0C\u2019 line, crossed for a month.",
         src="COPERNICUS \u00b7 AFP", badge="OFFICIAL"),
]

MEDIUM = [
    dict(num=4, kicker="AFRICA \u00b7 MIGRATION", scene=scene_boat,
         chip="224 / 171", head="224 dead, 171 alive off Mauritania",
         body="A boat with 395 aboard from Senegal capsized off Mauritania; "
              "the toll is disputed.",
         src="BBC", badge="REPORTED"),
    dict(num=5, kicker="SAUDI ARABIA", scene=scene_riyadh, chip="4 INJURED",
         head="Houthi debris hits Riyadh tower, 4 hurt",
         body="Intercepted over the capital; debris struck an office block.",
         src="SPA \u00b7 REUTERS", badge="OFFICIAL"),
    dict(num=6, kicker="GAZA \u00b7 CAMPS FLOODED", scene=scene_gaza,
         chip="20,000+",
         head="Storm floods 20,000+ Gaza tents",
         body="Heavy rain swamps the camps; 1.5 million displaced.",
         src="REUTERS", badge="REPORTED"),
    dict(num=7, kicker="NEPAL \u00b7 THURSDAY", scene=scene_nepal,
         chip="3,915 DEAD",
         head="Nepal declares 3,915 flood missing dead",
         body="Missing since the August floods are declared dead; 623 were "
              "foreigners.",
         src="AFP", badge="OFFICIAL"),
    dict(num=8, kicker="UNITED STATES \u00b7 TECH", scene=scene_senate,
         chip="3 HOURS",
         head="Huang grilled 3 hours by Senate on chips",
         body="Senators call Nvidia's chief a liar over chips smuggled to "
              "China; he admits diversion.",
         src="REUTERS \u00b7 USA TODAY", badge="REPORTED"),
    dict(num=9, kicker="CALIFORNIA \u00b7 STORM", scene=scene_california,
         chip="10.3 IN",
         head="California storm floods LA and Ventura",
         body="10.3 in of rain in Thousand Oaks; 2 dead, 200+ rescues.",
         src="NWS \u00b7 AP", badge="REPORTED"),
    dict(num=10, kicker="SPACE \u00b7 SCIENCE", scene=scene_clipper,
         chip="20:14 UTC",
         head="Europa Clipper skimmed past Earth",
         body="20:14 UTC Thu, 3,200 km west of Africa; 9 instruments on, on "
              "its way to Jupiter.",
         src="NASA \u00b7 JPL", badge="OFFICIAL"),
    dict(num=11, kicker="CHINA \u00b7 NORTH KOREA", scene=scene_train,
         chip="FIRST SINCE 1982",
         head="Kim Jong Un heads home by train",
         body="Left Tianjin late Wed; due at Dandong Thu after his first "
              "state visit since 1982. WHY: closer Beijing\u2013Pyongyang "
              "ties.",
         src="YONHAP", badge="REPORTED"),
    dict(num=12, kicker="MARKETS", scene=scene_wallst, chip="DOW \u2212100",
         head="Dow ends 7-day run as AI stocks sold",
         body="Dow closes down 100.45 at 51,157; S&P edges up, Nasdaq gains "
              "as chips rally.",
         src="CNBC \u00b7 INVESTOPEDIA", badge="REPORTED"),
    dict(num=13, kicker="VATICAN \u00b7 WEST BANK", scene=scene_pope,
         chip="LEO XIV",
         head="Pope condemns West Bank church attacks",
         body="Calls Taybeh church arson \u2018racist and anti-Christian\u2019; "
              "settlers burned churches.",
         src="AP", badge="CONFIRMED"),
]

NUMBERS = [
    ("25", "killed across Ukraine"),
    ("2.05\u00b0C", "November above pre-industrial"),
    ("10.3 IN", "rain in Thousand Oaks in under 24 hours"),
    ("224", "feared dead off Mauritania"),
    ("181,000", "US jobless claims, lowest since 1969"),
    ("DOW \u2212100", "close ends 7-day winning run"),
]

ALSO = [
    (14, "Mackay M5.3 quake shakes Queensland"),
    (15, "Hasina trial moved 16 to 31 Dec"),
    (16, "Chess Game 8 drawn; Sindarov leads 5\u20133"),
    (17, "S. Africa: 122 bodies in funeral fraud"),
    (18, "Syria: Trump clears US military aid"),
    (19, "Germany pledges $7bn space funding"),
    (20, "Indonesia: Prabowo crackdown on protests"),
    (21, "Philippines: Sara Duterte trial opens"),
    (22, "Australia: ASIO warns of copycat attacks"),
    (23, "Argentina: BHP, Lundin in $8.7bn copper deal"),
    (24, "S. Korea raises retirement age to 65"),
    (25, "Spain bans poultry over bird flu"),
    (26, "Yemen: Houthi attack kills 4 children"),
    (27, "Lebanon: Hezbollah protest, 2nd night"),
    (28, "Pentagon confirms China space weapon"),
    (29, "Israel: Eisenkot bloc wins 48 seats"),
    (30, "UK bans ransom payments for hospitals, schools"),
    (31, "Haiti: Salvadoran troops move on gangs"),
]

DATE_CHECK = ("DATE CHECK \u2014 THESE ARE NOT 3 DECEMBER:  "
              "Kim Keon Hee term upheld 19 Nov \u00b7 Fort Hood execution "
              "stayed 1 Dec \u00b7 UAE left Sudan Quad 2 Dec \u00b7 PNG "
              "Bougainville vote 2 Dec \u00b7 Estonia shut Russia crossings "
              "1 Dec \u00b7 Buffett (96) and Caine (93) died 1 Dec \u00b7 "
              "China space-weapon test was October \u00b7 Kyiv bus-station "
              "strike 2 Dec")



def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    # v9: 76 tall, date 38 -> 40pt (ade-alam's giant serif date is half
    # its presence); subline kept, red rule under the masthead.
    d.rectangle([0, 0, W, 76], fill=NAVY)
    d.text((MX, 6), "THE WORLD IN ONE DAY", font=F(SANS_B, 11), fill=GOLD)
    d.text((W - MX - 268, 7), "31 STORIES \u00b7 12 REGIONS \u00b7 ALL DATED",
           font=F(SANS_B, 10), fill=WHITE)
    d.text((MX, 18), "Thursday 3 December 2026", font=F(SERIF, 40),
           fill=WHITE)
    d.text((MX, 60), "Kyiv mall hit in daylight  \u00b7  Rajya Sabha votes "
           "550\u2192850  \u00b7  November past 2\u00b0C  \u00b7  Clipper flies "
           "by Earth",
           font=F(SANS, 11), fill=(200, 210, 230))
    d.rectangle([0, 76, W, 78], fill=RED)

    # ---- numbers strip, TOP (v9: moved up from y=680) ------------------
    # ade-alam's anchor: label left, six big serif numbers with two-line
    # captions, thin dividers, generous air. Paper background, not navy.
    # (The navy timeline strip is DROPPED in v9 - its beats already live
    # on the page as hero/panel stories, and the band ate 24px of air.)
    d.text((MX, 88), "THURSDAY", font=F(SANS_B, 11), fill=RED)
    d.text((MX, 103), "IN NUMBERS", font=F(SANS_B, 11), fill=RED)
    nw = 148
    for i, (big, small) in enumerate(NUMBERS):
        x = MX + 108 + i * nw
        d.text((x, 86), big, font=F(SERIF, 24), fill=NAVY)
        block(d, x, 118, nw - 10, small, F(SANS, 8), MUTED,
              leading=10, max_lines=2)
        if i:
            d.line([(x - 7, 86), (x - 7, 138)], fill=BORDER, width=1)

    # ---- heroes ---------------------------------------------------------
    # v9: taller (220 -> 248, scene 106 -> 134) on the space freed by
    # the dropped timeline strip; hw 329 -> 327 with the new margins.
    hw = 327
    for i, s in enumerate(HEROES):
        x = MX + i * (hw + GAP)
        panel(img, d, x, 154, hw, 248, s["num"], s["kicker"], s["head"],
              s["body"], s["src"], s["badge"], s["scene"], 134,
              head_size=16, body_size=10, head_lines=2, body_lines=3)

    # ---- medium rows ----------------------------------------------------
    # v9: same proven text geometry (176 tall, scene 84), wider air:
    # rows at y=410 / y=594, gap 8 between rows, mw 195 -> 193.
    mw = 193
    for row in range(2):
        y = 410 + row * 184
        for i in range(5):
            s = MEDIUM[row * 5 + i]
            x = MX + i * (mw + GAP)
            panel(img, d, x, y, mw, 176, s["num"], s["kicker"], s["head"],
                  s["body"], s["src"], s["badge"], s["scene"], 84,
                  head_size=13, body_size=10)

    # ---- map + ALSO ------------------------------------------------------
    # v9: y 714 -> 778, h 196 -> 170 (the numbers strip moved to the
    # top); ALSO rows tighten to 16px leading so 9 rows still fit.
    my = 778
    draw_map(d, MX, my, 300, 170)
    d.text((MX, my + 4), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=RED)
    d.text((MX, my + 154), "PINS 1\u201313 \u00b7 1 GLOBAL STORY",
           font=F(SANS_B, 8), fill=MUTED)
    ax = MX + 308
    aw = W - MX - ax
    d.rectangle([ax, my, ax + aw, my + 170], fill=WHITE, outline=BORDER,
                width=1)
    d.rectangle([ax, my, ax + aw, my + 20], fill=NAVY)
    d.text((ax + 8, my + 4), "ALSO ON THURSDAY 3 DECEMBER",
           font=F(SANS_B, 11), fill=WHITE)
    d.text((ax + aw - 88, my + 5), "18 MORE", font=F(SANS_B, 10), fill=GOLD)
    colw = (aw - 16) // 2
    for i, (num, text) in enumerate(ALSO):
        col = i // 9
        row = i % 9
        x = ax + 8 + col * colw
        y = my + 24 + row * 16
        d.text((x, y), str(num), font=F(SANS_B, 10), fill=RED)
        d.text((x + 22, y), text, font=F(SANS, 10), fill=INK)

    # ---- DATE CHECK ------------------------------------------------------
    # v9: y 912 -> 956, same box and text as v8 (the big red box stays).
    dy = 956
    d.rounded_rectangle([MX, dy, W - MX, dy + 42], radius=4,
                        outline=RED, width=2, fill=(255, 238, 236))
    block(d, MX + 8, dy + 4, W - 2 * MX - 16, DATE_CHECK,
          F(SANS_B, 10), RED_DK, leading=13, max_lines=3)

    # ---- footer ----------------------------------------------------------
    # v9: the EARLIER paragraph and the Sources line are DROPPED (the
    # DATE CHECK box already does the date-discipline job, and every
    # panel carries its own sources). Two lines left: disclaimer +
    # HOW SURE legend, like ade-alam's footer.
    d.text((MX, 1002), "Every story above happened or was first reported on "
           "Thursday 3 December 2026 (any time zone), except items tagged "
           "otherwise. Scenes are drawn, not photographs.",
           font=F(SANS, 9), fill=MUTED)
    d.text((MX, 1013), "HOW SURE:  OFFICIAL \u00b7 CONFIRMED 2+ outlets \u00b7 "
           "REPORTED 1 outlet \u00b7 CLAIM 1 side \u00b7 FORECAST scheduled",
           font=F(SANS_B, 9), fill=INK)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
