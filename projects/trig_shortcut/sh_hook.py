"""HOOK (0:00-0:37): the cover as the first frame (headline, trig table, neon circle); Pip slams the red X ("You never
had to"); the one line: angles over √0 … √4, all over two, simplified to every sine, read backwards for every cosine;
the uneven angle steps paced by Pip against the even count; the question in close-up; the promise."""
import math

from film_base import *
import kit
import hk
import fair
import board as B
from board import T, Row, Frac, Sp, v, r, op, mdraw, fn, TH, Sqrt, YEL, CYAN, LIME, RED, WHITE, AMBER
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


# ---- layout: the cover scaled to 1920x1080
TAB0 = (51.0, 252.0, 840.0, 780.0)               # the table as on the cover
TAB1 = (40.0, 26.0, 360.0, 300.0)                # the small crossed table, top left
CIRC0 = ((1432.0, 668.0), 327.0)
XS = [480.0 + 240.0 * i for i in range(5)]       # the line's columns
Y_ANG, Y_NUM, Y_COS = 330.0, 500.0, 680.0
GROUND = 960.0
PIP_H = 210.0
XPROP = [480.0 + a / 90.0 * 960.0 for a in B.ANGLES]   # the angles placed in proportion (uneven steps)

T_CROSS = C("cross")
T_LINE = C("line")
ANG_T = [C("ang") + 0.6 + 0.22 * i for i in range(5)]
_r0, _r1 = wt("h3", "square"), wt("h3", "four") + 0.2
ROOT_T = [lerp(_r0, _r1, i / 4) for i in range(5)]
T_BAR = C("over2")
T_SIMP = C("simp") + 0.25
T_REV = C("rev")
T_STEPS = C("steps")
GAP_T = [wt("h6", "thirty"), wt("h6", "fifteen"), wt("h6", "fifteen", 1), wt("h6", "thirty", 1)]
T_COUNT = C("count")
T_Q = C("q")
T_PROM = C("promise")

# ---- Pip
pip = hk.pip_at(PIP_H, 930.0, GROUND, -1.0)
pip.key(-1.0, POSES["stand"])
WIND = P(sN=-30, eN=80, lean=-6, head=-12, sF=12, eF=30)
SLAM = P(sN=118, eN=8, lean=14, head=10, sF=-10, eF=20, hN=10, kN=14)
pip.key(T_CROSS - 0.55, WIND)
pip.key(T_CROSS, SLAM, hold=0.35)
pip.key(T_CROSS + 0.9, POSES["stand"])
pip.look(0.3, T_CROSS + 0.6, (500.0, 640.0))
t_left = pip.walk(T_LINE + 0.3, 300.0, pace="brisk")
pip.turn(t_left + 0.05, 1.0)
TOSS = P(sN=135, eN=20, head=-22, lean=-4, sF=10, eF=30)
for k, tt in enumerate(ROOT_T):
    pip.key(tt - 0.22, WIND)
    pip.key(tt, TOSS, hold=0.05)
pip.key(T_BAR - 0.1, POSES["point"], hold=0.6)
pip.key(T_BAR + 0.9, POSES["stand"])
pip.look(ANG_T[0] - 0.4, T_BAR + 1.0, lambda t: (XS[min(4, int(clamp((t - ROOT_T[0]) / 0.45, 0, 4)))], Y_NUM - 40))
t_right = pip.walk(T_BAR + 1.1, 1640.0, pace="brisk")
pip.turn(t_right + 0.05, -1.0)
pip.key(T_SIMP + 0.6, POSES["point"], hold=0.8)
pip.key(T_SIMP + 1.8, POSES["stand"])
t_back = pip.walk(T_REV + 0.05, 300.0, pace="scurry")
pip.turn(t_back + 0.1, 1.0)
# pace the uneven steps: long, short, short, long
pip.walk(T_STEPS - 0.9, XPROP[0], pace="walk")
for k, tt in enumerate(GAP_T):
    pip.walk(tt - 0.15, XPROP[k + 1], pace="brisk" if k in (0, 3) else "stroll")
HOP0 = T_COUNT + 0.15
HOPS = [HOP0 + 0.42 * i for i in range(5)]


