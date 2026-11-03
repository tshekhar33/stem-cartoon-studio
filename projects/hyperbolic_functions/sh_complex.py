"""COMPLEX (7:04-7:58), SIGN (7:58-8:13), COIN (8:13-8:15) and the OUTRO and end screen.
Euler's formula beside ours; x -> ix; cos x = cosh(ix), sin x = sinh(ix)/i; check cosh(ix) directly; y -> iy turns
the hyperbola back into the circle; two sides of one coin."""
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
import sh_series as SS

PINK = hk.hx("#F78FB3")


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


def iv():
    return T("𝑖", "lmm", VIOLET)


def ix():
    return Row(iv(), v("x"))


def paren(node):
    return Row(r("("), node, r(")"))


EQX = 760.0        # where the "=" signs line up
S = 78


def side_by_side(ctx, lhs, rhs, y, a, rgb=CREAM):
    """lhs = rhs with the "=" centred on EQX; lhs None draws only the right side"""
    if lhs is not None:
        mdraw(ctx, Row(lhs, op("=")), EQX + mwidth(op("="), S) / 2, y, S, rgb, a, "r")
    mdraw(ctx, rhs, EQX + mwidth(op("="), S) / 2, y, S, rgb, a)


def draw_COMPLEX(ctx, t):
    SS.sky_panel(ctx, t, 1.0)
    c = ctx.c
    clear = smooth(clamp((t - C("check") + 0.1) / 0.5))
    A = 1.0 - clear
    # "complex numbers": the i arrives before Euler does, then flies into the exponent of e^{ix} on the word "i"
    y1 = 260.0
    t_e, t_i, t_x, t_eq = wt("x2", "e"), wt("x2", "i"), wt("x2", "x"), wt("x2", "equals")
    lhs_w = mwidth(Row(ex(ix()), op("=")), S)
    exp_x = EQX + mwidth(op("="), S) / 2 - lhs_w + mwidth(v("e"), S) + 0.02 * S   # left edge of the exponent i
    exp_y, exp_s = y1 - 0.42 * S, 0.64 * S
    ia = smooth(clamp((t - C("complex") + 0.1) / 0.3)) * (1.0 - smooth(clamp((t - t_i - 0.05) / 0.1)))
    if ia > 0:
        sc, al_ = kit.pop(t, C("complex") - 0.1)
        fl = in_out_cubic(clamp((t - (t_i - 0.85)) / 0.85))
        big = 260 * sc
        size = lerp(big, exp_s, fl)
        wbig = mwidth(T("𝑖", "lmm"), big)
        x = lerp(960 - wbig / 2, exp_x, fl)
        y = lerp(600, exp_y, fl)
        mdraw(ctx, T("𝑖", "lmm", VIOLET), x, y, size, VIOLET, ia * al_)
        ctx.g.drawCircle(x + mwidth(T("𝑖", "lmm"), size) / 2, y - 0.3 * size, 0.45 * size, paint(VIOLET, 0.5 * ia))
        ia2 = 1.0 - smooth(clamp((t - t_e + 0.6) / 0.4))
        mdraw(ctx, Row(Sup(iv(), r("2")), op("="), T("−", "lmm"), r("1")), 960, 780, 64, CREAM,
              ia2 * smooth(clamp((t - C("complex") - 0.4) / 0.4)), "c")
    eu = vis(t, C("euler") - 0.05, C("theorem") - 0.1, 0.3, 0.4) * (1.0 - smooth(clamp((t - C("check") + 0.1) / 0.5)))
    if eu > 0:
        text(ctx, "Euler's formula", EQX, 140, 46, SKY, eu, "c", "disp_sb")
    y1, y2, y3, y4 = 260.0, 420.0, 600.0, 770.0
    # Euler, written word by word: e, then the i lands in the exponent, x, =, cos x, + i sin x
    e1 = smooth(clamp((t - t_e + 0.15) / 0.4)) * A
    e1r = smooth(clamp((t - wt("x2", "cosine") + 0.1) / 0.4)) * A
    e1i = smooth(clamp((t - wt("x2", "plus") + 0.1) / 0.4)) * A
    a_i = lambda tt: 1.0 if tt >= t_i - 0.02 else 0.0
    a_x = lambda tt: smooth(clamp((tt - t_x + 0.1) / 0.25))
    a_q = lambda tt: smooth(clamp((tt - t_eq + 0.1) / 0.25))
    euler_lhs = Sup(v("e"), Row(Row(iv(), a=a_i), Row(v("x"), a=a_x)))
    mdraw(ctx, Row(euler_lhs, Row(op("="), a=a_q)), EQX + mwidth(op("="), S) / 2, y1, S, CREAM, e1, "r")
    side_by_side(ctx, None, Row(Row(r("cos"), Sp(0.17), v("x"), rgb=SKY, a=e1r / max(e1, 1e-3) if e1 > 0 else 0),
                                    Row(op("+"), iv(), Sp(0.1), r("sin"), Sp(0.17), v("x"), rgb=PINK, a=e1i / max(e1, 1e-3) if e1 > 0 else 0)),
                 y1, e1)
    # ours, then x -> ix
    rp = in_out_cubic(clamp((t - C("repl")) / 0.9))
    e2 = smooth(clamp((t - wt("x3", "e") + 0.15) / 0.4)) * A
    e2r = smooth(clamp((t - wt("x3", "hyperbolic") + 0.1) / 0.4))
    e2i = smooth(clamp((t - wt("x3", "plus") + 0.1) / 0.4))
    if rp < 1:
        side_by_side(ctx, ex("x"), Row(Row(r("cosh"), Sp(0.17), v("x"), rgb=TEAL, a=e2r),
                                       Row(op("+"), r("sinh"), Sp(0.17), v("x"), rgb=CORAL, a=e2i)), y2, e2 * (1 - rp))
    if rp > 0:
        side_by_side(ctx, ex(ix()), Row(Row(r("cosh"), paren(ix()), rgb=TEAL), Row(op("+"), r("sinh"), paren(ix()), rgb=CORAL)),
                     y2, e2 * rp)
        mt = smooth(clamp((t - C("matching")) / 0.4)) * A
        if mt > 0:
            lx = EQX - 120
            kit.glow_ring(ctx, lx, y1 - 30, 60, YELLOW, mt * there_and_back(clamp((t - C("matching")) / 1.4)))
            kit.glow_ring(ctx, lx, y2 - 30, 60, YELLOW, mt * there_and_back(clamp((t - C("matching")) / 1.4)))
            text(ctx, "same left side", lx - 90, (y1 + y2) / 2 - 10, 44, YELLOW, mt, "r", "disp_sb")
    tg = smooth(clamp((t - C("theorem")) / 0.4)) * A
    if tg > 0:
        kit.card(ctx, 1530, y1 - 62, 270, 76, tg, border=SKY, r=38)
        text(ctx, "theorem", 1665, y1 - 12, 40, SKY, tg, "c", "disp_sb")
    td = smooth(clamp((t - C("defn")) / 0.4)) * A
    if td > 0:
        kit.card(ctx, 1530, y2 - 62, 270, 76, td, border=TEAL, r=38)
        text(ctx, "definition", 1665, y2 - 12, 40, TEAL, td, "c", "disp_sb")
    al = vis(t, C("alike") - 0.1, C("repl") - 0.1, 0.3, 0.4) * A
    if al > 0:
        for dx in (-120, 160, 470):
            kit.dashed(c, EQX + dx, y1 + 30, EQX + dx, y2 - 80, YELLOW, 0.8 * al, 3, 10, 8)
        text(ctx, "they look alike", EQX - 210, (y1 + y2) / 2 - 10, 44, YELLOW, al, "r", "disp_sb")
    # real and imaginary parts
    rr = smooth(clamp((t - C("reim")) / 0.4)) * A
    if rr > 0:
        text(ctx, "real", EQX + 160, y1 + 60, 34, SKY, rr, "c", "disp_sb")
        text(ctx, "imaginary", EQX + 470, y1 + 60, 34, PINK, rr, "c", "disp_sb")
    c1 = smooth(clamp((t - C("cosrel")) / 0.4)) * A
    side_by_side(ctx, Row(r("cos"), Sp(0.17), v("x")), Row(r("cosh"), paren(ix())), y3, c1, SKY)
    c2 = smooth(clamp((t - C("sinrel")) / 0.4)) * A
    side_by_side(ctx, Row(r("sin"), Sp(0.17), v("x")), Frac(Row(r("sinh"), paren(ix())), iv()), y4, c2, PINK)
    # check the first one directly
    if clear > 0:
        f1 = smooth(clamp((t - C("ixform") + 0.2) / 0.5))
        node = Row(r("cosh"), paren(ix()), op("="), Frac(Row(ex(ix()), op("+"), ex(Row(T("−", "lmm"), iv(), v("x")))), r("2")))
        x0, x1 = mdraw(ctx, node, 900, 470, 92, TEAL, clear * f1, "c")
        f2 = smooth(clamp((t - C("cosformula")) / 0.4))
        if f2 > 0:
            mdraw(ctx, Row(op("="), r("cos"), Sp(0.17), v("x")), x1 + 10, 470, 92, SKY, clear * f2)
            kit.underline(ctx, x1 + 80, x1 + 310, 500, clear * f2)
        kit.label(ctx, "check it directly", 960, 230, t, C("check"), 50, CREAM, "disp_sb", "c", clear)
        kit.label(ctx, "exactly the formula for cosine  ✓", 960, 700, t, C("cosformula") + 0.3, 46, SKY, "disp_sb", "c", clear)


