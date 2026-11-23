"""HOOK (0:00-0:36, Studio's hook version 1, "trig in reverse"). The cover frame first: Pip already holds the cyan bead
at height 0.5 and the magenta arc glows. The camera eases out; sine runs forward (an angle gives a height), then the
row flips and Pip lifts the bead to height 0.5: the beam meets the circle and the arc lights back down: the answer
is an arc. "TRIG IN REVERSE"; the bracket π/6 ≈ 0.524 = 30°; three promise cards; then Pip lets the bead rise past 1,
the arc grows to a quarter turn and the beam misses the circle (the screen's answer to h6)."""
import math

import skia

from film_base import *
import kit
import covers as K
import reverse as R
from reverse import CYAN, MAGENTA, WHITE, DIM, YEL, GREEN, ORANGE, TEAL, POSES

T_SINE, T_ANG1, T_HT1 = C.word_time("h1", "sine"), C.word_time("h1", "angle"), C.word_time("h1", "height")
T_INV, T_HAND, T_HT2, T_ANG2 = C("inverse"), C.word_time("h2", "hand"), C.word_time("h2", "height"), C("angle")
T_REV, T_ARC = C("reverse"), C("arc")
T_HALF, T_PI6, T_ABOUT, T_EXACT = C("half"), C("pi6"), C.word_time("h4", "about"), C.word_time("h4", "exactly")
T_PROM, T_RANGE, T_NAME, T_PI = C("promise"), C("range"), C("name"), C("pi")
T_Q, T_EXC, T_ONE = C("q"), C.word_time("h6", "exceeds"), C.word_time("h6", "one")
T_END = C("a1") - 2.5 + 0.9

U = R.Circ(1250.0, 520.0, 350.0)                 # the working frame
COVER = (1357.5, 570.0, 405.0 / 350.0)           # where the cover puts the same circle (1280-space x 1.5)
CAM0, CAM1 = 1.30, 2.55
T_ROW = CAM0 + 0.15
HALF = (U.cx, U.Y(0.5))
P30 = U.P(30)
RISE0, RISE1 = T_Q + 0.55, T_ONE + 0.25         # the bead rises past 1


def bead_rise(t):
    return kf(t, [(RISE0, 0.5), (RISE1, 1.25)], smoother)


T_MISS = next(RISE0 + i * 0.01 for i in range(1000) if bead_rise(RISE0 + i * 0.01) > 1.0)
PUSH0, PUSH1 = T_MISS + 0.1, T_MISS + 0.9                 # a push-in on Pip's reaction


# ---- Pip, inside the circle, left of the y-axis, standing on the x-axis
pip = R.pip(170.0, U.cx - 50.0, U.cy, 1.0, seed=2.3)
pip.key(-1.0, POSES["hold_up"])
pip.grip_w(-1.0, CAM0 + 0.05, "N", HALF)
pip.key(CAM0 + 0.55, POSES["hold_chest"], hold=3.0)
pip.key(T_HAND - 0.35, POSES["hold_up"])
pip.grip_w(T_HAND - 0.1, 11.0, "N", HALF)
pip.key(11.35, POSES["stand"])
pip.key(T_ARC - 0.1, POSES["point"], hold=1.0)
pip.key(T_HALF + 0.3, POSES["tap"], hold=0.4)
pip.key(T_PI6 + 0.1, POSES["point"], hold=0.9)
pip.key(T_ABOUT + 0.2, POSES["tap"], hold=0.3)
pip.key(T_EXACT + 0.6, POSES["cheer"], hold=0.5)
pip.key(T_EXACT + 1.6, POSES["stand"])
pip.turn(T_PROM + 0.5, -1.0)
pip.key(T_RANGE + 0.1, POSES["present"], hold=0.8)
pip.key(T_NAME - 0.2, POSES["stand"])
pip.key(T_NAME + 0.15, POSES["present"], hold=0.8)
pip.key(T_PI - 0.25, POSES["stand"])
pip.key(T_PI + 0.1, POSES["gasp"], hold=0.5)
pip.turn(T_Q + 0.1, 1.0)
pip.key(T_Q + 0.5, POSES["point_up"], hold=1.6)
pip.key(T_MISS + 0.25, POSES["shrug"], hold=1.2)
pip.look_w(-1.0, CAM0, P30)
pip.look_w(CAM0 + 0.4, T_INV, lambda t: U.P(30 * smooth(clamp((t - 1.9) / 0.6))) if t < T_HT1 else
           (P30[0], kf(t, [(T_HT1, P30[1]), (T_HT1 + 0.4, U.cy)])))
