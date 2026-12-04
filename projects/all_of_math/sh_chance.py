"""CHANCE (chapter 6, 5:25-6:26, "pi in pure luck"). Two top hats full of whole numbers; Pip draws one from each.
6 and 10 share 2, 9 and 15 share 3, 7 and 10 share nothing. A tally of a thousand draws fills dot by dot (green: no
shared factor) and the share settles near 61 %. Why: a bar of all pairs loses the pairs that are both even (1/4, so 3/4
survive), then both multiples of 3 (1/9, so 8/9 survive), then 5, 7 ... The survivals multiply to 1 over the calculus
total (its card from chapter 5 turns upside down): the chance is 6/pi^2. Pip's favourite. Then six small counters, one
per region, all 3.14159: why?"""
import math
from math import gcd

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD

T0 = A.interlude(5)[0] + 0.35
T_HATS, T_PR1, T_PR2, T_PR3 = C("hats"), C("pair1"), C("pair2"), C("pair3")
T_TALLY, T_P61, T_EVENS, T_NINE, T_PRIME = C("tally"), C("p61"), C("evens"), C("nine"), C("prime")
T_UPSIDE, T_6P2, T_FAV, T_WHY = C("upside"), C("six_pi2"), C("favourite"), C("why")
T_P4, T_P6, T_P8, T_P9 = C.start("p4"), C.start("p6"), C.start("p8"), C.start("p9")
T_END = C.end("p9") + 0.9

HL, HR = (330.0, 640.0), (690.0, 640.0)      # the hats' centres (brims)
PAIRS = [((6, 10), 2, T_PR1), ((9, 15), 3, T_PR2), ((7, 10), 1, T_PR3)]
DRAWS = [T_PR1 - 0.9, T_PR2 - 0.9, T_PR3 - 0.9]


def _draws(n=1200, seed=20261204):
    """1,200 pairs of whole numbers from 1 to 1000 (Python's Mersenne Twister, seeded: the same dots every render)"""
    import random
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        a_, b_ = rnd.randint(1, 1000), rnd.randint(1, 1000)
        out.append(gcd(a_, b_) == 1)
    return out


TALLY = _draws()
P_WOOD = kit.hx("#8A5A34")
GX, GY, GC, GR, GS = 950.0, 300.0, 48, 25, 17.5     # the tally grid


# ---- Pip between the hats
pip = A.host(240.0, 510.0, 900.0, 1.0, seed=8.1)
pip.key(-1.0, POSES["stand"])
pip.key(T_HATS - 0.2, POSES["present"], hold=0.8)
for k, td in enumerate(DRAWS):
    pip.key(td, POSES["hold_up"], hold=0.6)
    pip.key(td + 0.9, POSES["point"], hold=0.6)
pip.key(T_TALLY - 0.4, POSES["cheer"], hold=0.4)
pip.key(T_P61 - 0.2, POSES["point"], hold=1.4)
pip.key(T_P4, POSES["think"], hold=1.6)
pip.key(T_6P2 - 0.2, POSES["cheer"], hold=1.0)
pip.key(T_FAV - 0.6, POSES["hold_chest"], hold=1.6)
pip.key(T_WHY - 0.5, POSES["shrug"], hold=1.0)
pip.look_w(-1.0, T_TALLY - 0.6, (510.0, 420.0))
pip.look_w(T_TALLY - 0.6, T_END, (1300.0, 500.0))
pip.expr(-1.0, "happy")
pip.expr(T_PR1, "determined")
pip.expr(T_PR3, "surprised")
pip.expr(T_P61, "happy")
pip.expr(T_P4, "think")
pip.expr(T_6P2, "grin")
pip.mark(T_6P2 + 0.1, "spark", 1.0)
pip.expr(T_FAV, "happy")
pip.mark(T_FAV - 0.2, "spark", 1.2)
pip.expr(T_WHY, "think")
pip.mark(T_WHY + 0.05, "?", 1.3)
pip.bake(t_end=T_END + 1.0)


