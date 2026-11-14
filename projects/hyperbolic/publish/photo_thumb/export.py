"""Feed check for the hyperbolic photo thumbnails A and B beside the speedometer and 1/x photo thumbnails, at the
YouTube home-feed (356 px) and suggested-column (168 px) sizes, on dark and light feeds, with duration badges.

    ~/.venv-manim/bin/python -I export.py OUT_PNG NAME=PNG=DURATION ...
"""
import sys

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-SemiBold.ttf"


def badged(img, w, dur):
    h = round(w * 9 / 16)
    t = img.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(t)
    bw, bh, m = round(w * 0.13), round(h * 0.11), round(w * 0.02)
    d.rounded_rectangle([w - m - bw, h - m - bh, w - m, h - m], radius=round(bh * 0.25), fill=(30, 30, 30))
    d.text((w - m - bw / 2, h - m - bh / 2), dur, fill="white", font=ImageFont.truetype(FONT, round(bh * 0.66)), anchor="mm")
    return t


out, rows = sys.argv[1], [a.split("=") for a in sys.argv[2:]]
lab = ImageFont.truetype(FONT, 18)
sheet = Image.new("RGB", (1000, 30 + 230 * len(rows)), (15, 15, 15))
d = ImageDraw.Draw(sheet)
d.rectangle([590, 0, 1000, sheet.height], fill=(249, 249, 249))
for r, (name, path, dur) in enumerate(rows):
    im = Image.open(path).convert("RGB")
    y = 30 + r * 230
    d.text((10, y - 24), name, fill=(220, 220, 220), font=lab)
    sheet.paste(badged(im, 356, dur), (10, y))
    sheet.paste(badged(im, 168, dur), (390, y))
    sheet.paste(badged(im, 356, dur), (620, y))
sheet.save(out, optimize=True)