pip.look_w(T_INV + 0.2, T_HT2 + 0.6, HALF)
pip.look_w(T_HT2 + 0.6, T_PROM + 0.3, lambda t: U.P(15))
pip.look_w(T_PROM + 0.6, T_Q, lambda t: (420.0, 470.0 + 170.0 * (2 if t > T_PI - 0.3 else 1 if t > T_NAME - 0.3 else 0)))
pip.look_w(T_Q + 0.2, T_END, lambda t: (U.cx, U.Y(bead_rise(t))))
pip.expr(-1.0, "happy")
pip.expr(CAM0 + 0.4, "neutral")
pip.expr(T_HT1 + 0.1, "happy")
pip.expr(T_INV + 0.1, "think")
pip.expr(T_HAND - 0.3, "determined")
pip.expr(T_ANG2 + 0.05, "surprised")
pip.mark(T_ANG2 + 0.1, "!")
pip.expr(T_ANG2 + 1.0, "happy")
pip.expr(T_ARC, "grin")
pip.expr(T_PI6, "happy")
pip.expr(T_EXACT + 0.6, "grin")
pip.mark(T_EXACT + 0.7, "spark", 1.0)
pip.expr(T_PROM + 0.3, "think")
pip.expr(T_RANGE, "neutral")
pip.expr(T_PI + 0.05, "surprised")
pip.mark(T_PI + 0.1, "!")
pip.expr(T_Q + 0.3, "think")
pip.expr(T_MISS - 0.1, "surprised")
pip.expr(T_MISS + 0.5, "worried")
pip.mark(T_MISS + 0.15, "?", 1.6)
pip.mark(T_MISS + 0.6, "sweat", 1.2)
pip.bake(t_end=T_END + 1.0)


def bead(t):
    if t < 11.0:
        return pip.hand_w(t)
    if t < RISE0:
        return HALF
    return (U.cx, U.Y(bead_rise(t)))


def cam_k(t):
    return smoother(clamp((t - CAM0) / (CAM1 - CAM0)))


def row_chips(ctx, t, a):
    """sine forward (angle -> height), then flipped (height -> angle)"""
    if a <= 0.003:
        return
    y = 520.0
    xs = (170.0, 395.0, 620.0)
    f = smoother(clamp((t - T_INV) / 0.8))                       # the flip
    lab_a = 1.0 - smooth(clamp((t - T_INV) / 0.4))
    R.word(ctx, "sine: an angle gives a height", 395, 420, 34, DIM, t, T_ROW, a * lab_a)
    R.word(ctx, "inverse sine: a height gives the angle", 395, 420, 34, YEL, t, T_INV + 0.3, a * (1 - lab_a))
    # arrows
    for x0 in (xs[0] + 70, xs[1] + 75):
        k = appear(t, T_ANG1 if x0 < 300 else T_HT1 - 0.15)
        if k > 0:
            ctx.c.drawLine(x0, y - 14, x0 + 48 * k, y - 14, R.paint(WHITE, 0.8 * a * k, 4))
            hd = skia.Path(); hd.moveTo(x0 + 56 * k, y - 14); hd.lineTo(x0 + 42 * k, y - 24); hd.lineTo(x0 + 42 * k, y - 4)
            hd.close(); ctx.c.drawPath(hd, R.paint(WHITE, 0.8 * a * k))
    # the angle chip travels over the top, the height chip under, when the row flips
    xa = lerp(xs[0], xs[2], f); ya = y - 120 * math.sin(math.pi * f)
    xh = lerp(xs[2], xs[0], f); yh = y + 120 * math.sin(math.pi * f)
    ba = R.lerp_col(WHITE, MAGENTA, f)
    bh = CYAN if f > 0.5 else YEL
    R.pop_chip(ctx, "30°", xa, ya, 52, t, T_ANG1, WHITE, ba, a)
    R.pop_chip(ctx, "0.5", xh, yh, 52, t, T_HT1, WHITE, bh, a)
    if t > T_ROW:
        node = R.inv("sin", None, mark=YEL) if f > 0.5 else R.r("sin")
        R.mbox(ctx, node, xs[1], y, 56, WHITE, YEL if f > 0.5 else DIM, t, T_ROW, a)
        if 0.35 < f < 0.95:
            kit.ring(ctx, xs[1], y - 20, t, T_INV + 0.35, YEL, 20, 140, 0.6)


