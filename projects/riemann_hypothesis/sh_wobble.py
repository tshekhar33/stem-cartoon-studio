"""WOBBLE (0:26-1:02, chapter 1): the chapter card in the music interlude; the primes up to 100 light up in no pattern;
Pip walks the number line and the true staircase pi(x) climbs above him, with the smooth li(x) and the tiny gap between
them; at one million, two counters: 78,498 real and 78,628 smooth (gap 130); the Riemann Hypothesis does not say where
each prime lands; it fences the gap inside the bound sqrt(x) ln x / 8 pi (Schoenfeld 1976; the true gap stays inside,
plotted from the real counts); the wobble becomes a sound, "how loud?", and a bridge from the whole numbers to the
primes, built by Euler."""
import math

import mpmath as mp
import numpy as np
import skia

from film_base import *
import kit
import proofroom as R
from proofroom import YEL, WHITE, CYAN, ORANGE, GREEN, AMBER, RED, DIM, TEAL
from mograph.stickrig3 import POSES

T0 = C("w1") - 3.0
T_PR, T_SM, T_WOB = C("primes"), C("smooth"), C("wobbles")
T_MIL, T_CNT, T_EST = C("million"), C("count"), C("estimate")
T_RH, T_IND = C("rh"), C.word_time("w4", "individual")
T_LIM, T_STRAY = C("limits"), C("stray")
T_LOUD, T_ANS, T_BRIDGE, T_EUL = C("loud"), C.word_time("w6", "answer"), C.word_time("w6", "bridge"), C("euler")
T_END = C("e1") - 3.0 + 0.9

PRIMES = R.PRIMES
rng = np.random.default_rng(7)
ORDER = {p: k for k, p in enumerate(rng.permutation(PRIMES))}

# ---- the staircase up to 100, with li(x)
PA = kit.Plot(240.0, 930.0, 1440.0, 680.0, 100.0, 32.0)
LIX = np.linspace(2.0, 100.0, 200)
LIV = np.array([float(mp.li(x)) for x in LIX])


def li_small(x):
    return float(np.interp(x, LIX, LIV))


# ---- the gap li - pi against the bound, log x from 10^3.5 to 10^6
CN = R.DATA["counts"]
GX = np.array([x for x in CN["x"] if x >= 3162], float)
GG = np.array([l - p for x, p, l in zip(CN["x"], CN["pi"], CN["li"]) if x >= 3162], float)
GB = np.sqrt(GX) * np.log(GX) / (8 * math.pi)
LX0, LX1 = math.log10(GX[0]), 6.0
EO = (250.0, 600.0, 1420.0, 330.0)                # ox, y of zero, width, half-height for 600


def EP(x, y):
    return (EO[0] + (math.log10(x) - LX0) / (LX1 - LX0) * EO[2], EO[1] - y / 600.0 * EO[3])


def poly(xs, ys, upto=1.0):
    p = skia.Path()
    n = max(2, int(len(xs) * clamp(upto)))
    for i in range(n):
        (p.lineTo if i else p.moveTo)(*EP(xs[i], ys[i]))
    return p


# ---- Pip: walks the number line (the staircase climbs above him), reads the counters, points at the fence, listens
pip = R.pip_on(150.0, PA.X(1.0), PA.oy, 1.0)
pip.key(T_PR - 0.5, POSES["stand"])
pip.look(T_PR, T_SM, (960.0, 420.0))
t_walk = T_SM - 0.5
pip.walk(t_walk, PA.X(100.0), pace="scurry", cadence=340)
pip.bake(t_end=T_MIL + 1.5)


def walk_x(t):
    """data x under Pip's feet"""
    return clamp((pip.root(t)[0] - PA.ox) / PA.w * 100.0, 0.0, 100.0)


pipC = R.pip_on(240.0, 960.0, 1010.0, 1.0)
pipC.key(T_MIL, POSES["stand"])
pipC.look(T_CNT - 0.3, T_EST - 0.3, (560.0, 560.0))
pipC.look(T_EST - 0.3, T_RH, (1360.0, 560.0))
pipC.key(T_EST + 1.6, POSES["shrug"], hold=1.0)
pipC.key(T_EST + 3.2, POSES["stand"])
pipC.bake(t_end=T_RH + 0.5)

pipF = R.pip_on(190.0, 1790.0, 1010.0, -1.0)
pipF.key(T_LIM, POSES["stand"])
pipF.key(T_STRAY + 0.1, POSES["point"], hold=1.6)
pipF.key(T_LOUD - 0.6, POSES["stand"])
pipF.look(T_LIM, T_LOUD, (1400.0, 450.0))
pipF.bake(t_end=T_LOUD + 0.5)

