"""HOOK (0:00-0:20, Studio's hook version 1, "The Physical Law Broken"). The cover's picture, live: the sheet in the
cover's perspective, the start shape [2 1; 0 2] (det 4) with Flat Pip printed in it, and the cover's headline, which
leaves at 1.3 s. Pip pulls a rope tied to the orange vector's tip: the vector slides down across the axis, the area
falls through 0 (Flat Pip squashed flat) and turns negative: the shape reappears below as its exact mirror image,
det [2 1; 0 −2] = −4, Flat Pip upside down. Its size is still 4; the sign is the flip. The start shape folds over the
axis onto it: "its own mirror reflection"."""
import math

import skia

from film_base import *
import kit
import covers as K
import sheet as R
from sheet import CYAN, BLUE, ORANGE, YEL, RED, WHITE, DIM, MINT, GREEN, POSES

T_DRAG, T_FLAT, T_ZERO = C("drag"), C("flat"), C.word_time("h1", "zero")
T_FLIPS, T_OUT = C("flips"), C.word_time("h2", "out")
T_NEG4, T_NONEG, T_MATRIX, T_MIRROR = C("neg4"), C("noneg"), C("matrix"), C("mirror")
T_END = C.end("h5") + 0.05 + 0.9

XR, YR = (-0.9, 4.3), (-2.6, 2.75)
V = R.HView([(XR[0], YR[1]), (XR[1], YR[1]), (XR[1], YR[0]), (XR[0], YR[0])],
            [(1102.5, 60.0), (1785.0, 142.5), (1902.0, 1057.5), (817.5, 1068.0)])     # the cover's view, x 1.5
HEAD_OUT0, HEAD_OUT1 = 1.15, 1.75


def jy(t):
    """the orange vector's tip: (1, y), dragged down across the axis"""
    return kf(t, [(T_DRAG + 0.15, 2.0), (T_ZERO + 0.05, 0.0), (T_OUT + 0.1, -2.0)], smooth)


def M_of(t):
    return (2.0, 1.0, 0.0, jy(t))


# ---- the host: pulls a rope tied to the orange tip, hand over hand
pip = R.host(340.0, 905.0, 1072.0, 1.0, seed=2.3)
pip.key(-1.0, POSES["stand"])
PULL0, PULL1 = T_DRAG - 0.1, T_OUT + 0.15
k_ = 0
tt = PULL0
while tt < PULL1:
    pip.key(tt, POSES["lever_up"] if k_ % 2 == 0 else POSES["lever_down"])
    tt += 0.42; k_ += 1
pip.key(PULL1 + 0.35, POSES["stand"])
pip.key(T_NEG4 + 0.1, POSES["gasp"], hold=0.9)
pip.key(T_NONEG + 0.6, POSES["shrug"], hold=1.0)
pip.key(T_MATRIX + 0.2, POSES["point"], hold=1.2)
pip.key(T_MIRROR + 0.2, POSES["present"], hold=0.8)


def pull_hand(t):
    x, _ = pip.root(t)
    ph = 0.5 + 0.5 * math.sin(2 * math.pi * (t - PULL0) / 0.84)
    return (x + lerp(48.0, 96.0, ph), 1072.0 - 340.0 * lerp(0.66, 0.98, ph))


pip.grip_w(PULL0, PULL1, "N", pull_hand, fade=0.2)
pip.grip_w(PULL0, PULL1, "F", lambda t: (pull_hand(t)[0] - 28.0, pull_hand(t)[1] + 30.0), fade=0.2)
pip.add(PULL0, PULL1, lambda t: {"lean": -10.0 - 4.0 * math.sin(2 * math.pi * (t - PULL0) / 0.84)})
pip.look_w(-1.0, PULL1, lambda t: V.P(1.0, jy(t)))
pip.look_w(PULL1, T_MATRIX, V.P(1.5, -1.0))
pip.look_w(T_MATRIX, T_END, (420.0, 700.0))
pip.expr(-1.0, "determined")
pip.expr(T_FLAT, "surprised")
pip.expr(T_FLIPS + 0.3, "grin")
pip.expr(T_NEG4, "surprised")
pip.mark(T_NEG4 + 0.1, "!", 1.0)
pip.expr(T_NONEG + 0.4, "think")
pip.mark(T_NONEG + 0.6, "?", 1.4)
pip.expr(T_MIRROR, "happy")
pip.bake(t_end=T_END + 1.0)

