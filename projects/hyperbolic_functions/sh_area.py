"""AREA (5:20-7:04): other travellers on the hyperbola; why this pair is special. The regular trig functions by
angle, then by area (the lantern's light: θ/2 above, θ in all); the same area idea on the hyperbola gives
(cosh a, sinh a). The geometric definition."""
import math

import skia

from film_base import *
import kit
import hk
from hk import (T, Row, Sup, Frac, Sp, v, r, op, ex, fn, mdraw, mwidth, TEAL, LILAC, SKY, GOLD, CORAL, CREAM, YELLOW,
                VIOLET)
from kit import paint, text
from mograph.stickrig3 import POSES, P
import sh_geom as SG

PINK = hk.hx("#F78FB3")
th = SG.th


def theta_frac(den):
    return Frac(th(), r(den))


# ================================================================================================ TRAVEL (still the GEOM picture)
pip_tr = hk.pip_at(150.0, 190.0, SG.GG.oy, 1.0)
pip_tr.key(-1.0, POSES["stand"])
pip_tr.key(C("fooling") + 0.2, POSES["shrug"], hold=0.8)
pip_tr.key(C("fooling") + 1.4, POSES["stand"])
pip_tr.key(C("special") + 0.1, POSES["think"], hold=1.0)
pip_tr.bake(t_end=C("a4") + 2)


def draw_TRAVEL(ctx, t):
    c = ctx.c
    SG.draw_geometry(ctx, t, 1.0)
    G = SG.GG
    sa = vis(t, C("satisfying") - 0.1, C("sectan") - 0.3, 0.3, 0.4)
    kit.label(ctx, "satisfying  ✓", 960, 160, t, C("satisfying"), 64, GOLD, "disp_sb", "c", sa)
    kit.label(ctx, "…but it proves nothing yet", 960, 240, t, C("fooling"), 50, CREAM, "disp_sb", "c", sa)
    # travellers along the right branch at different paces
    trav = []
    tt = t - C("sectan")
    if tt > -0.2:
        a1 = smooth(clamp((tt + 0.2) / 0.4))
        th_ = 1.15 * math.sin(0.9 * tt)
        trav.append(((1 / math.cos(th_), math.tan(th_)), CORAL, a1, "(sec 𝜃, tan 𝜃)"))
    tl = t - C("lots")
    if tl > -0.2:
        a2 = smooth(clamp((tl + 0.2) / 0.5))
        s_ = 0.62 * math.sin(1.7 * tl + 1.0)
        trav.append((((1 + s_ * s_) / (1 - s_ * s_), 2 * s_ / (1 - s_ * s_)), SKY, a2, None))
        u = 1.4 * math.sin(0.55 * tl + 2.0)
        trav.append(((math.cosh(u), math.sinh(u)), TEAL, a2, None))
        w = 1.2 * math.sin(2.3 * tl)
        trav.append(((math.cosh(w), math.sinh(w)), PINK, a2, None))
    end = 1.0 - smooth(clamp((t - C("special") - 0.6) / 0.6))
    for (x, y), rgb, al, lab in trav:
        q = G.P(x, y)
        c.drawCircle(*q, 12, paint(rgb, al * end)); ctx.g.drawCircle(*q, 28, paint(rgb, 0.8 * al * end))
    if trav:
        text(ctx, "x = sec 𝜃,  y = tan 𝜃", 1580, 670, 50, CORAL, trav[0][2] * end, "c", "lmm")
        kit.label(ctx, "lots of ways to travel along a hyperbola", 960, 110, t, C("lots"), 44, CREAM, "disp_sb", "c",
                  vis(t, C("lots"), C("special") - 0.1, 0.3, 0.3))
    qa = smooth(clamp((t - C("special")) / 0.35))
    if qa > 0:
        sc, al = kit.pop(t, C("special"))
        text(ctx, "Why this one?", 960, 860, 76 * sc, YELLOW, al, "c", "disp_sb", glow=0.3)
    pip_tr.draw(c, t)


# ================================================================================================ CIRC (angle, then area)
GC = hk.Graph(700.0, 560.0, 255.0, 255.0)
TH0 = 0.95
WAVE_X0, WAVE_K = 1080.0, 115.0
pip_a = hk.pip_at(170.0, 300.0, GC.oy, 1.0)
pip_a.key(-1.0, POSES["stand"])
pip_a.key(C("area") - 0.4, P(sN=30, eN=50, head=6))
t_lan = pip_a.walk(C("area") - 0.3, GC.ox - 70.0, pace="walk")
pip_a.key(t_lan + 0.2, POSES["crouch"], hold=0.5)
pip_a.key(t_lan + 1.2, POSES["stand"])
pip_a.walk(t_lan + 1.3, GC.ox - 340.0, pace="stroll")
pip_a.look(t_lan + 1.6, C("carries"), (GC.ox + 150, GC.oy - 150))
pip_a.bake(t_end=C("x1") + 2)
LANTERN_ON = t_lan + 0.4


