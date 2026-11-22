"""EULER (1:02-1:39, chapter 2): the chapter card; Euler's identity builds term by term, the sum over all whole numbers
equal to the product over the primes; at s = 2, tiles of area 1/n^2 fill a meter to pi^2/6 = 1.6449; the number line
opens into the complex plane; the critical strip; |zeta| over the strip (computed with mpmath), dark valleys where it
drops to zero; the first zero flagged at 1/2 + 14.13i; the plane slides left and each zero adds a wave (Riemann's
formula, computed); 1, 3, 10, 30, 100 waves rebuild the true staircase while Pip conducts; the line at 1/2 glows on
"one exact place"."""
import math

import numpy as np
import skia

from film_base import *
import kit
import proofroom as R
from proofroom import YEL, WHITE, CYAN, ORANGE, GREEN, AMBER, RED, DIM, TEAL
from hk import Row, Frac, Sup, Sp, T, v, r, op, mdraw, mwidth
from mograph.stickrig3 import POSES

T0 = C("e1") - 3.0
T_SUM, T_WHOLE, T_PROD, T_PRIMES = C("sum"), C.word_time("e1", "whole"), C("product"), C.word_time("e1", "primes")
T_TWO, T_ZETA, T_PI2 = C("two"), C.word_time("e2", "zeta"), C("pi2")
T_PLANE, T_STRIP, T_DROPS = C("plane"), C("strip"), C("drops")
T_FIRST, T_HALF, T_Z1 = C("first"), C.word_time("e5", "one-half"), C("z1")
T_WAVE, T_COMB, T_REB, T_EXACT = C("wave"), C("combine"), C("rebuilds"), C("exact")
T_END = C("n1") - 3.0 + 0.9
T_SLIDE = T_WAVE - 0.9

PLA = R.Plane(810.0, 960.0, 300.0, 15.4)          # the big plane (e3-e5)
PLB = R.Plane(200.0, 955.0, 240.0, 15.0)          # the small plane beside the waves (e6-e7)
PS = kit.Plot(800.0, 940.0, 1000.0, 560.0, 60.0, 18.0)       # the staircase being rebuilt
PW = kit.Plot(800.0, 250.0, 1000.0, 130.0, 60.0, 0.5, 0.0, -0.5)   # one wave on its own
NSCHED = [(T_COMB, 1.0), (T_COMB + 0.9, 3.0), (T_COMB + 1.9, 10.0), (T_REB, 30.0), (T_REB + 1.7, 100.0)]


def plane_at(t):
    u = in_out_cubic(clamp((t - T_SLIDE) / 1.1))
    return R.Plane(lerp(PLA.cx, PLB.cx, u), lerp(PLA.cy, PLB.cy, u), lerp(PLA.sx, PLB.sx, u), lerp(PLA.st, PLB.st, u))


def n_waves(t):
    return kf(t, NSCHED, out_cubic) if t >= T_COMB else 0.0


# ---- Pip
pipT = R.pip_on(210.0, 120.0, 1040.0, 1.0)
pipT.key(T_TWO - 0.3, POSES["stand"])
pipT.key(T_TWO + 0.4, POSES["point"], hold=2.0)
pipT.key(T_PI2 + 0.2, POSES["hands_hips"], hold=1.0)
pipT.look(T_TWO, T_PLANE, (700.0, 860.0))
pipT.bake(t_end=T_PLANE + 0.5)

pipP = R.pip_on(230.0, 1500.0, 1050.0, -1.0)
pipP.key(T_STRIP - 0.4, POSES["stand"])
pipP.look(T_STRIP, T_SLIDE, (960.0, 600.0))
pipP.key(T_Z1 + 0.1, POSES["point_up"], hold=2.0)
pipP.key(T_WAVE - 0.6, POSES["stand"])
pipP.bake(t_end=T_SLIDE + 1.0)

pipW = R.pip_on(200.0, 640.0, 1045.0, 1.0)
pipW.key(T_WAVE - 0.4, POSES["stand"])
tt = T_COMB - 0.2
k = 0
while tt < T_REB + 2.4:
    pipW.key(tt, POSES["conduct_a" if k % 2 == 0 else "conduct_b"])
    tt += 0.42; k += 1
