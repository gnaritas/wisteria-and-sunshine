#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Wisteria and Sunshine (Grand Rapids MI).
Deep plum field, warm sunshine glow up top, wisteria racemes hanging from the corners,
cream serif wordmark with lilac tagline. Shop identity only — no builder tokens. Hard fit assertions."""
import os, math, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
PLUM = (74, 58, 108)
PLUM2 = (48, 37, 71)
CREAM = (247, 243, 236)
LILAC = (185, 167, 216)
LILAC2 = (222, 211, 238)
GOLD = (229, 189, 107)

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def SANS(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), PLUM2)
dr = ImageDraw.Draw(img)

# vertical plum gradient
for y in range(H):
    t = y / max(1, H - 1)
    r = int(PLUM2[0] + (PLUM[0] - PLUM2[0]) * t)
    g = int(PLUM2[1] + (PLUM[1] - PLUM2[1]) * t)
    b = int(PLUM2[2] + (PLUM[2] - PLUM2[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# warm sunshine glow, upper right
GX, GY, GR = 950, 90, 620
for y in range(H):
    dy = y - GY
    if abs(dy) > GR:
        continue
    rowfall = (1 - (dy / GR) ** 2) ** 1.4
    span = int(GR * 1.55 * rowfall)
    xa, xb = max(0, GX - span), min(W, GX + span)
    for x in range(xa, xb):
        dx = (x - GX) / span if span else 1
        f = rowfall * (1 - dx * dx) ** 1.6
        if f <= 0.01:
            continue
        base = img.getpixel((x, y))
        nr = int(min(255, base[0] + (GOLD[0] - base[0]) * f * 0.34))
        ng = int(min(255, base[1] + (GOLD[1] - base[1]) * f * 0.34))
        nb = int(min(255, base[2] + (GOLD[2] - base[2]) * f * 0.26))
        img.putpixel((x, y), (nr, ng, nb))

# hanging wisteria racemes: clusters of lilac circles tapering downward, from
# a stem line along the top edge. Deterministic seed.
random.seed(20261128)
def raceme(cx, top, length, width):
    # stem curve
    dr.line([(cx, 0), (cx, top)], fill=LILAC2, width=3)
    n = 14
    for i in range(n):
        t = i / (n - 1)
        y = top + t * length
        # taper: widest near 0.35 of length
        wfac = math.sin(min(1.0, t * 1.9 + 0.15) * math.pi * 0.9) * (1 - 0.25 * t)
        r = max(3.0, width * wfac * (1 - 0.55 * t ** 1.6))
        jx = random.uniform(-width * 0.18, width * 0.18) * t
        shade = LILAC if i % 3 else LILAC2
        dr.ellipse([(cx + jx - r, y - r * 0.72), (cx + jx + r, y + r * 0.72)], fill=shade)
    # a gold petal at the tip
    tipr = width * 0.16
    dr.ellipse([(cx - tipr, top + length - tipr), (cx + tipr, top + length + tipr)], fill=GOLD)

# raceme bodies must END above the wordmark glyph band (dr.text top = 205):
# (cx, top, length, width) with top+length <= 200 for any cx inside the text x-span.
_RACEMES = [(52, 26, 300, 46), (150, 28, 170, 34), (266, 70, 120, 26),
            (1156, 22, 322, 56), (1040, 48, 150, 34)]
for _cx, _t, _l, _w in _RACEMES:
    raceme(_cx, _t, _l, _w)

# hairline gold rule
dr.line([(90, 442), (1110, 442)], fill=GOLD, width=2)

# wordmark, centered, with hard fit assertion
wm = "Wisteria and Sunshine"
size = 118
while True:
    f = SERIF(size)
    box = dr.textbbox((0, 0), wm, font=f)
    tw = box[2] - box[0]
    if tw <= 1020 or size < 40:
        break
    size -= 4
assert tw <= 1020, f"wordmark {tw}px hard-fits 1020"
dr.text(((W - tw) / 2 - box[0], 205), wm, font=f, fill=CREAM)
assert 40 <= size <= 126, f"wordmark size band {size}"
_WM_SIZE = size

# permanent gate: no raceme body may intrude on the wordmark glyph box
_gx = (W - tw) / 2 - box[0]
_gband = (_gx + box[0] - 4, 205 + box[1] - 4, _gx + box[2] + 4, 205 + box[3] + 4)
for _cx, _t, _l, _w in _RACEMES:
    _rx1, _rx2 = _cx - _w * 0.68, _cx + _w * 0.68
    _ry1, _ry2 = _t, _t + _l + _w * 0.16 + 3
    if not (_rx2 < _gband[0] or _rx1 > _gband[2] or _ry2 < _gband[1] or _ry1 > _gband[3]):
        raise AssertionError(f"raceme cx={_cx} bbox ({_rx1:.0f},{_ry1},{_rx2:.0f},{_ry2:.0f}) overlaps wordmark glyph box {_gband}")

# tagline
tl = "For those who appreciate wisteria and sunshine"
size = 44
while True:
    f = SERIF(size)
    box = dr.textbbox((0, 0), tl, font=f)
    tw = box[2] - box[0]
    if tw <= 980 or size < 20:
        break
    size -= 2
dr.text(((W - tw) / 2 - box[0], 472), tl, font=f, fill=LILAC2)
assert 18 <= size <= 48, f"tagline size band {size}"

# city line, mono-ish sans caps
cl = "GRAND RAPIDS, MICHIGAN  ·  EUROPEAN-INSPIRED BOUTIQUE"
f = SANS(26)
box = dr.textbbox((0, 0), cl, font=f)
tw = box[2] - box[0]
assert tw <= 1060, f"cityline {tw}px hard-fits 1060"
dr.text(((W - tw) / 2 - box[0], 548), cl, font=f, fill=GOLD)

img.save(OUT, "PNG", optimize=True)
sz = os.path.getsize(OUT)
print(f"wrote og.png hard-fit wordmark {size}px, {W}x{H}, {sz:,} B")
assert sz < 400_000, f"og.png {sz} exceeds 400 KB"
