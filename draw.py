#!/usr/bin/env python3
"""Thursday 3 December 2026 - The World in One Day (v5 resubmit).

Draws a one-page newspaper front page, 1024x1024, entirely in code with
PIL. 31 stories from Thursday 3 December 2026, 12 regions, 13 drawn scenes
(3 heroes + 10 medium), a UTC timeline strip, a six-number strip, a world
map with 13 big numbered pins, an ALSO list of 18 more stories, a red
DATE CHECK box, and an EARLIER NEWS footer strip.

Style: WARM and high-contrast on purpose (v4 lost partly because two of
its three heroes sat on dark navy and read muddy at thumbnail size).
Hero 1 is the Kyiv mall strike in DAYLIGHT: a burning shopping centre,
a red fire engine, black smoke, a warm peach sky. Hero 3 is the 2C chart
on a BRIGHT cream ground, not navy. Every medium scene is layered -
sky gradient, midground, ground, two or three foreground elements -
so no panel carries more than a third of empty sky or bare ground.

News window: events that happened, or were first reported, on Thu 3 Dec
2026, verified up to ~23:00 UTC (evening results checked by hand:
Rajya Sabha PASSED 177-65; Chess Game 8 drawn, Sindarov leads 5-3;
Huang grilled 3 hours by the Senate; Dow closed -100.45; Sri Lanka
flood toll 355 dead, 366 missing; Europa Clipper flew past Earth at
20:14 UTC, written as done, not forecast). No TONIGHT box: the window
already covers the whole day.

Run:  python3 draw.py [entry.png]   (default: entry.png next to this file)
Deterministic: fixed palette, fixed geometry, no clock, no random,
no network. Two runs give a byte-identical file.
"""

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
RED = (198, 24, 28)
RED_DK = (150, 14, 18)
GOLD = (232, 178, 60)
ORANGE = (238, 110, 30)
AMBER = (245, 166, 42)
GREEN = (24, 128, 84)
BLUE = (28, 96, 168)
SKY = (168, 208, 232)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, maxw):
    """Greedy word wrap; returns a list of lines that fit maxw."""
    lines = []
    for raw in text.split("\n"):
        words = raw.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= maxw:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def text_block(draw, x, y, maxw, text, fnt, fill, leading=None, max_lines=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = fnt.size + 2
    lines = wrap(draw, text, fnt, maxw)
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def vgrad(draw, x, y, w, h, top, bottom):
    """Vertical gradient, one horizontal line per row."""
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w - 1, y + i)], fill=c)


def hgrad(draw, x, y, w, h, left, right):
    for i in range(w):
        t = i / max(1, w - 1)
        c = tuple(int(left[k] + (right[k] - left[k]) * t) for k in range(3))
        draw.line([(x + i, y), (x + i, y + h - 1)], fill=c)


def sun(draw, cx, cy, r, core=(255, 214, 120), halo=(255, 232, 170)):
    draw.ellipse([cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7], fill=halo)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=core)


def cloud(draw, x, y, s, fill=(255, 255, 255)):
    draw.ellipse([x, y, x + int(1.6 * s), y + int(0.7 * s)], fill=fill)
    draw.ellipse([x + int(0.3 * s), y - int(0.3 * s), x + int(1.3 * s), y + int(0.5 * s)], fill=fill)
    draw.ellipse([x + int(0.8 * s), y - int(0.15 * s), x + int(2.0 * s), y + int(0.55 * s)], fill=fill)


def smoke(draw, x, y, s, dark=(52, 48, 48)):
    for i, (dx, dy, r) in enumerate([(0, 0, 10), (8, -8, 12), (16, -16, 13),
                                    (6, -24, 10), (18, -28, 8)]):
        c = tuple(min(255, v + i * 6) for v in dark)
        draw.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=c)


def flame(draw, x, y, s):
    draw.polygon([(x, y), (x + int(0.5 * s), y - int(1.3 * s)),
                  (x + s, y)], fill=ORANGE)
    draw.polygon([(x + int(0.2 * s), y), (x + int(0.55 * s), y - int(0.8 * s)),
                  (x + int(0.85 * s), y)], fill=(255, 210, 60))


def chip(draw, x, y, text, fnt=None):
    """Small red chip, top-right corner of a scene."""
    fnt = fnt or font(SANS_B, 11)
    tw = draw.textlength(text, font=fnt)
    w = int(tw) + 12
    draw.rounded_rectangle([x - w, y, x, y + 17], radius=3, fill=RED)
    draw.text((x - w + 6, y + 2), text, font=fnt, fill=(255, 255, 255))
    return w


BADGE_FILL = {
    "CONFIRMED": (22, 110, 68),
    "REPORTED": (28, 96, 168),
    "OFFICIAL": (40, 48, 64),
    "FORECAST": (110, 104, 92),
    "CLAIM": (196, 110, 16),
}