def hat(ctx, x, y, a, label):
    c = ctx.c
    c.drawOval(skia.Rect.MakeXYWH(x - 150, y - 26, 300, 52), kit.paint(kit.hx("#1A1F2E"), a))
    c.drawRect(skia.Rect.MakeXYWH(x - 100, y - 230, 200, 210), kit.paint(kit.hx("#232A3D"), a))
    c.drawRect(skia.Rect.MakeXYWH(x - 100, y - 70, 200, 34), kit.paint(RCOL[5], a))
    c.drawOval(skia.Rect.MakeXYWH(x - 100, y - 252, 200, 44), kit.paint(kit.hx("#2E3650"), a))
    A.text(ctx, label, x, y + 80, 34, DIM, a, "c", "disp_sb")


def ball(ctx, x, y, n, a, rgb=WHITE):
    ctx.c.drawCircle(x, y, 46, kit.paint(rgb, a))
    ctx.c.drawCircle(x, y, 46, kit.paint(INK0, a, 3))
    A.text(ctx, str(n), x, y + 16, 46, INK0, a, "c", "black")


def hats_scene(ctx, t, a):
    if a <= 0.003:
        return
    ctx.c.drawRoundRect(skia.Rect.MakeXYWH(140, 662, 740, 26), 8, 8, kit.paint(P_WOOD, a))
    hat(ctx, *HL, a, "whole numbers")
    hat(ctx, *HR, a, "whole numbers")
    # the drawn pairs rise out of the hats and settle in a column of verdicts
    for k, ((m, n), g, tk) in enumerate(PAIRS):
        td = DRAWS[k]
        if t < td:
            continue
        u = smooth(clamp((t - td) / 0.8))
        y_top = 220 + 120 * k
        settle = smooth(clamp((t - (tk - 0.1)) / 0.6))
        fade = 1.0 - appear(t, T_TALLY - 0.8, 0.5)
        x1 = lerp(HL[0], 1050, settle)
        x2 = lerp(HR[0], 1170, settle)
        y1 = lerp(HL[1] - 260, y_top, settle) - 120 * u * (1 - settle)
        ba = a * appear(t, td, 0.3) * fade
        ball(ctx, x1, y1, m, ba)
        ball(ctx, x2, y1, n, ba)
        if t > tk - 0.1:
            good = g == 1
            msg = "share nothing" if good else f"share {g}"
            A.pop_chip(ctx, msg, 1420, y_top + 14, 44, t, tk + 0.2, WHITE, GOOD if good else BAD, ba)


def tally(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    u = clamp((t - (T_TALLY - 0.4)) / (T_P61 - T_TALLY + 0.4))
    n = int(len(TALLY) * (u ** 0.85))
    A.card(ctx, GX - 30, GY - 90, GC * GS + 60, GR * GS + 130, a, DIM, INK0, 16, 2)
    A.text(ctx, "green: the pair shares no factor", GX + GC * GS / 2, GY - 40, 34, DIM, a, "c", "disp_sb")
    for i in range(n):
        x = GX + (i % GC) * GS + GS / 2
        y = GY + (i // GC) * GS + GS / 2
        c.drawCircle(x, y, GS * 0.36, kit.paint(GOOD if TALLY[i] else BAD, 0.9 * a))
    share = sum(TALLY[:n]) / max(1, n)
    s = f"{100 * share:.1f} %" if n >= 200 else "…"
    if t > T_P61 - 0.1:
        s = "≈ 61 %"
    A.counter(ctx, GX + GC * GS / 2, GY + GR * GS + 110, 360, s, YEL if t > T_P61 - 0.1 else CREAM, a, h=90, size=52)


def sieve(ctx, t, a):
    """a bar of all pairs; each prime removes the pairs it divides twice over"""
    if a <= 0.003:
        return
    c = ctx.c
    x0, y0, w, h = 900.0, 300.0, 860.0, 70.0
    steps = [(2, 3 / 4, T_EVENS - 0.3), (3, 8 / 9, T_NINE - 0.3), (5, 24 / 25, T_PRIME - 1.6), (7, 48 / 49, T_PRIME - 1.0),
             (11, 120 / 121, T_PRIME - 0.5)]
    frac = 1.0
    A.text(ctx, "all pairs", x0, y0 - 24, 34, DIM, a, "l", "disp_sb")
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), kit.paint(GOOD, 0.85 * a))
    yy = y0 + 120
    for p, keep, tk in steps:
        if t < tk:
            break
        u = smooth(clamp((t - tk) / 0.6))
        prev = frac
        frac *= lerp(1.0, keep, u)
        ra = a * appear(t, tk, 0.3)
        c.drawRect(skia.Rect.MakeXYWH(x0, yy, w * frac, h * 0.7), kit.paint(GOOD, 0.85 * ra))
        c.drawRect(skia.Rect.MakeXYWH(x0 + w * frac, yy, w * (prev - frac), h * 0.7), kit.paint(BAD, 0.6 * ra))
        if p == 2:
            lab = "both even: 1/4 out, 3/4 survive"
        elif p == 3:
            lab = "both multiples of 3: 1/9 out, 8/9 survive"
        else:
            lab = {5: "5: 24/25 survive", 7: "7: 48/49", 11: "11: 120/121"}[p]
        A.text(ctx, lab, x0 + 10, yy - 12, 30, WHITE, ra, "l", "disp_sb")
        yy += 82
    if t > T_PRIME - 0.2:
        A.text(ctx, "… every prime", x0 + 10, yy + 10, 34, DIM, a * appear(t, T_PRIME - 0.2, 0.3), "l", "disp_sb")