def theta_now(t):
    if t < C("track"):
        return TH0
    tr = smoother(clamp((t - C("track")) / 6.4))
    th_ = TH0 + 2 * math.pi * tr
    if t > C("area"):
        th_ = lerp(th_, 1.1, smooth(clamp((t - C("area")) / 0.8)))
    if t > C("redefine"):
        th_ = 1.1 + 0.45 * math.sin(0.9 * (t - C("redefine")))
    return th_


def circ_pts(th_, n=120, sign=1.0):
    return [GC.P(math.cos(th_ * i / n), sign * math.sin(th_ * i / n)) for i in range(n + 1)]


def draw_CIRC(ctx, t):
    c = ctx.c
    hk.boardwalk(c, GC.oy)
    # "let's go back": a rewind chip and the circle waiting as a ghost until the narration names it
    rw = vis(t, C("a4") - 0.1, C("regtrig") + 0.6, 0.3, 0.4)
    if rw > 0:
        gh = [GC.P(math.cos(2 * math.pi * i / 160), math.sin(2 * math.pi * i / 160)) for i in range(161)]
        hk.draw_pts(ctx, gh, SKY, 0.35 * rw, 3, 0.15, dash=[14, 10])
        for k in range(2):
            tri = skia.Path(); x_ = 760 + 34 * k
            tri.moveTo(x_, 160); tri.lineTo(x_ + 32, 140); tri.lineTo(x_ + 32, 180); tri.close()
            c.drawPath(tri, paint(SKY, rw * (0.6 + 0.4 * math.sin(6 * t + k))))
        text(ctx, "back to regular trig", 850, 175, 52, SKY, rw, "l", "disp_sb")
    morph = in_out_cubic(clamp((t - C("carries")) / 1.6))
    if True:   # the circle, and after "carries" its morph into the hyperbola (which then stays for the dissolve)
        ca = smoother(clamp((t - C("regtrig")) / 0.9))
        if morph > 0:
            right, left = SG.conic_pts(GC, 1 - 2 * morph, ymax=2.0)
            hk.draw_pts(ctx, right, tuple(lerp(p, q, morph) for p, q in zip(SKY, GOLD)), 1.0, 5.5, 0.4)
        else:
            hk.draw_pts(ctx, hk.grown([GC.P(math.cos(2 * math.pi * i / 200), math.sin(2 * math.pi * i / 200)) for i in range(201)], ca),
                        SKY, 1.0, 5.5, 0.4)
    th_ = theta_now(t)
    lit = smooth(clamp((t - C("slice") + 0.2) / 0.6)) * (1 - morph)
    # the lantern's light: the sector, then its mirror in the water
    if lit > 0:
        hk.beam_fill(ctx, GC.P(0, 0), [GC.P(1, 0)] + circ_pts(th_), lit)
        both = smooth(clamp((t - C("bothsides")) / 0.6))
        if both > 0:
            hk.beam_fill(ctx, GC.P(0, 0), [GC.P(1, 0)] + circ_pts(th_, sign=-1), lit * both * 0.8)
        disk = there_and_back(clamp((t - C("areapi") + 0.1) / 1.6))
        if disk > 0:
            c.drawCircle(GC.ox, GC.oy, GC.sx, paint(YELLOW, 0.18 * disk))
    pa = smooth(clamp((t - C("unitc")) / 0.4)) * (1 - morph)
    wave_a = vis(t, C("track") - 0.1, C("area") + 0.2, 0.3, 0.5)
    if pa > 0:
        q = GC.P(math.cos(th_), math.sin(th_))
        legs = smooth(clamp((t - C("horiz")) / 0.4))
        legv = smooth(clamp((t - C("vert")) / 0.4))
        c.drawLine(GC.ox, GC.oy, q[0], GC.oy, paint(SKY, pa * legs, 6)); c.drawLine(q[0], GC.oy, *q, paint(PINK, pa * legv, 6))
        if lit > 0:
            hk.beam_ray(ctx, GC.P(0, 0), q, lit)
        else:
            c.drawLine(GC.ox, GC.oy, *q, paint(CREAM, 0.7 * pa, 2.5))
        # the angle arc
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(GC.ox - 70, GC.oy - 70, GC.ox + 70, GC.oy + 70), 0, -math.degrees(th_ % (2 * math.pi)))
        c.drawPath(arc, paint(CREAM, 0.8 * pa * (1 - wave_a), 3))
        mdraw(ctx, th(), GC.ox + 92 * math.cos(th_ / 2), GC.oy - 92 * math.sin(th_ / 2) + 16, 50, CREAM, pa * (1 - wave_a), "c")
        c.drawCircle(*q, 12, paint(SKY, pa)); ctx.g.drawCircle(*q, 28, paint(SKY, 0.8 * pa))
        mdraw(ctx, fn("cos", th()), (GC.ox + q[0]) / 2, GC.oy + 66, 48, SKY, pa * legs, "c")
        mdraw(ctx, fn("sin", th()), q[0] + 24, (GC.oy + q[1]) / 2 + 16, 48, PINK, pa * legv)
    # the waves traced as theta grows
    if wave_a > 0:
        c.drawLine(WAVE_X0, GC.oy, WAVE_X0 + WAVE_K * 2 * math.pi + 20, GC.oy, paint(CREAM, 0.4 * wave_a, 2))
        n = 200
        lo = TH0
        hi = max(TH0, theta_now(min(t, C("area"))))
        cosp = [(WAVE_X0 + WAVE_K * (s - TH0), GC.Y(math.cos(s))) for s in [lo + (hi - lo) * i / n for i in range(n + 1)]]
        sinp = [(WAVE_X0 + WAVE_K * (s - TH0), GC.Y(math.sin(s))) for s in [lo + (hi - lo) * i / n for i in range(n + 1)]]
        hk.draw_pts(ctx, cosp, SKY, wave_a * smooth(clamp((t - C("track")) / 0.4)), 5, 0.35)
        hk.draw_pts(ctx, sinp, PINK, wave_a * smooth(clamp((t - C("track") - 0.3) / 0.4)), 5, 0.35)
        kit.label(ctx, "cosine wave", WAVE_X0 + 40, 230, t, C("coswave"), 46, SKY, "disp_sb", "l", wave_a)
        kit.label(ctx, "sine wave", WAVE_X0 + 400, 230, t, C("sinwave"), 46, PINK, "disp_sb", "l", wave_a)
    # the area statements, on the right
    X = 1520
    st = vis(t, C("slice") - 0.1, C("anglearea") - 0.1, 0.3, 0.4) * (1 - morph)
    if st > 0:
        mdraw(ctx, Row(Frac(th(), Row(r("2"), T("π", "lmm"))), Sp(0.3), r("of the circle")), X, 230, 58, YELLOW, st, "c")
        ar = smooth(clamp((t - C("areapi")) / 0.4)) * st
        mdraw(ctx, Row(r("circle area"), op("="), T("π", "lmm")), X, 360, 54, CREAM, ar, "c")
        a2 = smooth(clamp((t - C("th2")) / 0.4)) * st
        mdraw(ctx, Row(r("slice"), op("="), theta_frac("2")), X, 480, 64, YELLOW, a2, "c")
        a3 = smooth(clamp((t - C("exth")) / 0.4)) * st
        mdraw(ctx, Row(r("above + below"), op("="), th()), X, 610, 58, YELLOW, a3, "c")
        a4 = smooth(clamp((t - C("readoff")) / 0.4)) * st
        text(ctx, "area  →  point", X, 740, 50, CREAM, a4, "c", "disp_sb")
    ag = vis(t, C("anglearea") - 0.1, C("carries") - 0.1, 0.3, 0.4)
    if ag > 0:
        kit.card(ctx, X - 330, 330, 660, 260, ag, border=YELLOW)
        mdraw(ctx, Row(r("angle"), Sp(0.3), th()), X, 420, 60, CREAM, ag, "c")
        text(ctx, "⟷", X, 480, 60, YELLOW, ag, "c", "lmm")
        mdraw(ctx, Row(r("area"), Sp(0.3), theta_frac("2")), X, 560, 60, YELLOW, ag, "c")
    if t > LANTERN_ON:
        kit.lantern(ctx, GC.ox - 2, GC.oy - 46, smooth(clamp((t - LANTERN_ON) / 0.4)), 1.0)
    pip_a.draw(c, t)


