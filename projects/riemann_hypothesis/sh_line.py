"""LINE (1:39-2:47, chapter 3): the chapter card; "Why exactly one-half?"; a zero on the line and its wave, fenced by
sqrt(x); a hypothetical zero at Re(s) = 0.75 (red, the only red in the film) whose wave grows like x^0.75 and shatters
the fence (at x = 10^12: 10^6 against 10^9); the progress bar of zeros proved on the line, pushed notch by notch by Pip
(Hardy 1914, infinitely many; Levinson 1974, 1/3; Conrey 1989, 2/5); ten trillion zeros checked beside infinity, not a
proof; August 2026, Alpoge and Furman, 2/3; 20 November 2026, all of them, claimed (dashed); the Lean kernel checks
every logical step (the screen says logic where the voice says syntax: research/STUDIO-AI-REVIEW.md); the status
board; Clay's rule as it is (refereed publication, general acceptance, then two years) and the black box."""
import math

import numpy as np
import skia

from film_base import *
import kit
import proofroom as R
from proofroom import YEL, WHITE, CYAN, ORANGE, GREEN, AMBER, RED, DIM, CODE
from mograph.stickrig3 import POSES

T0 = C("n1") - 3.0
T_WHY = C("why")
T_ON, T_SQRT = C("online"), C("sqrt")
T_OFF, T_X75, T_LOUD, T_SHAT = C("offline"), C("x75"), C.word_time("n3", "loud"), C("shatters")
T_CENT, T_HARDY, T_LEV, T_CON = C("century"), C("hardy"), C("levinson"), C("conrey")
T_TRIL, T_NOTP = C("trillion"), C("notproof")
T_AUG, T_23 = C("august"), C("twothirds")
T_NOV, T_ALL = C("nov"), C("all")
T_LEAN, T_NOTYET, T_PRIZE, T_EXPL = C("lean"), C("notyet"), C("prize"), C("explained")
T_END = C("c1") - 3.0 + 0.9
G_ON, G_OFF = R.ZEROS[0], 20.0

# ---- part 1: the two waves
PLS = R.Plane(150.0, 960.0, 300.0, 14.0)
PV = kit.Plot(600.0, 940.0, 1220.0, 600.0, 200.0, 40.0, 1.0, -40.0)


def wave_on(x):
    return 0.95 * math.sqrt(x) * math.cos(G_ON * math.log(x))


def wave_off(x):
    return 0.95 * x ** 0.75 * math.cos(G_OFF * math.log(x))


def wave_path(f, x1, ylim=46.0, n=700):
    p = skia.Path()
    for i in range(n + 1):
        x = 1.0 + (x1 - 1.0) * (i / n) ** 1.6
        y = max(-ylim, min(ylim, f(x)))
        (p.lineTo if i else p.moveTo)(*PV.P(x, y))
    return p


SHARDS = []
rng = np.random.default_rng(11)
for sgn in (1, -1):
    xs = np.linspace(1.0, 200.0, 19)
    for a, b in zip(xs[:-1], xs[1:]):
        SHARDS.append((sgn, a, b, rng.uniform(-1, 1), rng.uniform(0.6, 1.4)))

# ---- part 2: the progress bar of zeros proved on the line
BX0, BX1, BY = 260.0, 1660.0, 700.0


def BXf(f):
    return BX0 + (BX1 - BX0) * f


pipW = R.pip_on(220.0, 560.0, 1010.0, 1.0)
pipW.key(T_WHY - 0.6, POSES["stand"])
pipW.look(T_WHY - 0.3, T_ON, (960.0, 420.0))
pipW.key(T_WHY + 0.3, POSES["think"], hold=1.0)
pipW.bake(t_end=T_ON + 0.5)

pipE = R.pip_on(165.0, 505.0, 1050.0, 1.0)
pipE.key(T_ON - 0.4, POSES["stand"])
pipE.look(T_ON, T_CENT, (1100.0, 560.0))
pipE.key(T_SHAT - 0.4, POSES["ears"], hold=1.6)
pipE.key(T_SHAT + 1.8, POSES["stand"])
pipE.bake(t_end=T_CENT + 0.5)

