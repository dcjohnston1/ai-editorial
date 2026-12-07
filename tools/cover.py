"""Generate 3000x3000 cover art. Usage: python tools/cover.py episodes/<date>
Reads <episode>/cover.json: {"seed": int, "motif": "strata|field|tiles|orbits",
"palette": ["#hex", ...] (background first), "note": "why this fits, not literally"}"""
import json
import math
import pathlib
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 3000
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_LIGHT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def rgb(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def strata(d, rnd, pal):
    y = 0
    while y < S:
        h = rnd.randint(40, 260)
        col = rgb(rnd.choice(pal[1:]), rnd.randint(90, 230))
        wl, ph, amp = rnd.randint(250, 900), rnd.random() * 6, rnd.randint(10, 90)
        pts = [(x, y + math.sin(x / wl + ph) * amp + math.sin(x / (wl / 3.7) + ph * 2) * amp * 0.25)
               for x in range(0, S + 25, 25)]
        d.polygon(pts + [(S, y + h + 120), (0, y + h + 120)], fill=col)
        y += h


def field(d, rnd, pal):
    k1, k2 = rnd.uniform(0.0008, 0.003), rnd.uniform(0.0008, 0.003)
    for _ in range(1400):
        x, y = rnd.uniform(0, S), rnd.uniform(0, S)
        col = rgb(rnd.choice(pal[1:]), rnd.randint(60, 200))
        w = rnd.choice([2, 3, 4, 6])
        pts = []
        for _ in range(rnd.randint(40, 160)):
            a = math.sin(x * k1) * 3 + math.cos(y * k2) * 3
            x, y = x + math.cos(a) * 8, y + math.sin(a) * 8
            pts.append((x, y))
        d.line(pts, fill=col, width=w)


def tiles(d, rnd, pal):
    n = rnd.choice([6, 8, 10, 12])
    c = S / n
    for i in range(n):
        for j in range(n):
            if rnd.random() < 0.12:
                continue
            col = rgb(rnd.choice(pal[1:]), rnd.randint(140, 255))
            off = rnd.uniform(-0.15, 0.15) * c if rnd.random() < 0.2 else 0
            x, y = i * c + off, j * c + off
            shape = rnd.random()
            if shape < 0.5:
                d.rectangle([x + 8, y + 8, x + c - 8, y + c - 8], fill=col)
            elif shape < 0.8:
                d.pieslice([x, y, x + 2 * c, y + 2 * c], 180, 270, fill=col)
            else:
                d.ellipse([x + 20, y + 20, x + c - 20, y + c - 20], fill=col)


def orbits(d, rnd, pal):
    cx, cy = rnd.uniform(0.3, 0.7) * S, rnd.uniform(0.3, 0.7) * S
    for r in range(80, int(S * 1.2), rnd.randint(28, 60)):
        col = rgb(rnd.choice(pal[1:]), rnd.randint(80, 230))
        start = rnd.uniform(0, 360)
        d.arc([cx - r, cy - r, cx + r, cy + r], start, start + rnd.uniform(40, 300), fill=col,
              width=rnd.randint(4, 22))


MOTIFS = {"strata": strata, "field": field, "tiles": tiles, "orbits": orbits}


def main():
    ep = pathlib.Path(sys.argv[1])
    spec = json.loads((ep / "cover.json").read_text())
    rnd = random.Random(spec["seed"])
    pal = spec["palette"]
    img = Image.new("RGBA", (S, S), rgb(pal[0]))
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    MOTIFS[spec["motif"]](ImageDraw.Draw(layer), rnd, pal)
    img = Image.alpha_composite(img, layer)
    grain = Image.effect_noise((S, S), 18).convert("L").filter(ImageFilter.GaussianBlur(0.6))
    img = Image.blend(img, Image.merge("RGBA", (grain, grain, grain, Image.new("L", (S, S), 255))), 0.06)
    d = ImageDraw.Draw(img)
    band = rgb(pal[0], 235)
    d.rectangle([0, S - 420, S, S], fill=band)
    ink = rgb(spec.get("ink", "#F4F1EA"))
    d.text((150, S - 360), "SECOND ORDER", font=ImageFont.truetype(FONT, 200), fill=ink)
    d.text((158, S - 130), spec.get("subtitle", ep.name), font=ImageFont.truetype(FONT_LIGHT, 80),
           fill=ink)
    img.convert("RGB").save(ep / "cover.png", optimize=True)
    print("wrote", ep / "cover.png")


if __name__ == "__main__":
    main()
