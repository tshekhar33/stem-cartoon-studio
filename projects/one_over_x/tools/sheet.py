"""Contact sheet of stills at given absolute times from a chapter clip.
usage: sheet.py CLIP START OUT.png t1 t2 ...  (times are absolute film seconds)"""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw
clip, start, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
ts = [float(x) for x in sys.argv[4:]]
ims = []
with tempfile.TemporaryDirectory() as d:
    for i, t in enumerate(ts):
        p = os.path.join(d, f"{i}.png")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t - start:.3f}", "-i", clip,
                        "-frames:v", "1", p], check=True)
        im = Image.open(p).convert("RGB")
        dr = ImageDraw.Draw(im)
        dr.rectangle([0, 0, 92, 22], fill=(0, 0, 0))
        dr.text((5, 4), f"{t:7.2f}s", fill=(255, 255, 255))
        ims.append(im)
w, h = ims[0].size
cols = 3
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (w * cols, h * rows), "white")
for i, im in enumerate(ims):
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out)
