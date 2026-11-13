"""Flag reels that may read as having borders (letterbox bars, plain margins, a frame around the content).

Facebook limits the reach of reels with borders. A border here means an edge band (top, bottom, left or right) that is
flat, i.e. nearly one colour and nearly still, for most of the video. A plain cream margin counts as a border just as
a black bar does. Content that reaches the edges (a textured background, objects that bleed off the frame) passes.

usage: python tools/border_check.py video.mp4 [--fps 2] [--band 0.08] [--flat 4.0] [--share 0.5]
For each band it prints the share of sampled frames in which the band is flat (pixel standard deviation below --flat,
on a 0-255 scale). A band that is flat in more than --share of the frames is a border risk. Exit code 1 on any risk.
"""
import argparse, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--fps', type=float, default=2.)
ap.add_argument('--band', type=float, default=.08, help='band depth as a share of the frame (default 8%%)')
ap.add_argument('--flat', type=float, default=4., help='std (0-255) under which a band counts as flat')
ap.add_argument('--share', type=float, default=.5, help='flat in more than this share of frames = border risk')
a = ap.parse_args()
W, H = 270, 480
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', a.video, '-vf', f'fps={a.fps},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'])
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(float)
bh, bw = max(2, int(a.band * H)), max(2, int(a.band * W))
bands = {'top': fr[:, :bh, :], 'bottom': fr[:, -bh:, :], 'left': fr[:, :, :bw], 'right': fr[:, :, -bw:]}
risk = False
for name, b in bands.items():
    std = b.reshape(len(b), -1).std(1); share = float((std < a.flat).mean())
    flag = share > a.share; risk |= flag
    print(f'{name:6s} flat in {share:6.1%} of {len(b)} frames (median std {np.median(std):5.1f})' + ('   <- BORDER RISK' if flag else ''))
print('FAIL (border risk)' if risk else 'PASS', a.video)
sys.exit(1 if risk else 0)
