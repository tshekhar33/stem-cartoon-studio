"""HOOK (0:00-0:27). The cover's picture first (1/2 = 3, the orange double underline, the emerald badge); then Pip cuts
a cake in half: 0.5 on the left. On the right a dial scale with five marks: Pip puts the half on its plate, the needle
runs a full lap and stops on 3. "No camera tricks" and "÷ 0" are crossed out, the badge stamps on at "verified". The
scale's five marks light up (what arithmetic was hiding), and at "what rule has to break" the dial lifts off and
lands on the pond as a ring of five lily pads."""
import math

import skia

from film_base import *
import kit
import pond as R
from pond import WHITE, DIM, YEL, ORANGE, RED, CREAM, TEAL, EMERALD, POSES

T_OBJ, T_CUT, T_ZP5 = C("object"), C("cut"), C("zp5")
T_SCALE, T_THREE = C("scale"), C("three_units")
T_TRICKS, T_CHEATS, T_VER = C("tricks"), C("cheats"), C("verified")
T_SMALL, T_HIDE, T_RULE, T_B3 = C("smaller"), C("hiding"), C("rule"), C("becomes3")
T_END = C.end("h6") + 0.05 + 0.9

COVER0, COVER1 = 0.0, 1.0                 # the cover frame holds, then the equation moves up
CAKE = (560.0, 930.0, 95.0)               # the cake on the jetty
SCALE_X, SCALE_Y, SCALE_S = 1430.0, 965.0, 300.0
DROP0, DROP1 = T_SCALE + 1.15, T_SCALE + 1.45   # the half leaves Pip's hand and lands on the plate
LIFT0, LIFT1 = T_RULE - 0.1, T_B3 + 0.1         # the dial lifts off and lands on the pond
RING = R.RING5


def needle(t):
    return kf(t, [(DROP1, 0.0), (T_THREE - 0.35, 8.35), (T_THREE, 8.0)], smooth)


# ---- the host
pip = R.host(300.0, 960.0, 1000.0, -1.0, seed=3.1)
pip.key(-1.0, POSES["stand"])
pip.key(T_OBJ - 0.1, POSES["present"], hold=0.6)
pip.key(T_CUT - 0.45, POSES["hold_up"], hold=0.25)
pip.key(T_CUT - 0.02, POSES["lever_down"], hold=0.4)
pip.key(T_ZP5, POSES["point"], hold=1.0)
pip.turn(T_SCALE - 0.55, 1.0)
pip.key(T_SCALE - 0.3, POSES["carry"], hold=0.5)
t_arr = pip.walk(T_SCALE + 0.05, 1185.0, pace="brisk")
pip.key(DROP0 - 0.15, POSES["hold_up"], hold=0.3)
pip.key(T_THREE + 0.05, POSES["gasp"], hold=0.9)
pip.key(T_TRICKS - 0.2, POSES["present"], hold=0.9)
pip.key(T_CHEATS, POSES["shrug"], hold=0.9)
pip.key(T_VER - 0.1, POSES["point_up"], hold=1.0)
pip.key(T_SMALL, POSES["think"], hold=1.4)
pip.key(T_HIDE - 0.2, POSES["look_down"], hold=1.6)
pip.key(T_RULE, POSES["gasp"], hold=1.0)
pip.key(T_B3, POSES["cheer"], hold=0.6)
pip.look_w(-1.0, T_SCALE - 0.4, (CAKE[0], CAKE[1] - 40))
pip.look_w(T_SCALE - 0.4, T_RULE, (SCALE_X, SCALE_Y - 200))
pip.look_w(T_RULE, T_END, lambda t: lift_dial(t)[:2])
pip.expr(-1.0, "neutral")
pip.expr(T_OBJ, "happy")
pip.expr(T_CUT, "determined")
pip.expr(T_ZP5, "happy")
pip.expr(T_THREE, "surprised")
pip.mark(T_THREE + 0.05, "!", 1.0)
pip.expr(T_TRICKS, "grin")
pip.expr(T_SMALL, "think")
pip.expr(T_HIDE, "neutral")
pip.expr(T_RULE, "surprised")
pip.expr(T_B3, "grin")
pip.mark(T_B3 + 0.1, "spark", 1.0)
pip.bake(t_end=T_END + 1.0)


