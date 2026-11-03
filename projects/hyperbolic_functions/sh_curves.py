"""THREE (0:30-0:44), EVEN (0:44-1:02), TRICK (1:02-1:33) and PROOF (1:33-1:55).

Three curves from one by flips in the mirror (y-axis) and in the water (x-axis); cos survives the mirror (even),
sin turns upside down (odd); Pip's elastic finds the even and odd parts of any function; the swap proof."""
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


def flip_phase(t, t0, dur=0.8):
    return math.pi * in_out_cubic(clamp((t - t0) / dur))


NEGX = Row(T("−", "lmm"), v("x"))


def fx(arg_neg=False, sign=False, rgb=None):
    """f(x), f(−x) or −f(−x)"""
    arg = NEGX if arg_neg else v("x")
    core = Row(v("f"), r("("), arg, r(")"))
    return Row(T("−", "lmm"), core, rgb=rgb) if sign else Row(core, rgb=rgb)


# ================================================================================================ THREE
G3 = hk.Graph(960.0, 610.0, 330.0, 105.0)
pip3 = hk.pip_at(150.0, 1560.0, G3.oy, -1.0)
pip3.key(-1.0, POSES["stand"])
pip3.key(C("flipy") - 0.1, POSES["point"], hold=1.2)
pip3.look(C("flipy") - 0.3, C("flipx") + 1.5, (960.0, 380.0))
pip3.key(C("emx") + 0.2, POSES["stand"])
pip3.key(C("flipx") - 0.1, P(sN=60, eN=10, head=12, lean=6), hold=1.4)
pip3.key(C("three") - 0.3, POSES["stand"])
pip3.bake(t_end=C("e1") + 2)

EXP = lambda x: math.exp(x)
EMX = lambda x: math.exp(-x)


def draw_THREE(ctx, t):
    c = ctx.c
    hk.boardwalk(c, G3.oy)
    hk.mirror(ctx, G3.ox, 240, G3.oy, 1.0, glint=math.sin(flip_phase(t, C("flipy"))) ** 2)
    base = G3.pts(EXP, -2.8, 2.8, 260, ymax=5.6)
    draw_u = smoother(clamp((t - C("ex") + 0.2) / 1.2))
    pulse = 1.0 + 0.6 * there_and_back(clamp((t - C("three")) / 1.0))
    hk.draw_pts(ctx, hk.grown(base, draw_u), YELLOW, 1.0, 5 * (1 + 0.15 * (pulse - 1)), 0.35 * pulse, tip=draw_u < 1)
    if t > C("flipy") - 0.05:
        ph = flip_phase(t, C("flipy"))
        hk.draw_pts(ctx, hk.flip_y(base, G3.ox, ph, G3.oy), LILAC, 1.0, 5, 0.35 * pulse)
    if t > C("flipx") - 0.05:
        ph = flip_phase(t, C("flipx"), 0.9)
        mir = hk.flip_y(base, G3.ox, math.pi)
        hk.draw_pts(ctx, hk.flip_x(mir, G3.oy, ph), LILAC, 1.0, 5, 0.3 * pulse, dash=[18, 12] if ph > 1.6 else None)
        hk.ripple(ctx, G3.X(-0.4), G3.oy, t, C("flipx") + 0.35)
    la = smooth(clamp((t - C("ex") - 0.6) / 0.4))
    mdraw(ctx, ex("x"), G3.X(1.35) + 34, G3.Y(math.exp(1.35)) + 30, 80, YELLOW, la)
    mdraw(ctx, ex(NEGX), G3.X(-1.35) - 34, G3.Y(math.exp(1.35)) + 30, 80, LILAC, smooth(clamp((t - C("emx")) / 0.4)), "r")
    mdraw(ctx, Row(T("−", "lmm"), ex(NEGX)), G3.X(-1.2), G3.Y(-3.2) + 20, 70, LILAC, smooth(clamp((t - C("nemx")) / 0.4)),
          "r")
    if t > C("three") - 0.1:
        kit.label(ctx, "three curves, all from one", 960, 130, t, C("three"), 54, CREAM, "disp_sb", "c",
                  vis(t, C("three"), 1e9, 0.3, 0.3))
    pip3.draw(c, t)


