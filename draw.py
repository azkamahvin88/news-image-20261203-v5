#!/usr/bin/env python3
"""Thursday 3 December 2026 - The World in One Day (v6 rework).

A one-page newspaper front page, 1024x1024, drawn entirely in code with
PIL. 31 stories from Thursday 3 December 2026, 12 regions, 13 drawn scenes
(3 heroes + 10 medium), a UTC timeline strip, a six-number strip, a world
map with 13 big numbered pins, an ALSO list of 18 more stories, a red
DATE CHECK box, and an EARLIER NEWS footer strip.

v6 rework vs v5 (same repo, new commit):
- Hero 1, the Kyiv mall strike, is drawn again from scratch: the mall now
  fills the frame (wide facade, ~96% of the panel width), a BIG red fire
  engine stands in the foreground, and thick smoke columns billow up to
  the top of the frame. In v5 the building was a small strip, the sky was
  mostly empty and the truck was tiny; the #3 live entry showed the same
  story executed this way, and it reads at a glance.
- The world map is a dot-grid map again (the v4 approach): land plotted
  as a grid of dots through the same projection as the pins, pins big and
  spread out. The v5 blob continents were a regression — unreadable as a
  world map and worse than every top-3 entry.
- Three medium panels are redrawn from scratch, subjects bigger and
  layered: Riyadh (tall tower with crown and spire, lit windows, skyline
  behind, street below), the US Senate hearing (full Capitol with dome
  and wings, hearing desks and microphones in front), Sri Lanka (big
  leaning palm, half-submerged houses, large rescue boat).
- Kept from v5: the bright cream 2C chart hero, the big red DATE CHECK
  box, the fresh evening numbers, the full-day window to ~23:00 UTC,
  no TONIGHT box, 31 stories / 12 regions / 13 scenes.

Style: WARM and high-contrast on purpose (v4 lost partly because two of
its three heroes sat on dark navy and read muddy at thumbnail size).
Every scene is layered - sky gradient, midground, ground, two or three
foreground elements - so no panel carries more than a third of empty sky
or bare ground.

News window: events that happened, or were first reported, on Thu 3 Dec
2026, verified up to ~23:00 UTC (evening results checked by hand:
Rajya Sabha PASSED 177-65; Chess Game 8 drawn, Sindarov leads 5-3;
Huang grilled 3 hours by the Senate; Dow closed -100.45; Sri Lanka
flood toll 355 dead, 366 missing; Europa Clipper flew past Earth at
20:14 UTC, written as done, not forecast; jobless claims 181,000,
lowest since 1969). No TONIGHT box: the window already covers the
whole day.

Run:  python3 draw.py [entry.png]   (default: entry.png next to this file)
Deterministic: fixed palette, fixed geometry, no clock, no random,
no network. Two runs give a byte-identical file.
"""

import math
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MX = 12          # side margin
GAP = 6          # gap between panels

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


def grad_h(d, x, y, w, h, left, right):
    for i in range(w):
        t = i / max(1, w - 1)
        c = tuple(int(left[k] + (right[k] - left[k]) * t) for k in range(3))
        d.line([(x + i, y), (x + i, y + h - 1)], fill=c)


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