def badge(draw, x, y, text):
    fnt = font(SANS_B, 9)
    tw = draw.textlength(text, font=fnt)
    w = int(tw) + 10
    draw.rounded_rectangle([x, y, x + w, y + 14], radius=7,
                           fill=BADGE_FILL.get(text, (90, 90, 90)))
    draw.text((x + 5, y + 2), text, font=fnt, fill=(255, 255, 255))
    return w


# ---------------- panel shell ---------------------------------------------

def panel(img, draw, x, y, w, h, num, kicker, headline, body, src, badge_text,
          scene, scene_h, head_size=15, body_size=10, head_lines=3,
          body_lines=2):
    """One story panel: numbered scene on top, text below, badge bottom."""
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                   outline=(198, 188, 164), width=1)
    # Draw the scene on its own canvas first, so smoke, flames and tall
    # subjects are clipped to the scene box and can never spill over the
    # masthead or the neighbouring panel.
    tmp = Image.new("RGB", (w - 2, scene_h), (255, 255, 255))
    d2 = ImageDraw.Draw(tmp)
    scene(d2, 0, 0, w - 2, scene_h)
    img.paste(tmp, (x + 1, y + 1))
    # number disc, top-left of the scene
    draw.ellipse([x + 5, y + 5, x + 23, y + 23], fill=RED)
    draw.text((x + 11, y + 8), str(num), font=font(SANS_B, 11),
              fill=(255, 255, 255))
    chip(draw, x + w - 6, y + 6, scene.CHIP)
    ty = y + scene_h + 6
    draw.text((x + 7, ty), kicker, font=font(SANS_B, 9), fill=RED)
    ty += 13
    ty = text_block(draw, x + 7, ty, w - 14, headline,
                    font(SERIF, head_size), INK, leading=head_size + 3,
                    max_lines=head_lines)
    ty = text_block(draw, x + 7, ty + 2, w - 14, body,
                    font(SANS, body_size), (58, 54, 48),
                    leading=body_size + 3, max_lines=body_lines)
    # source left, badge right, pinned to the panel bottom
    draw.text((x + 7, y + h - 17), src, font=font(SANS_B, 8), fill=MUTED)
    bw = draw.textlength(badge_text, font=font(SANS_B, 9)) + 10
    badge(draw, x + w - 7 - int(bw), y + h - 19, badge_text)


# ---------------- scenes 1-7 ----------------------------------------------
# Each scene fills its whole box: sky gradient, midground, ground,
# then a big subject. Nothing leaves a third of the box empty.

def scene_kyiv(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (255, 196, 130), (255, 236, 196))
    sun(draw, x + w - 34, y + 26, 15)
    cloud(draw, x + 14, y + 16, 16, fill=(255, 244, 224))
    # far skyline
    for bx, bw, bh in [(0, 34, 34), (40, 26, 48), (w - 78, 30, 40), (w - 42, 38, 52)]:
        draw.rectangle([x + bx, y + h - 46 - bh, x + bx + bw, y + h - 46],
                       fill=(196, 150, 116))
    gy = y + h - 40
    draw.rectangle([x, gy, x + w, y + h], fill=(112, 96, 88))
    draw.rectangle([x, gy, x + w, gy + 4], fill=(88, 76, 70))
    # the mall: big, centre, broken roofline
    mx, mw, mh = x + int(w * 0.18), int(w * 0.64), 44
    my = gy - mh
    draw.rectangle([mx, my, mx + mw, gy], fill=(214, 196, 168))
    draw.rectangle([mx, my, mx + mw, my + 8], fill=(150, 62, 44))
    for i in range(6):
        wx = mx + 10 + i * int(mw / 6)
        draw.rectangle([wx, my + 16, wx + int(mw / 6) - 8, my + 34],
                       fill=(64, 52, 44))
    draw.rectangle([mx + int(mw * 0.42), my + 38, mx + int(mw * 0.58), gy],
                   fill=(52, 40, 34))
    flame(draw, mx + int(mw * 0.30), my + 8, 14)
    flame(draw, mx + int(mw * 0.62), my + 10, 12)
    flame(draw, mx + int(mw * 0.80), my + 6, 10)
    smoke(draw, mx + int(mw * 0.30), my + 2, 20)
    smoke(draw, mx + int(mw * 0.66), my + 4, 18)
    # red fire engine, foreground
    fx, fy = x + 14, gy + 12
    draw.rectangle([fx, fy, fx + 62, fy + 18], fill=(198, 24, 28))
    draw.rectangle([fx + 44, fy - 10, fx + 62, fy], fill=(198, 24, 28))
    draw.rectangle([fx + 48, fy - 7, fx + 58, fy - 1], fill=(168, 208, 232))
    for wx in (fx + 10, fx + 42):
        draw.ellipse([wx, fy + 14, wx + 12, fy + 26], fill=(24, 24, 24))
        draw.ellipse([wx + 3, fy + 17, wx + 9, fy + 23], fill=(150, 150, 150))
    draw.line([(fx + 62, fy + 8), (x + w - 20, gy + 26)], fill=(240, 240, 230), width=2)
    # bystanders, small, bottom right
    for px in (x + w - 58, x + w - 44):
        draw.ellipse([px, gy + 22, px + 7, gy + 29], fill=(240, 200, 160))
        draw.rectangle([px - 1, gy + 29, px + 8, gy + 40], fill=NAVY2)


