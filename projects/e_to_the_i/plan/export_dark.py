"""Export dark thumbnails D and E at 1280x720 and a phone-size feed check beside the white A v2.

    ~/.venv-manim/bin/python export_dark.py MEDIA_DIR OUT_DIR

Files that already exist are never overwritten. The feed check shows each thumbnail at 320 px
(desktop home feed) and 168 px (mobile suggested), on light and dark feeds.
"""
import pathlib
import sys

from PIL import Image

media, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)


def latest(name):
    return sorted(media.glob(f"images/**/{name}*.png"))[-1]


def save_new(img, path):
    if path.exists():
        print("kept", path)
        return
    img.save(path, optimize=True)


thumbs = {k: Image.open(latest(f"Thumb{k}")).convert("RGB") for k in "DE"}
for k, im in thumbs.items():
    save_new(im.resize((1280, 720), Image.LANCZOS), out / f"ei_thumb_dark_{k}_v1.png")
white = out / "ei_thumb_mock_A_v2.png"
if white.exists():
    thumbs["A v2"] = Image.open(white).convert("RGB")
rows = [(k, bg) for k in thumbs for bg in (255, 15)]
sheet = Image.new("RGB", (560, 10 + 212 * len(rows)), "white")
for row, (k, bg) in enumerate(rows):
    sheet.paste(Image.new("RGB", (560, 210), (bg,) * 3), (0, 10 + row * 212))
    sheet.paste(thumbs[k].resize((320, 180), Image.LANCZOS), (15, 25 + row * 212))
    sheet.paste(thumbs[k].resize((168, 94), Image.LANCZOS), (370, 25 + row * 212))
save_new(sheet, out / "ei_thumb_feed_check_v1.png")
for f in sorted(out.glob("ei_thumb_*")):
    print(f, f.stat().st_size)
