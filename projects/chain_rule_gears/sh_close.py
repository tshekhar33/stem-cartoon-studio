"""CLOSE (2:42-3:14, Studio's "Final Open Problem"): a hard cut to the train lying on a flat grid, turning smoothly; the
grid curls into a dome and the gears tilt with it; as the voice says "jams", the teeth grind and spark; an orange
question mark on the jam; the end screen (15 s): the channel slot on the left, the next video on the right, Pip hosting.
No wrap-up line and no goodbye, as Studio asked."""
import math

import skia

from film_base import *
import kit
import hk
import works as K
import gears as Gm
from works import CYAN, YEL, WHITE, ORANGE, GREEN, AMBER, CRIM, DIM
from hk import Row, v, r, op, mdraw
from mograph.stickrig3 import POSES, P

T0 = C("c1") - 0.5
T_FLAT, T_TWIST, T_JAM, T_BENDS, T_BREAKS = C("flat"), C("twist"), C("jam"), C("bends"), C("breaks")
T_ES = C.end("c4") + 0.25
CX, CY, RG = 960.0, 560.0, 620.0
LEFT_SLOT = (150.0, 300.0, 870.0, 705.0)
RIGHT_SLOT = (1050.0, 300.0, 1770.0, 705.0)
# the train on the plane, in plane units (-1..1), with the film's teeth and a common module
GEARS = [((-0.5, 0.0), 60, 1.0), ((0.116, 0.0), 30, -2.0), ((0.363, 0.0), 6, 10.0)]
MODP = 8.5


def bend(t):
    return in_out_cubic(clamp((t - T_TWIST - 0.2) / 2.6))


def jam(t):
    return smooth(clamp((t - T_JAM) / 0.3))


def th(t):
    """the driver's angle: steady, then it stalls at the jam"""
    tj = T_JAM + 0.2
    if t < tj:
        return 0.7 * (t - T0)
    return 0.7 * (tj - T0) + 0.7 * 0.25 * (1 - math.exp(-(t - tj) * 4.0))