def lift_dial(t):
    """the dial's centre, radius and flatness (1 = round, 0.44 = lying on the pond) as it lifts off"""
    dcx, dcy, dr = SCALE_X, SCALE_Y - 0.92 * SCALE_S * 0.52, 0.36 * SCALE_S     # as pond.scale_prop draws it
    u = smoother(clamp((t - LIFT0) / (LIFT1 - LIFT0)))
    return (lerp(dcx, RING.cx, u), lerp(dcy, RING.cy, u) - 160 * math.sin(math.pi * u), lerp(dr, RING.rx, u),
            lerp(1.0, RING.ry / RING.rx, u), u)


def half_pos(t):
    """the right-hand half of the cake: on the jetty, in Pip's hand, then on the scale's plate"""
    if t < T_SCALE:
        return None
    hx_, hy_ = pip.hand_w(t)
    if t < DROP0:
        k = smooth(clamp((t - T_SCALE) / 0.35))
        x0 = CAKE[0] + CAKE[2] * 0.55
        return (lerp(x0, hx_, k), lerp(CAKE[1], hy_ + 30, k))
    plate = (SCALE_X, SCALE_Y - 0.92 * SCALE_S - 0.1 * SCALE_S - 0.02 * SCALE_S - 30)
    k = smooth(clamp((t - DROP0) / (DROP1 - DROP0)))
    return (lerp(hx_, plate[0], k), lerp(hy_ + 30, plate[1], k) - 50 * math.sin(math.pi * k))


