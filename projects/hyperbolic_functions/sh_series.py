"""SERIES (3:02-3:31) and DERIV (3:31-3:54): the series of e^x, coloured by parity and split into cosh and sinh;
then one term differentiated (the power drops, the factorial cancels) and the loop cosh -> sinh -> cosh."""
import math

import skia

from film_base import *
import kit
import hk
from hk import (T, Row, Sup, Frac, Sp, v, r, op, ex, fn, mdraw, mwidth, TEAL, LILAC, SKY, GOLD, CORAL, CREAM, YELLOW)
from kit import paint, text


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


def term(n):
    if n == 0:
        return r("1")
    if n == 1:
        return v("x")
    return Frac(Sup(v("x"), r(str(n))), r(f"{n}!"))


S = 88
PLUS = op("+")
DOTS = Row(op("+"), T("⋯", "lmm"))
Y1, Y2, Y3 = 290.0, 545.0, 770.0


def layout(prefix, ns, x_center):
    """x positions of each term index in a row 'prefix t0 + t1 + ... + ⋯' centred on x_center"""
    w = mwidth(prefix, S) + sum(mwidth(term(n), S) for n in ns) + mwidth(PLUS, S) * (len(ns) - 1) + mwidth(DOTS, S)
    x = x_center - w / 2
    pos = {"prefix": x}
    x += mwidth(prefix, S)
    plus = []
    for i, n in enumerate(ns):
        if i:
            plus.append(x); x += mwidth(PLUS, S)
        pos[n] = x; x += mwidth(term(n), S)
    pos["plus"] = plus
    pos["dots"] = x
    return pos


PRE1 = Row(ex("x"), op("="))
PRE2 = Row(r("cosh"), Sp(0.17), v("x"), op("="))
PRE3 = Row(r("sinh"), Sp(0.17), v("x"), op("="))
L1 = layout(PRE1, [0, 1, 2, 3, 4, 5], 960)
L2 = layout(PRE2, [0, 2, 4], 900)
L3 = layout(PRE3, [1, 3, 5], 900)


def appear_t(n):
    return {0: wt("s3", "one"), 1: wt("s3", "x", 1), 2: wt("s3", "x", 2), 3: wt("s3", "x", 3),
            4: wt("s3", "so") - 0.1, 5: wt("s3", "so") + 0.15}[n]


def sky_panel(ctx, t, a):
    c = ctx.c
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint(hk.NAVY_T, 0.86 * a))
    for i, (x, y, rr, b) in enumerate(kit._STARS[:120]):
        c.drawCircle(x, y * 1.8, rr, paint(CREAM, a * (0.12 + 0.35 * b) * (0.75 + 0.25 * math.sin(t * (0.6 + b) + i))))


def term_col(n, t):
    e = smooth(clamp((t - C("evenpow")) / 0.4)); o = smooth(clamp((t - C("oddpow")) / 0.4))
    if n % 2 == 0:
        return tuple(lerp(p, q, e) for p, q in zip(CREAM, TEAL))
    return tuple(lerp(p, q, o) for p, q in zip(CREAM, CORAL))


