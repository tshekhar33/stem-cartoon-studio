"""Render single frames of the Short at chosen times and tile them into a labelled contact sheet,
with YouTube Shorts' UI zones shaded so anything important that sits under them is visible.

    ~/.venv-manim/bin/python tools/qa_stills.py OUT.jpg 0,1.2,2.8 [--res 540x960] [--cols 5] [--no-zones]

Zones (frame units, 8 x 14.22 frame, origin at the centre): header above y = 6.0, buttons right of
x = 2.9 between y = -5.5 and 2.6, title / channel / Related-video link below y = -3.5.
"""
import argparse
import os
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parents[1]
FW, FH = 8.0, 8.0 * 16 / 9
ZONES = [((-4.0, 6.0), (4.0, FH / 2)),       # header
         ((2.9, -5.5), (4.0, 2.6)),          # buttons
         ((-4.0, -FH / 2), (4.0, -3.5))]     # title, channel, Related-video link


def to_px(x, y, w, h):
    return (x + FW / 2) / FW * w, (FH / 2 - y) / FH * h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("times")
    ap.add_argument("--res", default="540x960")
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--no-zones", action="store_true")
    a = ap.parse_args()
    w, h = (int(v) for v in a.res.split("x"))
    times = [float(t) for t in a.times.split(",")]
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, SHORT_TIMES=",".join(f"{t:.4f}" for t in times))
        r = subprocess.run([sys.executable, "-m", "manim", "-r", f"{w},{h}", "--fps", "60", "--disable_caching",
                            "--media_dir", tmp, "-o", "stills.mp4", str(HERE / "src/short_scene.py"), "RadiansShort"],
                           env=env, capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stdout[-6000:] + r.stderr[-6000:])
        mp4 = next(pathlib.Path(tmp).rglob("stills.mp4"))
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), f"{tmp}/f%04d.png"], check=True)
        frames = [Image.open(f"{tmp}/f{i + 1:04d}.png").convert("RGB") for i in range(len(times))]
    font = ImageFont.load_default()
    cols = min(a.cols, len(frames))
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + 24)), (20, 20, 20))
    for i, (t, im) in enumerate(zip(times, frames)):
        if not a.no_zones:
            ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            for (x0, y0), (x1, y1) in ZONES:
                p0, p1 = to_px(x0, y1, w, h), to_px(x1, y0, w, h)
                d.rectangle([p0, p1], fill=(255, 40, 40, 46), outline=(255, 60, 60, 160))
            im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        x, y = (i % cols) * w, (i // cols) * (h + 24)
        sheet.paste(im, (x, y + 24))
        ImageDraw.Draw(sheet).text((x + 6, y + 6), f"t = {t:.2f} s", fill=(235, 235, 235), font=font)
    sheet.save(a.out, quality=88)
    print(a.out)


if __name__ == "__main__":
    main()
