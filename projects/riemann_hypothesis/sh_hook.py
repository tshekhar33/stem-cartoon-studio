"""HOOK (0:00-0:26, Studio's hook version 2, "The 17-Million-Line Catch"): the cover frame (17M, LINES OF PROOF, the
1914-2026 bar) while Pip pushes the green fill to two thirds; the date, the name and a dashed "claimed" stamp; the
Lean column with the checker ticking; the bar's dashed end and its catch; the status board (checked on, the other two
will not light); the critical line with the real zeros and an orange question mark that Pip carries."""
import math

import skia

from film_base import *
import kit
import proofroom as R
from proofroom import YEL, WHITE, CYAN, ORANGE, GREEN, AMBER, RED, DIM, CODE
from mograph.stickrig3 import POSES

T_LINES, T_CHAL = C("lines"), C("challenged")
T_DATE, T_ALP, T_CLM = C("date"), C("alpoge"), C("claimed")
T_BUILT, T_CHK = C("built"), C("checked")
T_TL, T_CATCH = C("timeline"), C("catch")
T_CLAY = C("clay")
T_Q, T_UNS = C("q"), C("unsolved")
T_END = C("w1") - 3.0 + 0.9

BX0, BX1, BY = 170.0, 1700.0, 880.0
TWO3 = BX0 + (BX1 - BX0) * 2 / 3

# Pip on the bar (small): pushes the fill to two thirds, holds the date up, watches the checker, eyes the dashed end
pip = R.pip_on(118.0, BX0 + 10, BY - 18, 1.0)
pip.key(-0.5, POSES["push"])
t_arr = pip.walk(0.45, TWO3 - 18, pace="scurry", cadence=285)
pip.key(t_arr + 0.25, POSES["stand"])
pip.key(T_DATE + 0.4, POSES["hold_up"], hold=1.6)
pip.key(T_ALP - 0.2, POSES["point_up"], hold=1.2)
pip.key(T_CLM + 0.2, POSES["stand"])
pip.look(T_DATE, T_BUILT, (760.0, 380.0))
pip.look(T_BUILT, T_TL, (760.0, 420.0))
pip.look(T_TL, T_CLAY, (1500.0, 830.0))
pip.key(T_CATCH + 0.2, POSES["shrug"], hold=0.9)
pip.key(T_CATCH + 1.5, POSES["stand"])
pip.bake(t_end=T_CLAY + 1.0)

# Pip beside the status board (large): points at each lamp in turn
BOARD = (820.0, 520.0)
pipB = R.pip_on(300.0, 1460.0, 975.0, -1.0)
pipB.key(T_CLAY - 0.6, POSES["stand"])
pipB.key(T_CLAY + 0.5, POSES["point"], hold=0.6)
pipB.key(T_CLAY + 1.4, POSES["point_up"], hold=0.5)
pipB.key(T_CLAY + 2.3, POSES["point"], hold=0.4)
pipB.key(T_CLAY + 3.0, POSES["shrug"], hold=0.6)
pipB.look(T_CLAY, T_Q, (700.0, 500.0))
pipB.bake(t_end=T_Q + 1.0)

# Pip with the question mark: walks to the line, carrying it
PL = R.Plane(960.0 - 0.5 * 300.0, 990.0, 300.0, 15.2)
pipQ = R.pip_on(210.0, 420.0, 990.0, 1.0)
pipQ.key(T_Q - 0.6, POSES["carry"])
pipQ.walk(T_Q + 0.2, 760.0, pace="walk")
pipQ.key(T_UNS - 0.3, POSES["hold_up"], hold=2.0)
pipQ.look(T_Q, T_END, (960.0, 500.0))
pipQ.bake(t_end=T_END + 1.0)

LAMP_ON = [T_CLAY + 0.55, None, None]


def fill_at(t):
    x = pip.root(t)[0] + 18
    return clamp((x - BX0) / (BX1 - BX0), 0.0, 2 / 3) if t < T_CLAY + 1 else 2 / 3