pipL = R.pip_on(210.0, 120.0, 1010.0, 1.0)
pipL.key(T_LOUD - 0.3, POSES["stand"])
pipL.key(T_LOUD + 0.4, POSES["listen"], hold=2.4)
pipL.key(T_ANS, POSES["stand"])
pipL.look(T_ANS, T_END, (960.0, 420.0))
pipL.key(T_EUL + 0.1, POSES["point_up"], hold=1.5)
pipL.bake(t_end=T_END + 0.5)


def grid_cell(n):
    k = n - 1
    return (960.0 + (k % 10 - 4.5) * 104.0, 220.0 + (k // 10) * 74.0)


def bridge(ctx, t, a, t_draw):
    """an arch from the whole numbers to the primes; Euler's name on top"""
    if a <= 0.003:
        return
    c = ctx.c
    u = smooth(clamp((t - t_draw) / 1.1))
    xl, xr, y = 330.0, 1590.0, 760.0
    p = skia.Path()
    n = 60
    for i in range(int(n * u) + 1):
        s = i / n
        x = lerp(xl, xr, s); yy = y - 330 * math.sin(math.pi * s)
        (p.lineTo if i else p.moveTo)(x, yy)
    c.drawPath(p, R.paint(CYAN, a, 8)); ctx.g.drawPath(p, R.paint(CYAN, 0.5 * a, 14))
    for i in range(1, 12):
        s = i / 12
        if s > u:
            break
        x = lerp(xl, xr, s); yy = y - 330 * math.sin(math.pi * s)
        c.drawLine(x, yy, x, y, R.paint(CYAN, 0.45 * a, 3))
    c.drawLine(xl - 80, y, xr + 80, y, R.paint(WHITE, 0.6 * a * u, 4))
    for x, lab, rgb in ((xl, "1, 2, 3, 4, 5, …", WHITE), (xr, "2, 3, 5, 7, 11, …", YEL)):
        c.drawRect(skia.Rect.MakeLTRB(x - 40, y, x + 40, y + 160), R.paint(R.INK1, a))
        c.drawRect(skia.Rect.MakeLTRB(x - 40, y, x + 40, y + 160), R.paint(rgb, 0.7 * a, 3))
        kit.text(ctx, lab, x, y + 220, 40, rgb, a * u, "c", "disp_sb")
    kit.text(ctx, "all whole numbers", xl, y + 270, 30, DIM, a * u, "c", "disp_m")
    kit.text(ctx, "only the primes", xr, y + 270, 30, DIM, a * u, "c", "disp_m")


def draw_WOBBLE(ctx, t):
    c = ctx.c
    R.chapter_card(ctx, t, T0 + 0.15, T_PR + 0.1, "1", "The wobble")
    # ---- the grid of 1..100, primes lighting in no order
    ga = vis(t, T_PR - 0.4, T_SM + 0.2, 0.4, 0.5)
    if ga > 0.003:
        kit.text(ctx, "the primes up to 100", 960, 140, 44, DIM, ga * appear(t, T_PR), "c", "disp_sb")
        for n in range(1, 101):
            x, y = grid_cell(n)
            if n in ORDER:
                t_on = T_PR + 0.15 + ORDER[n] * 0.11
                k = smooth(clamp((t - t_on) / 0.2))
                if k > 0:
                    c.drawCircle(x, y - 14, 30, R.paint(YEL, 0.18 * ga * k))
                    ctx.g.drawCircle(x, y - 14, 30, R.paint(YEL, 0.5 * ga * k * R.flicker(t, 0.7, n)))
                kit.text(ctx, str(n), x, y, 40, YEL if k > 0.5 else DIM, ga * (0.5 + 0.5 * k), "c", "disp_sb")
            else:
                kit.text(ctx, str(n), x, y, 40, DIM, 0.4 * ga, "c", "disp_m")
    # ---- the staircase to 100 and the smooth curve
    sa = vis(t, T_SM - 0.5, T_MIL + 0.9, 0.4, 0.5)
    if sa > 0.003:
        PA.axes(ctx, sa, "x", "how many primes up to x", (10, 20, 30, 40, 50, 60, 70, 80, 90, 100), (10, 20, 30),
                1.0, WHITE)
        xw = walk_x(t)
        if xw > 2:
            path = skia.Path(); cnt = 0
            path.moveTo(*PA.P(2.0, 0))
            for p in PRIMES:
                if p > xw:
                    break
                path.lineTo(*PA.P(p, cnt)); cnt += 1; path.lineTo(*PA.P(p, cnt))
            path.lineTo(*PA.P(xw, cnt))
            c.drawPath(path, R.paint(WHITE, sa, 5)); ctx.g.drawPath(path, R.paint(WHITE, 0.35 * sa, 8))
            kit.text(ctx, str(cnt), PA.X(xw) + 14, PA.Y(cnt) - 14, 40, WHITE, sa, "l", "disp_sb")
        lu = smooth(clamp((t - T_SM) / 1.0))
        if lu > 0:
            PA.curve(ctx, li_small, 2.0, 2.0 + 98.0 * lu, YEL, sa, 5, 0.5)
            kit.text(ctx, "smooth curve li(x)", PA.X(78), PA.Y(li_small(78)) - 40, 36, YEL, sa * smooth(clamp(lu * 5 - 4)), "c",
                     "disp_sb")
        wa = smooth(clamp((t - T_WOB) / 0.5))
        if wa > 0 and xw > 3:
            pg = skia.Path(); pg.moveTo(*PA.P(2.0, li_small(2.0)))
            for x in np.linspace(2.0, xw, 120):
                pg.lineTo(*PA.P(x, li_small(x)))
            cnt = 0
            pts = [(2.0, 0)]
            for p in PRIMES:
                if p > xw:
                    break
                pts += [(p, cnt), (p, cnt + 1)]; cnt += 1
            pts.append((xw, cnt))
            for x, y in reversed(pts):
                pg.lineTo(*PA.P(x, y))
            pg.close()
            c.drawPath(pg, R.paint(CYAN, 0.28 * sa * wa * R.flicker(t, 1.3)))
            kit.text(ctx, "tiny wobbles", PA.X(22), PA.Y(21), 40, CYAN, sa * wa, "c", "disp_sb")
        pip.draw(c, t, alpha=sa)
    # ---- at one million: the two counters
    oa = vis(t, T_MIL - 0.1, T_RH + 0.1, 0.45, 0.4)
    if oa > 0.003:
        R.pop_chip(ctx, "up to 1,000,000", 960, 200, 64, t, T_MIL + 0.1, WHITE, CYAN, oa)
        v1 = 78498 * out_cubic(clamp((t - (T_CNT - 1.0)) / 1.3))
        v2 = 78628 * out_cubic(clamp((t - (T_EST - 0.2)) / 1.3))
        for x, val, lab, rgb, t_on in ((560.0, v1, "real count", WHITE, T_CNT - 1.0),
                                       (1360.0, v2, "smooth estimate", YEL, T_EST - 0.2)):
            k = appear(t, t_on - 0.2)
            if k > 0:
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 300, 430, 600, 210), 24, 24)
                c.drawRRect(rr, R.paint(R.INK0, 0.9 * oa * k)); c.drawRRect(rr, R.paint(rgb, 0.8 * oa * k, 4))
                R.big(ctx, R.fmt_int(val), x, 585, 120, rgb, oa * k, "c", glow=0.25)
                kit.text(ctx, lab, x, 700, 42, rgb, oa * k, "c", "disp_sb")
        if t > T_EST + 1.4:
            kit.text(ctx, "gap", 960, 500, 34, DIM, oa * appear(t, T_EST + 1.4), "c", "disp_sb")
            R.word(ctx, "130", 960, 565, 56, CYAN, t, T_EST + 1.4, oa)
        pipC.draw(c, t, alpha=oa * appear(t, T_MIL))
    # ---- the hypothesis is named: not where each prime lands
    ha = vis(t, T_RH - 0.15, T_LIM + 0.2, 0.35, 0.45)
    if ha > 0.003:
        R.big(ctx, "THE RIEMANN HYPOTHESIS", 960, 230, 104, YEL, ha * appear(t, T_RH, 0.3), "c", glow=0.3)
        y = 620.0
        x0, x1 = 160.0, 1760.0

        def NX(n):
            return x0 + (x1 - x0) * n / 130.0
        c.drawLine(x0, y, x1, y, R.paint(WHITE, 0.6 * ha, 3))
        for n in range(0, 131, 10):
            c.drawLine(NX(n), y, NX(n), y + 12, R.paint(WHITE, 0.5 * ha, 2))
            kit.text(ctx, str(n), NX(n), y + 48, 28, DIM, ha, "c")
        for p in PRIMES:
            k = smooth(clamp((t - T_RH - 0.3 - 0.03 * PRIMES.index(p)) / 0.2))
            c.drawCircle(NX(p), y, 9, R.paint(YEL, ha * k))
        for k, p in enumerate((101, 103, 107, 109, 113, 127)):
            if t > T_IND + 0.1 * k:
                kit.text(ctx, "?", NX(p), y - 30, 52, ORANGE, ha * R.flicker(t, 1.1, k), "c", "disp_sb")
        if t > T_IND:
            u = smooth(clamp((t - T_IND - 0.6) / 0.5))
            kit.text(ctx, "where each prime lands", 960, 840, 56, DIM, ha * appear(t, T_IND), "c", "disp_sb")
            wdt = kit.width("where each prime lands", 56, "disp_sb")
            c.drawLine(960 - wdt / 2 - 10, 822, 960 - wdt / 2 - 10 + (wdt + 20) * u, 822, R.paint(ORANGE, ha, 6))
            kit.text(ctx, "not predicted", 960, 920, 40, ORANGE, ha * u, "c", "disp_sb")
    # ---- the fence: the real gap inside the bound
    fa = vis(t, T_LIM - 0.2, T_LOUD + 0.5, 0.4, 0.5)
    if fa > 0.003:
        x0, y0 = EP(GX[0], 0)
        x1, _ = EP(GX[-1], 0)
        c.drawLine(x0, y0, x1 + 30, y0, R.paint(WHITE, 0.5 * fa, 2.5))
        for e, lab in ((4, "10,000"), (5, "100,000"), (6, "1,000,000")):
            xe, _ = EP(10 ** e, 0)
            c.drawLine(xe, y0 - 8, xe, y0 + 8, R.paint(WHITE, 0.5 * fa, 2))
            kit.text(ctx, lab, xe, y0 + 46, 28, DIM, fa, "c")
        wu = smooth(clamp((t - T_LIM - 0.2) / 1.2))
        if wu > 0:
            for sgn in (1, -1):
                p = poly(GX, sgn * GB, wu)
                c.drawPath(p, R.paint(AMBER, fa, 7)); ctx.g.drawPath(p, R.paint(AMBER, 0.5 * fa, 12))
            c.save()
            pf = poly(GX, GB, 1.0)
            for x, b in zip(GX[::-1], -GB[::-1]):
                pf.lineTo(*EP(x, b))
            pf.close()
            c.drawPath(pf, R.paint(AMBER, 0.06 * fa * wu))
            c.restore()
            kit.text(ctx, "the RH fence:  √x · ln x / 8π", 380, 200, 44, AMBER, fa * wu, "l", "disp_sb")
        gu = smooth(clamp((t - T_LIM - 0.9) / 1.4))
        if gu > 0:
            pg = poly(GX, GG, gu)
            push = 1.0 + 0.6 * vis(t, T_STRAY, T_STRAY + 1.4, 0.2, 0.6) * (0.5 + 0.5 * math.sin(2 * math.pi * 3 * t))
            c.drawPath(pg, R.paint(CYAN, fa, 5 * push)); ctx.g.drawPath(pg, R.paint(CYAN, 0.6 * fa, 9))
            kit.text(ctx, "smooth − real", 1500, EP(1e6, 130)[1] - 30, 38, CYAN, fa * gu, "c", "disp_sb")
        if t > T_STRAY:
            kit.ring(ctx, *EP(1e6, 550), t, T_STRAY + 0.2, AMBER, 20, 160)
            kit.ring(ctx, *EP(1e6, -550), t, T_STRAY + 0.35, AMBER, 20, 160)
            R.word(ctx, "it can stray only this far", 960, 1000, 44, WHITE, t, T_STRAY + 0.3, fa)
        pipF.draw(c, t, alpha=fa)
    # ---- how loud? then the bridge
    la = vis(t, T_LOUD - 0.2, 1e9, 0.5, 0.3)
    if la > 0.003:
        wa = la * (1.0 - smooth(clamp((t - T_ANS) / 0.8)) * 0.75)
        p = skia.Path()
        amp = 70 + 50 * math.sin(2 * math.pi * 0.7 * t)
        for i in range(321):
            x = 260 + 1400 * i / 320
            s = i / 320
            y = 470 - amp * math.sin(s * 30 + 4 * t) * math.sin(s * 7.3 - 2.1 * t) * (0.4 + 0.6 * s)
            (p.lineTo if i else p.moveTo)(x, y)
        c.drawPath(p, R.paint(CYAN, wa, 5)); ctx.g.drawPath(p, R.paint(CYAN, 0.6 * wa, 9))
        lvl = clamp(0.45 + 0.4 * math.sin(2 * math.pi * 1.7 * t) * math.sin(2 * math.pi * 0.43 * t + 1.0) + 0.15)
        mx = 1770.0
        for k in range(10):
            on = (k + 1) / 10 <= lvl
            col = GREEN if k < 6 else (AMBER if k < 8 else ORANGE)
            c.drawRect(skia.Rect.MakeXYWH(mx - 40, 680 - k * 44, 80, 34), R.paint(col, wa * (0.9 if on else 0.15)))
        kit.text(ctx, "how loud?", 960, 230, 72, WHITE, wa * appear(t, T_LOUD), "c", "disp_sb")
        if t > T_ANS - 0.2:
            bridge(ctx, t, la * appear(t, T_ANS - 0.2), T_ANS)
            if t > T_EUL:
                R.pop_chip(ctx, "Euler", 960, 390, 80, t, T_EUL, YEL, YEL, la)
        pipL.draw(c, t, alpha=la * appear(t, T_LOUD - 0.2))