# ---- Flat Pip, printed on the sheet
flat = R.flat_pip_actor(seed=3.3)
flat.key(0.0, POSES["cheer"], hold=1.0)
flat.key(2.0, POSES["stand"])
flat.key(T_FLIPS + 0.8, POSES["shrug"], hold=1.0)
flat.key(T_NEG4, POSES["gasp"], hold=2.0)
flat.key(T_MIRROR, POSES["stand"])
flat.expr(0.0, "happy")
flat.expr(T_FLAT - 0.3, "surprised")
flat.expr(T_OUT, "dizzy")
flat.expr(T_NEG4 + 0.4, "worried")
flat.bake(t_end=T_END + 1.0)


def mirror_fold(t):
    """the start shape folds down over the axis onto the flipped shape (0 -> 1)"""
    return smoother(clamp((t - (T_MIRROR - 0.1)) / 1.0))


def draw_HOOK(ctx, t):
    c = ctx.c
    M = M_of(t)
    y = M[3]
    a = 1.0
    R.grid(ctx, V, XR, YR, a)
    R.axes(ctx, V, XR, YR, a)
    # the start shape, dashed, once the vector has crossed
    if y < 0:
        ga = smooth(clamp(-y / 0.5))
        R.para(ctx, V, (2.0, 1.0, 0.0, 2.0), CYAN, ga * 0.9, 0.08, dashed=True)
    pos = y >= 0
    R.para(ctx, V, M, YEL if pos else ORANGE, a, 0.20 if pos else 0.24)
    R.draw_flat(ctx, V, flat, t, M, 0.95)
    # the fold: the start shape turns over the axis and lands on the flipped one
    fu = mirror_fold(t)
    if 0.0 < fu < 1.0:
        Mg = (2.0, 1.0, 0.0, 2.0 * math.cos(math.pi * fu))
        R.para(ctx, V, Mg, WHITE, 0.8, 0.10, edge=WHITE, glow=CYAN, w=3.5)
        R.draw_flat(ctx, V, flat, t, Mg, 0.45)
    if t > T_MIRROR + 0.85:
        kit.ring(ctx, *V.P(1.5, -1.0), t, T_MIRROR + 0.9, CYAN, 40, 420, 0.9)
    # the mirror: the axis shimmers silver
    if t > T_MIRROR - 0.3:
        ma = vis(t, T_MIRROR - 0.3, T_END, 0.3, 0.3)
        u = (t * 0.6) % 1.0
        R.seg(ctx, V, (XR[0], 0), (XR[1], 0), (0.85, 0.92, 1.0), 6.0, 0.6 * ma, 0.8)
        R.seg(ctx, V, (lerp(XR[0], XR[1], u) - 0.4, 0), (lerp(XR[0], XR[1], u) + 0.4, 0), WHITE, 9.0, ma, 1.0)
    # the vectors and the rope
    R.vector(ctx, V, (2.0, 0.0), BLUE, a, 9.0)
    R.vector(ctx, V, (1.0, y), ORANGE, a, 9.0)
    tip = V.P(1.0, y)
    if PULL0 - 0.3 < t < PULL1 + 0.6:
        ra = vis(t, PULL0 - 0.3, PULL1 + 0.6, 0.2, 0.4)
        hnd = pip.hand_w(t)
        R.rope(ctx, hnd, tip, 40.0 * (1 - 0.5 * math.sin(2 * math.pi * (t - PULL0) / 0.84) ** 2), a=ra)
    R.dot(ctx, *tip, 11, ORANGE, a)
    # the flip arrow and −A
    if t > T_FLIPS - 0.1:
        u = smooth(clamp((t - (T_FLIPS - 0.1)) / 0.6))
        pts = [V.P(3.1 + 0.95 * math.sin(math.pi * s * u), 1.35 - 2.7 * s * u) for s in [i / 30 for i in range(31)]]
        pth = skia.Path(); pth.moveTo(*pts[0])
        for q in pts[1:]:
            pth.lineTo(*q)
        ctx.g.drawPath(pth, R.paint(RED, 0.6, 26))
        c.drawPath(pth, R.paint((0.54, 0.03, 0.08), 1.0, 17)); c.drawPath(pth, R.paint(RED, 1.0, 11))
        if u > 0.95:
            R.arrow_head(ctx, pts[-4], pts[-1], RED, 40)
    if t > T_NEG4 - 0.05:
        x_, y_ = V.P(1.55, -1.05)
        K.text(c, "−A", x_, y_ + 52, "black", 150, (0xDD, 0xF7, 0xE6), "c", a=appear(t, T_NEG4 - 0.05, 0.3),
               outline=14, shadow=True)
    # the cover's headline, leaving
    ha = 1.0 - smooth(clamp((t - HEAD_OUT0) / (HEAD_OUT1 - HEAD_OUT0)))
    if ha > 0.003:
        dx = -320.0 * smooth(clamp((t - HEAD_OUT0) / (HEAD_OUT1 - HEAD_OUT0)))
        c.save(); c.translate(dx, 0); c.scale(1.5, 1.5)
        K.text(c, "IT FLIPS", 36, 178, "black", 158, (0xF4, 0xF6, 0xFA), "l", sx=0.86, outline=17, shadow=True, a=ha)
        c.drawRect(skia.Rect.MakeLTRB(44, 214, 520, 388), R.paint(YEL, ha))
        K.text(c, "INSIDE", 58, 366, "black", 176, (0x06, 0x0A, 0x10), "l", sx=0.82, a=ha)
        K.text(c, "OUT", 40, 576, "black", 200, (0xFF, 0xE0, 0x1B), "l", sx=0.86, outline=20, shadow=True, a=ha)
        c.restore()
    # ---- the left panel: the signed area, the stamp, the size and the sign, the matrix
    la = vis(t, HEAD_OUT1 - 0.2, T_END, 0.3, 0.3)
    if la > 0.003:
        area = 2.0 * y
        col = WHITE if area > 0.05 else (YEL if area > -0.05 else RED)
        kit.text(ctx, "signed area", 90, 170, 44, DIM, la, "l", "disp_sb")
        kit.text(ctx, f"{area:+.1f}".replace("-", "−") if abs(area) > 0.05 else "0.0", 90, 330, 170, col, la, "l",
                 "black", glow=0.3)
    if t > T_NEG4 - 0.1:
        R.stamp(ctx, "det = −4", 420, 500, 82, t, T_NEG4, RED, la, -5.0)
    if t > T_NONEG - 0.1:
        R.pop_chip(ctx, "size 4, but the sign is −", 420, 640, 46, t, T_NONEG + 0.3, WHITE, ORANGE, la)
    if t > T_MATRIX - 0.2:
        R.matrix_tex((2, 1, 0, -2), 300, 820, 64, WHITE, la * appear(t, T_MATRIX - 0.2), ctx, cols=(BLUE, ORANGE))
        R.word(ctx, "a matrix", 560, 800, 44, DIM, t, T_MATRIX, la, "l")
        R.word(ctx, "turns space", 560, 860, 44, DIM, t, T_MATRIX + 0.5, la, "l")
    pip.draw(c, t)