# ================================================================================================ EVEN (cos survives the mirror)
GE = hk.Graph(960.0, 600.0, 215.0, 170.0)


def draw_EVEN(ctx, t):
    c = ctx.c
    hk.boardwalk(c, GE.oy)
    hk.mirror(ctx, GE.ox, 270, GE.oy, 1.0, glint=math.sin(flip_phase(t, C("cosflip"), 1.0)) ** 2)
    odd_on = smooth(clamp((t - C("odd") + 0.1) / 0.4))
    cos_a = 1.0 - 0.75 * odd_on
    cpts = GE.pts(math.cos, -4.3, 4.3, 300)
    du = smoother(clamp((t - C.start("e1") + 0.1) / max(1.0, C("cos") - C.start("e1"))))
    hk.draw_pts(ctx, hk.grown(cpts, du), TEAL, cos_a, 5.5, 0.35, tip=du < 1)
    if t > C("cosflip") - 0.05:
        ph = flip_phase(t, C("cosflip"), 1.0)
        land = smooth(clamp((t - C("same")) / 0.4))
        hk.draw_pts(ctx, hk.flip_y(cpts, GE.ox, ph, GE.oy), CREAM, (0.9 - 0.5 * land) * cos_a, 3.5, 0.3, dash=[14, 10])
        if t > C("same"):
            kit.glow_ring(ctx, GE.ox, GE.Y(1), 40, TEAL, there_and_back(clamp((t - C("same")) / 0.9)))
    mdraw(ctx, Row(r("cos"), Sp(0.17), v("x")), 170, 200, 84, TEAL, smooth(clamp((t - C("cos")) / 0.4)) * cos_a)
    sa = smooth(clamp((t - C("same") - 0.2) / 0.4))
    mdraw(ctx, Row(r("cos"), r("("), NEGX, r(")"), op("="), r("cos"), Sp(0.17), v("x")), 960, 170, 72, CREAM,
          sa * (1 - odd_on), "c")
    kit.label(ctx, "survives the flip", 960, 860, t, C("survives"), 46, TEAL, "disp_sb", "c", 1 - odd_on)
    ea = smooth(clamp((t - C("even")) / 0.35))
    if ea > 0:
        sc, al = kit.pop(t, C("even"))
        text(ctx, "even", 1640, 210, 108 * sc, TEAL, al * (1 - odd_on), "c", "disp_sb", glow=0.3)
    # odd: sin turns upside down in the mirror
    if odd_on > 0:
        spts = GE.pts(math.sin, -4.3, 4.3, 300)
        su = smoother(clamp((t - C("odd") + 0.1) / 0.6))
        hk.draw_pts(ctx, hk.grown(spts, su), CORAL, odd_on, 5.5, 0.35)
        ph = flip_phase(t, C("odd") + 0.6, 0.8)
        if t > C("odd") + 0.6:
            hk.draw_pts(ctx, hk.flip_y(spts, GE.ox, ph, GE.oy), CREAM, 0.85 * odd_on, 3.5, 0.25, dash=[14, 10])
        oa = smooth(clamp((t - C("odd") - 1.3) / 0.4))
        mdraw(ctx, Row(r("sin"), r("("), NEGX, r(")"), op("="), T("−", "lmm"), r("sin"), Sp(0.17), v("x")), 960, 170, 72,
              CREAM, oa, "c")
        text(ctx, "odd", 1640, 210, 108, CORAL, odd_on, "c", "disp_sb", glow=0.3)
        mdraw(ctx, Row(r("sin"), Sp(0.17), v("x")), 170, 200, 84, CORAL, odd_on)


# ================================================================================================ TRICK (the halfway elastic)
GT = hk.Graph(960.0, 600.0, 290.0, 118.0)


def f(x):
    return 0.9 + 0.45 * x + 0.35 * math.sin(1.6 * x) + 0.12 * x * x


def fm(x):
    return f(-x)


def even(x):
    return (f(x) + f(-x)) / 2


def odd(x):
    return (f(x) - f(-x)) / 2