def draw_SERIES(ctx, t):
    sky_panel(ctx, t, 1.0)
    c = ctx.c
    # chips: "if you know Taylor series", "skip ahead"
    kit.label(ctx, "if you know Taylor series: a cool fact", 100, 120, t, C("taylor"), 42, CREAM, "disp_sb", "l",
              vis(t, C("taylor"), C("split") + 0.5, 0.3, 0.5))
    ka = vis(t, C("skip") - 0.05, C("series") + 1.5, 0.3, 0.5)
    if ka > 0:
        kit.card(ctx, 1440, 70, 380, 76, ka, border=YELLOW, r=38)
        text(ctx, "skip to 3:31", 1610, 120, 38, YELLOW, ka, "c", "disp_sb")
        tri = skia.Path(); tri.moveTo(1736, 94); tri.lineTo(1736, 130); tri.lineTo(1766, 112); tri.close()
        c.drawPath(tri, paint(YELLOW, ka))
    sp = in_out_cubic(clamp((t - C("split")) / 1.3))
    lab = smooth(clamp((t - C("split") - 0.6) / 0.6))
    row1 = 1.0 - sp
    # ask first: "e^x = ?" waits on the row before the terms arrive
    pa = smooth(clamp((t - C("taylor") - 0.4) / 0.5))
    if pa > 0:
        mdraw(ctx, PRE1, L1["prefix"], Y1, S, YELLOW, pa * max(row1, 0.0))
        qa = pa * (1 - smooth(clamp((t - appear_t(0) + 0.3) / 0.3)))
        if qa > 0:
            text(ctx, "?", L1[0] + 30, Y1, 1.1 * S, YELLOW, qa * (0.75 + 0.25 * math.sin(4 * t)), "c", "disp_sb", glow=0.3)
    for i, x in enumerate(L1["plus"]):
        n = [0, 1, 2, 3, 4, 5][i + 1]
        a = smooth(clamp((t - appear_t(n) + 0.25) / 0.3)) * row1
        mdraw(ctx, PLUS, x, Y1, S, CREAM, a)
    mdraw(ctx, DOTS, L1["dots"], Y1, S, CREAM, smooth(clamp((t - wt("s3", "on") + 0.1) / 0.4)) * row1)
    for n in range(6):
        a = smooth(clamp((t - appear_t(n) + 0.1) / 0.35))
        if a <= 0:
            continue
        L = L2 if n % 2 == 0 else L3
        yy = Y2 if n % 2 == 0 else Y3
        k = in_out_cubic(clamp((t - C("split") - 0.08 * n) / 1.1))
        x = lerp(L1[n], L[n], k)
        y = lerp(Y1, yy, k) - 60 * math.sin(math.pi * k)
        mdraw(ctx, term(n), x, y, S, term_col(n, t), a)
    # the new rows' plus signs, dots and names
    for L, yy, rgb, pre, tg in ((L2, Y2, TEAL, PRE2, "coshser"), (L3, Y3, CORAL, PRE3, "sinhser")):
        for x in L["plus"]:
            mdraw(ctx, PLUS, x, yy, S, rgb, lab)
        mdraw(ctx, DOTS, L["dots"], yy, S, rgb, lab)
        mdraw(ctx, pre, L["prefix"], yy, S, rgb, smooth(clamp((t - C(tg) + 0.2) / 0.4)))
    # the parity labels appear under the full row, then ride the split to their own rows
    mv = in_out_cubic(clamp((t - C("split") - 0.2) / 1.2))
    kit.label(ctx, "even powers", lerp(720, 1660, mv), lerp(445, Y2 - 6, mv), t, C("evenpow"), 44, TEAL, "disp_sb", "c")
    kit.label(ctx, "odd powers", lerp(1200, 1660, mv), lerp(445, Y3 - 6, mv), t, C("oddpow"), 44, CORAL, "disp_sb", "c")


