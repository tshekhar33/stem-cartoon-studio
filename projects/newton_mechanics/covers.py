"""Thumbnails for the Newton film, rendered as stills: t=0 -> A (the falling Moon, 1.4 mm/s), t=1 -> B (two balls,
same time?), t=2 -> C (falling forever). Render at scale 2/3 for 1280x720:
    python -m mograph.render --film projects/newton_mechanics/covers.py --scale 0.6667 --stills 0,1,2 --still-dir renders/newton_mechanics_v1/covers
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import skia
import nl, kit
from nl import paint, text, CHALK, GREY, PIP, VEL, FORCE, GOLD
import mograph.stickrig as R
from mograph.stickrig import Actor, P

W, H = 1920.0, 1080.0


def cover_a(c):
    kit.earth(c, 260, 1650, 1000, 1.0)
    mx, my, mr = 1480.0, 330.0, 190.0
    glow = skia.Paint(AntiAlias=True, Color=nl.sk((0.9, 0.92, 1.0), 0.18), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
    c.drawCircle(mx, my, mr * 1.2, glow)
    kit.moon(c, mx, my, mr)
    ux, uy = (260 - mx), (1650 - my); L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    nl.arrow(c, mx + ux * (mr + 20), my + uy * (mr + 20), mx + ux * (mr + 330), my + uy * (mr + 330), GOLD, 1.0, 22, 70)
    text(c, "1.4 mm/s", 120, 300, "sans_b", 190, GOLD, 1.0, "l")
    p = Actor("pip", PIP, H=200, gy=1650 - 1000 * math.cos(0.32) + 4, x=260 + 1000 * math.sin(0.32))
    p.key(0, R.LOOK_UP, idle=0.0)
    p.look(-1, 1, (mx, my))
    p.draw(c, 0.0)


def cover_b(c):
    gy = 860.0
    nl.floor_line(c, gy)
    kit.bench(c, 260, 720, 520, gy)
    x0, y0 = 760.0, 490.0
    kit.dashed(c, [(x0, y0), (x0, gy - 34)], kit.BALL_A, 1.0, 8, 22, 16)
    pts = [(x0 + 60 + 760 * k / 30, y0 + (gy - 34 - y0) * (k / 30) ** 2) for k in range(31)]
    kit.dashed(c, pts, kit.BALL_B, 1.0, 8, 22, 16)
    kit.lettered_ball(c, x0, gy - 34, 34, "A", kit.BALL_A)
    kit.lettered_ball(c, x0 + 820, gy - 34, 34, "B", kit.BALL_B)
    text(c, "?", 1160, 470, "sans_b", 360, GOLD, 1.0, "c")


def cover_c(c):
    cx, cy = 760.0, 600.0
    c.drawCircle(cx, cy, 300, paint(VEL, 0.12))
    kit.earth(c, cx, cy, 260, 1.0)
    pa = paint(GOLD, 0.9, 6); pa.setPathEffect(skia.DashPathEffect.Make([24, 16], 0))
    c.drawCircle(cx, cy, 400, pa)
    a = -0.6
    x, y = cx + 400 * math.cos(a), cy + 400 * math.sin(a)
    kit.iss(c, x, y, 1.1, a + math.pi / 2)
    nl.arrow(c, x, y, x - math.cos(a) * 190, y - math.sin(a) * 190, FORCE, 1.0, 14, 40)
    nl.arrow(c, x, y, x - math.sin(a) * 230, y + math.cos(a) * 230, VEL, 1.0, 14, 40)
    text(c, "FALLING", 1240, 470, "sans_b", 150, CHALK, 1.0, "l")
    text(c, "FOREVER", 1240, 630, "sans_b", 150, GOLD, 1.0, "l")


class Film:
    fps = 30
    duration = 3.0

    def __init__(self, scale=1.0):
        self.scale = scale

    def blur_samples(self, t): return [(0.0, 1.0)]
    def bloom(self, t): return (0.3, 0.2)
    def post_params(self, t): return dict(grain=0.006, chroma=0.0, vignette=0.7)

    def draw(self, ctx, t):
        c = ctx.c
        nl.draw_bg(ctx)
        nl.dot_grid(c, a=0.8)
        [cover_a, cover_b, cover_c][min(2, int(round(t)))](c)
