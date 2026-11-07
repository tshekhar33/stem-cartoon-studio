"""Feed check for the speedometer-calculus photo thumbnails A and B beside the 1/x photo thumbnail, at the
YouTube home-feed (356 px) and suggested-column (168 px) sizes, on dark and light feeds, with the film's 7:15 badge.

    ~/.venv-manim/bin/python -I export.py OX_PHOTO_PNG A_PNG B_PNG OUT_PNG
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


ox, a, b, out = sys.argv[1:5]
rows = [("1/x photo thumbnail", ox, "3:45"), ("A", a, "7:15"), ("B", b, "7:15")]
lab = ImageFont.truetype(FONT, 18)
sheet = Image.new("RGB", (1000, 30 + 230 * len(rows)), (15, 15, 15))
ImageDraw.Draw(sheet).rectangle([590, 0, 1000, sheet.height], fill=(249, 249, 249))
d = ImageDraw.Draw(sheet)
for r, (name, path, dur) in enumerate(rows):
    im = Image.open(path).convert("RGB")
    y = 30 + r * 230
    d.text((10, y - 24), name, fill=(220, 220, 220), font=lab)
    sheet.paste(badged(im, 356, dur), (10, y))
    sheet.paste(badged(im, 168, dur), (390, y))
    sheet.paste(badged(im, 356, dur), (620, y))
sheet.save(out, optimize=True)