pip = R.pip_on(150.0, BX0 + 12, BY - 18, 1.0)
pip.key(T_CENT - 0.5, POSES["push"])
pip.walk(T_LEV + 0.1, BXf(1 / 3) - 18, pace="scurry", cadence=330)
pip.walk(T_CON + 0.6, BXf(2 / 5) - 18, pace="scurry", cadence=300)
pip.key(T_TRIL - 0.2, POSES["stand"])
pip.look(T_TRIL, T_AUG, (900.0, 200.0))
pip.key(T_AUG + 0.6, POSES["push"])
pip.walk(T_23 - 1.15, BXf(2 / 3) - 18, pace="scurry", cadence=330)
pip.key(T_ALL - 0.3, POSES["point"], hold=1.2)
pip.look(T_NOV, T_LEAN, (BX1, BY))
pip.bake(t_end=T_LEAN + 0.5)

pipB = R.pip_on(300.0, 1460.0, 975.0, -1.0)
pipB.key(T_NOTYET - 0.6, POSES["stand"])
pipB.key(T_NOTYET + 0.3, POSES["point"], hold=0.4)
pipB.key(T_NOTYET + 0.9, POSES["point_up"], hold=0.3)
pipB.key(T_NOTYET + 1.5, POSES["shrug"], hold=0.5)
pipB.look(T_NOTYET, T_PRIZE, (700.0, 500.0))
pipB.bake(t_end=T_PRIZE + 0.5)

pipX = R.pip_on(210.0, 1560.0, 1040.0, -1.0)
pipX.key(T_PRIZE - 0.5, POSES["stand"])
pipX.look(T_PRIZE, T_END, (960.0, 380.0))
pipX.look(T_EXPL - 0.2, T_END, (960.0, 760.0))
pipX.key(T_EXPL + 0.3, POSES["shrug"], hold=1.2)
pipX.key(T_EXPL + 2.0, POSES["think"], hold=1.0)
pipX.bake(t_end=T_END + 0.5)


def fill_at(t):
    return clamp((pip.root(t)[0] + 18 - BX0) / (BX1 - BX0), 0.012, 2 / 3)


def note(ctx, t, t0, x, y, lines, a, rgb=WHITE, align="c", stem=True):
    """a label above the bar with a thin stem down to it"""
    if t < t0 or a <= 0.003:
        return
    k = appear(t, t0, 0.35)
    for i, (s, size, col) in enumerate(lines):
        kit.text(ctx, s, x, y + i * size * 1.15 + 14 * (1 - k), size, col or rgb, a * k, align, "disp_sb")
    if stem:
        y_low = y + (len(lines) - 1) * lines[-1][1] * 1.15 + 18
        xs = x if align == "c" else (x + 4 if align == "l" else x - 4)
        ctx.c.drawLine(xs, y_low, xs, BY - 26, R.paint(rgb, 0.5 * a * k, 2.5))