XL, XR = -2.85, 2.85
pip_t = hk.pip_at(150.0, -90.0, GT.oy, 1.0)
pip_t.key(C("trick") - 1.0, POSES["stand"])
t_in = pip_t.walk(C("trick") - 0.6, GT.X(XL) - 34.0, pace="walk")     # walks on as the trick is announced
pip_t.key(t_in + 0.2, POSES["wave_a"], hold=0.2)
pip_t.key(t_in + 0.7, POSES["stand"])
T_WALK = C("halfway") - 0.3
HOLD_R = P(sN=150, eN=10, sF=-4, eF=12, head=-14)            # an arm raised to the elastic
pip_t.key(T_WALK - 0.2, HOLD_R)
t_walk_end = pip_t.walk(T_WALK, GT.X(XR) - 30, pace="walk")
pip_t.key(t_walk_end + 0.3, POSES["stand"])
pip_t.look(C("negf") - 0.4, C("oddpart") + 1.0, (GT.X(0.0), GT.Y(-1.0)))
pip_t.key(C("prove") - 0.3, POSES["stand"])
pip_t.bake(t_end=C("c1") + 2)
EL_DX = 34.0
T_ODD0 = C("oddpart") - 0.6
T_ODD1 = C("oddpart") + 1.9


def even_x_now(t):
    """the data x where Pip's elastic is (the even trace reaches here)"""
    px = pip_t.root(t)[0] + EL_DX
    return clamp((px - GT.ox) / GT.sx, XL, XR)


def draw_TRICK_layer(ctx, t, dim=1.0):
    c = ctx.c
    hk.boardwalk(c, GT.oy)
    hk.mirror(ctx, GT.ox, 300, GT.oy, dim, glint=math.sin(flip_phase(t, C("mirror"), 0.9)) ** 2)
    tk = vis(t, C("trick") - 0.1, C("f") + 0.8, 0.3, 0.5) * dim
    if tk > 0:
        sc, al = kit.pop(t, C("trick") - 0.1)
        text(ctx, "the halfway trick", 960, 300, 84 * sc, YELLOW, tk * al, "c", "disp_sb", glow=0.25)
        # the elastic and its bead, waiting to be used
        bx, by0, by1 = 960, 380, 520
        hk.elastic(ctx, bx, by0 + 10 * math.sin(2.1 * t), by1 + 8 * math.sin(1.7 * t + 1), tk, TEAL)
    fpts = GT.pts(f, XL, XR, 280)
    du = smoother(clamp((t - C("f") + 0.2) / 1.1))
    hk.draw_pts(ctx, hk.grown(fpts, du), CREAM, dim, 5, 0.3, tip=du < 1)
    mpts = GT.pts(f, XL, XR, 280)
    if t > C("mirror") - 0.05:
        mir = hk.flip_y(mpts, GT.ox, flip_phase(t, C("mirror"), 0.9), GT.oy)
        hk.draw_pts(ctx, mir, LILAC, dim, 5, 0.3)
    if t > C("negf") - 0.05:
        refl = hk.flip_x(hk.flip_y(mpts, GT.ox, math.pi), GT.oy, flip_phase(t, C("negf"), 0.9))
        hk.draw_pts(ctx, refl, LILAC, dim, 4.5, 0.25, dash=[18, 12])
        hk.ripple(ctx, GT.X(0.3), GT.oy, t, C("negf") + 0.4)
    # even trace (the bead on Pip's elastic)
    if t > T_WALK - 0.2:
        xn = even_x_now(t) if t < C("negf") else XR
        epts = GT.pts(even, XL, xn, 220)
        hk.draw_pts(ctx, epts, TEAL, dim, 6, 0.4)
        if t < C("negf") - 0.3 and t < t_walk_end + 0.6:
            hk.elastic(ctx, GT.X(xn), GT.Y(f(xn)), GT.Y(f(-xn)), dim, TEAL)
    # odd trace, swept by the elastic on its own
    if t > T_ODD0:
        u = smoother(clamp((t - T_ODD0) / (T_ODD1 - T_ODD0)))
        xo = lerp(XL, XR, u)
        hk.draw_pts(ctx, GT.pts(odd, XL, xo, 220), CORAL, dim, 6, 0.4)
        if u < 1:
            hk.elastic(ctx, GT.X(xo), GT.Y(f(xo)), GT.Y(-f(-xo)), dim, CORAL)
    # labels
    mdraw(ctx, Row(v("f"), r("("), v("x"), r(")")), GT.X(2.2), GT.Y(f(2.2)) - 30, 64, CREAM, dim * smooth(clamp((t - C("f") - 0.4) / 0.4)))
    mdraw(ctx, Row(v("f"), r("("), NEGX, r(")")), GT.X(-2.2), GT.Y(f(2.2)) - 30, 64, LILAC,
          dim * smooth(clamp((t - C("mirror") - 0.6) / 0.4)), "c")
    mdraw(ctx, Row(T("−", "lmm"), v("f"), r("("), NEGX, r(")")), GT.X(-2.35), GT.Y(-f(2.35)) + 70, 58, LILAC,
          dim * smooth(clamp((t - C("negf") - 0.5) / 0.4)), "c")
    return fpts