def product(ctx, t, a):
    if a <= 0.003:
        return
    A.fm(ctx, "3/4 × 8/9 × 24/25 × 48/49 × … = 1 ÷ 1.64493", 960, 220, 56, WHITE, a * appear(t, T_P6 - 0.3, 0.5))
    # the calculus total, turned upside down
    u = smooth(clamp((t - (T_UPSIDE - 0.6)) / 0.9))
    c = ctx.c
    cx, cy = 1300.0, 520.0
    c.save(); c.translate(cx, cy); c.rotate(180 * u); c.translate(-cx, -cy)
    ctx.g.save(); ctx.g.translate(cx, cy); ctx.g.rotate(180 * u); ctx.g.translate(-cx, -cy)
    A.tower(ctx, cx, cy, 300, a, n=8, grow=1.0)
    c.restore(); ctx.g.restore()
    A.text(ctx, "the calculus tower", cx, cy + 230, 34, RCOL[4], a, "c", "disp_sb")
    if t > T_6P2 - 0.4:
        sa = a * appear(t, T_6P2 - 0.4, 0.4)
        A.fm(ctx, "chance = 6/π² ≈ 0.6079", 1180, 860, 72, YEL, sa)
        kit.ring(ctx, 1180, 840, t, T_6P2, YEL, 40, 400, 0.9)


def why_row(ctx, t, a):
    if a <= 0.003:
        return
    for k in range(6):
        x = 410 + 220 * k
        sc, al = kit.pop(t, T_P9 - 0.2 + 0.15 * k)
        A.card(ctx, x - 100, 380, 200, 220, a * al, RCOL[k], A.TILE, 16, 3)
        A.icon(ctx, k, x, 450, 100, a * al, t)
        A.text(ctx, "3.14159", x, 565, 32, YEL, a * al, "c", "mono_sb")
    A.question(ctx, 1800, 560, 160, t, T_WHY, a)


def draw_CHANCE(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    ha = a * (1 - appear(t, T_P4 - 0.8, 0.5))
    hats_scene(ctx, t, ha)
    tally(ctx, t, a * appear(t, T_TALLY - 0.6, 0.4) * (1 - appear(t, T_P4 - 0.8, 0.5)))
    sieve(ctx, t, a * appear(t, T_P4 - 0.4, 0.5) * (1 - appear(t, T_P6 - 0.6, 0.5)))
    product(ctx, t, a * appear(t, T_P6 - 0.4, 0.5) * (1 - appear(t, T_P9 - 0.6, 0.5)))
    why_row(ctx, t, a * appear(t, T_P9 - 0.3, 0.4))
    pa = a * (1 - 0.0 * appear(t, T_P9, 0.4))
    A.draw_pip(ctx, pip, t, pa)
