"""FLIP (the climax, 2:16-2:49, "Flipped through 3D"). The hook's start picture on a sheet in 3D: [2 1; 0 2], det +4,
Flat Pip upright. Pip turns a crank on the sheet's x-axis: the sheet turns over, a half-turn through the third
dimension (a rotation of space, det +1). Seen from the front again, its picture is the hook's flipped picture exactly:
the shape below the axis, Flat Pip upside down and mirrored, det −4. So the 2D mirror is a 3D half-turn. The formula
ad − bc is crossed out; two dials say what a determinant measures: how much space scales, and which way it faces
(with the screen's note: det = 0 means a dimension is lost)."""
import math

import skia

from film_base import *
import kit
import sheet as R
from sheet import CYAN, BLUE, ORANGE, YEL, RED, WHITE, DIM, MINT, GREEN, LILAC, POSES

T0 = C.end("c5") + 0.05
T_PAY, T_2D, T_FLIP, T_EXTRA = C("payoff"), C.word_time("c6", "two"), C("flipover"), C("extra")
T_NOF, T_MEAS, T_WHICH, T_FACING = C("noformula"), C.word_time("c10", "measure"), C.word_time("c10", "which"), C("facing")
T_END = C.end("c10") + 0.05 + 0.9

M0 = (2.0, 1.0, 0.0, 2.0)
XR, YR = (-1.0, 4.2), (-2.7, 2.9)
FL0, FL1 = T_FLIP - 0.4, T_FLIP + 2.0
SH0, SH1 = T_NOF - 1.4, T_NOF - 0.2                 # the sheet moves left to make room for the dials
CRANK = (1470.0, 690.0)


def phi(t):
    return 180.0 * smoother(clamp((t - FL0) / (FL1 - FL0)))


def view(t):
    k = smoother(clamp((t - SH0) / (SH1 - SH0)))
    return R.View(lerp(760.0, 470.0, k), lerp(560.0, 560.0, k), lerp(128.0, 92.0, k), tilt=18.0, yaw=-6.0, flip=phi(t))


# ---- the host turns the crank
pip = R.host(320.0, 1580.0, 1040.0, -1.0, seed=10.4)
pip.key(T0, POSES["stand"])
pip.key(T_PAY, POSES["present"], hold=1.0)
pip.walk(T_2D, 1560.0, pace="stroll")
pip.key(FL0 - 0.4, POSES["hold_chest"], hold=FL1 - FL0 + 0.4)


def handle(t):
    a = math.radians(-phi(t) * 2.0 + 90.0)                # the crank turns twice for the half-turn (geared)
    return (CRANK[0] + 52.0 * math.cos(a), CRANK[1] - 52.0 * math.sin(a))


pip.grip_w(FL0 - 0.3, FL1 + 0.2, "N", handle, fade=0.25)
pip.key(FL1 + 0.5, POSES["cheer"], hold=0.6)
pip.walk(SH1 - 0.8, 965.0, pace="brisk")
pip.turn(T_MEAS - 0.4, 1.0)
pip.key(T_MEAS + 0.2, POSES["point"], hold=1.2)
pip.key(T_WHICH, POSES["point_up"], hold=1.4)
pip.look_w(T0, FL0, lambda t: view(t).P(1.5, 1.0))
pip.look_w(FL0, FL1 + 0.8, lambda t: view(t).P(2.0, 0.0))
pip.look_w(FL1 + 0.8, T_NOF, (900.0, 300.0))
pip.look_w(T_MEAS, T_WHICH, (1180.0, 420.0))
pip.look_w(T_WHICH, T_END, (1640.0, 420.0))
pip.expr(T0, "neutral")
pip.expr(T_PAY, "happy")
pip.expr(FL0, "determined")
pip.expr(FL1, "surprised")
pip.mark(FL1 + 0.1, "!", 1.0)
pip.expr(T_EXTRA, "grin")
pip.mark(T_EXTRA + 0.3, "spark", 1.0)
pip.expr(T_NOF, "think")
pip.expr(T_MEAS, "happy")
pip.bake(t_end=T_END + 1.0)

flat = R.flat_pip_actor(seed=11.2)
flat.key(T0, POSES["stand"])
flat.key(FL0, POSES["gasp"], hold=FL1 - FL0)
flat.key(FL1 + 0.6, POSES["cheer"], hold=0.6)
flat.key(FL1 + 1.6, POSES["stand"])
flat.expr(T0, "happy")
flat.expr(FL0, "surprised")
flat.expr(FL1 + 0.4, "grin")
flat.bake(t_end=T_END + 1.0)