def even_formula(rgb=TEAL):
    return Frac(Row(fx(), op("+"), fx(True)), r("2"), rgb=rgb)


def odd_formula(rgb=CORAL):
    return Frac(Row(fx(), op("−"), fx(True)), r("2"), rgb=rgb)


def draw_TRICK(ctx, t):
    c = ctx.c
    draw_TRICK_layer(ctx, t)
    kit.label(ctx, "even part", GT.X(-1.6), GT.Y(even(-1.6)) + 58, t, C("evenpart"), 44, TEAL, "disp_sb", "c")
    sa = smooth(clamp((t - C("sum")) / 0.4))
    if sa > 0:
        mdraw(ctx, even_formula(), 700, 200, 66, TEAL, sa, "c")
    kit.label(ctx, "odd part", GT.X(-1.6), GT.Y(odd(-1.6)) + 64, t, C("oddpart") + 0.3, 46, CORAL, "disp_sb", "c")
    da = smooth(clamp((t - C("diff")) / 0.4))
    if da > 0:
        mdraw(ctx, odd_formula(), 1220, 200, 66, CORAL, da, "c")
    pip_t.draw(c, t)


# ================================================================================================ PROOF (swap the terms)
def _num_child_x(frac, S, x_frac, k):
    """screen x of child k of a Frac's numerator row, given the Frac's left x"""
    nw = frac.num.size(S)[0]
    w = frac.size(S)[0]
    return x_frac + (w - nw) / 2 + frac.num.offsets(S)[k]


