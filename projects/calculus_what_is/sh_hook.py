"""HOOK (0:00-0:42): the speedometer's impossible claim, the freeze, 0 m in 0 s, the calculator's error against the
needle's 72, the odometer, and the promise. Also the railway world clock shared by NOENTRY and the CLOSE.

World model (FACT-CHECK.md): the train leaves at world time 0 with s = t^2/4 m, so at the frozen instant
(world time 40 s) it is 400 m out at 20 m/s = 72 km/h. The film's opening shows world times 34.2-40 s."""
import math
import random

import skia

from film_base import *
import kit
from kit import (paint, text, runs, card, underline, CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE, NAVY, NAVY_D, PIP,
                 COACH, RAIL_Y, ROOF_Y, WIRE_Y)
from mograph.stickrig3 import POSES, P

# ================================================================================================================
# world clock
T_FREEZE = C("freeze")
T_UNFREEZE = C.end("c2") + 0.15
XF_F, PXM = 1450.0, 40.0            # nose x at the freeze; pixels per metre
GROUND = 935.0
HUD_S, HUD_O, HUD_R = (1500.0, 178.0), (1748.0, 178.0), 100.0


def tw(t):
    if t < T_FREEZE:
        return 40.0 - (T_FREEZE - t)
    if t < T_UNFREEZE:
        return 40.0
    return 40.0 + (t - T_UNFREEZE)


def s_of(w):
    return w * w / 4.0 if w <= 40.0 else 400.0 + 20.0 * (w - 40.0)


def v_of(w):
    return w / 2.0 if w <= 40.0 else 20.0


def kmh(t):
    return 3.6 * v_of(tw(t))


def nose_w(w):
    return XF_F + PXM * (s_of(w) - 400.0)


def nose(t):
    return nose_w(tw(t))


def freeze_k(t):
    return smoother(clamp((t - T_FREEZE) / 0.45)) * (1.0 - smoother(clamp((t - T_UNFREEZE) / 0.9)))


def draw_world(ctx, t, a=1.0, sat_floor=0.22, train_a=1.0, extra=None):
    """The fixed trackside view; desaturates while frozen. extra(ctx) draws inside the world layer."""
    c = ctx.c
    f = freeze_k(t)
    sat = 1.0 - (1.0 - sat_floor) * f
    with kit.layer(ctx, a, kit.saturation_filter(sat) if sat < 0.995 else None):
        w = tw(t)
        kit.sky(c, 720, 0.13, 1.0, w)
        kit.catenary(c, 0.0, 1.0)
        kit.rails(c, 0.0, 1.0)
        xf = nose(t)
        if xf > -60 and train_a > 0:
            kit.train(ctx, xf, train_a, coaches=3)
            kit.sparks(ctx, w, nose_w, train_a, since=-1e9)
        kit.platform(c, 1.0, 760.0, edge_line=False)
        c.drawOval(skia.Rect.MakeLTRB(200, GROUND - 26, 1760, GROUND + 30), paint(CREAM, 0.035, blur=30))
        if extra:
            extra(ctx)


def draw_riding(ctx, t, a=1.0):
    """View from the cab before the reveal: masts and sleepers sweep past."""
    if a <= 0.003:
        return
    c = ctx.c
    with kit.layer(ctx, a):
        w = tw(t)
        ox = -PXM * s_of(w)
        kit.sky(c, 720, 0.13, 1.0, w)
        kit.catenary(c, (ox % 560.0) - 560.0, 1.0)
        kit.rails(c, ox, 1.0, y=760)
        c.drawRect(skia.Rect(-400, 790, W + 400, H + 400), paint(NAVY_D, 1.0))
        for k in range(-2, 30):                                     # trackside markers streaming past
            x = ((ox * 1.6) % 180.0) + k * 180.0
            c.drawLine(x, 800, x - 60, 860, paint(CREAM, 0.07, 3))
        # cab frame and dashboard
        frame = skia.Path()
        frame.addRect(skia.Rect(-400, -400, W + 400, H + 400))
        win = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(70, 60, W - 70, 690), 60, 60)
        frame.addRRect(win, skia.PathDirection.kCCW)
        frame.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(frame, paint(COACH, 1.0))
        c.drawRRect(win, paint(CREAM, 0.5, 3))
        sh = skia.GradientShader.MakeLinear([(0, 690), (0, H)], [skia.Color4f(*kit.hx("#22324D"), 1),
                                                                 skia.Color4f(*NAVY_D, 1)])
        c.drawRect(skia.Rect(-400, 700, W + 400, H + 400), skia.Paint(Shader=sh))
        c.drawLine(-400, 700, W + 400, 700, paint(CREAM, 0.35, 2))


