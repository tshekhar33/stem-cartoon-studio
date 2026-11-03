"""HALVES (1:57-3:02): e^x through the even/odd machine gives cosh and sinh; Pip's elastic draws the smooth U
between e^x and e^-x, and the S between e^x and its reflected twin; the two symmetries."""
import math

import skia

from film_base import *
import kit
import hk
from hk import (T, Row, Sup, Frac, Sp, v, r, op, ex, fn, mdraw, mwidth, TEAL, LILAC, SKY, GOLD, CORAL, CREAM, YELLOW)
from kit import paint, text
from mograph.stickrig3 import POSES, P
import sh_curves as SC

NEGX = SC.NEGX
GH = hk.Graph(960.0, 600.0, 330.0, 100.0)
XL, XR = -2.65, 2.65

COSH_F = Frac(Row(ex("x"), op("+"), ex(NEGX)), r("2"))
SINH_F = Frac(Row(ex("x"), op("−"), ex(NEGX)), r("2"))

pip_h = hk.pip_at(150.0, GH.X(XL) - 120, GH.oy, 1.0)
pip_h.key(-1.0, POSES["stand"])
T_U = C("twographs") + 1.6
pip_h.key(T_U - 0.2, SC.HOLD_R)
t_u_end = pip_h.walk(T_U, GH.X(XR) - SC.EL_DX, pace="brisk")
pip_h.key(t_u_end + 0.2, POSES["stand"])
pip_h.key(C("atone") - 0.4, POSES["look_up"], hold=1.2)
T_S = C("negcurve") + 1.2
pip_h.key(T_S - 0.2, SC.HOLD_R)
t_s_end = pip_h.walk(T_S, GH.X(XL) + SC.EL_DX, pace="walk")
pip_h.key(t_s_end + 0.2, POSES["stand"])
pip_h.bake(t_end=C("s1") + 2)


def x_now(t):
    """where the elastic is (data x); Pip carries it on his near side"""
    px = pip_h.root(t)[0]
    face = 1.0 if t < T_S - 0.3 else -1.0
    return clamp((px + face * SC.EL_DX - GH.ox) / GH.sx, XL, XR)


def morph_f_to_exp(t):
    return smoother(clamp((t - C("doex")) / 0.9))