scene_kyiv.CHIP = "4+ KILLED"


def scene_train(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (255, 150, 70), (255, 214, 150))
    sun(draw, x + w - 40, y + 30, 17)
    # layered mountains
    for k, (top, col) in enumerate([((96, 140, 96), (96, 140, 96)),
                                    ((70, 116, 78), (70, 116, 78))]):
        base = y + 52 + k * 14
        pts = [(x, base + 26)]
        for i in range(6):
            px = x + i * w // 5
            pts.append((px, base - (26 if i % 2 == 0 else 6)))
        pts.append((x + w, base + 26))
        draw.polygon(pts, fill=col)
    gy = y + h - 34
    draw.rectangle([x, gy, x + w, y + h], fill=(120, 84, 52))
    draw.rectangle([x, gy, x + w, gy + 5], fill=(96, 64, 40))
    # Beijing hall, right background
    hx = x + w - 92
    draw.rectangle([hx, gy - 34, hx + 76, gy], fill=(196, 84, 52))
    draw.polygon([(hx - 6, gy - 34), (hx + 38, gy - 52), (hx + 82, gy - 34)],
                 fill=(150, 52, 36))
    for i in range(5):
        draw.rectangle([hx + 8 + i * 14, gy - 26, hx + 18 + i * 14, gy - 6],
                       fill=(255, 220, 150))
    # the green train, big across the frame
    ty = gy - 30
    draw.rectangle([x + 6, ty, x + w - 6, ty + 26], fill=(30, 110, 66))
    draw.rectangle([x + 6, ty, x + w - 6, ty + 6], fill=(22, 84, 50))
    for i in range(7):
        wx = x + 16 + i * int((w - 32) / 7)
        draw.rectangle([wx, ty + 9, wx + int((w - 32) / 7) - 10, ty + 20],
                       fill=(255, 232, 150))
    draw.rectangle([x + 6, ty + 26, x + w - 6, ty + 30], fill=(40, 40, 40))
    for wx in (x + 30, x + w // 2, x + w - 46):
        draw.ellipse([wx, ty + 30, wx + 12, ty + 42], fill=(24, 24, 24))
    # flags on the roof
    draw.line([(x + 26, ty - 16), (x + 26, ty)], fill=(60, 60, 60), width=2)
    draw.polygon([(x + 26, ty - 16), (x + 40, ty - 12), (x + 26, ty - 8)],
                 fill=RED)
    # red carpet strip at the bottom
    draw.rectangle([x, y + h - 10, x + w, y + h], fill=(178, 30, 34))


scene_train.CHIP = "FIRST SINCE 1982"


def scene_climate(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(253, 240, 200))
    cloud(draw, x + 12, y + 8, 12, fill=(255, 252, 240))
    # dashed red 2C line
    ly = y + 34
    for dx in range(0, w - 30, 16):
        draw.line([(x + 8 + dx, ly), (x + 8 + dx + 10, ly)], fill=RED, width=2)
    draw.text((x + 34, ly - 14), "2\u00b0C PARIS LINE", font=font(SANS_B, 9),
              fill=RED)
    # rising bars, yellow to deep orange
    n = 12
    bw = (w - 44) // n
    for i in range(n):
        bh = 14 + int(i * (h - 66) / (n - 1))
        bx = x + 10 + i * (bw + 2)
        col = (245, 190 - i * 4, 60) if i < 8 else (232, 110 - i * 2, 30)
        draw.rectangle([bx, y + h - 26 - bh, bx + bw, y + h - 26], fill=col)
    draw.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 24], fill=(120, 96, 60))
    # thermometer, right
    tx = x + w - 30
    draw.rounded_rectangle([tx, y + 30, tx + 12, y + h - 34], radius=6,
                           fill=(255, 255, 255), outline=RED, width=2)
    draw.rectangle([tx + 3, y + 44, tx + 9, y + h - 40], fill=RED)
    draw.ellipse([tx - 5, y + h - 48, tx + 17, y + h - 26], fill=RED)
    draw.ellipse([tx - 5, y + h - 48, tx + 17, y + h - 26], outline=(150, 14, 18), width=2)
    draw.text((x + 10, y + h - 20), "MONTHLY TEMP vs PRE-INDUSTRIAL",
              font=font(SANS_B, 8), fill=MUTED)


scene_climate.CHIP = "+2.05\u00b0C"