def draw_PROOF(ctx, t):
    c = ctx.c
    back = smooth(clamp((t - C("back") + 0.1) / 0.6))
    draw_TRICK_layer(ctx, t, 1.0)
    panel = smooth(clamp((t - C("prove") + 0.3) / 0.5)) * (1 - smooth(clamp((t - C("back") - 0.7) / 0.6)))
    if back > 0:                                        # the two parts add back onto f
        hk.draw_pts(ctx, GT.pts(f, XL, XR, 280), YELLOW, back * there_and_back(clamp((t - C("back") - 0.4) / 2.6)), 8, 0.8)
    if panel > 0.003:
        with kit.layer(ctx, panel):
            c.drawRect(skia.Rect.MakeXYWH(110, 80, 1700, 760), paint(hk.NAVY_D, 0.9))
            kit.card(ctx, 110, 80, 1700, 760, 1.0)
            S = 74
            y1, y2, y3 = 250.0, 480.0, 720.0
            xl = 560.0
            # even: E(-x) = (f(-x) + f(x))/2 = E(x)
            sw = in_out_cubic(clamp((t - C("swap") - 0.1) / 0.9))
            mdraw(ctx, Row(v("E"), r("("), NEGX, r(")"), op("=")), xl, y1, S, TEAL, 1.0, "r")
            wfr = _swap_frac(ctx, xl + 10, y1, S, TEAL, 1.0, sw, "+")
            ok = smooth(clamp((t - C("nochange")) / 0.4))
            x2 = xl + 20 + wfr
            _, x3 = mdraw(ctx, Row(op("="), v("E"), r("("), v("x"), r(")")), x2, y1, S, TEAL, ok)
            text(ctx, "nothing changes", x3 + 40, y1 - 14, 44, TEAL, ok, "l", "disp_sb")
            # odd: O(-x) = (f(-x) - f(x))/2 = -O(x)
            B = smooth(clamp((t - C("flipsign") + 0.9) / 0.4))
            sw2 = in_out_cubic(clamp((t - C("flipsign") + 0.5) / 0.9))
            mdraw(ctx, Row(v("O"), r("("), NEGX, r(")"), op("=")), xl, y2, S, CORAL, B, "r")
            wfr2 = _swap_frac(ctx, xl + 10, y2, S, CORAL, B, sw2, "−")
            fl = smooth(clamp((t - C("flipsign")) / 0.4))
            _, x4 = mdraw(ctx, Row(op("="), T("−", "lmm"), v("O"), r("("), v("x"), r(")")), xl + 20 + wfr2, y2, S, CORAL, B * fl)
            text(ctx, "flips the sign", x4 + 40, y2 - 14, 44, CORAL, B * fl, "l", "disp_sb")
            # add both: the f(-x) terms cancel and f(x) is back
            D = smooth(clamp((t - C("addboth") + 0.1) / 0.4))
            if D > 0:
                cancel = smooth(clamp((t - C("cancel")) / 0.5))
                num = Row(fx(), op("+"), Row(fx(True), a=1 - 0.55 * cancel), op("+"), fx(), op("−"),
                          Row(fx(True), a=1 - 0.55 * cancel))
                fr = Frac(num, r("2"))
                lhs = Row(v("E"), op("+"), v("O"), op("="))
                xf = xl + 10
                mdraw(ctx, lhs, xl, y3, S, CREAM, D, "r")
                fr.draw(ctx, xf, y3, S, CREAM, D)
                wf = fr.size(S)[0]
                if cancel > 0:
                    for k in (2, 6):
                        xa = _num_child_x(fr, S, xf, k)
                        wk = mwidth(num.items[k], S)
                        yy = y3 - 0.25 * S - 0.12 * S - 0.22 * S - 0.3 * S
                        c.drawLine(xa - 6, yy + 16, xa - 6 + (wk + 12) * cancel, yy - 16, paint(CORAL, D, 6))
                bk = smooth(clamp((t - C("back")) / 0.4))
                mdraw(ctx, Row(op("="), fx()), xf + wf + 10, y3, S + 6, YELLOW, D * bk)
                if bk > 0:
                    text(ctx, "f is back", xf + wf + 250, y3 - 14, 44, YELLOW, D * bk, "l", "disp_sb")
    ea = smooth(clamp((t - C("eplus")) / 0.4))
    if ea > 0:
        kit.card(ctx, 960 - 600, 70, 1200, 110, ea)
        kit.runs(ctx, [("every function = ", CREAM, "disp_sb"), ("even part", TEAL, "disp_sb"), (" + ", CREAM, "disp_sb"),
                       ("odd part", CORAL, "disp_sb")], 960, 142, 52, ea, "c")


def _swap_frac(ctx, x, y, S, rgb, a, sw, sign):
    """(f(x) ± f(-x))/2 with the two terms trading places as sw goes 0 -> 1; returns the width"""
    A, B = fx(), fx(True)
    wa, wb = mwidth(A, S), mwidth(B, S)
    wop = mwidth(op(sign), S)
    num_w = wa + wop + wb
    w = num_w + 0.24 * S
    if a <= 0.003:
        return w
    axis = y - 0.25 * S
    ny = axis - 0.12 * S - 0.22 * S
    xa0, xb0 = x + 0.12 * S, x + 0.12 * S + wa + wop
    xb1, xa1 = x + 0.12 * S, x + 0.12 * S + wb + wop
    arc = 0.6 * S * math.sin(math.pi * sw)
    mdraw(ctx, A, lerp(xa0, xa1, sw), ny - arc, S, rgb, a)
    mdraw(ctx, B, lerp(xb0, xb1, sw), ny + arc, S, rgb, a)
    mdraw(ctx, op(sign), lerp(x + 0.12 * S + wa, x + 0.12 * S + wb, sw), ny, S, rgb, a)
    ctx.c.drawRect(skia.Rect.MakeLTRB(x + 0.05 * S, axis - 0.028 * S, x + w - 0.05 * S, axis + 0.028 * S), paint(rgb, a))
    mdraw(ctx, r("2"), x + w / 2, axis + 0.14 * S + 0.70 * S, S, rgb, a, "c")
    return w
