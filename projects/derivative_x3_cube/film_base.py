"""Why the Derivative of x^3 Is 3x^2 -- the film.  Every quantity is a pure function of absolute time t,
keyed to narration cues (audio/timing.json).  Object ids follow design/WORD-LEVEL-VISUAL-SCORE.md."""
import math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np
import skia

from mograph.ease import *
from mograph.track import Track
from mograph.cues import Cues
from mograph.camera import Camera
from mograph.solids import (Solid, Style, PORCELAIN, accent_style, ghost_style, draw_solid, rot_x, rot_y, rot_z, LIGHT)
from mograph import typo
from mograph.typo import draw_text, draw_glyphs, width as tw

C = Cues(ROOT / "projects/derivative_x3_cube/audio/timing.json")

# ---- palette (design/VISUAL-SYSTEM.md) ----
BG0, BG1 = (0.047, 0.031, 0.075), (0.149, 0.106, 0.220)
BONE = (0.957, 0.933, 0.894)
ACC, ACC_LIT = (0.847, 0.957, 0.239), (0.937, 1.0, 0.478)
GHOST = (0.80, 0.77, 0.86)

SIDE = 2.0
PX = 195.0                                   # nominal pixels per world unit at the hook camera
FOCAL = 1950.0                               # fixed focal length (px): dollying in magnifies like a lens

def sk(rgb, a=1.0):
    return skia.Color4f(rgb[0], rgb[1], rgb[2], a)

def lerpc(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

def hull(points):
    pts = sorted(set(map(tuple, points)))
    if len(pts) <= 2: return pts
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


