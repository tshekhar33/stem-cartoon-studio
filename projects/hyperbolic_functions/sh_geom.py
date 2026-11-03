"""GEOM (3:55-5:20): the circle and the hyperbola, one sign apart (an honest morph x^2 + k y^2 = 1); the point
(cos θ, sin θ) and the point (cosh a, sinh a); cosh^2 - sinh^2 = (cosh + sinh)(cosh - sinh) = e^a e^-a = 1;
the gap e^-a to the line y = x shrinks: the asymptote."""
import math

import skia

from film_base import *
import kit
import hk
from hk import (T, Row, Sup, Frac, Sp, v, r, op, ex, fn, mdraw, mwidth, TEAL, LILAC, SKY, GOLD, CORAL, CREAM, YELLOW,
                VIOLET)
from kit import paint, text
from mograph.stickrig3 import POSES, P

GG = hk.Graph(960.0, 560.0, 160.0, 160.0)
TH = None


def th():
    return T("𝜃", "lmm")


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


def circle_pts(G, a0=0.0, a1=2 * math.pi, n=200):
    return [G.P(math.cos(a0 + (a1 - a0) * i / n), math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def hyper_pts(G, u0, u1, sign=1.0, n=200):
    return [G.P(sign * math.cosh(u0 + (u1 - u0) * i / n), math.sinh(u0 + (u1 - u0) * i / n)) for i in range(n + 1)]


def conic_pts(G, k, n=240, ymax=3.4):
    """x^2 + k y^2 = 1, right and left halves; k > 0 ellipse, k = 0 two lines, k < 0 hyperbola"""
    right, left = [], []
    for i in range(n + 1):
        y = -ymax + 2 * ymax * i / n
        s = 1 - k * y * y
        if s < 0:
            right.append(None); left.append(None); continue
        x = math.sqrt(s)
        right.append(G.P(x, y)); left.append(G.P(-x, y))
    return right, left


def x2(var, sign, rgb=None):
    return Row(Sup(v("x"), r("2")), op(sign), Sup(v(var), r("2")), op("="), r("1"), rgb=rgb)


def ch(arg="a", sq=False):
    return fn("cosh", arg, sq=sq)


def sh(arg="a", sq=False):
    return fn("sinh", arg, sq=sq)


pip_g = hk.pip_at(150.0, 190.0, GG.oy, 1.0)
pip_g.key(-1.0, POSES["stand"])
pip_g.look(C("geo"), C("asym") + 2, (GG.ox, GG.Y(1.0)))
pip_g.key(C("onesign") + 0.1, POSES["point"], hold=1.0)
pip_g.key(C("onesign") + 1.6, POSES["stand"])
pip_g.key(C("asym") + 0.1, POSES["point"], hold=1.2)
pip_g.key(C("asym") + 1.8, POSES["stand"])
pip_g.bake(t_end=C("a1") + 2)


def draw_geometry(ctx, t, dim=1.0):
    c = ctx.c
    hk.boardwalk(c, GG.oy)
    hk.mirror(ctx, GG.ox, 60, GG.oy, 0.8 * dim)
    ca = smoother(clamp((t - C("circle") + 0.2) / 1.0))
    hk.draw_pts(ctx, hk.grown(circle_pts(GG), ca), SKY, dim, 5.5, 0.4, tip=ca < 1)
    ha = smoother(clamp((t - C("hyper") + 0.2) / 1.1))
    for sg in (1.0, -1.0):
        pts = hyper_pts(GG, -1.95, 1.95, sg)
        mid = len(pts) // 2
        n = int(mid * ha)
        hk.draw_pts(ctx, pts[mid - n:mid + n + 1], GOLD, dim, 5.5, 0.4)
    # one sign: the circle morphs into the hyperbola (a ghost)
    mk = clamp((t - C("onesign") - 0.2) / 1.8)
    if 0 < mk < 1.0 or (t > C("onesign") and t < C("onesign") + 2.6):
        k = 1 - 2 * in_out_cubic(mk)
        right, left = conic_pts(GG, k)
        al = vis(t, C("onesign") + 0.1, C("onesign") + 2.6, 0.2, 0.5) * dim
        hk.draw_pts(ctx, right, CREAM, al, 3.5, 0.4, dash=[12, 8])
        hk.draw_pts(ctx, left, CREAM, al, 3.5, 0.4, dash=[12, 8])
        text(ctx, f"k = {k:+.2f}", GG.ox + 40, GG.Y(-2.6), 36, CREAM, al, "l", "disp_sb")


def eq_with_sign(ctx, x, y, sign, rgb, a, glow, align):
    node = x2("y", sign)
    x0, x1 = mdraw(ctx, node, x, y, 70, rgb, a, align)
    if glow > 0:
        offs = node.offsets(70)
        sx = x0 + offs[1] + mwidth(Sp(0.22), 70)
        text(ctx, sign, sx + 14, y + 4, 92, YELLOW, glow * a, "c", "disp_sb", glow=0.7)
    return x0, x1


def draw_GEOM(ctx, t):
    c = ctx.c
    chain_on = vis(t, C("dsq") - 0.4, C("onhyp") - 0.3, 0.5, 0.5)
    dim = 1.0 - 0.75 * chain_on
    draw_geometry(ctx, t, dim)
    kit.label(ctx, "hyperbola?", 960, 200, t, C("nohyp"), 72, GOLD, "disp_sb", "c", vis(t, C("nohyp"), C("circle") - 0.2, 0.3, 0.4))
    sg = there_and_back(clamp((t - C("onesign") + 0.1) / 1.6))
    eq_with_sign(ctx, 330, 140, "+", SKY, dim * smooth(clamp((t - C("circle") - 0.4) / 0.4)), sg, "c")
    eq_with_sign(ctx, 1640, 140, "−", GOLD, dim * smooth(clamp((t - C("hyper") - 0.4) / 0.4)), sg, "c")
    kit.label(ctx, "one sign", 960, 140, t, C("onesign"), 60, YELLOW, "disp_sb", "c", vis(t, C("onesign"), C("pyth"), 0.3, 0.4))
    # cos^2 + sin^2 = 1 and the point on the circle
    pa = smooth(clamp((t - C("pyth")) / 0.4)) * dim
    mdraw(ctx, Row(fn("cos", th(), sq=True), op("+"), fn("sin", th(), sq=True), op("="), r("1")), 330, 230, 58, SKY, pa, "c")
    cp = vis(t, C("cpoint") - 0.1, C("dsq") - 0.3, 0.3, 0.4) * dim
    if cp > 0:
        thv = 0.75 + 0.35 * math.sin(0.9 * (t - C("cpoint")))
        q = GG.P(math.cos(thv), math.sin(thv))
        c.drawLine(GG.ox, GG.oy, q[0], GG.oy, paint(SKY, cp, 5)); c.drawLine(q[0], GG.oy, *q, paint(hk.hx("#F78FB3"), cp, 5))
        c.drawLine(GG.ox, GG.oy, *q, paint(CREAM, 0.6 * cp, 2))
        c.drawCircle(*q, 11, paint(SKY, cp)); ctx.g.drawCircle(*q, 26, paint(SKY, 0.8 * cp))
        mdraw(ctx, Row(r("("), r("cos"), Sp(0.15), th(), r(","), Sp(0.2), r("sin"), Sp(0.15), th(), r(")")), q[0] - 20, q[1] - 30,
              46, SKY, cp, "r")
    hp = vis(t, C("hpoint") - 0.1, C("dsq") - 0.3, 0.3, 0.4) * dim
    mdraw(ctx, Row(v("x"), op("="), ch(), r(","), Sp(0.5), v("y"), op("="), sh()), 1640, 230, 54, GOLD,
          smooth(clamp((t - C("hpoint")) / 0.4)) * dim, "c")
    if hp > 0:
        a = 0.85 + 0.45 * math.sin(0.8 * (t - C("hpoint")))
        _hpoint(ctx, a, hp)
    # expand vs shortcut
    kit.label(ctx, "expand the squares…", 960, 860, t, C("expand"), 44, CREAM, "disp_sb", "c", vis(t, C("expand"), C("shortcut"), 0.3, 0.3) * 0.7)
    # the chain
    if chain_on > 0:
        kit.card(ctx, 160, 250, 1600, 560, chain_on)
        S = 70
        x0 = 960
        l1 = Row(ch(sq=True), op("−"), sh(sq=True))
        mdraw(ctx, l1, x0, 360, S, CREAM, chain_on * smooth(clamp((t - C("dsq")) / 0.4)), "c")
        f1 = Row(r("("), ch(), op("+"), sh(), r(")"), rgb=YELLOW)
        f2 = Row(r("("), ch(), op("−"), sh(), r(")"), rgb=VIOLET)
        a1 = smooth(clamp((t - wt("g10", "equals") + 0.1) / 0.4))
        a2 = smooth(clamp((t - C("factor2") + 0.1) / 0.4))
        l2 = Row(op("="), Row(f1, a=1.0), Row(f2, a=a2))
        xa, xb = mdraw(ctx, l2, x0, 500, S, CREAM, chain_on * a1, "c")
        e = smooth(clamp((t - C("eprod")) / 0.4))
        if e > 0:
            offs = l2.offsets(S)
            w1 = mwidth(f1, S)
            mdraw(ctx, ex("a"), xa + offs[1] + w1 / 2, 590, 52, YELLOW, chain_on * e, "c")
            mdraw(ctx, ex(Row(T("−", "lmm"), v("a"))), xa + offs[2] + mwidth(f2, S) / 2, 590, 52, VIOLET, chain_on * e, "c")
            mdraw(ctx, Row(op("="), ex("a", YELLOW), op("·"), ex(Row(T("−", "lmm"), v("a")), VIOLET)), x0 - 60, 710, S, CREAM,
                  chain_on * e, "c")
        o = smooth(clamp((t - C("one1")) / 0.35))
        if o > 0:
            mdraw(ctx, Row(op("="), r("1")), x0 + 300, 710, S + 10, YELLOW, chain_on * o)
            kit.underline(ctx, x0 + 360, x0 + 440, 732, chain_on * o)
    # always on the hyperbola; the asymptote
    oh = vis(t, C("onhyp") - 0.2, C("a1") + 1, 0.3, 0.4)
    if oh > 0:
        if t < C("differ"):
            a = -1.6 + 3.2 * smoother(clamp((t - C("onhyp") + 0.2) / 3.5))
            for k in range(1, 12):
                aa = a - 0.05 * k
                c.drawCircle(*GG.P(math.cosh(aa), math.sinh(aa)), 8 - 0.5 * k, paint(GOLD, oh * (0.5 - 0.04 * k)))
            _hpoint(ctx, a, oh)
            kit.label(ctx, "always on the hyperbola  ✓", 960, 860, t, C("onhyp") + 0.2, 46, GOLD, "disp_sb", "c", oh)
        else:
            la = smooth(clamp((t - C("differ") + 0.2) / 0.5)) * oh
            hk.draw_pts(ctx, [GG.P(0, 0), GG.P(3.3, 3.3)], CREAM, 0.8 * la, 3, 0.2, dash=[14, 10])
            hk.draw_pts(ctx, [GG.P(0, 0), GG.P(3.3, -3.3)], CREAM, 0.4 * la, 3, 0.1, dash=[14, 10])
            a = 0.6 + 1.25 * smoother(clamp((t - C("shrinks") + 0.8) / 4.0))
            q = GG.P(math.cosh(a), math.sinh(a))
            lp_ = GG.P(math.sinh(a), math.sinh(a))
            c.drawLine(*lp_, *q, paint(CORAL, la, 6)); ctx.g.drawLine(*lp_, *q, paint(CORAL, 0.7 * la, 8))
            _hpoint(ctx, a, la)
            mdraw(ctx, Row(v("x"), op("−"), v("y"), op("="), ex(Row(T("−", "lmm"), v("a")))), 330, 380, 64, CORAL, la, "c")
            text(ctx, f"= {math.exp(-a):.3f}", 330, 460, 46, CORAL, la, "c", "disp_sb")
            kit.label(ctx, "asymptote", GG.X(2.35) + 30, GG.Y(2.35) + 10, t, C("asym"), 54, CREAM, "disp_sb", "l", la, glow=0.2)
            kit.label(ctx, "closer and closer to y = x", 960, 860, t, C("closer"), 44, CREAM, "disp_sb", "c",
                      vis(t, C("closer"), C("asym") + 0.2, 0.3, 0.3) * la)
    pip_g.draw(c, t, alpha=dim)


def _hpoint(ctx, a, al):
    c = ctx.c
    q = GG.P(math.cosh(a), math.sinh(a))
    c.drawLine(GG.ox, GG.oy, q[0], GG.oy, paint(TEAL, al, 5)); c.drawLine(q[0], GG.oy, *q, paint(CORAL, al, 5))
    c.drawLine(GG.ox, GG.oy, *q, paint(CREAM, 0.6 * al, 2))
    c.drawCircle(*q, 11, paint(GOLD, al)); ctx.g.drawCircle(*q, 28, paint(GOLD, 0.8 * al))
    mdraw(ctx, Row(r("("), r("cosh"), Sp(0.15), v("a"), r(","), Sp(0.2), r("sinh"), Sp(0.15), v("a"), r(")")), q[0] + 24,
          q[1] - 24, 46, GOLD, al)
