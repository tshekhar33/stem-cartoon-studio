"""ZERO (chapter 3, 1:53-2:16, "The black hole of space"). The matrix [1 0.5; 2 1] has det 0: the grid and every
coloured point of the plane slide onto the single line y = 2x, and Flat Pip is squashed into it. The area is gone;
worse, information is gone: (1, 0) and (0, 2) land on the same point (1, 2). An arrow back splits into two question
marks (no inverse); Pip hauls on a rope tied to Flat Pip and cannot pull him out."""
import math

import skia

from film_base import *
import kit
import sheet as R
from sheet import CYAN, BLUE, ORANGE, YEL, RED, WHITE, DIM, MINT, GREEN, LILAC, POSES

T0 = C.end("o10") + 0.05
T_HIT, T_VAN, T_SCARY, T_COLL = C("hitzero"), C.word_time("c1", "vanishes"), C("scary"), C("collapse")
T_SMASH, T_LINE, T_NOBACK = C("smashed"), C.word_time("c4", "line"), C("noback")
T_END = C.end("c5") + 0.05 + 0.9

V = R.View(700.0, 600.0, 100.0)
XR, YR = (-5.8, 6.3), (-4.4, 4.5)
MS = (1.0, 0.5, 2.0, 1.0)
CO0, CO1 = T_HIT - 0.9, T_VAN + 0.3


def M_of(t):
    return R.lerp_m(R.I2, MS, smoother(clamp((t - CO0) / (CO1 - CO0))))


DOTS = [(x, y) for x in range(-4, 5) for y in range(-3, 4) if (x, y) != (0, 0)]


def dot_col(x, y):
    h = (math.atan2(y, x) / (2 * math.pi)) % 1.0
    r_ = 0.5 + 0.5 * math.cos(2 * math.pi * h); g_ = 0.5 + 0.5 * math.cos(2 * math.pi * (h - 1 / 3))
    b_ = 0.5 + 0.5 * math.cos(2 * math.pi * (h - 2 / 3))
    return (0.35 + 0.65 * r_, 0.35 + 0.65 * g_, 0.35 + 0.65 * b_)


# ---- the host: watches, scared; then hauls on a rope tied to Flat Pip, who will not come back
pip = R.host(300.0, 1700.0, 1040.0, -1.0, seed=8.4)
pip.key(T0, POSES["stand"])
pip.key(T_HIT, POSES["gasp"], hold=1.2)
pip.key(T_SCARY - 0.1, POSES["gasp"], hold=1.0)
pip.key(T_COLL, POSES["think"], hold=1.5)
pip.key(T_SMASH, POSES["point"], hold=1.4)
HAUL0, HAUL1 = T_LINE + 0.2, T_END
k_, tt = 0, HAUL0
while tt < HAUL1:
    pip.key(tt, POSES["lever_up"] if k_ % 2 == 0 else POSES["lever_down"])
    tt += 0.45; k_ += 1


def haul_hand(t):
    x, _ = pip.root(t)
    ph = 0.5 + 0.5 * math.sin(2 * math.pi * (t - HAUL0) / 0.9)
    return (x - lerp(48.0, 92.0, ph), 1040.0 - 300.0 * lerp(0.66, 0.96, ph))


pip.grip_w(HAUL0, HAUL1 + 1.0, "N", haul_hand, fade=0.2)
pip.grip_w(HAUL0, HAUL1 + 1.0, "F", lambda t: (haul_hand(t)[0] + 26.0, haul_hand(t)[1] + 28.0), fade=0.2)
pip.add(HAUL0, HAUL1 + 1.0, lambda t: {"lean": -12.0 - 4.0 * math.sin(2 * math.pi * (t - HAUL0) / 0.9)})
pip.look_w(T0, T_END, V.P(1.0, 2.0))
pip.expr(T0, "neutral")
pip.expr(T_HIT, "surprised")
pip.expr(T_SCARY, "worried")
pip.mark(T_SCARY + 0.1, "sweat", 1.4)
pip.expr(T_SMASH, "surprised")
pip.mark(T_SMASH + 0.1, "!", 1.0)
pip.expr(HAUL0, "determined")
pip.expr(T_NOBACK + 0.3, "tired")
pip.mark(T_NOBACK + 0.4, "sweat", 1.2)
pip.bake(t_end=T_END + 1.0)

flat = R.flat_pip_actor(seed=9.1)
flat.key(T0, POSES["stand"])
flat.key(T_HIT - 0.6, POSES["gasp"], hold=2.0)
flat.expr(T0, "neutral")
flat.expr(T_HIT - 0.7, "surprised")
flat.expr(T_VAN, "dizzy")
flat.bake(t_end=T_END + 1.0)


