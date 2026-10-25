"""Export the mock thumbnail at 1280x720, the transparent layer at full size, and a feed check.

    ~/.venv-manim/bin/python export_mock.py MEDIA_DIR OUT_DIR
"""
import pathlib
import sys

from PIL import Image

media, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
mock = Image.open(sorted(media.glob("images/**/MockA*.png"))[-1]).convert("RGB")
mock.resize((1280, 720), Image.LANCZOS).save(out / "pc_thumb_mock_A_v1.png", optimize=True)
Image.open(sorted(media.glob("images/**/LayerA*.png"))[-1]).save(out / "pc_thumb_layer_A_v1_2560x1440.png", optimize=True)

# feed check: 320 px (desktop home feed) and 168 px (mobile suggested) on light and dark feeds
sheet = Image.new("RGB", (560, 440), "white")
for row, bg in enumerate((255, 15)):
    sheet.paste(Image.new("RGB", (560, 210), (bg,) * 3), (0, 10 + row * 215))
    sheet.paste(mock.resize((320, 180), Image.LANCZOS), (15, 25 + row * 215))
    sheet.paste(mock.resize((168, 94), Image.LANCZOS), (370, 25 + row * 215))
sheet.save(out / "pc_thumb_feed_check_v1.png", optimize=True)
for f in sorted(out.glob("pc_thumb_*")):
    print(f, f.stat().st_size)