# ================================================================================================ DERIV
def draw_DERIV(ctx, t):
    sky_panel(ctx, t, 1.0)
    c = ctx.c
    fin = smooth(clamp((t - C("dcosh") + 0.3) / 0.5))
    rows_a = 1.0 - fin
    # the two rows stay (from SERIES)
    for L, yy, rgb, pre, ns in ((L2, Y2, TEAL, PRE2, [0, 2, 4]), (L3, Y3, CORAL, PRE3, [1, 3, 5])):
        mdraw(ctx, pre, L["prefix"], yy, S, rgb, rows_a)
        for x in L["plus"]:
            mdraw(ctx, PLUS, x, yy, S, rgb, rows_a)
        mdraw(ctx, DOTS, L["dots"], yy, S, rgb, rows_a)
        for n in ns:
            hi = there_and_back(clamp((t - C("prev") - 0.6) / 1.4)) if n == 3 else 0.0
            mdraw(ctx, term(n), L[n], yy, S, rgb, rows_a)
            if hi > 0:
                w = mwidth(term(n), S)
                kit.glow_ring(ctx, L[n] + w / 2, yy - 28, 84, YELLOW, hi)
    da = smooth(clamp((t - C("diffr")) / 0.4)) * rows_a
    mdraw(ctx, Frac(v("d"), Row(v("d"), v("x"))), L2["prefix"] - 20, Y2, S, YELLOW, da, "r")
    # the demonstration on one term, at the top
    dm = vis(t, C("diffr") + 0.2, C("dcosh") - 0.2, 0.4, 0.4)
    if dm > 0:
        y = 215.0
        drop = in_out_cubic(clamp((t - C("powdown")) / 0.8))
        canc = smooth(clamp((t - C("cancels")) / 0.6))
        x0 = 800.0
        # d/dx  x^4/4!  =  4 x^3 / 4!  =  x^3 / 3!
        mdraw(ctx, Row(Frac(v("d"), Row(v("d"), v("x"))), Sp(0.1), term(4)), x0, y, 80, TEAL, dm, "r")
        mdraw(ctx, op("="), x0 + 10, y, 80, CREAM, dm * smooth(clamp((t - C("powdown") + 0.2) / 0.3)))
        xs = x0 + 10 + mwidth(op("="), 80)
        if drop > 0:
            # the exponent 4 travels from the power to the front
            num = Row(Row(r("4"), a=drop), Sup(v("x"), Row(r("3"))))
            den = Row(r("4"), Row(r("·3"), a=canc), r("!"), a=1.0) if canc > 0 else r("4!")
            fr = Frac(num, den)
            mdraw(ctx, fr, xs, y, 80, CREAM, dm * drop)
            if canc > 0.05:
                wf = mwidth(fr, 80)
                c.drawLine(xs + 18, y - 70, xs + 18 + 50 * canc, y - 120, paint(CORAL, dm * canc, 6))
                c.drawLine(xs + wf / 2 - 70, y + 60, xs + wf / 2 - 70 + 50 * canc, y + 10, paint(CORAL, dm * canc, 6))
                res = smooth(clamp((t - C("cancels") - 0.6) / 0.4))
                fly = in_out_cubic(clamp((t - C("prev")) / 1.0))
                rx = lerp(xs + wf + 20 + mwidth(op("="), 80), L3[3], fly)
                ry = lerp(y, Y3, fly)
                mdraw(ctx, op("="), xs + wf + 20, y, 80, CREAM, dm * res)
                if fly > 0:  # a ghost stays behind so the line still reads
                    mdraw(ctx, term(3), xs + wf + 20 + mwidth(op("="), 80), y, 80, CORAL, 0.3 * dm * res)
                mdraw(ctx, term(3), rx, ry, lerp(80, S, fly), CORAL, dm * res)
        text(ctx, "the power comes down, the factorial cancels", 960, 905, 46, CREAM, dm * smooth(clamp((t - C("powdown")) / 0.4)),
             "c", "disp_sb")
    # the results and the loop
    if fin > 0:
        y1, y2 = 390.0, 640.0
        d_ = Frac(v("d"), Row(v("d"), v("x")))
        mdraw(ctx, Row(d_, Sp(0.1), r("cosh"), Sp(0.17), v("x"), op("="), Row(r("sinh"), Sp(0.17), v("x"), rgb=CORAL)), 860, y1,
              112, TEAL, fin, "c")
        f2 = smooth(clamp((t - C("dsinh") + 0.2) / 0.5))
        mdraw(ctx, Row(d_, Sp(0.1), r("sinh"), Sp(0.17), v("x"), op("="), Row(r("cosh"), Sp(0.17), v("x"), rgb=TEAL)), 860, y2,
              112, CORAL, f2, "c")
        if f2 > 0:
            kit.arrow(ctx, (1470, y1 - 40), (1470, y2 - 50), CORAL, f2, 7, 26, glow=0.4, bend=-0.4)
            kit.arrow(ctx, (1570, y2 - 50), (1570, y1 - 40), TEAL, f2, 7, 26, glow=0.4, bend=-0.4)
            text(ctx, "a loop of two", 1520, 820, 50, CREAM, f2, "c", "disp_sb")