# ================================================================================================ SIGN (y -> iy)
def draw_SIGN(ctx, t):
    c = ctx.c
    G = SG.GG
    hk.boardwalk(c, G.oy)
    hk.mirror(ctx, G.ox, 60, G.oy, 0.8)
    mk = in_out_cubic(clamp((t - C("becomes")) / 1.6))
    if mk <= 0:
        hk.draw_pts(ctx, SG.circle_pts(G), SKY, 0.45, 5, 0.2)
        for sg in (1.0, -1.0):
            hk.draw_pts(ctx, SG.hyper_pts(G, -1.95, 1.95, sg), GOLD, 1.0, 5.5, 0.4)
    else:
        k = -1 + 2 * mk
        right, left = SG.conic_pts(G, k)
        rgb = tuple(lerp(p, q, mk) for p, q in zip(GOLD, SKY))
        hk.draw_pts(ctx, right, rgb, 1.0, 5.5, 0.4)
        hk.draw_pts(ctx, left, rgb, 1.0, 5.5, 0.4)
    sub = smooth(clamp((t - C("yiy") + 0.1) / 0.5))
    pm = smooth(clamp((t - C("minusplus")) / 0.5))
    y = 150
    if sub <= 0:
        mdraw(ctx, SG.x2("y", "−"), 960, y, 80, GOLD, smooth(clamp((t - C("remsign")) / 0.4)), "c")
    elif pm < 1:
        node = Row(Sup(v("x"), r("2")), op("−"), Sup(paren(Row(iv(), v("y"))), r("2")), op("="), r("1"))
        mdraw(ctx, node, 960, y, 80, GOLD, sub * (1 - pm), "c")
    if pm > 0:
        mdraw(ctx, SG.x2("y", "+"), 960, y, 80, SKY, pm, "c")
        text(ctx, "the minus becomes a plus", 960, 245, 44, YELLOW, pm * (1 - mk), "c", "disp_sb")
    mdraw(ctx, Row(v("y"), op("→"), iv(), v("y")), 300, 150, 70, VIOLET, vis(t, C("yiy"), C("coin"), 0.3, 0.3), "c")


