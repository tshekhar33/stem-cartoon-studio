"""Export thumbnails A2 and E at 1280x720 and a feed check against v1, with the 3:35 duration badge drawn
in the size and place the owner's Studio screenshot shows (about 17 % of the width, bottom right).

    ~/.venv-manim/bin/python export_v2.py MEDIA_DIR OUT_DIR V1_PNG

Files that already exist are never overwritten.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

media, out, v1 = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
out.mkdir(parents=True, exist_ok=True)
FONT = "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-SemiBold.ttf"


def latest(name):
    return sorted(media.glob(f"images/**/{name}*.png"))[-1]


def save_new(img, path):
    if path.exists():
        print("kept", path)
        return
    img.save(path, optimize=True)


def badged(img, w):
    h = round(w * 9 / 16)
    t = img.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(t)
    bw, bh, m = round(w * 0.17), round(h * 0.13), round(w * 0.022)
    d.rounded_rectangle([w - m - bw, h - m - bh, w - m, h - m], radius=round(bh * 0.25), fill=(40, 40, 40))
    f = ImageFont.truetype(FONT, round(bh * 0.62))
    d.text((w - m - bw / 2, h - m - bh / 2), "3:35", fill="white", font=f, anchor="mm")
    return t


cards = {"v1 (live)": Image.open(v1).convert("RGB")}
for k in ("A2", "E"):
    im = Image.open(latest(f"Thumb{k}")).convert("RGB")
    save_new(im.resize((1280, 720), Image.LANCZOS), out / f"av_thumb_{k}_v2.png")
    cards[k] = im
sheet = Image.new("RGB", (580, 10 + 222 * len(cards)), (15, 15, 15))
for row, (k, im) in enumerate(cards.items()):
    sheet.paste(badged(im, 356), (10, 15 + row * 222))
    sheet.paste(badged(im, 168), (400, 15 + row * 222))
save_new(sheet, out / "av_thumb_feed_check_v2.png")
for f in sorted(out.glob("av_thumb_*")):
    print(f, f.stat().st_size)