def draw_HALVES(ctx, t):
    c = ctx.c
    hk.boardwalk(c, GH.oy)
    sy = math.sin(SC.flip_phase(t, C("twographs") + 0.2, 0.8)) ** 2
    hk.mirror(ctx, GH.ox, 300, GH.oy, 1.0, glint=max(sy, there_and_back(clamp((t - C("symm")) / 0.9))))
    m = morph_f_to_exp(t)
    graph_a = 1.0 - 0.6 * vis(t, C("evenex") - 0.1, C("twographs") - 0.3, 0.3, 0.4)
    # the curve: f morphs into e^x
    epts = GH.pts(lambda x: lerp(SC.f(x), math.exp(x), m), XL, XR, 280, ymax=5.8)
    hk.draw_pts(ctx, epts, tuple(lerp(p, q, m) for p, q in zip(CREAM, YELLOW)), graph_a, 5, 0.35)
    # e^-x by the mirror again, then its reflection in the water
    if t > C("twographs") + 0.2:
        ph = SC.flip_phase(t, C("twographs") + 0.2, 0.8)
        hk.draw_pts(ctx, hk.flip_y(GH.pts(math.exp, XL, XR, 280, ymax=5.8), GH.ox, ph, GH.oy), LILAC, 1.0, 5, 0.3)
    if t > C("negcurve") - 0.05:
        ph = SC.flip_phase(t, C("negcurve"), 0.9)
        base = hk.flip_y(GH.pts(math.exp, XL, XR, 280, ymax=5.8), GH.ox, math.pi)
        hk.draw_pts(ctx, hk.flip_x(base, GH.oy, ph), LILAC, 1.0, 4.5, 0.25, dash=[18, 12])
        hk.ripple(ctx, GH.X(-0.3), GH.oy, t, C("negcurve") + 0.4)
    # cosh: the bead between e^x and e^-x, carried left to right
    if t > T_U - 0.1:
        xn = x_now(t) if t < t_u_end + 0.3 else XR
        hk.draw_pts(ctx, GH.pts(math.cosh, XL, xn, 240, ymax=5.8), TEAL, 1.0, 6.5, 0.45)
        if t < t_u_end + 0.3:
            hk.elastic(ctx, GH.X(xn), GH.Y(math.exp(xn)), GH.Y(math.exp(-xn)), 1.0, TEAL)
    # sinh: the bead between e^x and -e^-x, carried back right to left
    if t > T_S - 0.1:
        xs = x_now(t) if t < t_s_end + 0.3 else XL
        hk.draw_pts(ctx, GH.pts(math.sinh, xs, XR, 240, ymax=5.8), CORAL, 1.0, 6.5, 0.45)
        if t < t_s_end + 0.3:
            hk.elastic(ctx, GH.X(xs), GH.Y(math.exp(xs)), GH.Y(-math.exp(-xs)), 1.0, CORAL)
    # symmetries: cosh mirrors onto itself; sinh turns half a turn about the origin onto itself
    if t > C("symy") - 0.1:
        ph = SC.flip_phase(t, C("symy"), 1.0)
        al = vis(t, C("symy") - 0.1, C("symo") - 0.3, 0.2, 0.3)
        hk.draw_pts(ctx, hk.flip_y(GH.pts(math.cosh, XL, XR, 240, ymax=5.8), GH.ox, ph, GH.oy), CREAM, 0.9 * al, 3, 0.3,
                    dash=[14, 10])
    if t > C("symo") - 0.1:
        u = in_out_cubic(clamp((t - C("symo")) / 1.1))
        al = vis(t, C("symo") - 0.1, C("s1") + 1, 0.2, 0.3)
        ang = math.pi * u
        ca, sa_ = math.cos(ang), math.sin(ang)
        pts = [None if q is None else (GH.ox + (q[0] - GH.ox) * ca - (q[1] - GH.oy) * sa_,
                                       GH.oy + (q[0] - GH.ox) * sa_ + (q[1] - GH.oy) * ca)
               for q in GH.pts(math.sinh, XL, XR, 240, ymax=5.8)]
        hk.draw_pts(ctx, pts, CREAM, 0.9 * al, 3, 0.3, dash=[14, 10])
        c.drawCircle(GH.ox, GH.oy, 9, paint(CREAM, al))
    # the point (0, 1)
    oa = vis(t, C("atone") - 0.05, C("negcurve"), 0.3, 0.5)
    if oa > 0:
        q = GH.P(0, 1)
        c.drawCircle(*q, 12, paint(YELLOW, oa)); ctx.g.drawCircle(*q, 30, paint(YELLOW, 0.8 * oa))
        mdraw(ctx, Row(r("("), r("0"), r(","), Sp(0.2), r("1"), r(")")), q[0] + 26, q[1] - 22, 52, YELLOW, oa)
    # ---- formulas: the machine applied to e^x, then the names
    S = 62
    ka = smooth(clamp((t - C("evenex") + 0.1) / 0.4)) * (1 - smooth(clamp((t - C("halves") + 0.2) / 0.4)))
    if ka > 0:
        nm = smooth(clamp((t - C("names") + 0.1) / 0.4))
        x0 = 120
        text(ctx, "even part", x0, 120, 40, TEAL, ka * (1 - nm), "l", "disp_sb")
        mdraw(ctx, Row(Row(r("cosh"), Sp(0.17), v("x"), op("="), a=nm), COSH_F), x0, 250, S, TEAL, ka)
        ob = smooth(clamp((t - C("oddex") + 0.1) / 0.4)) * ka
        nm2 = smooth(clamp((t - C("sinhname") + 0.1) / 0.4))
        text(ctx, "odd part", 1800, 120, 40, CORAL, ob * (1 - nm2), "r", "disp_sb")
        mdraw(ctx, Row(Row(r("sinh"), Sp(0.17), v("x"), op("="), a=nm2), SINH_F), 1800, 250, S, CORAL, ob, "r")
    ha = smooth(clamp((t - C("halves")) / 0.5))
    if ha > 0:
        row = Row(ex("x", YELLOW), op("="), Row(r("cosh"), Sp(0.17), v("x"), rgb=TEAL), op("+"),
                  Row(r("sinh"), Sp(0.17), v("x"), rgb=CORAL))
        hb = ha * (1 - smooth(clamp((t - C("negcurve") + 0.4) / 0.5)))
        mdraw(ctx, row, 960, 800, 84, CREAM, hb, "c")
        text(ctx, "the two halves of the exponential", 960, 880, 40, CREAM, 0.8 * hb * (1 - smooth(clamp((t - C("twographs")) / 0.5))),
             "c", "disp_m")
    # labels on the curves
    mdraw(ctx, ex("x"), GH.X(1.62) + 24, GH.Y(5.0) + 60, 64, YELLOW, smooth(clamp((t - C("twographs")) / 0.4)))
    mdraw(ctx, ex(NEGX), GH.X(-1.62) - 24, GH.Y(5.0) + 60, 64, LILAC, smooth(clamp((t - C("twographs") - 0.6) / 0.4)), "r")
    kit.label(ctx, "smooth U", GH.X(1.9), GH.Y(math.cosh(1.9)) + 80, t, C("smoothu"), 46, TEAL, "disp_sb", "l")
    kit.label(ctx, "symmetric", GH.ox + 30, GH.Y(3.3), t, C("symm"), 44, CREAM, "disp_sb", "l",
              vis(t, C("symm"), C("negcurve"), 0.3, 0.4))
    kit.label(ctx, "S through the origin", GH.X(0.35), GH.Y(-1.0) + 30, t, C("scurve") + 0.2, 46, CORAL, "disp_sb", "l")
    sy_a = vis(t, C("symy") - 0.1, C("s1") + 1, 0.3, 0.3)
    kit.label(ctx, "mirror about the y-axis", 300, 860, t, C("symy"), 40, TEAL, "disp_sb", "c", sy_a)
    kit.label(ctx, "half-turn about the origin", 1620, 860, t, C("symo"), 40, CORAL, "disp_sb", "c", sy_a)
    pip_h.draw(c, t)
