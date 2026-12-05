#!/usr/bin/env python3
"""Measure Pip's presence in a render with a hue mask (his orange, hue 15-27°, saturation 0.45-0.72, value > 0.75),
two samples a second: on screen (at least 40 mask pixels at 540p), large (mask taller than 30 % of the frame), and
moving (mask centroid or area changes between samples). A guide, not an exact figure: other orange pixels count too.
usage: pip_presence.py video.mp4"""
import subprocess
import sys

import numpy as np

W, H = 960, 540
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"fps=2,scale={W}:{H}", "-f", "rawvideo",
                      "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32) / 255
on, large, moving, prev = 0, 0, 0, None
for f in fr:
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mx, mn = f.max(-1), f.min(-1)
    s = (mx - mn) / np.maximum(mx, 1e-6)
    hue = np.where(mx == r, 60 * ((g - b) / np.maximum(mx - mn, 1e-6)), 999)
    m = (hue > 15) & (hue < 27) & (s > 0.45) & (s < 0.72) & (mx > 0.75)
    n = int(m.sum())
    cur = None
    if n >= 40:
        on += 1
        ys, xs = np.nonzero(m)
        if ys.max() - ys.min() > 0.30 * H:
            large += 1
        cur = (xs.mean(), ys.mean(), n)
        if prev is not None and (abs(cur[0] - prev[0]) + abs(cur[1] - prev[1]) > 1.0 or abs(cur[2] - prev[2]) > 0.06 * prev[2]):
            moving += 1
    prev = cur
N = len(fr)
print(f"samples {N} ({N / 2:.0f} s); Pip on screen {on / N:.0%} ({on / 2:.0f} s); moving while on screen "
      f"{moving / max(on, 1):.0%}; large {large / 2:.0f} s")
