"""HOOK (0:00-0:30): a cold open on the payoff (the lantern sweeping a hyperbolic sector over the lake), then the
chalkboard: the worst introduction, "Why?", and the two questions in the name."""
import math

import skia

from film_base import *
import kit
import hk
from hk import (T, Row, Sup, Frac, Sp, v, r, op, ex, fn, mdraw, mwidth, TEAL, LILAC, SKY, GOLD, CORAL, CREAM, YELLOW)
from kit import paint, text
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


# ================================================================================================ COLD
GC = hk.Graph(760.0, 640.0, 150.0, 150.0)
pip_c = hk.pip_at(170.0, 380.0, 640.0, 1.0)
pip_c.key(-1.0, POSES["stand"])
pip_c.look(0.0, 7.0, (900.0, 430.0))
pip_c.key(1.4, POSES["look_up"], hold=3.0)
pip_c.bake(t_end=8.0)


def hyp_pts(G, u0, u1, n=160, sign=1.0):
    return [G.P(sign * math.cosh(u0 + (u1 - u0) * i / n), math.sinh(u0 + (u1 - u0) * i / n)) for i in range(n + 1)]


def draw_COLD(ctx, t):
    c = ctx.c
    hk.lake(ctx, GC.oy, t)
    hk.boardwalk(c, GC.oy)
    hk.mirror(ctx, GC.ox, 250, GC.oy, 0.6)
    a_in = smooth(clamp(t / 0.8))
    hk.draw_pts(ctx, hyp_pts(GC, -1.75, 1.75), GOLD, a_in, 5, 0.4)
    hk.draw_pts(ctx, hyp_pts(GC, -1.75, 1.75, sign=-1.0), GOLD, 0.35 * a_in, 4, 0.15)
    # the lantern sweeps: area grows, its reflection in the water mirrors it
    a = 1.45 * smoother(clamp((t - 0.6) / 4.4))
    if a > 0.01:
        up = [GC.P(1, 0)] + hyp_pts(GC, 0, a, 80)
        dn = [GC.P(1, 0)] + hyp_pts(GC, 0, -a, 80)
        hk.beam_fill(ctx, GC.P(0, 0), up, 0.9)
        hk.beam_fill(ctx, GC.P(0, 0), dn, 0.45)
        hk.beam_ray(ctx, GC.P(0, 0), GC.P(math.cosh(a), math.sinh(a)), 1.0)
        c.drawCircle(*GC.P(math.cosh(a), math.sinh(a)), 10, paint(GOLD, 1.0))
    kit.lantern(ctx, GC.ox - 2, GC.oy - 46, 1.0, 1.0)
    pip_c.draw(c, t)
    kit.label(ctx, "Hyperbolic", 1180, 330, t, C("title") - 0.2, 104, CREAM, "disp_sb", "l", glow=0.15)
    kit.label(ctx, "functions", 1180, 440, t, C("title") + 0.1, 104, CREAM, "disp_sb", "l", glow=0.15)
    mdraw(ctx, Row(Sup(v("x"), r("2")), op("−"), Sup(v("y"), r("2")), op("="), r("1")), 1186, 540, 56, GOLD,
          smooth(clamp((t - C("title") - 0.8) / 0.5)))


# ================================================================================================ BOARD
BX, BY, BW_, BH_ = 150.0, 80.0, 1620.0, 690.0
pip_b = hk.pip_at(230.0, 1640.0, 1010.0, -1.0)
pip_b.key(-1.0, POSES["stand"])
pip_b.look(C("worst"), C("formulas"), (900.0, 330.0))
pip_b.key(C("why") + 0.05, POSES["shrug"], hold=0.9)
pip_b.add(C("why") - 0.1, C("why") + 1.3, lambda t: {"head": 8 * math.sin(clamp((t - C("why") + 0.1) / 1.4) * math.pi)})
pip_b.key(C("why") + 1.4, POSES["stand"])
pip_b.key(C("cosine") + 0.1, POSES["think"], hold=2.2)
pip_b.key(C("hyperbola") + 0.3, POSES["point"], hold=1.0)
pip_b.key(C("formulas") - 0.2, POSES["stand"])
pip_b.bake(t_end=C("t1") + 1)

