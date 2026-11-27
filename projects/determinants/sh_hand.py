"""HAND (chapter 2, 1:05-1:53, "The handedness trap"). Blue (2, 0.5) first, orange (1, 2) second: the sweep from blue to
orange turns counter-clockwise and det = +3.5. The sheet tilts into 3D: the right-hand rule's thumb points out of the
sheet, at you (Pip shows a thumbs-up fist). Blue is dragged across orange's line (reflected, to (−0.8, 1.9)): the
sweep turns clockwise, det = −3.5, the thumb points into the sheet, the fist turns over and Pip somersaults. Size 3.5
both times; the alarm bell rings for a left-handed world (Flat Pip mirrored). Then blue stops on orange's line:
det = 0, the bridge to chapter 3."""
import math

import skia

from film_base import *
import kit
import sheet as R
from sheet import CYAN, BLUE, ORANGE, YEL, RED, WHITE, DIM, MINT, GREEN, POSES

T0 = C.end("a9") + 0.05
T_ORDER, T_BLUE, T_ORANGE, T_CCW = C("order"), C("blue"), C("orange"), C("ccw")
T_POSROT, T_THUMB = C("posrot"), C("thumb")
T_CROSS, T_REV, T_UPSIDE = C("cross"), C("reverses"), C("upside")
T_FOOT, T_ALARM, T_LEFTY = C("footage"), C("alarm"), C("lefty")
T_INV, T_HALF, T_BOUND = C("inverts"), C("halfway"), C.word_time("o10", "boundary")
T_END = C.end("o10") + 0.05 + 0.9

XR, YR = (-2.6, 4.0), (-1.2, 3.5)
ORANGE_V = (1.0, 2.0)
BLUE_A, BLUE_B = (2.0, 0.5), (-0.8, 1.9)                    # blue, and blue reflected across orange's line
LEN = math.hypot(*BLUE_A)
ANG_A, ANG_B = math.degrees(math.atan2(0.5, 2.0)), math.degrees(math.atan2(1.9, -0.8))
ANG_O = math.degrees(math.atan2(2.0, 1.0))
TILT0, TILT1 = T_THUMB - 0.7, T_THUMB + 0.3
UNTILT0, UNTILT1 = T_INV - 0.3, T_INV + 0.8


def blue_ang(t):
    return kf(t, [(T_CROSS - 0.1, ANG_A), (T_REV + 0.3, ANG_B), (T_HALF - 0.2, ANG_B), (T_BOUND + 0.2, ANG_O)], smoother)


def blue(t):
    a = math.radians(blue_ang(t))
    return (LEN * math.cos(a), LEN * math.sin(a))


def M_of(t):
    b = blue(t)
    return (b[0], ORANGE_V[0], b[1], ORANGE_V[1])


def view(t):
    k = smoother(clamp((t - TILT0) / (TILT1 - TILT0))) * (1 - smoother(clamp((t - UNTILT0) / (UNTILT1 - UNTILT0))))
    return R.View(lerp(620.0, 680.0, k), lerp(880.0, 760.0, k), lerp(182.0, 180.0, k), tilt=52.0 * k, yaw=-18.0 * k)


# ---- the host
pip = R.host(300.0, 1760.0, 1040.0, -1.0, seed=6.2)
pip.key(T0, POSES["stand"])
pip.key(T_ORDER, POSES["point"], hold=0.6)
pip.key(T_BLUE - 0.05, POSES["point"], hold=0.3)
pip.key(T_ORANGE, POSES["point_up"], hold=0.6)
pip.key(T_POSROT, POSES["present"], hold=0.8)
pip.key(T_THUMB - 0.2, POSES["hold_up"], hold=4.0)
pip.key(T_CROSS + 1.4, POSES["hold_up"], hold=1.0)
pip.hop(T_UPSIDE - 0.25, h=150.0, dur=0.85, spin=1.0, land_pose="hold_up")
pip.key(T_FOOT, POSES["shrug"], hold=0.8)
pip.key(T_ALARM, POSES["ears"] if "ears" in POSES else POSES["gasp"], hold=1.2)
pip.key(T_LEFTY + 0.6, POSES["stand"])
pip.key(T_INV, POSES["present"], hold=1.0)
pip.key(T_HALF, POSES["point"], hold=1.5)
pip.look_w(T0, T_END, lambda t: view(t).P(1.0, 1.2))
pip.expr(T0, "neutral")
pip.expr(T_CCW, "happy")
pip.expr(T_THUMB, "grin")
pip.expr(T_CROSS, "determined")
pip.expr(T_REV, "surprised")
pip.mark(T_REV + 0.1, "!", 0.9)
pip.expr(T_UPSIDE - 0.3, "determined")
pip.expr(T_UPSIDE + 0.7, "dizzy")
pip.mark(T_UPSIDE + 0.65, "dizzy", 1.6)
pip.expr(T_FOOT, "think")
pip.expr(T_ALARM, "worried")
pip.mark(T_ALARM + 0.1, "sweat", 1.2)
pip.expr(T_INV, "neutral")
pip.expr(T_HALF, "think")
pip.mark(T_BOUND + 0.2, "?", 1.2)
pip.bake(t_end=T_END + 1.0)

flat = R.flat_pip_actor(seed=7.7)
flat.key(T0, POSES["stand"])
flat.key(T_CCW, POSES["cheer"], hold=0.8)
flat.key(T_CCW + 1.4, POSES["stand"])
flat.key(T_REV, POSES["gasp"], hold=2.0)
flat.key(T_LEFTY, POSES["shrug"], hold=1.0)
flat.expr(T0, "happy")
flat.expr(T_CROSS, "surprised")
flat.expr(T_REV + 0.6, "worried")
flat.bake(t_end=T_END + 1.0)