def draw_HOOK(ctx, t):
    c = ctx.c
    a = vis(t, -1.0, T_END, 0.3, 0.45)
    # ---- the cover frame: 1/2 = 3 and the badge, then the equation moves up and shrinks
    mv = smoother(clamp((t - COVER1) / 0.8))
    ex, ey, es = lerp(960, 960, mv), lerp(600, 175, mv), lerp(330, 120, mv)
    ea = a * (1 - smooth(clamp((t - (T_ZP5 - 0.3)) / 0.4)))
    R.big_eq(ctx, ex, ey, es, "3", ea)
    if t < COVER1 + 0.6:
        R.badge(ctx, 330, 230, 74, t, -1.0, a * (1 - smooth(clamp((t - COVER1) / 0.4))))
    sa = a * smooth(clamp((t - (COVER1 + 0.2)) / 0.6))
    R.jetty(ctx, sa)
    # ---- the split: 0.5 on the left, 3 on the right
    if t > T_ZP5 - 0.3:
        la = vis(t, T_ZP5 - 0.3, LIFT0, 0.3, 0.4) * a
        R.eq_draw(ctx, "1/2 = 0.5", 520, 250, 120, WHITE, la)
        if t > T_THREE - 0.1:
            rx0, rx1 = R.big_eq(ctx, 1420, 250, 120, "3", la * appear(t, T_THREE - 0.1, 0.3),
                                underline=clamp((t - T_THREE) / 0.5))
        p = R.paint(DIM, 0.5 * la, 3)
        p.setPathEffect(skia.DashPathEffect.Make([14, 12], 0))
        c.drawLine(960, 140, 960, 860, p)
        if t > T_SMALL - 0.1:
            R.pop_chip(ctx, "1 → 0.5: smaller", 520, 360, 44, t, T_SMALL, WHITE, TEAL, la)
            R.pop_chip(ctx, "1 → 3: bigger?", 1420, 360, 44, t, T_SMALL + 0.4, WHITE, ORANGE, la)
    # ---- the cake, the knife
    if t > T_OBJ - 0.3:
        ca = a * appear(t, T_OBJ - 0.2, 0.35) * (1 - smooth(clamp((t - LIFT0) / 0.5)))
        split = smooth(clamp((t - T_CUT) / 0.5))
        R.cake(ctx, CAKE[0], CAKE[1] - 40, CAKE[2], split, ca, half_only="L" if t > T_SCALE else None)
        if T_OBJ + 0.3 < t < T_CUT + 0.9:
            hx_, hy_ = pip.hand_w(t)
            R.knife(ctx, hx_, hy_, 110, 160.0 if t < T_CUT else 120.0, a * vis(t, T_OBJ + 0.3, T_CUT + 0.9, 0.2, 0.3))
    # ---- the dial scale
    if t > T_SCALE - 0.6:
        sx = lerp(2150, SCALE_X, out_cubic(clamp((t - (T_SCALE - 0.6)) / 0.7)))
        lifted = t > LIFT0
        sca = a * (1 - smooth(clamp((t - LIFT1) / 0.4)))
        (px_, py_), (dcx, dcy, dr) = R.scale_prop(ctx, sx, SCALE_Y, SCALE_S, needle(t), 5, sca,
                                                  face_a=0.0 if lifted else 1.0, t=t)
        if T_HIDE - 0.1 < t < LIFT0 + 0.2:
            for k in range(5):
                th = math.radians(-90 + 72 * k)
                q = (dcx + dr * 0.62 * math.cos(th), dcy + dr * 0.62 * math.sin(th))
                R.dot(ctx, q[0], q[1] - 8, 26, YEL, a * appear(t, T_HIDE + 0.22 * k, 0.25) * 0.6, 1.0, hollow=True)
    hp = half_pos(t)
    if hp is not None:
        R.cake(ctx, hp[0] - CAKE[2] * 0.25, hp[1], CAKE[2] * 0.7, 0.0, a * (1 - smooth(clamp((t - LIFT0) / 0.4))),
               half_only="R")
    # ---- no tricks, no cheats
    if t > T_TRICKS - 0.3:
        na = vis(t, T_TRICKS - 0.3, T_VER - 0.3, 0.3, 0.4) * a
        R.camera_icon(ctx, 760, 600, 1.0, na * appear(t, T_TRICKS - 0.25, 0.3))
        R.crossout(ctx, 680, 660, 840, 540, t, T_TRICKS + 0.1, na)
        R.eq_draw(ctx, "÷ 0", 1160, 630, 110, WHITE, na * appear(t, T_CHEATS - 0.25, 0.3))
        R.crossout(ctx, 1080, 660, 1240, 540, t, T_CHEATS + 0.1, na)
    if t > T_VER - 0.05:
        R.badge(ctx, 960, 610, 78, t, T_VER, a * vis(t, T_VER - 0.05, T_SMALL - 0.4, 0.1, 0.4))
    # ---- what rule breaks: the dial lifts off and lands as the ring of pads
    if t > LIFT0:
        x, y, r_, flat, u = lift_dial(t)
        la = a
        if u < 0.98:
            c.save(); c.translate(x, y); c.scale(1.0, flat); c.translate(-x, -y)
            R.dial_face(ctx, x, y, r_, needle(t), 5, la * (1 - smooth(clamp((u - 0.75) / 0.25))), t)
            c.restore()
        if u > 0.6:
            pa = la * smooth(clamp((u - 0.6) / 0.4))
            pts = [(k, *RING.xy(k), 1.0) for k in range(5)]
            R.draw_ring(ctx, pts, t, pa, lit={3: 1.0}, scale_fn=RING.scale, ring=RING)
        R.eq_draw(ctx, "1 ÷ 2 = ?", 960, 190, 110, WHITE, la * appear(t, T_RULE, 0.4), cols={4: YEL})
    R.draw_pip(ctx, pip, t, a * appear(t, COVER1 + 0.1, 0.5))