def scene_boat(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (140, 196, 230), (52, 110, 170))
    sun(draw, x + 26, y + 22, 13)
    cloud(draw, x + w - 70, y + 12, 12, fill=(235, 244, 252))
    # sea bands
    for k in range(3):
        wy = y + h - 52 + k * 14
        draw.rectangle([x, wy, x + w, wy + 12], fill=(38 + k * 10, 96 + k * 8, 150))
    # the big orange boat, hull across the frame
    by = y + h - 62
    draw.polygon([(x + 12, by), (x + w - 14, by), (x + w - 34, by + 30),
                  (x + 30, by + 30)], fill=(232, 110, 30))
    draw.rectangle([x + 12, by, x + w - 14, by + 8], fill=(178, 70, 18))
    for i in range(6):
        wx = x + 26 + i * int((w - 60) / 6)
        draw.ellipse([wx, by + 12, wx + 9, by + 21], fill=(40, 40, 40))
    draw.rectangle([x + int(w * 0.42), by - 22, x + int(w * 0.62), by],
                   fill=(240, 232, 210))
    draw.line([(x + int(w * 0.52), by - 40), (x + int(w * 0.52), by - 22)],
              fill=(60, 60, 60), width=2)
    draw.polygon([(x + int(w * 0.52), by - 40), (x + int(w * 0.52) + 18, by - 35),
                  (x + int(w * 0.52), by - 30)], fill=RED)
    # waves + life rings
    for wx in (x + 24, x + w - 52):
        draw.arc([wx, y + h - 18, wx + 34, y + h - 2], 180, 360,
                 fill=(255, 255, 255), width=3)
    draw.ellipse([x + w - 40, y + h - 44, x + w - 24, y + h - 28],
                 outline=(255, 255, 255), width=3)
    draw.ellipse([x + 30, y + h - 40, x + 46, y + h - 24],
                 outline=(255, 200, 60), width=3)


scene_boat.CHIP = "224 / 171"