# ================================================================================================================
# Pip (rig v3, H 232)
pip = kit.make_pip(232.0, 700.0, GROUND, -1.0)
pip.key(0.0, POSES["stand"])
T_PASS = next(T_FREEZE - (40.0 - w / 100.0) for w in range(3000, 4001) if nose_w(w / 100.0) >= 700.0)
pip.look(3.5, T_FREEZE + 0.2, lambda t: (nose(t) + 30.0, 560.0))
pip.turn(T_PASS - 0.05, 1.0)
pip.key(T_FREEZE + 0.5, POSES["stand"])
SPARK_PT = (XF_F - 560.0, 230.0)
pip.look(T_FREEZE + 0.5, C("calculus") - 0.2, SPARK_PT)
pip.key(T_FREEZE + 1.0, POSES["look_up"], hold=0.7)
pip.key(C("calculus") - 0.1, POSES["think"], hold=0.9)
pip.key(C("h3") + 0.05, POSES["stand"])
t_arr = pip.walk(C("h3") + 0.05, 1330.0, pace="walk")
NOSE_PT = (XF_F - 6.0, 640.0)
pip.key(max(t_arr + 0.15, C("nodist") + 0.1), POSES["point"], hold=0.7)
pip.look(t_arr, C("notime") - 0.1, NOSE_PT)
WATCH = (1215.0, 545.0)
pip.key(C("notime") + 0.2, POSES["look_up"], hold=1.0)
pip.look(C("notime"), C("dist") - 0.3, WATCH)
pip.turn(C("dist") - 0.2, -1.0)
pip.key(C("dist") + 0.1, POSES["stand"])
FORMULA_PT = (420.0, 230.0)
pip.look(C("dist"), C("needle") - 0.3, FORMULA_PT)
pip.key(C("calc") + 0.2, POSES["hands_hips"], hold=1.2)
pip.turn(C("needle") - 0.25, 1.0)
pip.key(C("needle") + 0.1, POSES["look_up"], hold=1.0)
pip.look(C("needle"), C("why") - 0.1, HUD_S)
pip.key(C("why") + 0.15, POSES["shrug"], hold=0.75)
pip.add(C("why") - 0.1, C("why") + 1.3,
        lambda t: {"head": 7.0 * math.sin(clamp((t - C("why") + 0.1) / 1.4) * math.pi)})
pip.key(C("why") + 1.6, POSES["stand"])
pip.look(C("odo") - 0.1, C("adding") + 1.2, HUD_O)
pip.key(C("odo") + 0.2, POSES["look_up"], hold=1.4)
pip.key(C("adding") - 0.2, POSES["think"], hold=1.4)
pip.key(C("one") + 0.2, POSES["stand"])
pip.bake(t_end=C("older") + 2.0)


# ================================================================================================================
def _ruler(ctx, x, y, a):
    """Zero-length measurement at the nose: both ends of the bracket on the same point."""
    if a <= 0.003:
        return
    c = ctx.c
    c.drawLine(x - 70, y, x + 70, y, paint(CREAM, 0.55 * a, 2))
    for k in range(-7, 8):
        h = 12 if k % 5 == 0 else 6
        c.drawLine(x + 10 * k, y, x + 10 * k, y - h, paint(CREAM, 0.45 * a, 1.5))
    for s in (-1, 1):
        c.drawLine(x, y - 34, x, y + 6, paint(YELLOW, a, 4))
        c.drawLine(x, y - 30, x + 9 * s, y - 22, paint(YELLOW, a, 3))
    card(ctx, x - 120, y - 112, 240, 62, a, border=CORAL, r=12)
    text(ctx, "0 m", x, y - 66, 50, CORAL, a, "c", "disp_sb", glow=0.3)
    text(ctx, "distance covered", x, y + 40, 24, CREAM, 0.8 * a, "c", "disp_m")


