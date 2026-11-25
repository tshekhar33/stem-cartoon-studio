"""Stills at absolute film times from the rendered chapter clips (before assembly).

    ~/.venv-manim/bin/python tools/stills.py MEDIA_DIR OUT.png t1 t2 ...
"""
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from chapter import BOUNDS  # noqa: E402

media, out = pathlib.Path(sys.argv[1]), sys.argv[2]
ts = [float(x) for x in sys.argv[3:]]
ims = []
with tempfile.TemporaryDirectory() as d:
    for i, t in enumerate(ts):
        scene, (a, b) = next((s, ab) for s, ab in BOUNDS.items() if ab[0] <= t < ab[1])
        clip = sorted(media.glob(f"{scene}/videos/*/*/{scene}.mp4"))[0]
        p = pathlib.Path(d) / f"{i}.png"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t - a:.3f}", "-i", str(clip),
                        "-frames:v", "1", str(p)], check=True)
        im = Image.open(p).convert("RGB")
        dr = ImageDraw.Draw(im)
        W_, H_ = im.size
        dr.rectangle([W_ - 60, H_ - 14, W_, H_], fill=(0, 0, 0))
        dr.text((W_ - 56, H_ - 13), f"{t:7.2f}s", fill=(255, 255, 255))
        ims.append(im)
w, h = ims[0].size
cols = 3
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (w * cols, h * rows), "white")
for i, im in enumerate(ims):
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out)
print(out)