def draw_LINE(ctx, t):
    c = ctx.c
    R.chapter_card(ctx, t, T0 + 0.15, T_WHY - 0.1, "3", "The line at ½")
    # ---- why one half?
    wa = vis(t, T_WHY - 0.5, T_ON - 0.1, 0.4, 0.45)
    if wa > 0.003:
        c.drawLine(960, 1080, 960, 0, R.paint(YEL, 0.6 * wa, 5))
        ctx.g.drawLine(960, 1080, 960, 0, R.paint(YEL, 0.4 * wa, 14))
        R.word(ctx, "½", 960, 600, 320, YEL, t, T_WHY - 0.2, wa, "c", "black", 0.3)
        R.question(ctx, 1210, 520, 220, t, T_WHY + 0.5, wa)
        R.word(ctx, "why exactly one half?", 960, 820, 52, WHITE, t, T_WHY + 0.2, wa)
        pipW.draw(c, t, alpha=wa)
    # ---- the two waves
    pa = vis(t, T_ON - 0.3, T_CENT - 0.2, 0.4, 0.5)
    if pa > 0.003:
        R.strip(ctx, PLS, pa * 0.9, 55.0, 1.0, t)
        R.zero_dots(ctx, PLS, pa, 10, 55.0, t, T_ON - 0.2, 0.05, 7.0)
        kit.text(ctx, "½", PLS.P(0.5, 0)[0], PLS.cy + 46, 34, YEL, pa, "c", "disp_sb")
        q = PLS.P(0.5, G_ON)
        kit.ring(ctx, *q, t, T_ON + 0.1, WHITE, 12, 90)
        y0 = PV.Y(0)
        c.drawLine(PV.ox, y0, PV.ox + PV.w + 20, y0, R.paint(WHITE, 0.5 * pa, 2.5))
        c.drawLine(PV.ox, PV.Y(-42), PV.ox, PV.Y(42), R.paint(WHITE, 0.5 * pa, 2.5))
        for xv in (50, 100, 150, 200):
            c.drawLine(PV.X(xv), y0 - 8, PV.X(xv), y0 + 8, R.paint(WHITE, 0.5 * pa, 2))
            kit.text(ctx, str(xv), PV.X(xv), y0 + 40, 26, DIM, pa, "c")
        kit.text(ctx, "x", PV.ox + PV.w + 30, y0 + 40, 30, DIM, pa, "c")
        # the fence +-sqrt(x), and its shatter
        fu = smooth(clamp((t - T_ON - 0.4) / 1.0))
        sh = clamp((t - T_SHAT) / 1.3) if t > T_SHAT else 0.0
        if fu > 0 and sh <= 0:
            for sgn in (1, -1):
                p = PV.path(lambda x: sgn * math.sqrt(x), 1.0, 1.0 + 199.0 * fu, 160)
                hot = 1.0 + 0.8 * vis(t, T_X75 + 1.4, T_SHAT, 0.6, 0.05) * (0.5 + 0.5 * math.sin(40 * t))
                c.drawPath(p, R.paint(AMBER, pa, 6 * hot)); ctx.g.drawPath(p, R.paint(AMBER, 0.5 * pa, 12))
        elif sh > 0:
            for sgn, a_, b_, spin, speed in SHARDS:
                pa_ = PV.P(a_, sgn * math.sqrt(a_)); pb_ = PV.P(b_, sgn * math.sqrt(b_))
                mx, my = (pa_[0] + pb_[0]) / 2, (pa_[1] + pb_[1]) / 2
                d = out_cubic(sh) * 260 * speed
                ang = spin * 2.2 * sh
                dx, dy = (pb_[0] - pa_[0]) / 2, (pb_[1] - pa_[1]) / 2
                ca, sa_ = math.cos(ang), math.sin(ang)
                rx, ry = dx * ca - dy * sa_, dx * sa_ + dy * ca
                cx_, cy_ = mx + spin * d * 0.4, my - sgn * d
                c.drawLine(cx_ - rx, cy_ - ry, cx_ + rx, cy_ + ry, R.paint(AMBER, pa * (1 - sh), 6))
            kit.ring(ctx, PV.X(120), y0, t, T_SHAT, RED, 40, 700, 1.0, 8)
        if fu > 0:
            kit.text(ctx, "√x", PV.X(200) + 20, PV.Y(math.sqrt(200)) - 8, 44, AMBER, pa * fu * (1 - sh), "l",
                     "disp_sb")
        # the wave of a zero on the line
        ou = smooth(clamp((t - T_ON - 0.3) / 2.4))
        if ou > 0:
            p = wave_path(wave_on, 1.0 + 199.0 * ou)
            c.drawPath(p, R.paint(CYAN, pa, 4)); ctx.g.drawPath(p, R.paint(CYAN, 0.6 * pa, 8))
            R.pop_chip(ctx, "a zero on the line", PV.X(100), 150, 44, t, T_ON + 0.2, CYAN, CYAN, pa)
            if t > T_SQRT:
                R.word(ctx, "its wave grows only like √x", PV.X(100), 220, 40, AMBER, t, T_SQRT, pa)
        # the off-line zero (hypothetical) and its wave
        if t > T_OFF - 0.1:
            qa = pa * appear(t, T_OFF)
            q = PLS.P(0.75, G_OFF)
            sc, al = kit.pop(t, T_OFF)
            c.drawCircle(*q, 12 * sc, R.paint(RED, qa * al))
            ctx.g.drawCircle(*q, 26, R.paint(RED, 0.8 * qa * al * R.flicker(t, 1.4)))
            kp = R.paint(RED, 0.6 * qa, 2.5); kp.setPathEffect(skia.DashPathEffect.Make([8, 7], 0))
            c.drawLine(PLS.P(0.5, G_OFF)[0], q[1], q[0] - 12, q[1], kp)
            kit.text(ctx, "Re(s) = 0.75", q[0] + 24, q[1] - 22, 34, RED, qa, "l", "disp_sb")
            kit.text(ctx, "(hypothetical)", q[0] + 24, q[1] + 16, 26, DIM, qa, "l", "disp_m")
            ru = smooth(clamp((t - T_X75 + 0.3) / 2.2))
            if ru > 0:
                p = wave_path(wave_off, 1.0 + 199.0 * ru, 42.0)
                c.drawPath(p, R.paint(RED, pa, 4.5)); ctx.g.drawPath(p, R.paint(RED, 0.7 * pa, 9))
                R.pow_chip(ctx, "its wave grows like x", "0.75", PV.X(100), 290, 40, RED, pa * appear(t, T_X75))
            if t > T_SHAT + 0.6:
                R.pop_chip(ctx, "at x = 10¹²:   on the line ≈ 10⁶   off the line ≈ 10⁹", 1210, 1030, 40, t,
                           T_SHAT + 0.6, WHITE, RED, pa)
        pipE.draw(c, t, alpha=pa)
    # ---- the progress bar
    ba = vis(t, T_CENT - 0.2, T_LEAN - 0.1, 0.4, 0.45)
    if ba > 0.003:
        kit.text(ctx, "zeros proved to lie on the line", 960, 1000, 44, WHITE, ba * appear(t, T_CENT), "c", "disp_sb")
        for f, lab in ((0, "0"), (1 / 3, "⅓"), (2 / 5, "⅖"), (2 / 3, "⅔"), (1, "all")):
            kit.text(ctx, lab, BXf(f), BY + 76, 40, YEL if f == 1 else WHITE, ba * 0.8, "c", "disp_sb")
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 2.0 * t) if t > T_ALL else 0.25
        R.progress_bar(ctx, BX0, BX1, BY, fill_at(t), ba, 1.0, t, None, True, 22.0, pulse)
        if t > T_ALL:
            g_ = vis(t, T_ALL, 1e9, 0.3, 0.3)
            ctx.g.drawCircle(BX1, BY, 60, R.paint(YEL, 0.8 * ba * g_))
            kit.ring(ctx, BX1, BY, t, T_ALL + 0.05, YEL, 20, 220)
        note(ctx, t, T_HARDY + 0.1, BX0 + 4, 450, [("1914 · Hardy", 38, None),
                                                   ("infinitely many on the line", 30, DIM)], ba, WHITE, "l")
        note(ctx, t, T_LEV + 0.9, BXf(1 / 3), 380, [("1974 · Levinson · ⅓", 36, None)], ba)
        note(ctx, t, T_CON + 0.7, BXf(2 / 5), 300, [("1989 · Conrey · ⅖", 36, None)], ba)
        note(ctx, t, T_23, BXf(2 / 3), 470, [("Aug 2026 · Alpöge & Furman · ⅔", 36, GREEN)], ba, GREEN)
        if t > T_AUG - 0.1:
            R.pop_chip(ctx, "August 2026", BXf(2 / 3), 250, 48, t, T_AUG + 0.3, WHITE, GREEN,
                       ba * (1 - appear(t, T_23 + 0.8)))
        if t > T_NOV:
            R.pop_chip(ctx, "20 November 2026", 1240, 160, 48, t, T_NOV + 0.1, WHITE, YEL, ba)
            note(ctx, t, T_ALL, BX1, 300, [("Alpöge · all of them (claimed)", 36, YEL)], ba, YEL, "r")
            R.lean_column(ctx, 1330.0, 820.0, 1075.0, t, 900.0, 0.55 * ba * appear(t, T_NOV + 0.5), 22, 4_200_000,
                          width=560)
        # ten trillion, beside infinity
        ka = ba * vis(t, T_TRIL - 0.1, T_AUG + 0.1, 0.3, 0.4)
        if ka > 0.003:
            u = smooth(clamp((t - T_TRIL - 0.2) / 1.9))
            val = 10 ** (13 * u) if u < 1 else 1e13
            R.big(ctx, f"{int(val):,}", 760, 170, 92, WHITE, ka, "c")
            kit.text(ctx, "zeros checked by computer", 760, 228, 36, DIM, ka, "c", "disp_sb")
            R.big(ctx, "∞", 1560, 185, 170, YEL, ka * appear(t, T_TRIL + 1.6), "c", 0.3)
            kit.text(ctx, "zeros in all", 1560, 235, 34, YEL, ka * appear(t, T_TRIL + 1.8), "c", "disp_sb")
            R.stamp(ctx, "NOT A PROOF", 1230, 262, 62, t, T_NOTP, ORANGE, ka)
        pip.draw(c, t, alpha=ba)
    # ---- the Lean check
    la = vis(t, T_LEAN - 0.3, T_NOTYET - 0.1, 0.4, 0.4)
    if la > 0.003:
        ticks = smooth(clamp((t - T_LEAN - 0.4) / 1.4))
        R.lean_column(ctx, 300.0, 80.0, 1000.0, t, 260.0 + 400 * ticks, la, 28, 9_100_000, ticks, width=860)
        R.pop_chip(ctx, "the Lean check", 1570, 330, 56, t, T_LEAN, WHITE, CYAN, la)
        if t > T_LEAN + 1.2:
            R.pop_chip(ctx, "✓ every logical step", 1570, 470, 52, t, T_LEAN + 1.2, GREEN, GREEN, la)
            R.word(ctx, "from the axioms up", 1570, 560, 36, DIM, t, T_LEAN + 1.6, la)
    # ---- not yet accepted: the board again
    ea = vis(t, T_NOTYET - 0.2, T_PRIZE - 0.05, 0.35, 0.35)
    if ea > 0.003:
        tr1 = vis(t, T_NOTYET + 0.8, T_NOTYET + 1.2, 0.05, 0.05)
        tr2 = vis(t, T_NOTYET + 1.3, T_NOTYET + 1.7, 0.05, 0.05)
        fl = 1 if tr1 > 0 else (2 if tr2 > 0 else None)
        R.word(ctx, "status", 820, 300, 44, DIM, t, T_NOTYET - 0.1, ea)
        R.status_board(ctx, 820.0, 520.0, t, [1.0, tr1 * 0.6, tr2 * 0.6], ea, fl)
        R.word(ctx, "not yet accepted", 820, 780, 56, AMBER, t, T_NOTYET + 0.4, ea)
        pipB.draw(c, t, alpha=ea)
    # ---- Clay's rule, and the black box
    xa = vis(t, T_PRIZE - 0.2, 1e9, 0.4, 0.3)
    if xa > 0.003:
        steps = [("refereed publication", T_PRIZE + 0.3), ("general acceptance", T_PRIZE + 1.0),
                 ("then two more years", T_PRIZE + 1.7)]
        for k, (s, t_on) in enumerate(steps):
            x = 380.0 + 580.0 * k
            if t > t_on:
                sc, al = kit.pop(t, t_on)
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 250 * sc, 170, 500 * sc, 150), 20, 20)
                c.drawRRect(rr, R.paint(R.INK0, 0.92 * xa * al)); c.drawRRect(rr, R.paint(WHITE, 0.6 * xa * al, 3))
                kit.text(ctx, str(k + 1), x - 200, 268, 64, YEL, xa * al * 0.8, "c", "black")
                kit.text(ctx, s, x + 30, 262, 36, WHITE, xa * al, "c", "disp_sb")
                if k:
                    kit.arrow(ctx, (x - 330, 245), (x - 262, 245), WHITE, xa * al, 4, 14)
        R.pop_chip(ctx, "then the $1,000,000 prize", 960, 420, 56, t, T_PRIZE + 2.4, YEL, YEL, xa)
        if t > T_EXPL - 0.3:
            ba_ = xa * appear(t, T_EXPL - 0.3)
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(760, 620, 400, 260), 24, 24)
            R.lean_column(ctx, 230.0, 640.0, 860.0, t, 700.0, 0.8 * ba_, 22, 15_300_000, width=520)
            c.drawRRect(rr, R.paint((0.0, 0.0, 0.0), 0.96 * ba_))
            c.drawRRect(rr, R.paint(DIM, 0.8 * ba_, 3))
            kit.text(ctx, "Claude's proof", 960, 760, 40, DIM, ba_, "c", "disp_sb")
            R.question(ctx, 1290, 800, 170, t, T_EXPL + 0.3, ba_)
            R.word(ctx, "explained by a human: not yet", 960, 960, 50, WHITE, t, T_EXPL + 0.4, xa)
        pipX.draw(c, t, alpha=xa)