def _fly(t, t0, p0, p1, dur=0.65, lift=-120):
    u = smoother(clamp((t - t0) / dur))
    x = lerp(p0[0], p1[0], u)
    y = lerp(p0[1], p1[1], u) + lift * 4 * u * (1 - u)
    return x, y, u


def hud(ctx, t, s_xy=HUD_S, o_xy=HUD_O, r=HUD_R, a_s=1.0, a_o=0.0, metres=400.0, ghost=None, blank=False,
        labels=True):
    kit.speed_dial(ctx, s_xy[0], s_xy[1], r, kmh(t), a_s, ghost=ghost,
                   label_txt="speedometer" if labels else None)
    kit.odo_dial(ctx, o_xy[0], o_xy[1], r, metres, a_o, label_txt="odometer" if labels else "", blank=blank)


def draw_HOOK(ctx, t):
    c = ctx.c
    dim = 1.0 - 0.72 * smooth(clamp((t - C("one") + 0.2) / 0.8))
    # ---- the riding view and the reveal
    rev = smoother(clamp((t - 3.15) / 1.0))
    if rev < 1.0:
        draw_riding(ctx, t, 1.0)
    if rev > 0.0:
        draw_world(ctx, t, rev * dim)
    # freeze flash
    if T_FREEZE <= t < T_FREEZE + 0.3:
        c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint(CREAM, 0.10 * (1 - (t - T_FREEZE) / 0.3)))
    kit.ring(ctx, *HUD_S, t, T_FREEZE, YELLOW, 30, 900, 1.2, 6)
    # ---- Pip
    pip.draw(c, t, alpha=rev * (1.0 - 0.65 * (1 - dim) / 0.72))
    # ---- nose ruler and stopwatch
    ga = vis(t, C("nodist") - 0.1, C("one") - 0.3, 0.3, 0.4)
    zz = C("zz")
    stay = 1.0 - smooth(clamp((t - zz) / 0.25))
    _ruler(ctx, XF_F - 6, 742, ga * (0.35 + 0.65 * stay) if t > zz else ga)
    sw_s, sw_a = kit.pop(t, C("notime"))
    if t > C("notime"):
        kit.stopwatch(ctx, WATCH[0], WATCH[1], 60 * sw_s, "0.000 s", sw_a * vis(t, C("notime"), C("one") - 0.3, 0.1, 0.4))
    # ---- the formula card
    fa = vis(t, C("dist") - 0.1, C("one") - 0.2, 0.35, 0.45)
    if fa > 0:
        card(ctx, 80, 58, 800, 262, fa)
        k = smooth(clamp((t - C("dist")) / 0.4))
        runs(ctx, [("speed", TEAL, "disp_sb"), (" = ", CREAM, "disp_m"), ("distance", GREEN, "disp_sb"),
                   (" ÷ ", CREAM, "disp_m"), ("time", CREAM, "disp_sb")], 120, 152 + 12 * (1 - k), 54, fa * k)
        if t > zz:
            x1, y1, u1 = _fly(t, zz, (XF_F - 6, 694), (190, 262))
            x2, y2, u2 = _fly(t, zz + 0.12, (WATCH[0], WATCH[1] + 21), (455, 262))
            text(ctx, "0 m", x1, y1, lerp(40, 66, u1), CORAL, fa, "c", "disp_sb", glow=0.3)
            text(ctx, "÷", 325, 262, 66, CREAM, fa * smooth(clamp((t - zz - 0.5) / 0.3)), "c", "disp_m")
            text(ctx, "0 s", x2, y2, lerp(30, 66, u2), CORAL, fa, "c", "disp_sb", glow=0.3)
            text(ctx, "= ?", 640, 262, 60, CREAM, fa * smooth(clamp((t - zz - 0.9) / 0.3)), "c", "disp_m")
    # calculator
    ca_s, ca_a = kit.pop(t, C("calc"))
    if t > C("calc"):
        sh = max(0.0, 1.0 - (t - C("calc") - 0.25) / 0.6) if t > C("calc") + 0.25 else 0.0
        kit.calculator(ctx, 905, 74, ca_a * vis(t, C("calc"), C("one") - 0.2, 0.1, 0.45), sh)
    # ---- the dials: opening close-up -> HUD -> centre stage
    k1 = smoother(clamp((t - 3.15) / 1.1))
    k2 = smoother(clamp((t - C("one")) / 1.0))
    k3 = smoother(clamp((t - C("byend") + 0.1) / 0.9))
    k4 = smoother(clamp((t - C("p3") - 0.2) / 1.2))
    s_xy = (lerp(960, HUD_S[0], k1), lerp(560, HUD_S[1], k1))
    r = lerp(290, HUD_R, k1)
    o_xy = HUD_O
    if k2 > 0:
        r = lerp(r, 168, k2) - 30 * k3
        cy = lerp(HUD_S[1], 470, k2) - 40 * k3
        s_xy = (lerp(HUD_S[0], 700 + 95 * k4, k2), cy)
        o_xy = (lerp(HUD_O[0], 1220 - 95 * k4, k2), cy)
    ghost = None
    if t > C("wobble") - 0.2:
        gw = vis(t, C("wobble") - 0.2, C("one") + 0.4, 0.4, 0.5)
        ghost = [(kmh(t) + 7 * math.sin(2 * math.pi * 1.3 * t) + 3 * math.sin(2 * math.pi * 2.9 * t), 0.4 * gw, CREAM)]
    a_o = smooth(clamp((t - C("odo")) / 0.4))
    hud(ctx, t, s_xy, o_xy, r, 1.0, a_o, 400.0, ghost, labels=(t > 4.6))
    if 1.6 < t < 3.4:                                               # the impossible claim: the needle tip glows
        an = math.radians(140 + 260 * kmh(t) / 120.0)
        tip = (s_xy[0] + (r - 26 * r / 108) * math.cos(an), s_xy[1] + (r - 26 * r / 108) * math.sin(an))
        gl = vis(t, C("impossible"), 3.3, 0.25, 0.3)
        ctx.g.drawCircle(*tip, 34, paint(YELLOW, 0.9 * gl))
        c.drawCircle(*tip, 11, paint(YELLOW, gl))
    # the 72 against the error
    if t > C("needle"):
        kit.glow_ring(ctx, *s_xy, r, YELLOW, vis(t, C("needle"), C("why") + 0.4, 0.2, 0.5) * (1 - k2))
    wa = vis(t, C("why"), C("one") - 0.2, 0.3, 0.4)
    if wa > 0:
        kit.dashed(c, 1080, 175, HUD_S[0] - HUD_R - 20, 175, CREAM, 0.45 * wa)
        text(ctx, "?", 1240, 160, 64, YELLOW, wa, "c", "disp_sb", glow=0.5)
    if t > C("adding"):
        text(ctx, "+ ?", HUD_O[0], HUD_O[1] + HUD_R + 46, 40, GREEN,
             vis(t, C("adding"), C("one") + 0.2, 0.3, 0.4), "c", "disp_sb")
    # ---- the promise
    if t > C("one") - 0.1:
        a = 1.0 - smooth(clamp((t - C("older") + 0.4) / 0.5))
        kit.label(ctx, "Both dials run on one idea:", 960, 140 - 20 * k3, t, C("one"), 44, CREAM, "disp_m", "c", a)
        tc = C.word_time("h7", "calculus")
        kit.label(ctx, "calculus", 960, 236 - 26 * k3, t, tc, 92, YELLOW, "disp_sb", "c", a, glow=0.35)
        items = [("p1", "where the 72 comes from", TEAL), ("p2", "how the odometer adds up a changing speed", GREEN),
                 ("p3", "why both dials are secretly one dial", YELLOW)]
        for i, (tag, s, rgb) in enumerate(items):
            t0 = C(tag) - 0.15
            u = smooth(clamp((t - t0) / 0.4))
            if u <= 0:
                continue
            y = 712 + i * 100
            card(ctx, 960 - 480, y - 52 + 18 * (1 - u), 960, 84, u * a)
            c.drawCircle(960 - 440, y - 10 + 18 * (1 - u), 11, paint(rgb, u * a))
            text(ctx, s, 960 - 410, y + 3 + 18 * (1 - u), 40, CREAM, u * a, "l", "disp_m")
        if k4 > 0:
            kit.glow_ring(ctx, 960, s_xy[1], 300, YELLOW, 0.5 * there_and_back(clamp((t - C("p3") - 0.6) / 1.6)) * a)