def smoke_puff(d, x, y, s, base=(52, 48, 48)):
    """A rising column of smoke puffs, getting paler as it climbs."""
    steps = [(0, 0, 1.0), (8, -9, 1.1), (16, -17, 1.15),
             (7, -25, 0.95), (16, -30, 0.8)]
    for i, (dx, dy, k) in enumerate(steps):
        r = int(s * k)
        c = tuple(min(255, v + i * 7) for v in base)
        d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=c)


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
    """v6 rewrite. The mall FILLS the frame: a wide facade across ~96% of
    the panel, a big red fire engine in front, smoke billowing out of the
    top of the frame. Warm daylight sky, ground line, no empty sky."""
    grad_v(d, x, y, w, h, (255, 198, 132), (255, 238, 198))
    sun_disc(d, x + 58, y + 18, 10)
    puff(d, x + 12, y + 8, 10, fill=(255, 244, 224))
    # far skyline, low and pale behind the mall
    for bx, bw, bh in [(0, 36, 20), (48, 28, 28), (w - 88, 32, 22),
                       (w - 44, 40, 30)]:
        d.rectangle([x + bx, y + 30 - bh, x + bx + bw, y + 30],
                    fill=(198, 158, 124))
    gy = y + h - 34
    # the mall: wide facade, broken roofline where the missile hit
    mx, mw, my = x + 4, w - 8, y + 20
    d.rectangle([mx, my, mx + mw, gy], fill=(222, 196, 158))
    d.rectangle([mx, my, mx + mw, my + 7], fill=(150, 62, 44))
    d.polygon([(mx + int(mw * 0.60), my), (mx + int(mw * 0.72), my - 5),
               (mx + int(mw * 0.84), my + 2), (mx + mw, my - 3),
               (mx + mw, my + 7), (mx + int(mw * 0.60), my + 7)],
              fill=(52, 40, 34))
    d.rectangle([mx, my + 7, mx + mw, my + 14], fill=(240, 220, 186))
    # big glass windows, two rows; the hit side glows with fire
    for row, wy in enumerate((my + 17, my + 30)):
        for c in range(10):
            wx = mx + 10 + c * 31
            hit = (row == 0 and c in (7, 8)) or (row == 1 and c == 8)
            fill = (238, 110, 30) if hit else (64, 52, 44)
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
    # flames over the hit, smoke billowing out of the top of the frame
    flame_tongue(d, mx + int(mw * 0.66), my + 8, 20)
    flame_tongue(d, mx + int(mw * 0.79), my + 6, 17)
    flame_tongue(d, mx + int(mw * 0.58), my + 10, 13)
    smoke_puff(d, mx + int(mw * 0.66), my + 2, 9, base=(72, 68, 68))
    smoke_puff(d, mx + int(mw * 0.82), my + 4, 8, base=(72, 68, 68))
    smoke_puff(d, mx + int(mw * 0.54), my + 6, 7, base=(72, 68, 68))
    # street
    d.rectangle([x, gy, x + w, y + h], fill=(112, 96, 88))
    d.rectangle([x, gy, x + w, gy + 4], fill=(88, 76, 70))
    for dx in range(x + 8, x + w - 8, 26):
        d.line([(dx, y + h - 6), (dx + 12, y + h - 6)],
               fill=(240, 230, 210), width=2)
    # BIG red fire engine, foreground left
    fx, fy = x + 12, gy + 10
    d.rectangle([fx + 6, fy - 6, fx + 82, fy - 2], fill=(150, 150, 150))
    for rx in range(fx + 10, fx + 80, 10):
        d.line([(rx, fy - 6), (rx, fy - 2)], fill=(90, 90, 90), width=1)
    d.rectangle([fx, fy, fx + 118, fy + 20], fill=RED)
    d.rectangle([fx + 84, fy - 12, fx + 118, fy], fill=RED)
    d.rectangle([fx + 88, fy - 9, fx + 100, fy - 2], fill=SKY)
    d.rectangle([fx + 104, fy - 9, fx + 114, fy - 2], fill=SKY)
    d.rectangle([fx, fy + 6, fx + 118, fy + 10], fill=WHITE)
    for wx in (fx + 16, fx + 58, fx + 100):
        disc(d, wx + 7, fy + 20, 7, (24, 24, 24))
        disc(d, wx + 7, fy + 20, 3, (150, 150, 150))
    # hose from the engine to the mall doors
    d.line([(fx + 118, fy + 12), (ex0 - 6, gy + 16)], fill=(240, 240, 230),
           width=3)
    d.line([(ex0 - 6, gy + 16), (ex0 + 2, gy + 26)], fill=(240, 240, 230),
           width=3)
    # firefighters at the hose, bystanders right
    for px in (fx + 128, fx + 144):
        disc(d, px + 4, gy + 18, 4, (240, 200, 160))
        d.rectangle([px, gy + 22, px + 8, gy + 32], fill=NAVY2)
    for px in (x + w - 34, x + w - 20):
        disc(d, px + 3, gy + 22, 3, (240, 200, 160))
        d.rectangle([px, gy + 25, px + 7, gy + 34], fill=(90, 70, 60))


scene_kyiv.CHIP = "4+ KILLED"