def promise_card(ctx, t, t0, y, kind, line, a):
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0, 0.38)
    c = ctx.c
    x0, x1 = 90.0, 840.0
    xf = R.xform(ctx, 440, y, sc); xf.__enter__()
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y - 66, x1, y + 66), 22, 22)
    c.drawRRect(rr, R.paint(R.INK0, 0.88 * a * al)); c.drawRRect(rr, R.paint(WHITE, 0.35 * a * al, 2.5))
    mini = R.Circ(165.0, y, 46.0)
    if kind == "range":
        R.circle(ctx, mini, a * al * 0.5, 3)
        R.arc(ctx, mini, -90, 90, GREEN, 8, a * al)
        R.dot(ctx, *mini.P(90), 6, GREEN, a * al); R.dot(ctx, *mini.P(-90), 6, GREEN, a * al)
    elif kind == "name":
        R.circle(ctx, mini, a * al * 0.5, 3)
        R.arc(ctx, mini, 0, 30 + 25 * math.sin(2 * math.pi * 0.4 * (t - t0)) ** 2, MAGENTA, 9, a * al)
    else:
        R.big(ctx, "π", 165, y + 30, 92, MAGENTA, a * al, "c", glow=0.5)
    kit.text(ctx, line, 240, y + 14, 38, WHITE, a * al, "l", "disp_sb")
    xf.__exit__()


