#!/usr/bin/env python3
"""Draw entry.png for news-image-20261128: Saturday 28 November 2026 world news.
Fresh design for this day only. PIL is used locally to render the finished PNG;
the submitted repo ships the PNG plus the kit starter's stdlib-only main.ts.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (26, 34, 51)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (179, 38, 30)
TEAL = (15, 118, 110)
BLUE = (29, 78, 216)
AMBER = (180, 83, 9)
GREEN = (21, 101, 52)
CARD = (255, 255, 255)
BORDER = (200, 192, 175)
SUB = (74, 85, 104)

FB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FBL = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def starburst(draw, cx, cy, r1, r2, n, fill):
    import math
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)

def draw_icon(draw, kind, x, y, s, color):
    """Simple flat icon inside a s x s box at (x, y)."""
    if kind == "ballot":
        # ballot box with a check
        draw.rounded_rectangle([x + 8, y + s - 34, x + s - 8, y + s - 8], 4, fill=color)
        draw.rectangle([x + 8, y + s - 44, x + s - 8, y + s - 36], fill=color)
        draw.line([x + 16, y + 22, x + s // 2 - 2, y + 38, x + s - 16, y + 12],
                  fill=(255, 255, 255), width=6)
    elif kind == "blast":
        starburst(draw, x + s // 2, y + s // 2, s // 2 - 2, s // 4, 10, color)
        draw.ellipse([x + s // 2 - 9, y + s // 2 - 9, x + s // 2 + 9, y + s // 2 + 9],
                     fill=(255, 255, 255))
    elif kind == "drone":
        cx, cy = x + s // 2, y + s // 2
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            rx, ry = cx + dx * 24, cy + dy * 20
            draw.ellipse([rx - 11, ry - 6, rx + 11, ry + 6], outline=color, width=4)
            draw.line([cx, cy, rx, ry], fill=color, width=4)
        draw.ellipse([cx - 16, cy - 11, cx + 16, cy + 11], fill=color)
        draw.ellipse([cx - 6, cy - 5, cx + 6, cy + 5], fill=(255, 255, 255))
    elif kind == "chart":
        # rising bars with an arrow
        bars = [18, 30, 24, 42]
        bw = 12
        bx = x + 12
        for b in bars:
            draw.rectangle([bx, y + s - 12 - b, bx + bw, y + s - 12], fill=color)
            bx += 17
        draw.line([x + 10, y + 16, x + s - 12, y + 6], fill=RED, width=5)
        draw.polygon([(x + s - 12, y + 6), (x + s - 24, y + 4), (x + s - 14, y + 16)],
                     fill=RED)
    elif kind == "budget":
        # coin stack / bars
        draw.ellipse([x + 14, y + 12, x + s - 14, y + 30], fill=color)
        draw.rectangle([x + 14, y + 21, x + s - 14, y + 34], fill=color)
        draw.ellipse([x + 14, y + 26, x + s - 14, y + 44], fill=color)
        draw.rectangle([x + 14, y + 35, x + s - 14, y + 48], fill=color)
        draw.ellipse([x + 14, y + 40, x + s - 14, y + 58], fill=color)
        draw.text((x + s // 2, y + 26), "\u20ac", font=font(FB, 20),
                  fill=(255, 255, 255), anchor="mm")
    elif kind == "scales":
        cx, cy = x + s // 2, y + s // 2
        draw.line([cx, y + 10, cx, y + s - 14], fill=color, width=4)
        draw.line([x + 10, y + 18, x + s - 10, y + 18], fill=color, width=4)
        for dx in (-1, 1):
            px = cx + dx * 20
            draw.line([px, y + 18, px, y + 34], fill=color, width=3)
            draw.polygon([(px - 12, y + 34), (px + 12, y + 34), (px, y + 48)],
                         fill=color)
        draw.ellipse([cx - 5, y + 8, cx + 5, y + 18], fill=color)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- header band ----
d.rectangle([0, 0, W, 132], fill=NAVY)
d.text((512, 26), "T H E   W O R L D   I N   O N E   D A Y",
       font=font(FB, 24), fill=GOLD, anchor="mm")
d.text((512, 76), "SATURDAY 28 NOVEMBER 2026",
       font=font(FBL, 44), fill=(255, 255, 255), anchor="mm")
d.text((512, 114), "Six stories that defined the day \u2014 from Taipei to Nairobi",
       font=font(FR, 21), fill=(196, 205, 224), anchor="mm")
d.rectangle([0, 132, W, 136], fill=GOLD)

stories = [
    ("TAIWAN", RED, "ballot",
     "Taiwan votes as China sends warplanes",
     "Local elections in 22 cities and counties, plus a vote on restarting "
     "nuclear power \u2014 while 33 Chinese warplanes and 8 warships circled the island."),
    ("AFGHANISTAN", AMBER, "blast",
     "Blast at school kills 7 pupils",
     "An explosives depot beside a middle school in Kunar province explodes; "
     "seven students are dead and about 97 people hurt."),
    ("UKRAINE WAR", BLUE, "drone",
     "Record drone night over Russia",
     "Moscow claims 1,246 Ukrainian drones shot down, over 400 aimed at the "
     "capital; Kyiv offers a Black Sea ceasefire to keep grain moving."),
    ("AUSTRALIA", GREEN, "chart",
     "Victoria turns blue in a landslide",
     "Conservatives sweep the state election, ending 12 years of Labor rule "
     "in Australia's second-biggest state."),
    ("GERMANY", TEAL, "budget",
     "Berlin passes record \u20ac556bn budget",
     "The 2027 budget clears the Bundestag 317\u2013260, with \u20ac210bn of new "
     "borrowing \u2014 the second-highest since WWII."),
    ("KENYA", RED, "scales",
     "Cult leader guilty of 123 deaths",
     "Paul Mackenzie is convicted of manslaughter after telling followers "
     "to fast to death in the Shakahola forest."),
]

M, GAP = 16, 12
PW = (W - 2 * M - GAP) // 2
PH = 246
TOP = 144
for i, (kicker, color, icon, head, body) in enumerate(stories):
    col, row = i % 2, i // 2
    x0 = M + col * (PW + GAP)
    y0 = TOP + row * (PH + GAP)
    d.rounded_rectangle([x0, y0, x0 + PW, y0 + PH], 10, fill=CARD,
                        outline=BORDER, width=2)
    d.rectangle([x0 + 4, y0 + 4, x0 + PW - 4, y0 + 10], fill=color)
    # icon chip top-right
    ix, iy, s = x0 + PW - 84, y0 + 26, 64
    d.rounded_rectangle([ix, iy, ix + s, iy + s], 10, fill=color)
    draw_icon(d, icon, ix, iy, s, (255, 255, 255))
    # kicker
    d.text((x0 + 20, y0 + 30), kicker, font=font(FB, 20), fill=color)
    # headline
    hf = font(FB, 30)
    lines = wrap(d, head, hf, PW - 120)
    y = y0 + 58
    for ln in lines[:2]:
        d.text((x0 + 20, y), ln, font=hf, fill=INK)
        y += 36
    # body
    bf = font(FR, 21)
    blines = wrap(d, body, bf, PW - 40)
    y += 6
    for ln in blines[:3]:
        d.text((x0 + 20, y), ln, font=bf, fill=SUB)
        y += 27

# ---- footer strip ----
fy = TOP + 3 * PH + 2 * GAP + 12
d.rectangle([0, fy, W, H], fill=NAVY)
d.text((M + 4, fy + 16), "ALSO TODAY", font=font(FB, 22), fill=GOLD)
items = ("US Thanksgiving storm leaves 400,000+ without power  \u00b7  "
         "Two MSF staff killed in Gaza  \u00b7  "
         "Peru army helicopter crash kills 8  \u00b7  "
         "Saudi air defence downs a Houthi missile aimed at Riyadh")
ff = font(FR, 20)
flines = wrap(d, items, ff, W - 2 * M)
y = fy + 44
for ln in flines[:2]:
    d.text((M + 4, y), ln, font=ff, fill=(226, 232, 240))
    y += 25

out = "/home/hatch/workspace/makefun/news-image-20261128-29-nov-2026/entry.png"
img.save(out, optimize=True)
import os
print("saved", out, os.path.getsize(out), "bytes", img.size)