def scene_train(d, x, y, w, h):
    grad_v(d, x, y, w, h, (255, 150, 70), (255, 214, 150))
    sun_disc(d, x + w - 40, y + 28, 16)
    # layered mountains
    for k, col in enumerate([(96, 140, 96), (70, 116, 78)]):
        base = y + 50 + k * 14
        pts = [(x, base + 26)]
        for i in range(6):
            pts.append((x + i * w // 5, base - (26 if i % 2 == 0 else 6)))
        pts.append((x + w, base + 26))
        d.polygon(pts, fill=col)
    gy = y + h - 34
    d.rectangle([x, gy, x + w, y + h], fill=(120, 84, 52))
    d.rectangle([x, gy, x + w, gy + 5], fill=(96, 64, 40))
    # Beijing hall, right background
    hx = x + w - 92
    d.rectangle([hx, gy - 34, hx + 76, gy], fill=(196, 84, 52))
    d.polygon([(hx - 6, gy - 34), (hx + 38, gy - 52), (hx + 82, gy - 34)],
              fill=(150, 52, 36))
    for i in range(5):
        d.rectangle([hx + 8 + i * 14, gy - 26, hx + 18 + i * 14, gy - 6],
                    fill=(255, 220, 150))
    # the green train, big across the frame
    ty = gy - 30
    d.rectangle([x + 6, ty, x + w - 6, ty + 26], fill=(30, 110, 66))
    d.rectangle([x + 6, ty, x + w - 6, ty + 6], fill=(22, 84, 50))
    for i in range(7):
        wx = x + 16 + i * int((w - 32) / 7)
        d.rectangle([wx, ty + 9, wx + int((w - 32) / 7) - 10, ty + 20],
                    fill=(255, 232, 150))
    d.rectangle([x + 6, ty + 26, x + w - 6, ty + 30], fill=(40, 40, 40))
    for wx in (x + 30, x + w // 2, x + w - 46):
        disc(d, wx + 6, ty + 36, 6, (24, 24, 24))
    # flag on the roof
    d.line([(x + 26, ty - 16), (x + 26, ty)], fill=(60, 60, 60), width=2)
    d.polygon([(x + 26, ty - 16), (x + 40, ty - 12), (x + 26, ty - 8)],
              fill=RED)
    # red carpet strip at the bottom
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(178, 30, 34))


scene_train.CHIP = "FIRST SINCE 1982"


def scene_climate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(253, 240, 200))
    puff(d, x + 12, y + 8, 12, fill=(255, 252, 240))
    # dashed red 2C line
    ly = y + 34
    for dx in range(0, w - 30, 16):
        d.line([(x + 8 + dx, ly), (x + 8 + dx + 10, ly)], fill=RED, width=2)
    d.text((x + 34, ly - 14), "2\u00b0C PARIS LINE", font=F(SANS_B, 9),
           fill=RED)
    # rising bars, yellow to deep orange
    n = 12
    bw = (w - 44) // n
    for i in range(n):
        bh = 14 + int(i * (h - 66) / (n - 1))
        bx = x + 10 + i * (bw + 2)
        col = (245, 190 - i * 4, 60) if i < 8 else (232, 110 - i * 2, 30)
        d.rectangle([bx, y + h - 26 - bh, bx + bw, y + h - 26], fill=col)
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 24],
                fill=(120, 96, 60))
    # thermometer, right
    tx = x + w - 30
    d.rounded_rectangle([tx, y + 30, tx + 12, y + h - 34], radius=6,
                        fill=WHITE, outline=RED, width=2)
    d.rectangle([tx + 3, y + 44, tx + 9, y + h - 40], fill=RED)
    disc(d, tx + 6, y + h - 37, 11, RED)
    disc(d, tx + 6, y + h - 37, 11, RED, outline=RED_DK, width=2)
    d.text((x + 10, y + h - 20), "MONTHLY TEMP vs PRE-INDUSTRIAL",
           font=F(SANS_B, 8), fill=MUTED)


scene_climate.CHIP = "+2.05\u00b0C"


# ---------------- scenes 4-7: medium panels, first row --------------------

def scene_boat(d, x, y, w, h):
    grad_v(d, x, y, w, h, (140, 196, 230), (52, 110, 170))
    sun_disc(d, x + 26, y + 22, 13)
    puff(d, x + w - 70, y + 12, 12, fill=(235, 244, 252))
    # sea bands
    for k in range(3):
        wy = y + h - 52 + k * 14
        d.rectangle([x, wy, x + w, wy + 12], fill=(38 + k * 10, 96 + k * 8, 150))
    # the big orange boat, hull across the frame
    by = y + h - 62
    d.polygon([(x + 12, by), (x + w - 14, by), (x + w - 34, by + 30),
               (x + 30, by + 30)], fill=(232, 110, 30))
    d.rectangle([x + 12, by, x + w - 14, by + 8], fill=(178, 70, 18))
    for i in range(6):
        wx = x + 26 + i * int((w - 60) / 6)
        disc(d, wx + 4, by + 16, 4, (40, 40, 40))
    d.rectangle([x + int(w * 0.42), by - 22, x + int(w * 0.62), by],
                fill=(240, 232, 210))
    d.line([(x + int(w * 0.52), by - 40), (x + int(w * 0.52), by - 22)],
           fill=(60, 60, 60), width=2)
    d.polygon([(x + int(w * 0.52), by - 40), (x + int(w * 0.52) + 18, by - 35),
               (x + int(w * 0.52), by - 30)], fill=RED)
    # waves + life rings
    for wx in (x + 24, x + w - 52):
        d.arc([wx, y + h - 18, wx + 34, y + h - 2], 180, 360,
              fill=WHITE, width=3)
    d.ellipse([x + w - 40, y + h - 44, x + w - 24, y + h - 28],
              outline=WHITE, width=3)
    d.ellipse([x + 30, y + h - 40, x + 46, y + h - 24],
              outline=(255, 200, 60), width=3)


scene_boat.CHIP = "224 / 171"