# ================================================================================================ COIN
def face_circle(ctx):
    G = hk.Graph(0, 0, 120, 120)
    hk.draw_pts(ctx, [G.P(math.cos(2 * math.pi * i / 120), math.sin(2 * math.pi * i / 120)) for i in range(121)], SKY, 1.0, 7, 0.4)
    mdraw(ctx, Row(r("cos"), r(","), Sp(0.2), r("sin")), 0, 190, 50, SKY, 1.0, "c")


def face_hyper(ctx):
    G = hk.Graph(0, 0, 70, 70)
    for sg in (1.0, -1.0):
        hk.draw_pts(ctx, [G.P(sg * math.cosh(-1.6 + 3.2 * i / 80), math.sinh(-1.6 + 3.2 * i / 80)) for i in range(81)], GOLD, 1.0, 7, 0.4)
    mdraw(ctx, Row(r("cosh"), r(","), Sp(0.2), r("sinh")), 0, 190, 50, GOLD, 1.0, "c")


def draw_COIN(ctx, t):
    c = ctx.c
    a = smooth(clamp((t - C("coin") + 0.3) / 0.5))
    phi = math.pi * 0.9 * max(0.0, t - C("coin") - 0.4)
    hk.coin(ctx, 960, 470, 250, phi, face_circle, face_hyper, a)
    kit.label(ctx, "two sides of the same coin", 960, 860, t, C("coin") + 0.2, 56, CREAM, "disp_sb", "c", a)
    kit.label(ctx, "trig", 520, 480, t, C("coin") + 0.5, 60, SKY, "disp_sb", "c", a)
    kit.label(ctx, "hyperbolic trig", 1440, 480, t, C("coin") + 0.8, 60, GOLD, "disp_sb", "c", a)