# ================================================================================================ HAREA (the same idea on the hyperbola)
def hyp_pts(a0, a1, n=140, sign=1.0):
    return [GC.P(math.cosh(a0 + (a1 - a0) * i / n), sign * math.sinh(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def a_now(t):
    if t < C("givea"):
        return 1.0
    return lerp(1.0, 0.45, smooth(clamp((t - C("givea")) / 0.5))) if t < C("givea") + 0.5 else \
        0.45 + 0.8 * smoother(clamp((t - C("givea") - 0.5) / 3.6))


def draw_HAREA(ctx, t):
    c = ctx.c
    hk.boardwalk(c, GC.oy)
    hk.draw_pts(ctx, hyp_pts(-1.45, 1.45), GOLD, 1.0, 5.5, 0.4)
    a = a_now(t)
    lit = smooth(clamp((t - C("region") + 0.2) / 0.6))
    if lit > 0:
        hk.beam_fill(ctx, GC.P(0, 0), [GC.P(1, 0)] + hyp_pts(0, a), lit)
        both = smooth(clamp((t - C("updown")) / 0.6))
        if both > 0:
            hk.beam_fill(ctx, GC.P(0, 0), [GC.P(1, 0)] + hyp_pts(0, a, sign=-1), lit * both * 0.8)
        q = GC.P(math.cosh(a), math.sinh(a))
        hk.beam_ray(ctx, GC.P(0, 0), q, lit)
        legs = smooth(clamp((t - C("hcosh")) / 0.4)); legv = smooth(clamp((t - C("hsinh")) / 0.4))
        c.drawLine(GC.ox, GC.oy, q[0], GC.oy, paint(TEAL, legs, 6)); c.drawLine(q[0], GC.oy, *q, paint(CORAL, legv, 6))
        c.drawCircle(*q, 12, paint(GOLD, lit)); ctx.g.drawCircle(*q, 28, paint(GOLD, 0.8 * lit))
        mdraw(ctx, fn("cosh", "a"), (GC.ox + q[0]) / 2, GC.oy + 66, 50, TEAL, legs, "c")
        gd_ = smooth(clamp((t - C("geodef")) / 0.5))
        mdraw(ctx, fn("sinh", "a"), q[0] + 26, (GC.oy + q[1]) / 2 + 16, 50, CORAL, legv * (1 - gd_))
    kit.lantern(ctx, GC.ox - 2, GC.oy - 46, 1.0, 1.0)
    X = 1560
    st = vis(t, C("region") + 0.3, C("geodef") - 0.1, 0.3, 0.4)
    if st > 0:
        mdraw(ctx, Row(r("total area"), op("="), v("a")), X, 230, 60, YELLOW, smooth(clamp((t - C("totala")) / 0.4)) * st, "c")
        mdraw(ctx, Row(r("each side"), op("="), Frac(v("a"), r("2"))), X, 370, 60, YELLOW, smooth(clamp((t - C("a2")) / 0.4)) * st, "c")
        ga = smooth(clamp((t - C("givea")) / 0.4)) * st
        if ga > 0:
            mdraw(ctx, Row(v("a"), op("="), r(f"{a:.2f}")), X, 520, 64, GOLD, ga, "c")
        pa = smooth(clamp((t - C("hcosh")) / 0.4)) * st
        text(ctx, "the point:", X, 640, 42, GOLD, pa, "c", "disp_sb")
        mdraw(ctx, Row(r("("), r("cosh"), Sp(0.15), v("a"), r(","), Sp(0.2), r("sinh"), Sp(0.15), v("a"), r(")")), X, 720, 56, GOLD,
              pa, "c")
    gd = smooth(clamp((t - C("geodef")) / 0.5))
    if gd > 0:
        kit.card(ctx, X - 275, 150, 550, 680, gd, border=GOLD)
        text(ctx, "the geometric", X, 220, 46, GOLD, gd, "c", "disp_sb")
        text(ctx, "definition", X, 272, 46, GOLD, gd, "c", "disp_sb")
        mdraw(ctx, Row(r("area"), Sp(0.3), Frac(v("a"), r("2"))), X, 380, 62, YELLOW, gd, "c")
        text(ctx, "↓", X, 470, 60, CREAM, gd, "c", "lmm")
        mdraw(ctx, Row(r("("), r("cosh"), Sp(0.15), v("a"), r(","), Sp(0.2), r("sinh"), Sp(0.15), v("a"), r(")")), X, 580, 60, GOLD, gd, "c")
        text(ctx, "just as area θ/2", X, 712, 38, SKY, gd, "c", "disp_m")
        text(ctx, "gives (cos θ, sin θ)", X, 764, 38, SKY, gd, "c", "disp_m")
    pip_a.draw(c, t)