def sweep(ctx, V, t, a):
    """the curved sweep from blue to orange: counter-clockwise green while positive, clockwise red once crossed"""
    if a <= 0.003:
        return
    b = blue_ang(t)
    pos = b < ANG_O
    rr = 0.95
    n = 30
    pts = [V.P(rr * math.cos(math.radians(lerp(b, ANG_O, i / n))), rr * math.sin(math.radians(lerp(b, ANG_O, i / n))))
           for i in range(n + 1)]
    grow = smooth(clamp((t - (T_CCW - 0.3)) / 0.7))
    m = max(2, int((n + 1) * grow))
    pth = skia.Path(); pth.moveTo(*pts[0])
    for q in pts[1:m]:
        pth.lineTo(*q)
    col = GREEN if pos else RED
    ctx.g.drawPath(pth, R.paint(col, 0.6 * a, 18))
    ctx.c.drawPath(pth, R.paint(col, a, 7))
    if m >= n:
        R.arrow_head(ctx, pts[-3], pts[-1], col, 30, a)


def draw_HAND(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.4)
    V = view(t)
    M = M_of(t)
    d = R.det(M)
    R.grid(ctx, V, XR, YR, a, two_tone=False, fill=0.25)
    R.axes(ctx, V, XR, YR, 0.8 * a)
    R.para(ctx, V, M, YEL if d > 0 else ORANGE, a * appear(t, T_ORDER - 0.3), 0.22 if d > 0 else 0.26)
    R.draw_flat(ctx, V, flat, t, M, a * appear(t, T_ORDER - 0.3))
    sweep(ctx, V, t, a * appear(t, T_CCW - 0.3, 0.2))
    R.vector(ctx, V, blue(t), BLUE, a, 10.0, label="1st: blue" if t < T_CROSS else None, lsize=40)
    R.vector(ctx, V, ORANGE_V, ORANGE, a, 10.0, label="2nd: orange", lsize=40)
    # the thumb: out of the sheet while positive, into it once crossed
    ta = vis(t, T_THUMB - 0.4, UNTILT0 + 0.3, 0.3, 0.3) * a
    if ta > 0.003:
        z = kf(t, [(T_UPSIDE - 0.3, 1.7), (T_UPSIDE + 0.4, -1.7)], smoother)
        col = GREEN if z > 0 else RED
        p0, p1 = V.P(0, 0), V.p3(0, 0, z)
        ctx.g.drawLine(*p0, *p1, R.paint(col, 0.6 * ta, 22))
        c.drawLine(*p0, *p1, R.paint(col, ta, 9))
        R.arrow_head(ctx, V.p3(0, 0, z * 0.85), p1, col, 34, ta)
        kit.text(ctx, "thumb: out, at you" if z > 0 else "thumb: into the sheet", p1[0] + 24, p1[1] + 10, 40, col,
                 ta * abs(z) / 1.7, "l", "disp_sb")
    # the fist in Pip's raised hand
    fa = vis(t, T_THUMB - 0.1, T_FOOT, 0.3, 0.3) * a
    if fa > 0.003:
        hx, hy = pip.hand_w(t)
        rot = 180.0 * smoother(clamp((t - (T_UPSIDE - 0.2)) / 0.6))
        R.fist(ctx, hx, hy - 50, 90.0, rot, fa)
    # ---- the panel
    if t > T_CCW - 0.2:
        col = GREEN if d > 0.05 else (RED if d < -0.05 else YEL)
        kit.text(ctx, "det", 1350, 170, 48, DIM, a, "c", "disp_sb")
        kit.text(ctx, (f"{d:+.1f}".replace("-", "−") if abs(d) > 0.05 else "0.0"), 1350, 300, 140, col, a, "c", "black",
                 glow=0.3)
    R.pop_chip(ctx, "counter-clockwise: positive", 1350, 420, 44, t, T_POSROT, GREEN, GREEN,
               a * vis(t, T_POSROT, T_CROSS, 0.3, 0.3))
    R.pop_chip(ctx, "clockwise: negative", 1350, 420, 44, t, T_REV + 0.2, RED, RED, a * vis(t, T_REV + 0.2, T_INV, 0.3, 0.3))
    R.pop_chip(ctx, "size 3.5 both times", 1350, 520, 44, t, T_FOOT, WHITE, YEL, a * vis(t, T_FOOT, T_HALF, 0.3, 0.3))
    if t > T_ALARM - 0.1:
        R.bell(ctx, 1660, 160, 100, t, T_ALARM, a * vis(t, T_ALARM - 0.1, T_INV, 0.3, 0.3))
    R.pop_chip(ctx, "left-handed: det < 0", 1350, 620, 48, t, T_LEFTY, WHITE, RED, a * vis(t, T_LEFTY, T_HALF, 0.3, 0.3))
    R.pop_chip(ctx, "the sign flips, the size stays", 1350, 720, 44, t, T_INV, WHITE, CYAN,
               a * vis(t, T_INV, T_END, 0.3, 0.3))
    if t > T_BOUND:
        R.pop_chip(ctx, "on the line: det = 0", 1350, 820, 48, t, T_BOUND + 0.2, YEL, YEL, a)
    pip.draw(c, t, alpha=a)
    R.chapter_band(ctx, t, T0, C("o1") - 0.05, "2", "The handedness trap")