COSH_DEF = Row(r("cosh"), Sp(0.17), v("x"), op("="), Frac(Row(ex("x"), op("+"), ex(Row(T("−", "lmm"), v("x")))), r("2")))
FX, FY, FS = 960.0, 330.0, 104.0


def chalk_reveal(ctx, node, x, y, S, t0, t1, rgb=CREAM, t=0.0, align="c"):
    """write a formula left to right between t0 and t1 (a clip that sweeps like a chalk hand)"""
    w = mwidth(node, S)
    x0 = x - w / 2 if align == "c" else x
    u = smooth(clamp((t - t0) / (t1 - t0)))
    if u <= 0:
        return x0, x0
    c = ctx.c
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 20, y - 2 * S, x0 - 20 + (w + 40) * u, y + 2 * S))
    mdraw(ctx, node, x0, y, S, rgb, 1.0)
    c.restore()
    if 0 < u < 1:
        hx_, hy_ = x0 + w * u, y - 0.3 * S
        c.drawCircle(hx_, hy_, 7, paint(CREAM, 0.9))
        ctx.g.drawCircle(hx_, hy_, 22, paint(CREAM, 0.6))
    return x0, x0 + w


def draw_BOARD(ctx, t):
    c = ctx.c
    hk.lake(ctx, 820.0, t, 0.6)
    zoom = 1.0 + 0.22 * smoother(clamp((t - C("formulas")) / 2.0))
    fade = 1.0 - smooth(clamp((t - C("geometry") - 0.2) / 1.2))
    with kit.cam(ctx, FX, FY, FX, FY, zoom):
        with kit.layer(ctx, fade):
            hk.chalkboard(ctx, BX, BY, BW_, BH_)
            chalk_reveal(ctx, COSH_DEF, FX, FY, FS, C("board") + 0.3, wt("h2", "two") + 0.2, hk.hx("#EFEBDD"), t)
            sa = smooth(clamp((t - C("says")) / 0.35))
            if sa > 0:
                y = FY + 175
                split = smoother(clamp((t - C("name")) / 0.8))
                xl, xr = lerp(960 - 150, 960 - 330, split), lerp(960 + 170, 960 + 330, split)
                text(ctx, "hyperbolic", xl, y, 66, YELLOW, sa, "c", "disp_sb")
                text(ctx, "cosine", xr, y, 66, YELLOW, sa, "c", "disp_sb")
                kit.underline(ctx, 960 - 340, 960 + 340, y + 22, sa * (1 - split))
                # the two questions in the name
                qa = smooth(clamp((t - C("cosine")) / 0.4))
                if qa > 0:
                    cx, cy = 960 + 330, y + 170
                    c.drawCircle(cx, cy, 90, paint(SKY, qa, 5))
                    c.drawLine(cx - 120, cy, cx + 120, cy, paint(CREAM, 0.5 * qa, 2))
                    c.drawLine(cx, cy - 120, cx, cy + 120, paint(CREAM, 0.5 * qa, 2))
                    text(ctx, "?", cx + 140, cy + 30, 90, SKY, qa, "c", "disp_sb")
                ha = smooth(clamp((t - C("hyperbola")) / 0.4))
                if ha > 0:
                    G = hk.Graph(960 - 330, y + 170, 55, 55)
                    hk.draw_pts(ctx, hyp_pts(G, -1.6, 1.6), GOLD, ha, 5, 0.3)
                    hk.draw_pts(ctx, hyp_pts(G, -1.6, 1.6, sign=-1), GOLD, ha, 5, 0.3)
                    text(ctx, "?", 960 - 330 + 190, y + 200, 90, GOLD, ha, "c", "disp_sb")
            wa = vis(t, C("why") - 0.05, C("name") + 0.4, 0.2, 0.4)
            if wa > 0:
                sc, al = kit.pop(t, C("why"))
                text(ctx, "Why?", 1430, 650, 130 * sc, CORAL, wa * al, "c", "disp_sb", glow=0.3)
    pip_b.draw(c, t, alpha=fade)