pipW.key(T_REB + 2.8, POSES["stand"])
pipW.look(T_WAVE, T_EXACT, (1200.0, 600.0))
pipW.look(T_EXACT, T_END, (330.0, 500.0))
pipW.key(T_EXACT + 0.2, POSES["point_up"], hold=1.0)
pipW.bake(t_end=T_END + 0.5)


def tri(t, t_on, dur=0.35):
    return smooth(clamp((t - t_on) / dur))


def sum_row(t, S=None):
    on = [T_SUM + 0.3 + 0.3 * k for k in range(5)]
    terms = [r("1")]
    for k, n in enumerate((2, 3, 4)):
        terms += [op("+", a=tri(t, on[k + 1])), Frac(r("1"), Sup(r(str(n)), v("s")), a=tri(t, on[k + 1]))]
    terms += [op("+", a=tri(t, on[4])), r("…", a=tri(t, on[4]))]
    return Row(*terms, rgb=WHITE)


def prod_row(t):
    items = []
    for k, p in enumerate((2, 3, 5)):
        a = tri(t, T_PROD + 0.15 + 0.3 * k)
        if k:
            items.append(op("·", a=a))
        items.append(Frac(r("1"), Row(r("1"), op("−"), Sup(r(str(p)), Row(T("−", "lmm"), v("s")))), a=a))
    items += [op("·", a=tri(t, T_PROD + 1.05)), r("…", a=tri(t, T_PROD + 1.05))]
    return Row(*items, rgb=YEL)


def tiles(ctx, t, a):
    c = ctx.c
    x = 260.0
    unit = 210.0
    n_on = 0
    for n in range(1, 15):
        t_on = T_TWO + 0.15 + 0.17 * (n - 1)
        k = smooth(clamp((t - t_on) / 0.2))
        s = unit / n
        if k > 0:
            n_on = n if k > 0.5 else n_on
            rect = skia.Rect.MakeXYWH(x, 1000 - s * k, s, s * k)
            c.drawRect(rect, R.paint(CYAN, 0.35 * a)); c.drawRect(rect, R.paint(CYAN, a, 2.5))
            if n <= 4:
                kit.text(ctx, f"1/{n * n}", x + s / 2, 1000 - s - 16, 30, WHITE, a * k, "c", "disp_sb")
        x += s + 10
    return n_on


