"""Export mocks at 1280x720, their transparent layers at full size, and one feed check.

    ~/.venv-manim/bin/python export_mock.py MEDIA_DIR OUT_DIR [KEYS] [FEED_NAME]

KEYS (default AB) are the mocks to write; files that already exist are never overwritten. The feed
check shows every mock found in MEDIA_DIR, at 320 px (desktop home feed) and 168 px (mobile
suggested), on light and dark feeds. FEED_NAME defaults to ox_thumb_feed_check_v1.png.
"""
import pathlib
import sys

from PIL import Image

media, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
keys = sys.argv[3] if len(sys.argv) > 3 else "AB"
feed = sys.argv[4] if len(sys.argv) > 4 else "ox_thumb_feed_check_v1.png"
out.mkdir(parents=True, exist_ok=True)


def latest(pattern):
    found = sorted(media.glob(f"images/**/{pattern}*.png"))
    return found[-1] if found else None


def save_new(img, path):
    if path.exists():
        print("kept", path)
        return
    img.save(path, optimize=True)


mocks = {}
for k in "ABCDEFGH":
    if latest(f"Mock{k}"):
        mocks[k] = Image.open(latest(f"Mock{k}")).convert("RGB")
for k in keys:
    save_new(mocks[k].resize((1280, 720), Image.LANCZOS), out / f"ox_thumb_mock_{k}_v1.png")
    save_new(Image.open(latest(f"Layer{k}")), out / f"ox_thumb_layer_{k}_v1_2560x1440.png")

rows = [(k, bg) for k in mocks for bg in (255, 15)]
sheet = Image.new("RGB", (560, 10 + 212 * len(rows)), "white")
for row, (k, bg) in enumerate(rows):
    sheet.paste(Image.new("RGB", (560, 210), (bg,) * 3), (0, 10 + row * 212))
    sheet.paste(mocks[k].resize((320, 180), Image.LANCZOS), (15, 25 + row * 212))
    sheet.paste(mocks[k].resize((168, 94), Image.LANCZOS), (370, 25 + row * 212))
save_new(sheet, out / feed)
for f in sorted(out.glob("ox_thumb_*")):
    print(f, f.stat().st_size)
