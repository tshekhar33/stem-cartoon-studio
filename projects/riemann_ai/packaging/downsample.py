"""Downsample the 2560x1440 thumbnail renders to 1280x720 and draw a feed-size check sheet.

    ~/.venv-manim/bin/python downsample.py MEDIA_DIR OUT_DIR
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

media, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
names = []
for v in "ABC":
    src = sorted(media.glob(f"images/**/Thumb{v}*.png"))[-1]
    im = Image.open(src).convert("RGB").resize((1280, 720), Image.LANCZOS)
    dst = out / f"riemann_thumb_{v}_v1.png"
    im.save(dst, optimize=True)
    names.append(dst)
    print(dst, f"{dst.stat().st_size / 1e6:.2f} MB")

# feed check: each variant at 320 px (desktop home feed) and 160 px (mobile suggested), light and dark
font = ImageFont.truetype("/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Medium.ttf", 15)
sheet = Image.new("RGB", (3 * 520 + 20, 2 * 230 + 20), "white")
for row, (bg, fg) in enumerate(((255, 15), (15, 241))):
    band = Image.new("RGB", (sheet.width, 230), (bg,) * 3)
    sheet.paste(band, (0, 10 + row * 230))
    d = ImageDraw.Draw(sheet)
    for i, p in enumerate(names):
        im = Image.open(p)
        x, y = 20 + i * 520, 20 + row * 230
        sheet.paste(im.resize((320, 180), Image.LANCZOS), (x, y))
        sheet.paste(im.resize((160, 90), Image.LANCZOS), (x + 335, y))
        d.text((x, y + 186), p.stem, fill=(fg,) * 3, font=font)
sheet.save(out / "riemann_thumbs_feed_check_v1.png")
print(out / "riemann_thumbs_feed_check_v1.png")