def scene_riyadh(d, x, y, w, h):
    """v6 rewrite. The tower is BIG and layered now: a tall crowned tower
    with a spire, lit window grid, a second tower beside it, a lit skyline
    behind and a street with lights below — not a dark slab."""
    grad_v(d, x, y, w, h, (40, 36, 80), (210, 120, 75))
    for sx, sy in [(x + 16, y + 12), (x + w - 26, y + 18), (x + w // 2, y + 8)]:
        disc(d, sx, sy, 1, WHITE)
    gy = y + h - 22
    # skyline with lit windows, behind the tower
    for bx, bw, bh in [(0, 30, 34), (34, 22, 50), (w - 62, 26, 40),
                       (w - 30, 30, 54)]:
        d.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=(44, 38, 66))
        for wy in range(gy - bh + 6, gy - 6, 10):
            for wx in range(x + bx + 5, x + bx + bw - 5, 9):
                if (wx + wy) % 17 < 8:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 210, 110))
    # second tower, left, slimmer and shorter
    tx2, tw2 = x + 66, 24
    d.rectangle([tx2, gy - 44, tx2 + tw2, gy], fill=(58, 50, 84))
    d.polygon([(tx2 - 3, gy - 44), (tx2 + tw2 // 2, gy - 54),
               (tx2 + tw2 + 3, gy - 44)], fill=(84, 74, 110))
    for wy in range(gy - 40, gy - 6, 11):
        d.rectangle([tx2 + 5, wy, tx2 + tw2 - 5, wy + 4], fill=(255, 210, 110))
    # THE tower: tall, crowned, spire, lit grid, impact glow near the top
    tx, tw = x + 104, 46
    d.rectangle([tx, y + 10, tx + tw, gy], fill=(96, 88, 128))
    d.rectangle([tx, y + 10, tx + 6, gy], fill=(118, 110, 152))
    d.polygon([(tx - 5, y + 10), (tx + tw // 2, y - 2), (tx + tw + 5, y + 10)],
              fill=(132, 122, 164))
    d.rectangle([tx + tw // 2 - 2, y - 2, tx + tw // 2 + 2, y + 10],
                fill=(150, 140, 180))
    d.rectangle([tx, y + 24, tx + tw, y + 28], fill=(255, 190, 90))
    for wy in range(y + 34, gy - 8, 11):
        for wx in (tx + 9, tx + 21, tx + 33):
            d.rectangle([wx, wy, wx + 7, wy + 5], fill=(255, 210, 110))
    # debris hit: orange glow + small flame + grey wisp at the crown
    disc(d, tx + tw - 6, y + 16, 8, (255, 150, 60))
    flame_tongue(d, tx + tw - 13, y + 14, 12)
    d.arc([tx - 30, y - 2, tx + 4, y + 26], 90, 270, fill=(220, 220, 220),
          width=3)
    d.arc([tx - 22, y + 8, tx + 8, y + 30], 90, 270, fill=(200, 200, 200),
          width=2)
    # street below, lamps glowing
    d.rectangle([x, gy, x + w, y + h], fill=(36, 30, 52))
    for lx in range(x + 8, x + w - 8, 22):
        disc(d, lx + 2, gy + 9, 2, (255, 190, 90))


scene_riyadh.CHIP = "4 INJURED"


def scene_gaza(d, x, y, w, h):
    grad_v(d, x, y, w, h, (120, 132, 150), (196, 200, 204))
    for cx in (x + 10, x + w - 60, x + w // 2 - 20):
        puff(d, cx, y + 10, 14, fill=(96, 104, 116))
    # rain streaks
    for rx in range(x + 8, x + w - 4, 16):
        d.line([(rx, y + 26), (rx - 4, y + 44)], fill=(220, 228, 236), width=2)
    gy = y + h - 30
    d.rectangle([x, gy, x + w, y + h], fill=(112, 96, 78))
    # flooded ground: pale water band with reflections
    d.rectangle([x, gy, x + w, gy + 12], fill=(150, 168, 182))
    # tents in a row, big
    for i in range(3):
        tx = x + 8 + i * int((w - 16) / 3)
        tw = int((w - 16) / 3) - 8
        d.polygon([(tx, gy), (tx + tw // 2, gy - 34), (tx + tw, gy)],
                  fill=(226, 214, 186))
        d.polygon([(tx + tw // 2 - 4, gy - 34), (tx + tw // 2 + 4, gy - 34),
                   (tx + tw // 2, gy - 22)], fill=(178, 150, 110))
        d.rectangle([tx + tw // 2 - 6, gy - 8, tx + tw // 2 + 6, gy],
                    fill=(90, 70, 52))
    # puddle highlights
    for px in (x + 18, x + w - 60):
        d.ellipse([px, gy + 16, px + 34, gy + 24], fill=(170, 188, 202))


scene_gaza.CHIP = "20,000+"


def scene_nepal(d, x, y, w, h):
    grad_v(d, x, y, w, h, (150, 196, 228), (255, 226, 170))
    sun_disc(d, x + w - 30, y + 20, 12)
    # mountains, two layers
    for base, col in [(y + 44, (110, 140, 170)), (y + 58, (84, 116, 148))]:
        pts = [(x, base + 18)]
        for i in range(6):
            pts.append((x + i * w // 5, base - (24 if i % 2 else 4)))
        pts.append((x + w, base + 18))
        d.polygon(pts, fill=col)
    # flood river, brown, across the lower half
    ry = y + h - 44
    d.rectangle([x, ry, x + w, y + h], fill=(146, 104, 66))
    d.rectangle([x, ry, x + w, ry + 5], fill=(178, 138, 92))
    for wx in range(x + 10, x + w - 10, 26):
        d.arc([wx, ry + 10, wx + 20, ry + 20], 180, 360,
              fill=(210, 178, 130), width=2)
    # houses on the bank, one tilted
    for hx in (x + 16, x + w // 2 - 10, x + w - 52):
        d.rectangle([hx, ry - 26, hx + 30, ry], fill=(196, 120, 74))
        d.polygon([(hx - 3, ry - 26), (hx + 15, ry - 40), (hx + 33, ry - 26)],
                  fill=(140, 52, 40))
        d.rectangle([hx + 11, ry - 12, hx + 19, ry], fill=(60, 44, 32))
    # uprooted tree in the water
    d.line([(x + w - 70, ry + 26), (x + w - 52, ry + 8)],
           fill=(70, 52, 34), width=3)
    disc(d, x + w - 49, ry + 5, 9, (70, 116, 70))


scene_nepal.CHIP = "3,915 DEAD"


# ---------------- scenes 8-13: medium panels, second row ------------------

def scene_senate(d, x, y, w, h):
    """v6 rewrite. A FULL Capitol, big and layered: dome with lantern,
    columned drum, pediment wings left and right, flags flanking, and a
    hearing row — desks, microphones, seated figures — in the foreground.
    Not a dome that reads like a cake."""
    grad_v(d, x, y, w, h, (150, 196, 232), (232, 226, 200))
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


def scene_srilanka(d, x, y, w, h):
    """v6 rewrite. The palm is BIG and leaning over the flood, the houses
    are large and half-submerged, and the orange rescue boat in front
    carries three people. Rain, grey storm sky, water with wave arcs."""
    grad_v(d, x, y, w, h, (110, 122, 142), (176, 184, 190))
    for cx in (x + 8, x + w - 64):
        puff(d, cx, y + 8, 14, fill=(88, 96, 108))
    for rx in range(x + 6, x + w - 4, 14):
        d.line([(rx, y + 24), (rx - 4, y + 42)], fill=(216, 224, 232), width=2)
    wy = y + h - 48
    d.rectangle([x, wy, x + w, y + h], fill=(110, 128, 142))
    d.rectangle([x, wy, x + w, wy + 4], fill=(140, 158, 172))
    # two big half-submerged houses
    for hx, tilt in [(x + 12, 0), (x + w // 2 - 2, 0)]:
        d.rectangle([hx, wy - 26, hx + 42, wy + 10], fill=(190, 150, 104))
        d.polygon([(hx - 4, wy - 26), (hx + 21, wy - 42), (hx + 46, wy - 26)],
                  fill=(150, 62, 44))
        d.rectangle([hx + 15, wy - 12, hx + 25, wy + 2], fill=(60, 44, 32))
    # waterline redrawn over the house bottoms, so they read submerged
    d.rectangle([x, wy, x + w, wy + 10], fill=(110, 128, 142))
    for wx in range(x + 8, x + w - 8, 30):
        d.arc([wx, wy + 12, wx + 22, wy + 22], 180, 360,
              fill=(170, 190, 205), width=2)
    # BIG leaning palm, left, fronds spread across the top
    d.line([(x + 14, y + h), (x + 30, wy - 30)], fill=(70, 56, 40), width=4)
    d.line([(x + 30, wy - 30), (x + 36, wy - 40)], fill=(70, 56, 40), width=3)
    for dx, dy in [(-30, -6), (-18, -18), (0, -24), (18, -20), (30, -8),
                   (-8, -28)]:
        d.line([(x + 36, wy - 40), (x + 36 + dx, wy - 40 + dy)],
               fill=(56, 110, 66), width=3)
    disc(d, x + 40, wy - 34, 3, (90, 70, 40))
    disc(d, x + 32, wy - 32, 3, (90, 70, 40))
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


scene_srilanka.CHIP = "355 DEAD"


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


def scene_parliament(d, x, y, w, h):
    grad_v(d, x, y, w, h, (255, 214, 150), (255, 240, 200))
    sun_disc(d, x + 26, y + 20, 12)
    gy = y + h - 30
    # parliament building, left, triangular facade
    px = x + 10
    d.rectangle([px, gy - 40, px + 78, gy], fill=(226, 196, 150))
    d.polygon([(px - 4, gy - 40), (px + 39, gy - 62), (px + 82, gy - 40)],
              fill=(190, 120, 60))
    for i in range(4):
        cx = px + 10 + i * 17
        d.rectangle([cx, gy - 32, cx + 8, gy - 6], fill=(160, 110, 66))
    d.rectangle([px + 30, gy - 18, px + 48, gy], fill=(90, 60, 40))
    # ballot box, centre
    bx = x + int(w * 0.52)
    d.rectangle([bx, gy - 26, bx + 30, gy], fill=(240, 240, 236))
    d.rectangle([bx, gy - 26, bx + 30, gy - 20], fill=NAVY2)
    d.rectangle([bx + 4, gy - 40, bx + 26, gy - 26], fill=WHITE,
                outline=(120, 120, 120))
    d.line([(bx + 12, gy - 40), (bx + 22, gy - 52)], fill=RED, width=2)
    # seat diagram: arc of dots, saffron + green
    cx, cy, r = x + w - 42, gy - 8, 26
    for k in range(9):
        ang = math.pi * (0.15 + 0.7 * k / 8)
        dx = cx + int(r * 1.5 * math.cos(ang))
        dy = cy - int(r * math.sin(ang))
        disc(d, dx, dy, 4, (232, 120, 30) if k < 5 else GREEN)
    d.rectangle([x, gy, x + w, y + h], fill=(150, 112, 70))
    d.rectangle([x, gy, x + w, gy + 4], fill=(120, 88, 52))


scene_parliament.CHIP = "177\u201365 PASSED"


def scene_wallst(d, x, y, w, h):
    grad_v(d, x, y, w, h, (210, 226, 240), (250, 244, 224))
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
    grad_v(d, x, y, w, h, (255, 200, 140), (255, 238, 200))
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


# ---------------- world map: dot-grid land, big pins ----------------------
# Land as a grid of dots through the same lon/lat projection as the pins
# (the v4 approach, brought back: the v5 blob continents were unreadable).

LAND_ROWS = [
    [(0, 4), (8, 18), (20, 24), (28, 28), (34, 58)],   # 75N Arctic
    [(0, 5), (7, 19), (20, 25), (29, 32), (33, 58)],   # 68N
    [(0, 5), (6, 19), (21, 24), (29, 32), (33, 58)],   # 61N
    [(6, 18), (27, 33), (33, 58)],                      # 55N
    [(7, 17), (27, 34), (35, 45), (44, 51), (52, 52)],  # 48N
    [(7, 17), (27, 34), (34, 39), (40, 51), (51, 53)],  # 41N
    [(7, 16), (25, 35), (35, 39), (40, 42), (44, 50), (52, 52)],  # 34N
    [(9, 14), (25, 36), (36, 39), (40, 43), (44, 47)],  # 27N
    [(11, 15), (25, 36), (41, 43), (44, 47)],           # 21N
    [(13, 15), (25, 30), (33, 37), (44, 47)],           # 14N
    [(15, 19), (25, 29), (30, 35), (44, 48)],           # 7N
    [(15, 21), (28, 34), (44, 50)],                     # 0
    [(15, 21), (28, 35), (45, 52)],                     # 7S
    [(16, 21), (28, 35), (37, 37), (47, 52)],           # 14S
    [(16, 21), (28, 34), (37, 37), (47, 53)],           # 21S
    [(17, 21), (29, 33), (47, 53)],                     # 27S
    [(17, 20), (48, 52), (56, 57)],                     # 34S
    [(18, 19), (56, 57)],                               # 41S
    [(18, 19)],                                          # 48S
]

# (number, lon, lat, dx, dy). Pin 3 marks the global climate story over
# the Arctic; pin 10 marks the Clipper flyby, west of Africa. dx/dy keep
# close pins (Gaza/Riyadh, Delhi/Nepal) from stacking into one blob.
MAP_PINS = [
    (1, 30, 50, 0, -4),      # Kyiv
    (2, 117, 39, 0, 0),      # Tianjin / Beijing
    (3, 0, 72, 0, 0),        # Arctic (global climate)
    (4, -16, 20, 0, 0),      # Mauritania
    (5, 47, 25, 0, 9),       # Riyadh
    (6, 34, 31, -4, -9),     # Gaza
    (7, 84, 28, 10, -6),     # Nepal
    (8, -77, 39, 0, 0),      # Washington
    (9, 81, 7, 0, 0),        # Sri Lanka
    (10, -30, 10, 0, 0),     # Clipper flyby, west of Africa
    (11, 77, 29, -8, 8),     # New Delhi
    (12, -74, 41, 0, -8),    # New York
    (13, 12, 42, -8, 4),     # Vatican
]


def draw_map(d, x, y, w, h):
    """World map: dot-grid land on a gradient sea, red numbered pins."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 234), outline=BORDER)
    grad_v(d, x + 1, y + 1, w - 2, h - 2, (218, 230, 238), (202, 216, 230))

    def proj(lon, lat):
        px = x + 8 + (lon + 170) / 360.0 * (w - 16)
        py = y + 18 + (75 - lat) / 130.0 * (h - 26)
        return px, py

    # dot-grid land: one dot per land cell, tone varies deterministically
    for ri, ranges in enumerate(LAND_ROWS):
        lat = 75 - (ri + 0.5) * (130.0 / 19)
        for c0, c1 in ranges:
            for c in range(c0, c1 + 1):
                lon = -170 + (c + 0.5) * (360.0 / 60)
                px, py = proj(lon, lat)
                tone = (158, 170, 128) if (c * 7 + ri * 13) % 5 else (144, 156, 116)
                d.ellipse([px - 1.9, py - 1.9, px + 1.9, py + 1.9], fill=tone)
    for n, lon, lat, dx, dy in MAP_PINS:
        px, py = proj(lon, lat)
        px += dx
        py += dy
        r = 7
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=WHITE, width=2)
        fnt = F(SANS_B, 9)
        tw = d.textlength(str(n), font=fnt)
        d.text((px - tw / 2, py - 6), str(n), font=fnt, fill=WHITE)


# ---------------- story data + assembly ------------------------------------

HEROES = [
    dict(num=1, kicker="UKRAINE \u00b7 WAR", scene=scene_kyiv, chip="4+ KILLED",
         head="Russian missile hits a Kyiv shopping centre",
         body="At least four people died in the daytime strike, officials "
              "say; many hurt. Overnight strikes killed 25 across Ukraine. "
              "WHY: strikes now hit embassies and malls; NATO warns the war "
              "could spread.",
         src="AP \u00b7 REUTERS \u00b7 BBC", badge="CONFIRMED"),
    dict(num=2, kicker="CHINA \u00b7 NORTH KOREA", scene=scene_train,
         chip="FIRST SINCE 1982",
         head="Kim Jong Un heads home by train",
         body="Left Tianjin late Wed; due at Dandong Thu after his first "
              "state visit since 1982. WHY: closer Beijing\u2013Pyongyang "
              "ties; Seoul says China still rejects the North's nuclear "
              "status.",
         src="YONHAP", badge="REPORTED"),
    dict(num=3, kicker="GLOBAL \u00b7 CLIMATE", scene=scene_climate,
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
    dict(num=9, kicker="SRI LANKA \u00b7 DISASTER", scene=scene_srilanka,
         chip="355 DEAD",
         head="Sri Lanka flood toll passes 350",
         body="355 dead, 366 missing after Cyclone Ditwah; 1.1 million in "
              "shelters.",
         src="DMC \u00b7 ADA DERANA", badge="REPORTED"),
    dict(num=10, kicker="SPACE \u00b7 SCIENCE", scene=scene_clipper,
         chip="20:14 UTC",
         head="Europa Clipper skimmed past Earth",
         body="20:14 UTC Thu, 3,200 km west of Africa; 9 instruments on, on "
              "its way to Jupiter.",
         src="NASA \u00b7 JPL", badge="OFFICIAL"),
    dict(num=11, kicker="INDIA \u00b7 PARLIAMENT", scene=scene_parliament,
         chip="177\u201365 PASSED",
         head="Rajya Sabha passes bill to enlarge parliament",
         body="Upper house votes 177\u201365; Lok Sabha ceiling rises 550 to "
              "850, with 33% seats for women.",
         src="REUTERS \u00b7 AP", badge="CONFIRMED"),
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

TIMELINE = [
    ("OVERNIGHT", "Russia: 918 drones downed"),
    ("MORNING", "Kim Keon Hee term final"),
    ("DAYTIME", "Kyiv mall strike kills 4+"),
    ("AFTERNOON", "Huang grilled 3 hours"),
    ("EVENING", "Rajya Sabha passes 177\u201365"),
    ("20:14 UTC", "Clipper flies past Earth"),
]

NUMBERS = [
    ("25", "killed across Ukraine"),
    ("2.05\u00b0C", "November above pre-industrial"),
    ("355", "Sri Lanka flood dead"),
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
    (30, "California storm brings 10.3 in of rain"),
    (31, "Haiti: Salvadoran troops move on gangs"),
]

DATE_CHECK = ("DATE CHECK \u2014 THESE ARE NOT 3 DECEMBER:  "
              "Kim Keon Hee term upheld 19 Nov \u00b7 Fort Hood execution "
              "stayed 1 Dec \u00b7 UAE left Sudan Quad 2 Dec \u00b7 PNG "
              "Bougainville vote 2 Dec \u00b7 Estonia shut Russia crossings "
              "1 Dec \u00b7 Buffett (96) and Caine (93) died 1 Dec \u00b7 "
              "China space-weapon test was October \u00b7 Kyiv bus-station "
              "strike 2 Dec")

EARLIER = ("EARLIER NEWS, NOT SHOWN AS DEC 3:  UN Lebanon war-crimes report "
           "Tue 1 Dec \u00b7 Senate passed Epstein bill Tue 2 Dec \u00b7 "
           "Supreme Court heard AR-15 case 2 Dec \u00b7 Estonia shut Russia "
           "border crossings 1 Dec \u00b7 China space-weapon test was "
           "October \u00b7 PNG rejected Bougainville bid 81\u201325 on 2 Dec "
           "\u00b7 Buffett (96) and Caine (93) died 1 Dec")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 74], fill=NAVY)
    d.text((MX, 6), "THE WORLD IN ONE DAY", font=F(SANS_B, 11), fill=GOLD)
    d.text((W - MX - 268, 7), "31 STORIES \u00b7 12 REGIONS \u00b7 ALL DATED",
           font=F(SANS_B, 10), fill=WHITE)
    d.text((MX, 20), "Thursday 3 December 2026", font=F(SERIF, 38),
           fill=WHITE)
    d.text((MX, 60), "Kyiv mall hit in daylight  \u00b7  Kim heads home  \u00b7  "
           "November past 2\u00b0C  \u00b7  Clipper flies by Earth",
           font=F(SANS, 11), fill=(200, 210, 230))
    d.rectangle([0, 74, W, 76], fill=RED)

    # ---- timeline strip -------------------------------------------------
    d.rectangle([0, 76, W, 100], fill=NAVY2)
    tw = (W - 2 * MX) // 6
    for i, (when, what) in enumerate(TIMELINE):
        x = MX + i * tw
        d.text((x + 2, 79), when, font=F(SANS_B, 9), fill=GOLD)
        block(d, x + 2, 90, tw - 8, what, F(SANS, 9), WHITE,
              leading=10, max_lines=1)
        if i:
            d.line([(x - 3, 80), (x - 3, 96)], fill=(90, 110, 150), width=1)

    # ---- heroes ---------------------------------------------------------
    hw = 329
    for i, s in enumerate(HEROES):
        x = MX + i * (hw + GAP)
        panel(img, d, x, 102, hw, 220, s["num"], s["kicker"], s["head"],
              s["body"], s["src"], s["badge"], s["scene"], 106,
              head_size=16, body_size=10, head_lines=2, body_lines=3)

    # ---- medium rows ----------------------------------------------------
    mw = 195
    for row in range(2):
        y = 324 + row * 178
        for i in range(5):
            s = MEDIUM[row * 5 + i]
            x = MX + i * (mw + GAP)
            panel(img, d, x, y, mw, 176, s["num"], s["kicker"], s["head"],
                  s["body"], s["src"], s["badge"], s["scene"], 84,
                  head_size=13, body_size=10)

    # ---- numbers strip --------------------------------------------------
    d.rectangle([0, 680, W, 712], fill=NAVY)
    d.text((MX, 686), "THURSDAY\nIN NUMBERS", font=F(SANS_B, 9), fill=GOLD)
    nw = (W - MX - 110) // 6
    for i, (big, small) in enumerate(NUMBERS):
        x = MX + 104 + i * nw
        d.text((x, 683), big, font=F(SANS_B, 17), fill=WHITE)
        block(d, x, 701, nw - 8, small, F(SANS, 8), (200, 210, 230),
              leading=9, max_lines=1)
        if i:
            d.line([(x - 5, 684), (x - 5, 708)], fill=(90, 110, 150), width=1)

    # ---- map + ALSO ------------------------------------------------------
    my = 714
    draw_map(d, MX, my, 300, 196)
    d.text((MX, my + 4), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=RED)
    d.text((MX, my + 178), "PINS 1\u201313 \u00b7 1 GLOBAL STORY",
           font=F(SANS_B, 8), fill=MUTED)
    ax = MX + 306
    aw = W - MX - ax
    d.rectangle([ax, my, ax + aw, my + 196], fill=WHITE, outline=BORDER,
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
        y = my + 26 + row * 19
        d.text((x, y), str(num), font=F(SANS_B, 10), fill=RED)
        d.text((x + 22, y), text, font=F(SANS, 10), fill=INK)

    # ---- DATE CHECK ------------------------------------------------------
    dy = 912
    d.rounded_rectangle([MX, dy, W - MX, dy + 42], radius=4,
                        outline=RED, width=2, fill=(255, 238, 236))
    block(d, MX + 8, dy + 4, W - 2 * MX - 16, DATE_CHECK,
          F(SANS_B, 10), RED_DK, leading=13, max_lines=3)

    # ---- footer ----------------------------------------------------------
    fy = 960
    block(d, MX, fy, W - 2 * MX, EARLIER, F(SANS, 9),
          (90, 60, 50), leading=11, max_lines=2)
    d.text((MX, 984), "Every story above happened or was first reported on "
           "Thursday 3 December 2026 (any time zone), except items tagged "
           "otherwise. Scenes are drawn, not photographs.",
           font=F(SANS, 9), fill=MUTED)
    d.text((MX, 998), "HOW SURE:  OFFICIAL \u00b7 CONFIRMED 2+ outlets \u00b7 "
           "REPORTED 1 outlet \u00b7 CLAIM 1 side \u00b7 FORECAST scheduled",
           font=F(SANS_B, 9), fill=INK)
    d.text((MX, 1012), "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 AFP \u00b7 "
           "Yonhap \u00b7 France 24 \u00b7 Copernicus \u00b7 NASA/JPL \u00b7 "
           "SPA \u00b7 UN News \u00b7 FIDE \u00b7 DMC \u00b7 CNBC",
           font=F(SANS, 8), fill=MUTED)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