pip = hk.pip_at(180.0, -80.0, 900.0, 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.walk(T0 + 0.2, 260.0, pace="walk")
pip.look(T_TWIST, T_BENDS, (CX, CY))
pip.key(T_JAM + 0.3, POSES["shrug"], hold=1.2)
pip.key(T_BENDS - 0.1, POSES["stand"])
pip.look(T_BENDS, T_ES, (300.0, 600.0))
pip.key(T_BREAKS + 0.3, POSES["think"], hold=2.0)
pip.bake(t_end=T_ES + 1.0)

pipE = hk.pip_at(190.0, 960.0, 930.0, 1.0)
pipE.key(T_ES - 0.5, POSES["stand"])
pipE.key(T_ES + 0.8, POSES["point"], hold=4.0)
pipE.key(T_ES + 5.5, POSES["wave_a"]); pipE.key(T_ES + 5.8, POSES["wave_b"]); pipE.key(T_ES + 6.1, POSES["wave_a"])
pipE.key(T_ES + 6.6, POSES["point"], hold=6.0)
pipE.look(T_ES, C.duration, (1410.0, 500.0))
pipE.bake(t_end=C.duration + 0.5)


END_TRAIN = K.Train(470.0, 840.0, 4.6, [0.0, 0.0])


def spark(ctx, x, y, t, seed, a):
    c = ctx.c
    for k in range(9):
        ang = seed * 2.3 + k * 0.7 + 7.0 * t
        ln = 18 + 26 * abs(math.sin(13.0 * t + k * 1.9 + seed))
        x1, y1 = x + ln * math.cos(ang), y + ln * math.sin(ang)
        c.drawLine(x, y, x1, y1, kit.paint(YEL if k % 2 else ORANGE, a, 3))
        ctx.g.drawLine(x, y, x1, y1, kit.paint(ORANGE, 0.6 * a, 6))


def draw_CLOSE(ctx, t):
    c = ctx.c
    es = smooth(clamp((t - T_ES) / 0.8))
    sa = 1.0 - es
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0 + 0.04 * clamp((t - T0) / 12.0)):
        if sa > 0.003:
            b = bend(t)
            Pm = K.curved_grid(ctx, CX, CY, RG, b, t, sa * appear(t, T0, 0.2))
            j = jam(t)
            shake = j * 0.05 * math.sin(2 * math.pi * 18 * t)
            for k, ((u, w), n, rate) in enumerate(GEARS):
                x, y = Pm(u, w)
                # the surface tilts the gear: flatter (sy smaller) and smaller towards the dome's edge
                tilt = 0.45 - 0.12 * b * min(1.0, math.hypot(u, w) * 2.2)
                sz = 1.0 - 0.18 * b * min(1.0, math.hypot(u, w) * 2.0)
                ang = rate * th(t) + 0.4 * n + shake * (k + 1)
                K.flat_gear(ctx, x, y, n, MODP * sz, ang, CYAN if k < 2 else ORANGE, sa, sy=tilt, depth=12, holes=0)
            if j > 0:
                for k in range(2):
                    (u0, w0), n0, _ = GEARS[k]
                    (u1, w1), n1, _ = GEARS[k + 1]
                    x0, y0 = Pm(u0, w0)
                    x1, y1 = Pm(u1, w1)
                    f_ = Gm.pitch_r(n0, MODP) / (Gm.pitch_r(n0, MODP) + Gm.pitch_r(n1, MODP))
                    spark(ctx, lerp(x0, x1, f_), lerp(y0, y1, f_) - 6, t, k + 1.0, sa * j * (0.6 + 0.4 * math.sin(30 * t)))
            if t > T_FLAT:
                fa = sa * vis(t, T_FLAT + 0.2, T_TWIST + 0.2, 0.4, 0.4)
                kit.text(ctx, "flat space", CX, 180, 64, CYAN, fa, "c", "disp_sb")
                ca = sa * vis(t, T_TWIST + 0.6, T_BENDS, 0.4, 0.4)
                kit.text(ctx, "curved space", CX, 180, 64, ORANGE, ca, "c", "disp_sb")
            if t > T_BENDS:
                (u1, w1), _, _ = GEARS[1]
                x, y = Pm(u1, w1)
                K.question(ctx, x + 40, y - 150, 200, t, T_BENDS, sa)
            pip.draw(c, t, alpha=sa)
    # ---- the end screen
    if es > 0:
        for k, (x0, y0, x1, y1) in enumerate((LEFT_SLOT, RIGHT_SLOT)):
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
            c.drawRRect(rr, kit.paint(K.INK0, 0.55 * es))
            c.drawRRect(rr, kit.paint(kit.CREAM, 0.3 * es, 2))
        kit.text(ctx, "Neutron & Numbers", (LEFT_SLOT[0] + LEFT_SLOT[2]) / 2, 262, 44, kit.CREAM, 0.85 * es, "c", "disp_m")
        kit.text(ctx, "Watch next", (RIGHT_SLOT[0] + RIGHT_SLOT[2]) / 2, 262, 48, YEL, es, "c", "disp_sb")
        # the next-video slot breathes, and a light runs round its border
        br_ = 0.5 + 0.5 * math.sin(2 * math.pi * 0.6 * (t - T_ES))
        x0, y0, x1, y1 = RIGHT_SLOT
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
        ctx.g.drawRRect(rr, kit.paint(YEL, (0.25 + 0.45 * br_) * es, 12))
        c.drawRRect(rr, kit.paint(YEL, (0.35 + 0.4 * br_) * es, 3))
        pth = skia.Path(); pth.addRRect(rr)
        meas = skia.PathMeasure(pth, False)
        Lp = meas.getLength()
        seg = skia.Path()
        s0 = ((t - T_ES) * 520.0) % Lp
        meas.getSegment(s0, min(Lp, s0 + 260), seg, True)
        c.drawPath(seg, kit.paint(YEL, es, 6)); ctx.g.drawPath(seg, kit.paint(YEL, 0.8 * es, 16))
        # a small turning train beside Pip keeps the frame alive
        END_TRAIN.draw(ctx, 1.1 * (t - T_ES), a=0.8 * es, glow=0.3)
        pipE.draw(c, t, alpha=es)