def _hops(t):
    for h in HOPS:
        if h <= t < h + 0.36:
            u = (t - h) / 0.36
            return (0.0, -46 * 4 * u * (1 - u))
    return (0.0, 0.0)


pip.offset(HOPS[0], HOPS[-1] + 0.4, _hops)
pip.turn(T_Q - 0.4, -1.0)
pip.key(T_Q + 0.2, POSES["shrug"], hold=1.0)
pip.key(T_Q + 1.6, POSES["stand"])
pip.walk(T_PROM + 0.4, 960.0, pace="walk")
pip.look(T_PROM + 0.5, T_PROM + 4.0, (960.0, 520.0))
pip.bake(t_end=C("s1") + 1.0)


def draw_HOOK(ctx, t):
    c = ctx.c
    # camera: a slow push on the cover, a jolt on the X, a close-up for the question
    shake = 0.0
    if T_CROSS <= t < T_CROSS + 0.5:
        shake = 7.0 * (1 - (t - T_CROSS) / 0.5) * math.sin(70 * (t - T_CROSS))
    hx_, hy_ = pip.joints(t)["head"]
    q = smoother(clamp((t - T_Q + 0.5) / 1.1)) * (1 - smoother(clamp((t - T_PROM + 0.6) / 1.2)))
    z = lerp(1.0 + 0.04 * smooth(clamp(t / 4.5)) * (1 - appear(t, T_LINE, 0.6)), 2.1, q)
    fx, fy = lerp(960.0, hx_ + 40, q), lerp(540.0, hy_ + 70, q)
    with kit.cam(ctx, fx + shake, fy, 960, 540, z):
        # ---- the cover: headline, table, circle
        ha = 1.0 - smooth(clamp((t - 1.8) / 0.6))
        if ha > 0:
            B.headline(ctx, [("NEVER", YEL), ("MEMORIZE", WHITE), ("TRIG", WHITE)], 51, 192 - 60 * smooth(clamp((t - 1.8) / 0.6)),
                       177, ha)
        mv = in_out_cubic(clamp((t - T_LINE) / 0.8))
        out = smooth(clamp((t - T_PROM - 0.3) / 0.8))
        tx, ty, tw, th = [lerp(a, b, mv) for a, b in zip(TAB0, TAB1)]
        tx -= 500 * out
        sin_hl = smooth(clamp((t - wt("h4", "sheet")) / 0.3))
        cos_hl = smooth(clamp((t - T_REV - 0.6) / 0.3))
        B.table(ctx, tx, ty, tw, th, a=lerp(1.0, 0.75, mv) * (1 - out),
                hl=[(LIME, sin_hl), (CYAN, cos_hl), None], size=lerp(52, 24, mv))
        xu = smoother(clamp((t - T_CROSS) / 0.4))
        B.red_x(ctx, tx + 0.06 * tw, ty + 0.06 * th, tx + 0.94 * tw, ty + 0.94 * th, xu, 1 - out, lerp(66, 26, mv))
        ca = 1.0 - smooth(clamp((t - T_LINE) / 0.5))
        if ca > 0:
            (cx, cy), rad = CIRC0
            cx += 700 * smooth(clamp((t - T_LINE) / 0.6))
            B.axes(ctx, (cx, cy), rad, ca, 1.18)
            B.ncircle(ctx, (cx, cy), rad, ca)
            pP = B.pt(50, (cx, cy), rad)
            B.legs(ctx, (cx, cy), pP, ca, size=50, rad=rad)
            B.radius_arrow(ctx, (cx, cy), pP, ca, size=50)
            B.dot(ctx, pP, YEL, ca)
        # ---- the one line (it rises to a banner on the promise)
        la = appear(t, T_LINE + 0.3, 0.4)
        bu = in_out_cubic(clamp((t - T_PROM - 0.2) / 1.0))
        with kit.cam(ctx, 960.0, 480.0, 960.0, lerp(480.0, 175.0, bu), lerp(1.0, 0.58, bu)):
            draw_line(ctx, t, la)
        # the promise: the circle grows under the banner
        ph = smooth(clamp((t - T_PROM - 0.6) / 1.2))
        if ph > 0:
            B.ncircle(ctx, (960.0, 650.0), 250.0, 0.7 * ph, ph)
        pip.draw(c, t)
        B.marker(ctx, pip.hand(t, "N"), 1.0, ang=-1.9 if t < T_CROSS + 0.4 else -0.9)
        hx2, hy2 = pip.joints(t)["head"]
        fair.mark(ctx, "?", hx2, hy2 - 60, t, T_Q + 0.2, YEL, hold=1.8, size=80)