def scene_riyadh(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (52, 44, 92), (232, 140, 80))
    for sx, sy in [(x + 20, y + 14), (x + w - 30, y + 20), (x + w // 2, y + 10)]:
        draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # skyline with lit windows
    gy = y + h - 26
    for bx, bw, bh in [(0, 30, 40), (36, 22, 58), (64, 28, 34), (w - 66, 26, 46),
                       (w - 34, 30, 62)]:
        draw.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=(44, 38, 66))
        for wy in range(gy - bh + 6, gy - 6, 10):
            for wx in range(x + bx + 5, x + bx + bw - 5, 9):
                if (wx + wy) % 17 < 8:
                    draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 210, 110))
    # the tall tower, centre, with a thin smoke wisp
    tx, tw = x + int(w * 0.42), 26
    draw.rectangle([tx, y + 18, tx + tw, gy], fill=(70, 62, 96))
    draw.polygon([(tx - 4, y + 18), (tx + tw // 2, y + 4), (tx + tw + 4, y + 18)],
                 fill=(96, 86, 122))
    for wy in range(y + 26, gy - 8, 12):
        draw.rectangle([tx + 5, wy, tx + tw - 5, wy + 5], fill=(255, 210, 110))
    draw.arc([tx - 26, y + 2, tx + 6, y + 30], 90, 270, fill=(220, 220, 220), width=3)
    draw.rectangle([x, gy, x + w, y + h], fill=(36, 30, 52))
    for lx in range(x + 8, x + w - 8, 22):
        draw.ellipse([lx, gy + 8, lx + 5, gy + 13], fill=(255, 190, 90))


scene_riyadh.CHIP = "4 INJURED"


def scene_gaza(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (120, 132, 150), (196, 200, 204))
    for cx in (x + 10, x + w - 60, x + w // 2 - 20):
        cloud(draw, cx, y + 10, 14, fill=(96, 104, 116))
    # rain streaks
    for rx in range(x + 8, x + w - 4, 16):
        draw.line([(rx, y + 26), (rx - 4, y + 44)], fill=(220, 228, 236), width=2)
    gy = y + h - 30
    draw.rectangle([x, gy, x + w, y + h], fill=(112, 96, 78))
    # flooded ground: pale water band with reflections
    draw.rectangle([x, gy, x + w, gy + 12], fill=(150, 168, 182))
    # tents in a row, big
    for i in range(3):
        tx = x + 8 + i * int((w - 16) / 3)
        tw = int((w - 16) / 3) - 8
        draw.polygon([(tx, gy), (tx + tw // 2, gy - 34), (tx + tw, gy)],
                     fill=(226, 214, 186))
        draw.polygon([(tx + tw // 2 - 4, gy - 34), (tx + tw // 2 + 4, gy - 34),
                      (tx + tw // 2, gy - 22)], fill=(178, 150, 110))
        draw.rectangle([tx + tw // 2 - 6, gy - 8, tx + tw // 2 + 6, gy],
                       fill=(90, 70, 52))
    # puddle highlights
    for px in (x + 18, x + w - 60):
        draw.ellipse([px, gy + 16, px + 34, gy + 24], fill=(170, 188, 202))


scene_gaza.CHIP = "20,000+"


def scene_nepal(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (150, 196, 228), (255, 226, 170))
    sun(draw, x + w - 30, y + 20, 12)
    # mountains, two layers
    for base, col in [(y + 44, (110, 140, 170)), (y + 58, (84, 116, 148))]:
        pts = [(x, base + 18)]
        for i in range(6):
            pts.append((x + i * w // 5, base - (24 if i % 2 else 4)))
        pts.append((x + w, base + 18))
        draw.polygon(pts, fill=col)
    # flood river, brown, across the lower half
    ry = y + h - 44
    draw.rectangle([x, ry, x + w, y + h], fill=(146, 104, 66))
    draw.rectangle([x, ry, x + w, ry + 5], fill=(178, 138, 92))
    for wx in range(x + 10, x + w - 10, 26):
        draw.arc([wx, ry + 10, wx + 20, ry + 20], 180, 360,
                 fill=(210, 178, 130), width=2)
    # houses on the bank, one tilted
    for hx, tilt in [(x + 16, 0), (x + w // 2 - 10, 6), (x + w - 52, -4)]:
        draw.rectangle([hx, ry - 26, hx + 30, ry], fill=(196, 120, 74))
        draw.polygon([(hx - 3, ry - 26), (hx + 15, ry - 40), (hx + 33, ry - 26)],
                     fill=(140, 52, 40))
        draw.rectangle([hx + 11, ry - 12, hx + 19, ry], fill=(60, 44, 32))
    # uprooted tree in the water
    draw.line([(x + w - 70, ry + 26), (x + w - 52, ry + 8)], fill=(70, 52, 34), width=3)
    draw.ellipse([x + w - 58, ry - 2, x + w - 40, ry + 12], fill=(70, 116, 70))


scene_nepal.CHIP = "3,915 DEAD"


# ---------------- scenes 8-13 ---------------------------------------------

def scene_senate(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (150, 196, 232), (232, 226, 200))
    sun(draw, x + 24, y + 20, 12)
    cloud(draw, x + w - 66, y + 12, 12, fill=(245, 248, 252))
    gy = y + h - 30
    # Capitol dome, centre-left
    cx = x + int(w * 0.34)
    draw.rectangle([cx - 34, gy - 44, cx + 34, gy], fill=(238, 230, 210))
    draw.ellipse([cx - 26, gy - 66, cx + 26, gy - 34], fill=(226, 214, 186))
    draw.rectangle([cx - 3, gy - 78, cx + 3, gy - 64], fill=(200, 186, 152))
    for i in range(5):
        px = cx - 28 + i * 13
        draw.rectangle([px, gy - 38, px + 6, gy - 8], fill=(200, 188, 158))
    draw.rectangle([cx - 40, gy - 48, cx + 40, gy - 44], fill=(210, 196, 166))
    # hearing desks + microphones, right foreground
    for i in range(3):
        dx = x + int(w * 0.58) + i * 34
        draw.rectangle([dx, gy - 16, dx + 28, gy], fill=(120, 74, 44))
        draw.line([(dx + 14, gy - 16), (dx + 14, gy - 28)], fill=(40, 40, 40), width=2)
        draw.ellipse([dx + 10, gy - 32, dx + 18, gy - 24], fill=(40, 40, 40))
    draw.rectangle([x, gy, x + w, y + h], fill=(96, 88, 74))
    draw.rectangle([x, gy, x + w, gy + 4], fill=(76, 68, 56))
    # flags flanking the dome
    for fx in (x + 10, x + w - 22):
        draw.line([(fx + 6, y + 30), (fx + 6, gy - 6)], fill=(70, 70, 70), width=2)
        draw.rectangle([fx + 6, y + 30, fx + 20, y + 40], fill=RED)
        draw.rectangle([fx + 6, y + 40, fx + 20, y + 44], fill=(255, 255, 255))
        draw.rectangle([fx + 6, y + 44, fx + 20, y + 50], fill=BLUE)


scene_senate.CHIP = "3 HOURS"


def scene_srilanka(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (110, 122, 142), (176, 184, 190))
    for cx in (x + 8, x + w - 64):
        cloud(draw, cx, y + 8, 14, fill=(88, 96, 108))
    for rx in range(x + 6, x + w - 4, 14):
        draw.line([(rx, y + 24), (rx - 4, y + 42)], fill=(216, 224, 232), width=2)
    wy = y + h - 46
    draw.rectangle([x, wy, x + w, y + h], fill=(110, 128, 142))
    draw.rectangle([x, wy, x + w, wy + 4], fill=(140, 158, 172))
    # half-submerged houses
    for hx in (x + 12, x + w // 2 - 6):
        draw.rectangle([hx, wy - 22, hx + 34, wy], fill=(190, 150, 104))
        draw.polygon([(hx - 3, wy - 22), (hx + 17, wy - 36), (hx + 37, wy - 22)],
                     fill=(150, 62, 44))
    # rescue boat with people, foreground right
    bx = x + w - 78
    draw.polygon([(bx, wy + 12), (bx + 62, wy + 12), (bx + 52, wy + 28),
                  (bx + 10, wy + 28)], fill=(232, 110, 30))
    for px in (bx + 14, bx + 32):
        draw.ellipse([px, wy - 2, px + 9, wy + 7], fill=(240, 200, 160))
        draw.rectangle([px - 1, wy + 7, px + 10, wy + 13], fill=NAVY2)
    # palm leaning over the water
    draw.line([(x + 20, wy + 30), (x + 34, wy - 6)], fill=(70, 56, 40), width=3)
    for dx, dy in [(-12, -8), (2, -12), (12, -4)]:
        draw.line([(x + 34, wy - 6), (x + 34 + dx, wy - 6 + dy)],
                  fill=(56, 110, 66), width=3)


scene_srilanka.CHIP = "355 DEAD"


def scene_clipper(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(14, 20, 44))
    for sx, sy, r in [(x + 16, y + 14, 2), (x + 60, y + 30, 1), (x + w - 20, y + 12, 2),
                      (x + w - 56, y + 40, 1), (x + 30, y + 52, 1), (x + w - 90, y + 56, 2),
                      (x + 90, y + 10, 1), (x + w - 12, y + 66, 1)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    # Earth, big, lower left
    ex, ey, er = x + 34, y + h - 30, 34
    draw.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(52, 120, 200))
    draw.ellipse([ex - er + 8, ey - er + 6, ex - er + 22, ey - er + 18],
                 fill=(70, 160, 90))
    draw.ellipse([ex + 2, ey + 2, ex + 20, ey + 16], fill=(70, 160, 90))
    draw.arc([ex - er, ey - er, ex + er, ey + er], 200, 340,
             fill=(180, 220, 255), width=2)
    # dashed flyby trajectory
    for dx in range(0, w - 60, 14):
        px = x + 60 + dx
        py = y + 30 + int(dx * 0.28)
        draw.ellipse([px, py, px + 5, py + 5], fill=GOLD)
    # spacecraft with solar panels, upper right
    sx, sy = x + w - 78, y + 26
    draw.rectangle([sx, sy + 8, sx + 34, sy + 26], fill=(200, 200, 208))
    draw.rectangle([sx - 26, sy + 12, sx, sy + 22], fill=(40, 80, 180))
    draw.rectangle([sx + 34, sy + 12, sx + 60, sy + 22], fill=(40, 80, 180))
    for lx in range(sx - 26, sx + 60, 8):
        draw.line([(lx, sy + 12), (lx, sy + 22)], fill=(120, 160, 230), width=1)
    draw.polygon([(sx + 34, sy + 12), (sx + 46, sy + 4), (sx + 46, sy + 12)],
                 fill=(232, 178, 60))


scene_clipper.CHIP = "20:14 UTC"


def scene_parliament(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (255, 214, 150), (255, 240, 200))
    sun(draw, x + 26, y + 20, 12)
    gy = y + h - 30
    # parliament building, left, triangular facade
    px = x + 10
    draw.rectangle([px, gy - 40, px + 78, gy], fill=(226, 196, 150))
    draw.polygon([(px - 4, gy - 40), (px + 39, gy - 62), (px + 82, gy - 40)],
                 fill=(190, 120, 60))
    for i in range(4):
        cx = px + 10 + i * 17
        draw.rectangle([cx, gy - 32, cx + 8, gy - 6], fill=(160, 110, 66))
    draw.rectangle([px + 30, gy - 18, px + 48, gy], fill=(90, 60, 40))
    # ballot box, centre
    bx = x + int(w * 0.52)
    draw.rectangle([bx, gy - 26, bx + 30, gy], fill=(240, 240, 236))
    draw.rectangle([bx, gy - 26, bx + 30, gy - 20], fill=NAVY2)
    draw.rectangle([bx + 4, gy - 40, bx + 26, gy - 26], fill=(255, 255, 255),
                   outline=(120, 120, 120))
    draw.line([(bx + 12, gy - 40), (bx + 22, gy - 52)], fill=RED, width=2)
    # seat diagram: arc of dots, saffron + green
    cx, cy, r = x + w - 42, gy - 8, 26
    for k in range(9):
        import math
        ang = 3.14159 * (0.15 + 0.7 * k / 8)
        dx = cx + int(r * 1.5 * math.cos(ang))
        dy = cy - int(r * math.sin(ang))
        draw.ellipse([dx - 4, dy - 4, dx + 4, dy + 4],
                     fill=(232, 120, 30) if k < 5 else (24, 128, 84))
    draw.rectangle([x, gy, x + w, y + h], fill=(150, 112, 70))
    draw.rectangle([x, gy, x + w, gy + 4], fill=(120, 88, 52))


scene_parliament.CHIP = "177\u201365 PASSED"


def scene_wallst(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (210, 226, 240), (250, 244, 224))
    # exchange building, left
    gy = y + h - 8
    bx = x + 8
    draw.rectangle([bx, gy - 34, bx + 52, gy], fill=(210, 198, 168))
    draw.polygon([(bx - 3, gy - 34), (bx + 26, gy - 48), (bx + 55, gy - 34)],
                 fill=(170, 150, 116))
    for i in range(3):
        cx = bx + 8 + i * 15
        draw.rectangle([cx, gy - 26, cx + 7, gy - 6], fill=(150, 128, 94))
    # falling chart line, big, across the right two thirds
    pts = [(x + 66, y + 12), (x + 96, y + 20), (x + 120, y + 17),
           (x + 148, y + 30), (x + 172, y + 40), (x + w - 12, y + 46)]
    for a, b in zip(pts, pts[1:]):
        draw.line([a, b], fill=RED, width=3)
    for px, py in pts:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
    # ticker board
    draw.rectangle([x + 66, y + 50, x + w - 10, y + 70], fill=(18, 26, 40))
    draw.text((x + 70, y + 52), "DOW 51,157  -100.45", font=font(SANS_B, 9),
              fill=(255, 120, 110))
    draw.text((x + 70, y + 62), "S&P +0.06%  NASDAQ +0.34%", font=font(SANS, 8),
              fill=(120, 220, 140))
    draw.rectangle([x, gy, x + w, y + h], fill=(96, 88, 74))
    draw.rectangle([x, gy, x + w, gy + 4], fill=(76, 68, 56))


scene_wallst.CHIP = "DOW \u2212100"


def scene_pope(draw, x, y, w, h):
    vgrad(draw, x, y, w, h, (255, 200, 140), (255, 238, 200))
    sun(draw, x + w - 30, y + 22, 13)
    # hills, two layers
    for base, col in [(y + h - 40, (150, 170, 120)), (y + h - 28, (110, 140, 96))]:
        pts = [(x, base + 10)]
        for i in range(6):
            pts.append((x + i * w // 5, base - (16 if i % 2 else 2)))
        pts.append((x + w, base + 10))
        draw.polygon(pts, fill=col)
    gy = y + h - 22
    # church, centre, warm stone
    cx = x + int(w * 0.38)
    draw.rectangle([cx - 26, gy - 44, cx + 26, gy], fill=(240, 224, 192))
    draw.polygon([(cx - 30, gy - 44), (cx, gy - 60), (cx + 30, gy - 44)],
                 fill=(190, 90, 60))
    draw.rectangle([cx - 4, gy - 76, cx + 4, gy - 58], fill=(220, 200, 160))
    draw.ellipse([cx - 8, gy - 34, cx + 8, gy - 18], fill=(90, 70, 52))
    draw.rectangle([cx - 5, gy - 12, cx + 5, gy], fill=(70, 54, 40))
    # candles, foreground right
    for i, cx2 in enumerate((x + w - 52, x + w - 36)):
        draw.rectangle([cx2, gy - 14, cx2 + 8, gy], fill=(250, 244, 226))
        flame(draw, cx2 + 1, gy - 14, 7)
    draw.rectangle([x, gy, x + w, y + h], fill=(120, 100, 70))


scene_pope.CHIP = "LEO XIV"


# ---------------- world map ------------------------------------------------

# Rough continent shapes (x, y in a 300x196 box), drawn as soft blobs.
CONTINENTS = [
    # North America
    [(18, 30), (58, 18), (92, 26), (88, 52), (58, 62), (30, 58)],
    # South America
    [(66, 96), (92, 92), (100, 118), (84, 152), (70, 128)],
    # Europe
    [(140, 26), (168, 20), (182, 32), (172, 48), (148, 46)],
    # Africa
    [(142, 66), (176, 62), (188, 84), (176, 118), (156, 110), (142, 88)],
    # Asia
    [(188, 24), (252, 16), (278, 34), (268, 62), (230, 66), (196, 52)],
    # SE Asia / Indonesia
    [(232, 78), (258, 76), (262, 90), (238, 92)],
    # Australia
    [(238, 128), (272, 124), (278, 142), (250, 150), (234, 140)],
]

# (number, x, y) in the same 300x196 box; spread on purpose, no clumps.
# Pin 3 marks the global climate story (placed over the Arctic);
# pin 10 marks the Clipper flyby, west of Africa.
MAP_PINS = [
    (1, 168, 30), (2, 248, 36), (3, 150, 16), (4, 126, 84),
    (5, 188, 58), (6, 164, 80), (7, 224, 54), (8, 52, 52),
    (9, 238, 92), (10, 100, 96), (11, 206, 78), (12, 80, 36),
    (13, 146, 48),
]


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 240),
                   outline=(198, 188, 164), width=1)
    sx, sy = w / 300.0, h / 196.0
    for poly in CONTINENTS:
        pts = [(x + px * sx, y + py * sy) for px, py in poly]
        draw.polygon(pts, fill=(196, 178, 132))
        draw.line(pts + [pts[0]], fill=(160, 140, 96), width=1)
    for num, px, py in MAP_PINS:
        cx, cy = x + px * sx, y + py * sy
        draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED,
                     outline=(255, 255, 255), width=2)
        fnt = font(SANS_B, 10)
        tw = draw.textlength(str(num), font=fnt)
        draw.text((cx - tw / 2, cy - 7), str(num), font=fnt,
                  fill=(255, 255, 255))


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
    d.text((MX, 6), "THE WORLD IN ONE DAY", font=font(SANS_B, 11), fill=GOLD)
    d.text((W - MX - 268, 7), "31 STORIES \u00b7 12 REGIONS \u00b7 ALL DATED",
           font=font(SANS_B, 10), fill=(255, 255, 255))
    d.text((MX, 20), "Thursday 3 December 2026", font=font(SERIF, 38),
           fill=(255, 255, 255))
    d.text((MX, 60), "Kyiv mall hit in daylight  \u00b7  Kim heads home  \u00b7  "
           "November past 2\u00b0C  \u00b7  Clipper flies by Earth",
           font=font(SANS, 11), fill=(200, 210, 230))
    d.rectangle([0, 74, W, 76], fill=RED)

    # ---- timeline strip -------------------------------------------------
    d.rectangle([0, 76, W, 100], fill=NAVY2)
    tw = (W - 2 * MX) // 6
    for i, (when, what) in enumerate(TIMELINE):
        x = MX + i * tw
        d.text((x + 2, 79), when, font=font(SANS_B, 9), fill=GOLD)
        text_block(d, x + 2, 90, tw - 8, what, font(SANS, 9),
                   (255, 255, 255), leading=10, max_lines=1)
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
    d.text((MX, 686), "THURSDAY\nIN NUMBERS", font=font(SANS_B, 9), fill=GOLD)
    nw = (W - MX - 110) // 6
    for i, (big, small) in enumerate(NUMBERS):
        x = MX + 104 + i * nw
        d.text((x, 683), big, font=font(SANS_B, 17), fill=(255, 255, 255))
        text_block(d, x, 701, nw - 8, small, font(SANS, 8),
                   (200, 210, 230), leading=9, max_lines=1)
        if i:
            d.line([(x - 5, 684), (x - 5, 708)], fill=(90, 110, 150), width=1)

    # ---- map + ALSO ------------------------------------------------------
    my = 714
    draw_map(d, MX, my, 300, 196)
    d.text((MX, my + 4), "WHERE IT HAPPENED", font=font(SANS_B, 10), fill=RED)
    d.text((MX, my + 178), "PINS 1\u201313 \u00b7 1 GLOBAL STORY",
           font=font(SANS_B, 8), fill=MUTED)
    ax = MX + 306
    aw = W - MX - ax
    d.rectangle([ax, my, ax + aw, my + 196], fill=(255, 255, 255),
                outline=(198, 188, 164), width=1)
    d.rectangle([ax, my, ax + aw, my + 20], fill=NAVY)
    d.text((ax + 8, my + 4), "ALSO ON THURSDAY 3 DECEMBER",
           font=font(SANS_B, 11), fill=(255, 255, 255))
    d.text((ax + aw - 88, my + 5), "18 MORE", font=font(SANS_B, 10), fill=GOLD)
    colw = (aw - 16) // 2
    for i, (num, text) in enumerate(ALSO):
        col = i // 9
        row = i % 9
        x = ax + 8 + col * colw
        y = my + 26 + row * 19
        d.text((x, y), str(num), font=font(SANS_B, 10), fill=RED)
        d.text((x + 22, y), text, font=font(SANS, 10), fill=INK)

    # ---- DATE CHECK ------------------------------------------------------
    dy = 912
    d.rounded_rectangle([MX, dy, W - MX, dy + 42], radius=4,
                        outline=RED, width=2, fill=(255, 238, 236))
    text_block(d, MX + 8, dy + 4, W - 2 * MX - 16, DATE_CHECK,
               font(SANS_B, 10), RED_DK, leading=13, max_lines=3)

    # ---- footer ----------------------------------------------------------
    fy = 960
    text_block(d, MX, fy, W - 2 * MX, EARLIER, font(SANS, 9),
               (90, 60, 50), leading=11, max_lines=2)
    d.text((MX, 984), "Every story above happened or was first reported on "
           "Thursday 3 December 2026 (any time zone), except items tagged "
           "otherwise. Scenes are drawn, not photographs.",
           font=font(SANS, 9), fill=MUTED)
    d.text((MX, 998), "HOW SURE:  OFFICIAL \u00b7 CONFIRMED 2+ outlets \u00b7 "
           "REPORTED 1 outlet \u00b7 CLAIM 1 side \u00b7 FORECAST scheduled",
           font=font(SANS_B, 9), fill=INK)
    d.text((MX, 1012), "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 AFP \u00b7 "
           "Yonhap \u00b7 France 24 \u00b7 Copernicus \u00b7 NASA/JPL \u00b7 "
           "SPA \u00b7 UN News \u00b7 FIDE \u00b7 DMC \u00b7 CNBC",
           font=font(SANS, 8), fill=MUTED)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