def draw_EULER(ctx, t):
    c = ctx.c
    R.chapter_card(ctx, t, T0 + 0.15, T_SUM + 0.1, "2", "Euler's bridge")
    # ---- the identity
    fa = vis(t, T_SUM - 0.3, T_PLANE + 0.1, 0.35, 0.5)
    if fa > 0.003:
        S = 64.0
        zeta = Row(T("ζ", "lmm"), r("("), v("s"), r(")"), op("="), rgb=WHITE)
        za = tri(t, T_ZETA - 0.1)
        sr, pr = sum_row(t), prod_row(t)
        wz, ws, wp = mwidth(zeta, S) * za, mwidth(sr, S), mwidth(pr, S)
        weq = mwidth(op("="), S)
        x = 960 - (wz + ws + weq + wp) / 2
        y = 300.0
        if za > 0.003:
            mdraw(ctx, zeta, x, y, S, WHITE, fa * za)
        mdraw(ctx, sr, x + wz, y, S, WHITE, fa)
        ea = tri(t, T_PROD - 0.2)
        mdraw(ctx, op("="), x + wz + ws, y, S, WHITE, fa * ea)
        mdraw(ctx, pr, x + wz + ws + weq, y, S, YEL, fa)
        ua = fa * (1 - tri(t, T_TWO, 0.5))
        kit.text(ctx, "all whole numbers", x + wz + ws / 2, 430, 36, WHITE, ua * tri(t, T_WHOLE), "c", "disp_sb")
        kit.text(ctx, "only the primes", x + wz + ws + weq + wp / 2, 430, 36, YEL, ua * tri(t, T_PRIMES), "c",
                 "disp_sb")
        if t > T_SUM:
            c.drawLine(x + wz + 20, 360, x + wz + ws - 20, 360, R.paint(WHITE, 0.5 * ua * tri(t, T_WHOLE), 3))
            c.drawLine(x + wz + ws + weq + 20, 360, x + wz + ws + weq + wp - 20, 360,
                       R.paint(YEL, 0.5 * ua * tri(t, T_PRIMES), 3))
        # s = 2
        if t > T_TWO - 0.2:
            ta = fa * tri(t, T_TWO - 0.2)
            row2 = Row(T("ζ", "lmm"), r("(2)"), op("="), r("1"), op("+"), Frac(r("1"), r("4")), op("+"),
                       Frac(r("1"), r("9")), op("+"), Frac(r("1"), r("16")), op("+"), r("…"), rgb=WHITE)
            mdraw(ctx, row2, 960, 520, 60, WHITE, ta, "c")
            n_on = tiles(ctx, t, ta)
            part = sum(1.0 / k ** 2 for k in range(1, n_on + 1)) if n_on else 0.0
            tail = smooth(clamp((t - T_PI2) / 0.8))
            val = lerp(part, math.pi ** 2 / 6, tail) if t > T_PI2 else part
            x0m, ym, scale = 1220.0, 900.0, 330.0
            c.drawRect(skia.Rect.MakeLTRB(x0m, ym - 22, x0m + scale * 1.8, ym + 22), R.paint(R.INK0, 0.9 * ta))
            c.drawRect(skia.Rect.MakeLTRB(x0m, ym - 22, x0m + scale * val, ym + 22), R.paint(CYAN, 0.85 * ta))
            c.drawRect(skia.Rect.MakeLTRB(x0m, ym - 22, x0m + scale * 1.8, ym + 22), R.paint(WHITE, 0.6 * ta, 2.5))
            xt = x0m + scale * math.pi ** 2 / 6
            c.drawLine(xt, ym - 50, xt, ym + 50, R.paint(YEL, ta, 4))
            kit.text(ctx, f"{val:.4f}", x0m, ym - 50, 48, WHITE, ta, "l", "disp_sb")
            for xv, lab in ((0.0, "0"), (1.0, "1")):
                kit.text(ctx, lab, x0m + scale * xv, ym + 60, 28, DIM, ta, "c")
            if t > T_PI2:
                lab = Row(op("=", pad=0.1), Frac(Sup(T("π", "lmm"), r("2")), r("6")), r(" = 1.6449…"), rgb=YEL)
                mlabel_a = tri(t, T_PI2)
                mdraw(ctx, lab, 960, 700, 72, YEL, ta * mlabel_a, "c")
                kit.ring(ctx, xt, ym, t, T_PI2 + 0.1, YEL, 20, 200)
            pipT.draw(c, t, alpha=ta)
    # ---- the plane, the strip, the landscape, the first zero; then it slides left
    pa = vis(t, T_PLANE - 0.3, 1e9, 0.4, 0.3)
    if pa > 0.003:
        PL = plane_at(t)
        big = 1.0 - smooth(clamp((t - T_SLIDE) / 0.6))
        x0, _ = PL.P(-1.5, 0)
        x1, _ = PL.P(2.6, 0)
        c.drawLine(x0, PL.cy, x1, PL.cy, R.paint(WHITE, 0.7 * pa * max(big, 0.0), 3))
        xs0, _ = PL.P(-0.25, 0); xs1, _ = PL.P(1.25, 0)
        c.drawLine(xs0 - 30, PL.cy, xs1 + 30, PL.cy, R.paint(WHITE, 0.7 * pa * (1 - big), 3))
        gu = smooth(clamp((t - T_PLANE - 0.4) / 1.0))
        c.drawLine(PL.cx, PL.cy + 30, PL.cx, lerp(PL.cy, PL.P(0, 56)[1], gu), R.paint(WHITE, 0.7 * pa, 3))
        for sg in (-1, 1, 2):
            xg, _ = PL.P(sg, 0)
            c.drawLine(xg, PL.cy, xg, lerp(PL.cy, PL.P(0, 56)[1], gu), R.paint(DIM, 0.12 * pa * big, 1.5))
        for tg in range(10, 60, 10):
            _, yg = PL.P(0, tg)
            if tg <= 56 * gu:
                c.drawLine(x0, yg, x1, yg, R.paint(DIM, 0.12 * pa * big, 1.5))
                kit.text(ctx, f"{tg}i", PL.cx - 14, yg + 9, 24, DIM, pa * big, "r")
        for sv, lab in ((0, "0"), (1, "1"), (2, "2")):
            kit.text(ctx, lab, PL.P(sv, 0)[0], PL.cy + 44, 30, WHITE, 0.8 * pa * big, "c")
        if big > 0.01:
            q2 = PL.P(2, 0)
            c.drawCircle(*q2, 10, R.paint(YEL, pa * big))
            kit.text(ctx, "ζ(2) = 1.6449…", q2[0], q2[1] - 26, 30, YEL, pa * big * (1 - tri(t, T_STRIP)), "c",
                     "disp_sb")
            kit.text(ctx, "real part", x1 - 10, PL.cy + 46, 28, DIM, pa * big, "r", "disp_m")
            kit.text(ctx, "imaginary part", PL.cx - 14, PL.P(0, 56)[1] + 10, 28, DIM, pa * big * gu, "r", "disp_m")
            R.word(ctx, "the complex plane: s = σ + it", 1520, 200, 44, WHITE, t, T_PLANE + 0.6, pa * big)
        sa = tri(t, T_STRIP, 0.5)
        if sa > 0:
            la = smooth(clamp((t - T_DROPS) / 0.9))
            R.landscape(ctx, PL, pa * la * 0.9)
            R.strip(ctx, PL, pa * sa * (1 - 0.6 * la), 52.0, tri(t, T_HALF - 0.3, 0.8), t)
            kit.text(ctx, "critical strip", PL.P(0.5, 0)[0], PL.P(0, 53.5)[1], 36 * lerp(0.75, 1, big), CYAN,
                     pa * sa, "c", "disp_sb")
            if big > 0.01:
                R.word(ctx, "0 < Re(s) < 1", 1520, 290, 40, CYAN, t, T_STRIP + 0.3, pa * big)
            if la > 0 and big > 0.01:
                kit.text(ctx, "|ζ(s)|: bright = big, dark = near zero", 1520, 380, 32, DIM, pa * big * la, "c",
                         "disp_m")
            if t > T_DROPS + 0.3:
                nlit = n_waves(t)
                for kz, g in enumerate(R.ZEROS[:10]):
                    tz = T_DROPS + 0.3 + 0.09 * kz
                    if t < tz:
                        continue
                    sc, al = kit.pop(t, tz)
                    q = PL.P(0.5, g)
                    lit = 1.0 if (t < T_COMB or kz < nlit) else 0.45
                    rad = lerp(6.0, 9.0, big) * sc
                    c.drawCircle(*q, rad, R.paint(WHITE, pa * al * lit))
                    ctx.g.drawCircle(*q, rad * 2, R.paint(YEL if kz < nlit else WHITE, 0.6 * pa * al * lit))
        if t > T_Z1 - 0.1:
            fl = pa * vis(t, T_Z1 - 0.1, T_SLIDE + 0.3, 0.3, 0.4)
            q = PL.P(0.5, R.ZEROS[0])
            u = smooth(clamp((t - T_Z1 + 0.1) / 0.4))
            c.drawLine(q[0], q[1], q[0], q[1] - 90 * u, R.paint(WHITE, fl, 4))
            fp = skia.Path(); fp.moveTo(q[0], q[1] - 90 * u); fp.lineTo(q[0] + 56 * u, q[1] - 75 * u)
            fp.lineTo(q[0], q[1] - 60 * u); fp.close()
            c.drawPath(fp, R.paint(ORANGE, fl))
            R.pop_chip(ctx, "½ + 14.13i", q[0] + 220, q[1] - 40, 52, t, T_Z1, YEL, YEL, fl)
            kit.ring(ctx, q[0], q[1], t, T_Z1, YEL, 16, 140)
        if big > 0.01:
            pipP.draw(c, t, alpha=pa * tri(t, T_STRIP - 0.4) * big)
        # ---- the waves
        wa = smooth(clamp((t - T_SLIDE - 0.6) / 0.6))
        if wa > 0:
            n = n_waves(t)
            # one wave on its own, from the first zero
            w1 = vis(t, T_SLIDE, T_COMB + 0.4, 0.5, 0.5) * pa
            if w1 > 0.003:
                du = smooth(clamp((t - T_WAVE) / 1.2))
                ys = R.WAVES[0]
                p = skia.Path()
                m = max(2, int(len(R.SX) * du))
                for i in range(m):
                    (p.lineTo if i else p.moveTo)(*PW.P(R.SX[i], ys[i]))
                c.drawLine(PW.ox, PW.oy - PW.h / 2, PW.ox + PW.w, PW.oy - PW.h / 2, R.paint(DIM, 0.5 * w1, 2))
                c.drawPath(p, R.paint(CYAN, w1, 4)); ctx.g.drawPath(p, R.paint(CYAN, 0.6 * w1, 8))
                kit.text(ctx, "the wave of the zero at ½ + 14.13i", PW.ox, PW.oy - PW.h - 30, 34, CYAN, w1, "l",
                         "disp_sb")
                q = PL.P(0.5, R.ZEROS[0])
                kp = R.paint(CYAN, 0.5 * w1 * du, 2.5); kp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                c.drawLine(q[0] + 12, q[1], PW.ox - 10, PW.oy - PW.h / 2, kp)
            sa2 = wa * pa
            PS.axes(ctx, sa2, "x", "primes up to x", (10, 20, 30, 40, 50, 60), (5, 10, 15), 1.0, WHITE)
            c.drawPath(R.stair_path(PS), R.paint(WHITE, 0.55 * sa2, 4))
            ys = R.rebuilt(n) if n > 0 else R.SMOOTH
            pth = R.series_path(PS, ys)
            col = CYAN if t >= T_COMB else YEL
            c.drawPath(pth, R.paint(col, sa2, 4.5)); ctx.g.drawPath(pth, R.paint(col, 0.6 * sa2, 9))
            lab = "smooth part only" if t < T_COMB else f"{int(round(n))} wave{'s' if round(n) != 1 else ''}"
            R.chip(ctx, lab, 1560 if t >= T_COMB else 1150, 300 if t >= T_COMB else 420, 54, col, col, sa2 * (1.0 if t >= T_COMB else
                                                                                       tri(t, T_WAVE + 0.4)))
            if t >= T_REB:
                R.word(ctx, "the true staircase, rebuilt from the zeros", 1300, 1030, 36, WHITE, t, T_REB + 0.4,
                       sa2)
            if n > 10.5:
                R.word(ctx, f"+ {int(round(n)) - 10} more zeros, higher up", PL.P(0.5, 0)[0] + 30,
                       PL.P(0, 54)[1] - 50, 28, DIM, t, T_COMB + 2.0, pa)
            if t > T_EXACT - 0.1:
                ea = pa * tri(t, T_EXACT - 0.1, 0.3)
                xh, _ = PL.P(0.5, 0)
                ytop = PL.P(0, 52)[1]
                g_ = 0.6 + 0.4 * math.sin(2 * math.pi * 2.0 * t)
                c.drawLine(xh, PL.cy, xh, ytop, R.paint(YEL, ea, 9))
                ctx.g.drawLine(xh, PL.cy, xh, ytop, R.paint(YEL, ea * g_, 26))
                R.pop_chip(ctx, "all on Re(s) = ½ ?", 660, 470, 46, t, T_EXACT, YEL, YEL, pa)
            pipW.draw(c, t, alpha=sa2)