def draw_ZERO(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.4)
    M = M_of(t)
    d = R.det(M)
    R.grid(ctx, V, XR, YR, a, M=M, two_tone=False, fill=0.25, ghost=appear(t, CO0, 0.4))
    R.axes(ctx, V, XR, YR, 0.8 * a)
    # the line everything lands on: an event horizon that glows and pulls
    ha = appear(t, CO1 - 0.4, 0.6) * a
    if ha > 0.003:
        pul = 0.6 + 0.4 * math.sin(2 * math.pi * 1.2 * t)
        R.seg(ctx, V, (-2.3, -4.6), (3.2, 6.4), LILAC, 6.0 + 3 * pul, ha, 1.0)
        for k in range(14):                                  # particles streaming in towards the line
            ph = (t * 0.35 + k / 14.0) % 1.0
            side = 1 if k % 2 else -1
            s_ = -2.0 + 4.0 * ((k * 0.37) % 1.0)
            px, py = s_ + side * 2.2 * (1 - ph) * 0.89, 2 * s_ - side * 2.2 * (1 - ph) * 0.45
            R.dot(ctx, *V.P(px, py), 4, LILAC, ha * math.sin(math.pi * ph))
    # the coloured points of the plane
    for (x, y) in DOTS:
        q = R.apply(M, x, y)
        sx, sy = V.P(*q)
        if -50 < sx < W + 50 and -50 < sy < H + 50:
            R.dot(ctx, sx, sy, 7, dot_col(x, y), 0.85 * a * appear(t, T0 + 0.3 + 0.01 * (x + y), 0.4), 0.4)
    R.para(ctx, V, M, YEL, a, 0.22)
    R.draw_flat(ctx, V, flat, t, M, a)
    R.vector(ctx, V, R.apply(M, 1, 0), BLUE, a, 8.0)
    R.vector(ctx, V, R.apply(M, 0, 1), ORANGE, a, 8.0)
    # two points, one landing place
    if t > T_SMASH - 0.2:
        sa = vis(t, T_SMASH - 0.2, T_END, 0.3, 0.3) * a
        land = V.P(1.0, 2.0)
        for src, col, lab, dy in (((1.0, 0.0), RED, "(1, 0)", 0), ((0.0, 2.0), GREEN, "(0, 2)", 1)):
            p0 = V.P(*src)
            u = smooth(clamp((t - (T_SMASH + 0.2 * dy)) / 0.9))
            p = R.paint(col, 0.8 * sa, 3); p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
            c.drawLine(*p0, lerp(p0[0], land[0], u), lerp(p0[1], land[1], u), p)
            R.dot(ctx, *p0, 10, col, sa, hollow=True)
            kit.text(ctx, lab, p0[0] + (24 if dy == 0 else -24), p0[1] + 46 * (1 if dy == 0 else -0.6), 40, col, sa,
                     "l" if dy == 0 else "r", "disp_sb")
        R.dot(ctx, *land, 14, YEL, sa)
        R.word(ctx, "both land on (1, 2)", land[0] + 30, land[1] - 40, 42, YEL, t, T_LINE - 0.2, sa, "l")
    # no way back
    if t > T_NOBACK - 0.3:
        na = vis(t, T_NOBACK - 0.3, T_END, 0.3, 0.3) * a
        land = V.P(1.0, 2.0)
        for tgt in ((1.0, 0.0), (0.0, 2.0)):
            q = V.P(*tgt)
            u = smooth(clamp((t - (T_NOBACK - 0.2)) / 0.6))
            p = R.paint(WHITE, 0.7 * na, 3); p.setPathEffect(skia.DashPathEffect.Make([8, 10], -(t * 30) % 18))
            c.drawLine(*land, lerp(land[0], q[0], 0.55 * u), lerp(land[1], q[1], 0.55 * u), p)
            R.question(ctx, lerp(land[0], q[0], 0.62), lerp(land[1], q[1], 0.62) + 20, 70, t, T_NOBACK + 0.2, na)
    # the rope to Flat Pip
    if t > HAUL0 - 0.3:
        ra = vis(t, HAUL0 - 0.3, T_END, 0.2, 0.3) * a
        R.rope(ctx, pip.hand_w(t), V.P(*R.apply(M, 0.6, 0.6)), 30.0, a=ra)
    # ---- the panel
    if t > T0 + 0.5:
        col = YEL if abs(d) < 0.05 else WHITE
        kit.text(ctx, "det", 1600, 170, 48, DIM, a, "c", "disp_sb")
        kit.text(ctx, f"{d:.2f}" if abs(d) > 0.005 else "0", 1600, 300, 140, col, a, "c", "black", glow=0.3)
        R.matrix_tex(MS, 1600, 440, 56, WHITE, a * appear(t, CO0), ctx, cols=(BLUE, ORANGE))
    R.pop_chip(ctx, "area: gone", 1600, 590, 46, t, T_VAN, WHITE, YEL, a * vis(t, T_VAN, T_SMASH, 0.3, 0.3))
    R.pop_chip(ctx, "information: gone", 1600, 590, 46, t, T_COLL, WHITE, LILAC, a * vis(t, T_COLL, T_END, 0.3, 0.3))
    R.pop_chip(ctx, "no inverse", 1600, 680, 50, t, T_NOBACK + 0.3, WHITE, RED, a)
    pip.draw(c, t, alpha=a)
    R.chapter_band(ctx, t, T0, C("c1") - 0.05, "3", "The black hole of space")