def draw_FLIP(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.4)
    V = view(t)
    ph = phi(t)
    edge_on = abs(math.cos(math.radians(ph))) < 0.06
    quad = R.sheet_quad(V, XR, YR)
    # the sheet: front, or its back once turned (the print shows through: it is the mirror image)
    back = V.facing() < 0
    c.drawPath(quad, R.paint((0.16, 0.22, 0.28) if not back else (0.28, 0.24, 0.20), 0.85 * a))
    c.drawPath(quad, R.paint(WHITE, 0.6 * a, 3))
    if not edge_on:
        R.grid(ctx, V, XR, YR, a, two_tone=False)
        R.axes(ctx, V, XR, YR, 0.8 * a)
        R.para(ctx, V, M0, YEL if not back else ORANGE, a, 0.22)
        R.draw_flat(ctx, V, flat, t, M0, a)
        R.vector(ctx, V, (2.0, 0.0), BLUE, a, 8.0)
        R.vector(ctx, V, (1.0, 2.0), ORANGE, a, 8.0)
    # the hinge: the sheet's x-axis glows while it turns, and the shaft to the crank
    ga = vis(t, FL0 - 0.6, FL1 + 0.6, 0.3, 0.4) * a * (1 - smoother(clamp((t - SH0) / 0.8)))
    if ga > 0.003:
        R.seg(ctx, V, (XR[0], 0), (XR[1], 0), (0.85, 0.92, 1.0), 7.0, ga, 1.0)
    ca = a * (1 - smoother(clamp((t - SH0) / 0.8)))
    if ca > 0.003:
        hp = V.P(XR[1], 0.0)
        c.drawLine(*hp, *CRANK, R.paint((0.6, 0.66, 0.72), ca, 9))
        c.drawLine(CRANK[0], CRANK[1], CRANK[0], 1040, R.paint((0.35, 0.4, 0.46), ca, 12))
        c.drawCircle(*CRANK, 52, R.paint((0.6, 0.66, 0.72), 0.6 * ca, 4))
        hx, hy = handle(t)
        c.drawLine(*CRANK, hx, hy, R.paint((0.75, 0.8, 0.86), ca, 8))
        c.drawCircle(hx, hy, 12, R.paint(RED, ca))
    # labels
    sa = vis(t, T_PAY - 0.2, SH0, 0.3, 0.4) * a
    if sa > 0.003:
        before = t < FL0 + (FL1 - FL0) / 2
        kit.text(ctx, "det = +4" if before else "det = −4", 1240, 200, 72, GREEN if before else RED, sa, "c", "black",
                 glow=0.3)
        R.pop_chip(ctx, "a 2D sheet: no imaginary realm", 1240, 300, 44, t, T_2D, WHITE, CYAN,
                   sa * vis(t, T_2D, FL0, 0.3, 0.3))
        if t > FL1 + 0.3:
            R.pop_chip(ctx, "the hook's mirror image", 1240, 300, 44, t, FL1 + 0.3, WHITE, CYAN, sa)
    if t > T_EXTRA - 0.2:
        ea = vis(t, T_EXTRA - 0.2, SH0 + 0.3, 0.3, 0.4) * a
        R.pop_chip(ctx, "a half-turn in 3D (det +1)  =  a mirror in 2D (det −1)", 960, 960 - 40, 44, t, T_EXTRA, WHITE,
                   LILAC, ea)
    if t > T_NOF - 0.3:
        fa = vis(t, T_NOF - 0.3, T_END, 0.3, 0.4) * a
        node = R.Row(R.v("ad"), R.op("−"), R.v("bc"))
        R.mlabel(ctx, node, 1400, 190, 80, WHITE, t, T_NOF - 0.2, fa)
        st = smooth(clamp((t - (T_NOF + 1.0)) / 0.4))
        if st > 0:
            c.drawLine(1260, 175, lerp(1260, 1540, st), lerp(175, 150, st), R.paint(RED, fa, 9))
        R.dial(ctx, 1160, 470, 125, kf(t, [(T_MEAS + 0.2, 0.0), (T_MEAS + 1.4, 0.5)], smooth),
               "how much space scales", "× 4", YEL, fa * appear(t, T_MEAS - 0.2), t)
        R.dial(ctx, 1640, 470, 125, kf(t, [(T_WHICH, 0.0), (T_WHICH + 1.0, 0.9)], smooth),
               "which way it faces", "flipped", RED, fa * appear(t, T_WHICH - 0.3), t)
        R.word(ctx, "det = 0: a dimension is lost", 1400, 790, 40, LILAC, t, T_FACING + 0.1, fa)
    pip.draw(c, t, alpha=a)
    R.chapter_band(ctx, t, T0, C("c6") - 0.05, "4", "Flipped through 3D")
