"""Check a vertical render for content outside the Shorts safe zone and for anything touching the frame edge.

usage: python tools/safe_zone_check.py video.mp4 [--bg '#14161B'] [--fps 2]
Safe zone (house rule, src/shorts_style.py): left 5 %, right 14 %, top 10 %, bottom 25 % stay free of content.
Background is estimated from the first frame's corners unless --bg is given. Exit code 1 on any violation.
"""
import argparse, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--bg'); ap.add_argument('--fps', type=float, default=2.)
ap.add_argument('--tol', type=int, default=60, help='summed RGB distance that counts as content')
a = ap.parse_args()
W, H = 270, 480
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', a.video, '-vf', f'fps={a.fps},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(int)
bg = np.array([int(a.bg[i:i+2], 16) for i in (1, 3, 5)]) if a.bg else np.median(fr[0, [0, 0, -1, -1], [0, -1, 0, -1]], 0)
content = np.abs(fr - bg).sum(-1) > a.tol
zones = {'top 10%': content[:, :int(.10*H), :], 'bottom 25%': content[:, int(.75*H):, :],
         'left 5%': content[:, :, :int(.05*W)], 'right 14%': content[:, :, int(.86*W):]}
edge = content[:, :, :2].any((1, 2)) | content[:, :, -2:].any((1, 2)) | content[:, :2, :].any((1, 2)) | content[:, -2:, :].any((1, 2))
bad = False
for k, z in zones.items():
    hit = z.any((1, 2)); n = int(hit.sum())
    if n:
        bad = True; first = np.argmax(hit) / a.fps
        print(f'{k}: content in {n} of {len(fr)} sampled frames (first at {first:.1f} s)')
if edge.any():
    bad = True; print(f'frame edge touched in {int(edge.sum())} sampled frames (first at {np.argmax(edge)/a.fps:.1f} s)')
print('FAIL' if bad else 'PASS', a.video)
sys.exit(1 if bad else 0)
