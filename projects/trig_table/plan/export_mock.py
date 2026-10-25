"""Export mocks A and B at 1280x720, their transparent layers at full size, and one feed check.

    ~/.venv-manim/bin/python export_mock.py MEDIA_DIR OUT_DIR
"""
import pathlib
import sys

from PIL import Image

media, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
mocks = {}
for k in "AB":
    mock = Image.open(sorted(media.glob(f"images/**/Mock{k}*.png"))[-1]).convert("RGB")
    mock.resize((1280, 720), Image.LANCZOS).save(out / f"tt_thumb_mock_{k}_v1.png", optimize=True)
    Image.open(sorted(media.glob(f"images/**/Layer{k}*.png"))[-1]).save(out / f"tt_thumb_layer_{k}_v1_2560x1440.png", optimize=True)
    mocks[k] = mock

# feed check: 320 px (desktop home feed) and 168 px (mobile suggested), A then B, on light and dark feeds
sheet = Image.new("RGB", (560, 860), "white")
for row, (k, bg) in enumerate((("A", 255), ("A", 15), ("B", 255), ("B", 15))):
    sheet.paste(Image.new("RGB", (560, 210), (bg,) * 3), (0, 10 + row * 212))
    sheet.paste(mocks[k].resize((320, 180), Image.LANCZOS), (15, 25 + row * 212))
    sheet.paste(mocks[k].resize((168, 94), Image.LANCZOS), (370, 25 + row * 212))
sheet.save(out / "tt_thumb_feed_check_v1.png", optimize=True)
for f in sorted(out.glob("tt_thumb_*")):
    print(f, f.stat().st_size)