def draw_line(ctx, t, la):
    c = ctx.c
    if la <= 0.003:
        return
    prop = in_out_cubic(clamp((t - T_STEPS - 0.1) / 0.7)) * (1 - in_out_cubic(clamp((t - T_PROM - 0.2) / 0.6)))
    ang_x = [lerp(a, b, prop) for a, b in zip(XS, XPROP)]
    val_u = smoother(clamp((t - T_SIMP) / 0.6)) * (1 - smoother(clamp((t - T_STEPS + 0.6) / 0.5)))
    rts = ROOT_T if t < T_STEPS else None
    B.cheat_line(ctx, XS, Y_ANG, Y_NUM, t, la, rts, T_BAR, 84, LIME, ang_t=ANG_T, ang_x=ang_x,
                 vals=B.SIN, val_u=val_u)
    # flight of each root from Pip's hand
    for i, tt in enumerate(ROOT_T):
        if tt - 0.32 < t < tt:
            u = clamp((t - tt + 0.32) / 0.32)
            h0 = pip.hand(tt - 0.32, "N")
            x = lerp(h0[0], XS[i], u); y = lerp(h0[1], Y_NUM - 30, u) - 120 * 4 * u * (1 - u)
            mdraw(ctx, Sqrt(str(i)), x, y, 54, LIME, 0.9, "c")
    # gaps between the angles while they sit in proportion
    if prop > 0.02:
        for k in range(4):
            ga = prop * appear(t, GAP_T[k] - 0.05, 0.25)
            x0, x1 = ang_x[k] + 6, ang_x[k + 1] - 6
            y = Y_ANG + 34
            c.drawLine(x0, y, x1, y, kit.paint(AMBER, ga, 3))
            for xx in (x0, x1):
                c.drawLine(xx, y - 10, xx, y + 10, kit.paint(AMBER, ga, 3))
            kit.text(ctx, ("30", "15", "15", "30")[k], (x0 + x1) / 2, y + 44, 40, AMBER, ga, "c", "disp_sb")
    # the even count while Pip hops: each radicand pulses yellow in turn
    for i in range(5):
        tt = HOPS[i]
        if tt <= t < tt + 0.9:
            u = (t - tt) / 0.9
            mdraw(ctx, Sqrt(str(i)), XS[i], Y_NUM, 84 * (1 + 0.22 * math.sin(math.pi * min(1, u * 2))), YEL,
                  la * (1 - u), "c")
            ctx.g.drawCircle(XS[i] + 20, Y_NUM - 28, 60, kit.paint(YEL, 0.5 * la * (1 - u)))
    # labels: sin row, cos row
    sa = la * smooth(clamp((t - wt("h4", "sine")) / 0.3)) * (1 - smooth(clamp((t - T_STEPS + 0.6) / 0.4)))
    if sa > 0:
        mdraw(ctx, Row(op("="), fn("sin")), XS[-1] + 120, Y_NUM + 14, 56, LIME, sa, "l")
    ru = smoother(clamp((t - T_REV - 0.1) / 0.9))
    ra = la * appear(t, T_REV - 0.05, 0.3) * (1 - smooth(clamp((t - T_STEPS + 0.6) / 0.4)))
    if ra > 0:
        for i in range(5):
            x = lerp(XS[i], XS[4 - i], ru)
            y = lerp(Y_NUM, Y_COS, smoother(clamp((t - T_REV) / 0.35))) - 90 * math.sin(math.pi * ru) * (1 if i % 2 else -1) * 0.4
            mdraw(ctx, B.VAL[B.SIN[i]](), x, y + 12, 76, CYAN, ra, "c")
        mdraw(ctx, Row(op("="), fn("cos")), XS[-1] + 120, Y_COS + 14, 56, CYAN, ra * smooth(clamp((ru - 0.8) / 0.2)), "l")