def draw_HOOK(ctx, t):
    c = ctx.c
    # ---- A: the cover frame, then the cards; the Lean column drifts on the right throughout A-B
    ta = vis(t, -1.0, T_DATE - 0.1, 0.3, 0.45)
    punch = 1.0 + 0.05 * math.exp(-max(0.0, t - T_CHAL) * 5.0) * (t > T_CHAL)
    la = vis(t, -1.0, T_BUILT - 0.3, 0.3, 0.5)
    speed = 46.0 + 260.0 * smooth(clamp((t - T_CHAL) / 0.8))
    R.lean_column(ctx, 1190.0, 40.0, 770.0, t, speed, la * 0.85, 25, 1)
    if ta > 0.003:
        c.save(); c.translate(110, 430); c.scale(punch, punch)
        R.big(ctx, "17M", 0, 0, 330, WHITE, ta)
        c.restore()
        R.big(ctx, "LINES OF PROOF", 110, 640, 132, YEL, ta, glow=0.15)
        if t > T_LINES:
            R.chip(ctx, "17,400,000 lines of Lean · 175,187 files", 560, 742, 36, WHITE, CYAN,
                   ta * appear(t, T_LINES + 0.4))
    # ---- B: the date, the name, the claim
    ba = vis(t, T_DATE - 0.2, T_BUILT - 0.15, 0.3, 0.4)
    if ba > 0.003:
        R.pop_chip(ctx, "20 November 2026", 560, 300, 86, t, T_DATE + 0.1, WHITE, YEL, ba)
        R.word(ctx, "mathematician", 560, 420, 40, DIM, t, T_ALP - 0.4, ba)
        R.pop_chip(ctx, "Levent Alpöge", 560, 520, 84, t, T_ALP, YEL, CYAN, ba)
        R.stamp(ctx, "CLAIMED PROOF", 560, 680, 72, t, T_CLM, YEL, ba)
        R.word(ctx, "of the Riemann Hypothesis", 560, 790, 50, YEL, t, T_CLM + 0.35, ba, glow=0.2)
    # ---- C: the checker over the Lean files
    ca = vis(t, T_BUILT - 0.3, T_TL + 0.1, 0.4, 0.4)
    if ca > 0.003:
        ticks = smooth(clamp((t - T_CHK) / 1.0))
        R.lean_column(ctx, 400.0, 60.0, 780.0, t, 180.0 + 500.0 * ticks, ca, 28, 812_000, ticks, width=860)
        R.pop_chip(ctx, "built with AI", 1600, 230, 50, t, T_BUILT, WHITE, CYAN, ca)
        R.word(ctx, "Alpöge + Claude (Anthropic)", 1600, 320, 34, DIM, t, T_BUILT + 0.3, ca)
        if t > T_CHK:
            R.pop_chip(ctx, "✓ checked by computer", 1600, 470, 52, t, T_CHK, GREEN, GREEN, ca)
            kit.ring(ctx, 1600, 455, t, T_CHK + 0.1, GREEN, 30, 300)
            R.word(ctx, "every step, by the Lean kernel", 1600, 560, 32, DIM, t, T_CHK + 0.5, ca)
    # ---- D: the timeline and its catch
    da = vis(t, T_TL - 0.2, T_CLAY - 0.1, 0.4, 0.4)
    if da > 0.003:
        R.big(ctx, "1914", 330, 420, 150, WHITE, da * appear(t, T_TL))
        R.big(ctx, "2026", 1590, 420, 150, YEL, da * appear(t, T_TL + 0.35), "r")
        u = smooth(clamp((t - T_TL - 0.3) / 0.9))
        if u > 0:
            c.drawLine(640, 370, lerp(640, 1250, u), 370, R.paint(WHITE, da, 6))
            c.drawLine(1250, 370, 1222, 352, R.paint(WHITE, da * u, 6))
            c.drawLine(1250, 370, 1222, 388, R.paint(WHITE, da * u, 6))
        R.word(ctx, "112 years", 945, 320, 56, WHITE, t, T_TL + 0.6, da)
        R.word(ctx, "1914: Hardy's first result on the line", 960, 520, 38, DIM, t, T_TL + 1.0, da)
        if t > T_CATCH:
            R.question(ctx, (TWO3 + BX1) / 2, 760, 170, t, T_CATCH, da)
            R.word(ctx, "the dashed part", (TWO3 + BX1) / 2, 590, 40, YEL, t, T_CATCH + 0.3, da)
    # ---- the bar: present from the cover frame through D
    bar_a = vis(t, -1.0, T_CLAY + 0.1, 0.3, 0.4)
    if bar_a > 0.003:
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 2.2 * t) if t > T_CATCH else 0.3
        R.progress_bar(ctx, BX0, BX1, BY, fill_at(t), bar_a, 1.0, t, ("1914", "2026"), True, 18.0, pulse)
        pip.draw(c, t, alpha=bar_a)
    # ---- E: the status board
    ea = vis(t, T_CLAY - 0.2, T_Q - 0.05, 0.4, 0.4)
    if ea > 0.003:
        on0 = smooth(clamp((t - LAMP_ON[0]) / 0.15))
        tr1 = vis(t, T_CLAY + 1.3, T_CLAY + 1.95, 0.05, 0.05)
        tr2 = vis(t, T_CLAY + 2.2, T_CLAY + 2.85, 0.05, 0.05)
        R.word(ctx, "status", BOARD[0], 300, 44, DIM, t, T_CLAY - 0.1, ea)
        lam = [on0, tr1 * 0.6, tr2 * 0.6]
        fl = 1 if tr1 > 0 else (2 if tr2 > 0 else None)
        R.status_board(ctx, BOARD[0], BOARD[1], t, lam, ea, fl)
        R.word(ctx, "Clay Institute: unsolved", BOARD[0], 780, 46, AMBER, t, T_CLAY + 2.9, ea)
        pipB.draw(c, t, alpha=ea)
    # ---- F: the critical line, the zeros, the question
    fa = vis(t, T_Q - 0.2, 1e9, 0.45, 0.3)
    if fa > 0.003:
        R.strip(ctx, PL, fa * 0.8, 60.0, smooth(clamp((t - T_Q + 0.1) / 0.8)), t)
        R.zero_dots(ctx, PL, fa, 13, 60.0, t, T_Q + 0.4, 0.07, 8.0)
        R.word(ctx, "Re(s) = ½", PL.P(0.5, 0)[0], 1040, 36, YEL, t, T_Q + 0.3, fa)
        for k, g in enumerate(R.ZEROS[:13]):
            q = PL.P(0.5, g)
            fk = R.flicker(t, 0.9, k * 1.7)
            if t > T_Q + 0.9 + 0.1 * k:
                kit.text(ctx, "?", q[0] + (36 if k % 2 else -36), q[1] + 12, 40, ORANGE, fa * fk * 0.8,
                         "c", "disp_sb")
        R.pop_chip(ctx, "understood by people?", 470, 330, 46, t, T_Q + 0.5, WHITE, AMBER, fa)
        R.pop_chip(ctx, "or never explained?", 1470, 560, 46, t, T_UNS, WHITE, ORANGE, fa)
        hx_, hy_ = pipQ.hand(t)
        pipQ.draw(c, t, alpha=fa)
        kit.text(ctx, "?", hx_ + 6, hy_ - 6, 92, ORANGE, fa, "c", "disp_sb", glow=0.5)