def draw_HOOK(ctx, t):
    c = ctx.c
    k = cam_k(t)
    sx, sy, z = lerp(COVER[0], U.cx, k), lerp(COVER[1], U.cy, k), lerp(COVER[2], 1.0, k)
    pk = smoother(clamp((t - PUSH0) / (PUSH1 - PUSH0)))
    fx, fy = lerp(U.cx, 1330.0, pk), lerp(U.cy, 300.0, pk)
    sx, sy, z = lerp(sx, 1160.0, pk), lerp(sy, 470.0, pk), lerp(z, 1.5, pk)
    # ------------------------------------------------------------------ the stage (world = U)
    with kit.cam(ctx, fx, fy, sx, sy, z):
        R.axes(ctx, U, 1.0, 62.0)
        rg = vis(t, T_RANGE - 0.1, T_RANGE + 2.6, 0.3, 0.5)
        R.circle(ctx, U, 1.0)
        if rg > 0.003:                                               # card 1 on the circle: the right half
            R.arc(ctx, U, -90, 90, GREEN, 12, rg)
            R.text(ctx, "90°", U.cx + 18, U.Y(1) - 22, 36, GREEN, rg, "l", "disp_sb")
            R.text(ctx, "−90°", U.cx + 18, U.Y(-1) + 50, 36, GREEN, rg, "l", "disp_sb")
        if t > T_PI - 0.05:                                          # card 3: a glow runs round the whole circle
            u = clamp((t - T_PI) / 1.1)
            if u < 1:
                R.arc(ctx, U, 360 * u - 50, 360 * u, MAGENTA, 12, math.sin(math.pi * u))
        # the cover's picture, which then resets
        ca = 1.0 - smooth(clamp((t - CAM0) / 0.55))
        if ca > 0.003:
            R.sector(ctx, U, 0, 30, MAGENTA, 0.16 * ca)
            R.beam(ctx, HALF, (P30[0] - 4, P30[1]), t, CYAN, ca, 9)
            R.arc(ctx, U, 0, 30, MAGENTA, 22, ca, 0.8)
            R.dot(ctx, *U.P(0), 9, MAGENTA, ca); R.dot(ctx, *P30, 15, MAGENTA, ca)
            R.glow_line(ctx, (U.cx, U.cy), P30, WHITE, 0.45 * ca, 2.5, 0)
            K.text(c, "0.5", U.cx + 18, HALF[1] - 26, "black", 50, (0xF4, 0xF6, 0xFA), "l", a=ca, outline=6.0,
                   shadow=True)
        # h1: sine forward: the angle sweeps, the height drops
        fa = vis(t, 1.85, T_INV + 0.7, 0.2, 0.5)
        if fa > 0.003:
            u = smooth(clamp((t - 1.9) / 0.6))
            R.glow_line(ctx, (U.cx, U.cy), U.P(30 * u), WHITE, 0.5 * fa, 2.5, 0)
            R.arc(ctx, U, 0, 30 * u, WHITE, 12, fa, 0.4)
            R.angle_mark(ctx, U, 0, 30 * u, 70, WHITE, fa, 3)
            R.text(ctx, "30°", U.P(15, 0.31)[0], U.P(15, 0.31)[1] + 12, 32, WHITE, fa * u, "l", "disp_sb")
            hu = smooth(clamp((t - T_HT1) / 0.4))
            if hu > 0:
                R.glow_line(ctx, P30, (P30[0], lerp(P30[1], U.cy, hu)), YEL, fa, 7, 0.5)
                R.dot(ctx, *P30, 10, WHITE, fa)
                R.text(ctx, "height 0.5", U.cx + U.r + 18, (P30[1] + U.cy) / 2 + 2, 36, YEL, fa * hu, "l", "disp_sb")
        # h2 onwards: the bead's beam meets the circle; the arc lights back down to (1, 0)
        ba = vis(t, T_HT2 - 0.05, RISE0 + 0.1, 0.15, 0.25)
        if ba > 0.003:
            u = smooth(clamp((t - T_HT2) / 0.45))
            R.beam(ctx, HALF, R.grow(HALF, (P30[0] - 4, P30[1]), u), t, CYAN, ba, 9)
            au = smooth(clamp((t - T_ANG2) / 0.6))
            if au > 0:
                R.sector(ctx, U, 30 - 30 * au, 30, MAGENTA, 0.14 * ba)
                R.arc(ctx, U, 30 - 30 * au, 30, MAGENTA, 20, ba, 0.8)
                R.arc_pulse(ctx, U, 0, 30, t, WHITE, ba * au, 20, 0.55)
            if u > 0.95:
                R.dot(ctx, *P30, 15, MAGENTA, ba)
            if au > 0.98:
                R.dot(ctx, *U.P(0), 9, MAGENTA, ba)
            if t > T_ARC - 0.2:                                      # the radius is 1
                ra = appear(t, T_ARC - 0.2, 0.5) * ba
                R.glow_line(ctx, (U.cx, U.cy), P30, WHITE, 0.55 * ra, 3, 0)
                mid = U.P(30, 0.5)
                R.text(ctx, "1", mid[0] - 6, mid[1] - 14, 36, WHITE, ra, "c", "disp_sb")
                g = math.exp(-max(0.0, t - T_ARC) * 2.2) * (t > T_ARC)
                if g > 0.01:
                    R.arc(ctx, U, 0, 30, WHITE, 30, 0.6 * g * ba, 1.0)
            # h4: the bracket and the numbers
            if t > T_PI6 - 0.1:
                pa = appear(t, T_PI6 - 0.1, 0.5) * ba
                R.arc(ctx, U, 0, 30 * pa, MAGENTA, 3.5, pa, 0.3, 1.14)
                for d in (0, 30):
                    if pa > 0.9:
                        R.glow_line(ctx, U.P(d, 1.10), U.P(d, 1.18), MAGENTA, pa, 3.5, 0.3)
                lx, ly = U.P(15, 1.27)
                R.word(ctx, "π/6", lx + 8, ly + 14, 68, MAGENTA, t, T_PI6, ba, "l", "black", 0.4)
                R.word(ctx, "≈ 0.524", lx + 14, ly + 66, 40, WHITE, t, T_ABOUT + 0.2, ba, "l")
            if t > T_EXACT + 0.6:
                ea = appear(t, T_EXACT + 0.6) * ba
                R.angle_mark(ctx, U, 0, 30, 80, YEL, ea, 4)
                R.word(ctx, "30°", U.P(15, 0.36)[0], U.P(15, 0.36)[1] + 14, 40, YEL, t, T_EXACT + 0.6, ba, "l")
        # h6: the bead rises; the arc grows to a quarter turn; past 1 the beam misses the circle
        if t > RISE0 - 0.05:
            h = bead_rise(t)
            b = (U.cx, U.Y(h))
            if h <= 1.0:
                ang = math.degrees(math.asin(h))
                hit = U.P(ang)
                R.beam(ctx, b, (hit[0] - 4, hit[1]), t, CYAN, 1.0, 9)
                R.arc(ctx, U, 0, ang, MAGENTA, 20, 1.0, 0.8)
                R.dot(ctx, *hit, 15, MAGENTA)
                R.text(ctx, f"{h:.2f}", b[0] - 30, b[1] + 14, 40, CYAN, 1.0, "r", "disp_sb")
            else:
                fl = 0.55 + 0.45 * math.sin(2 * math.pi * 6.0 * t)
                R.beam(ctx, b, (U.cx + 640, b[1]), t, CYAN, fl, 9)
                R.arc(ctx, U, 0, 90, MAGENTA, 20, max(0.0, 1 - (h - 1) / 0.08) * 1.0, 0.8)
                R.text(ctx, f"{h:.2f}", b[0] - 30, b[1] + 14, 40, CYAN, 1.0, "r", "disp_sb")
                R.question(ctx, U.cx + 470, b[1] + 170, 120, t, T_MISS + 0.05)
        pip.draw(c, t)
        R.prop_bead(ctx, *bead(t), CYAN, 1.0, 15.0, t)
    # ------------------------------------------------------------------ the cover headline, leaving
    ha = 1.0 - smooth(clamp((t - CAM0) / 0.6))
    if ha > 0.003:
        dx = -260.0 * smooth(clamp((t - CAM0) / 0.6))
        c.save(); c.translate(dx, 0); c.scale(1.5, 1.5)
        x = 40.0
        _, x1 = K.text(c, "TRIG IN", x, 500, "black", 120, (0xF4, 0xF6, 0xFA), sx=0.84, outline=14.4, shadow=True, a=ha)
        K.text(c, "REVERSE", 34, 660, "black", 168, (0x00, 0xE5, 0xFF), sx=0.84, outline=20.2, shadow=True, a=ha)
        c.restore()
    # ------------------------------------------------------------------ the left panel
    ra = vis(t, T_ROW, T_PROM - 0.1, 0.3, 0.45)
    row_chips(ctx, t, ra)
    if t > T_REV - 0.1:
        ta = vis(t, T_REV - 0.1, T_Q + 0.2, 0.35, 0.45)
        u = appear(t, T_REV - 0.1, 0.45)
        R.big(ctx, "TRIG IN", 92 - 40 * (1 - u), 190, 112, WHITE, ta * u)
        R.big(ctx, "REVERSE", 92 - 60 * (1 - u), 312, 112, CYAN, ta * appear(t, T_REV + 0.6, 0.45), glow=0.3)
    if t > T_PI6 - 0.2:
        fa = vis(t, T_PI6 - 0.2, T_PROM - 0.1, 0.3, 0.45)
        node = R.Row(R.inv("sin", "(0.5)"), R.op("="), R.r("π/6", MAGENTA),
                     R.r(" ≈ 0.524", a=lambda tt: appear(tt, T_ABOUT + 0.2)),
                     R.r(" = 30°", rgb=YEL, a=lambda tt: appear(tt, T_EXACT + 0.6)))
        R.mbox(ctx, node, 92, 745, 54, WHITE, MAGENTA, t, T_PI6 - 0.2, fa, "l")
    pa = vis(t, T_PROM, T_END, 0.3, 0.4) * (1.0 - 0.6 * smooth(clamp((t - T_Q) / 0.5)))
    promise_card(ctx, t, T_RANGE, 470.0, "range", "answers only from −90° to 90°", pa)
    promise_card(ctx, t, T_NAME, 640.0, "name", "why we call it arc-sine", pa)
    promise_card(ctx, t, T_PI, 810.0, "pi", "how it calculates π", pa)
    if t > T_MISS + 0.2:
        qa = vis(t, T_MISS + 0.2, T_END, 0.3, 0.3)
        R.pop_chip(ctx, "above 1, the beam misses the circle", 470, 200, 42, t, T_MISS + 0.2, WHITE, ORANGE, qa)
        R.word(ctx, "no angle has a sine above 1", 470, 280, 36, DIM, t, T_MISS + 0.6, qa)
