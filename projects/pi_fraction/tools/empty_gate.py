#!/usr/bin/env python3
"""Empty-screen gate: find stretches where the frame holds almost nothing to look at besides Pip and the series map.

The motion gates pass whenever Pip moves, so they cannot see a bare background behind a moving host. This counts, at
4 frames a second, the share of pixels that are clearly brighter than the navy background, leaving out Pip (his
orange hue) and the map's corner, and reports every run of 0.6 s or more below the floor.

usage: empty_gate.py video.mp4 [floor_percent=0.6]"""
import subprocess
import sys

import numpy as np

W, H, FPS = 320, 180, 4
path = sys.argv[1]
floor = float(sys.argv[2]) / 100 if len(sys.argv) > 2 else 0.006
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo",
                      "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.int16)
r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
pip = (r > 150) & (r - b > 60) & (g > 70) & (g < 200)                 # Pip's skin and shirt: warm orange
bright = (lum > 70) & ~pip
bright[:, : int(H * 0.22), int(W * 0.88):] = False                    # the series map's corner
share = bright.reshape(len(fr), -1).mean(1)
low = share < floor
runs, i = [], 0
while i < len(low):
    if low[i]:
        j = i
        while j < len(low) and low[j]:
            j += 1
        if (j - i) / FPS >= 0.6:
            runs.append((i / FPS, j / FPS, float(share[i:j].mean())))
        i = j
    else:
        i += 1
print(f"frames {len(fr)} at {FPS} fps; content share median {np.median(share):.2%}; floor {floor:.2%}")
print(f"empty runs >= 0.6 s: {len(runs)}")
for a, b_, m in runs:
    print(f"  {int(a // 60)}:{a % 60:05.2f}-{int(b_ // 60)}:{b_ % 60:05.2f}  ({b_ - a:.2f} s, mean {m:.2%})")