# ================================================================================================ OUTRO and END
T_END = C.narration_end + 0.2
pip_o = hk.pip_at(220.0, 760.0, 640.0, 1.0)
pip_o.key(-1.0, POSES["stand"])
pip_o.key(C("enjoy") + 0.1, POSES["wave_a"], hold=0.1)
for k in range(5):
    pip_o.key(C("enjoy") + 0.5 + 0.42 * k, POSES["wave_b"] if k % 2 == 0 else POSES["wave_a"])
pip_o.key(C("enjoy") + 2.7, POSES["stand"])
pip_o.key(C("comments") + 0.2, POSES["point"], hold=1.2)
pip_o.key(C("comments") + 2.0, POSES["stand"])
pip_o.walk(C.narration_end + 0.4, 960.0, pace="walk")   # between the end-screen slots, clear of both
pip_o.key(T_END + 4.0, POSES["wave_a"], hold=0.1)
for k in range(4):
    pip_o.key(T_END + 4.4 + 0.42 * k, POSES["wave_b"] if k % 2 == 0 else POSES["wave_a"])
pip_o.key(T_END + 6.4, POSES["stand"])
pip_o.bake(t_end=C.duration + 1)


def draw_OUTRO(ctx, t):
    c = ctx.c
    hk.boardwalk(c, 640.0)
    e = smooth(clamp((t - T_END) / 0.6))
    G = hk.Graph(1260.0, 640.0, 120.0, 120.0)
    hk.draw_pts(ctx, [G.P(math.cosh(-1.5 + 3 * i / 100), math.sinh(-1.5 + 3 * i / 100)) for i in range(101)], GOLD, 0.6 * (1 - e), 5, 0.3)
    hk.draw_pts(ctx, [G.P(math.cos(2 * math.pi * i / 120), math.sin(2 * math.pi * i / 120)) for i in range(121)], SKY, 0.6 * (1 - e), 5, 0.3)
    kit.lantern(ctx, G.ox - 2, G.oy - 46, 1.0 - e, 1.0)
    ca = vis(t, C("comments") - 0.1, T_END + 0.2, 0.3, 0.4)
    if ca > 0:
        sc, al = kit.pop(t, C("comments"))
        bx, by = 960, 200
        c.save(); c.translate(bx, by); c.scale(sc, sc); c.translate(-bx, -by)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 300, by - 56, 600, 104), 52, 52)
        c.drawRRect(rr, paint(CREAM, 0.95 * al * ca))
        tail = skia.Path(); tail.moveTo(bx - 80, by + 44); tail.lineTo(bx - 120, by + 92); tail.lineTo(bx - 30, by + 46); tail.close()
        c.drawPath(tail, paint(CREAM, 0.95 * al * ca))
        text(ctx, "questions? leave a comment", bx, by + 14, 40, hk.NAVY, al * ca, "c", "disp_sb")
        c.restore()
    if e > 0:
        with kit.layer(ctx, e):
            c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint(hk.NAVY_T, 0.55))
            kit.label(ctx, "Keep exploring", 960, 140, t, T_END + 0.1, 60, CREAM, "disp_sb", "c")
            for i, lab in enumerate(("watch next", "for you")):
                x = 200 + i * 820
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, 200, 700, 394), 22, 22)
                c.drawRRect(rr, paint(NAVY_D_, 0.85))
                p = paint(CREAM, 0.35, 2.5); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                c.drawRRect(rr, p)
                text(ctx, lab, x + 350, 410, 34, CREAM, 0.45, "c", "disp_m")
            br = 1.0 + 0.04 * math.sin(2 * math.pi * t / 1.7)
            c.drawCircle(1180, 760, 84 * br, paint(CORAL, 0.15)); c.drawCircle(1180, 760, 84 * br, paint(CORAL, 0.7, 3))
            text(ctx, "subscribe", 1180, 770, 30, CREAM, 0.85, "c", "disp_sb")
            text(ctx, "Neutron & Numbers", 1520, 775, 44, CREAM, 0.9, "c", "disp_sb")
    pip_o.draw(c, t)


NAVY_D_ = hk.NAVY_D
