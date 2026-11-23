"""PI (chapter 5, 3:31-4:15, "The arc that finds π"). Pip holds up a key: the derivative 1/(1 + x²) answers the hook's
third card. He walks under the curve y = 1/(1 + x²) with a paint roller and fills the area from 0 to 1; a small
circle shows that area is tan⁻¹(1), the 45° arc: exactly π/4. The curve expands into 1 − x² + x⁴ − …, whose areas give
1 − 1/3 + 1/5 − 1/7 + …; Pip leaps between the partial sums on a number line, closing in on π/4. A timeline: Madhava
of Kerala (credited, c. 1350-1425) long before Gregory (1671) and Leibniz (1673). Then a counter: 1,000 terms, times
4, give 3.1406 (π = 3.14159…), while Pip yawns."""
import math

import skia

from film_base import *
import kit
import reverse as R
from reverse import CYAN, MAGENTA, WHITE, DIM, YEL, GREEN, ORANGE, POSES

T0 = C("p1") - 3.0
T_KEY, T_RIDDLE = C.word_time("p1", "key"), C.word_time("p1", "riddle")
T_REM, T_PI2 = C("remember"), C.word_time("p2", "pi")
T_AREA, T_ZERO, T_ONE, T_EQ, T_EXACT, T_QUART = C("area"), C.word_time("p3", "zero"), C.word_time("p3", "one", 2), \
    C.word_time("p3", "equals"), C.word_time("p3", "exactly"), C("quarter")
T_EXP, T_W1, T_W3, T_W5, T_W7 = C("expand"), C.word_time("p4", "one"), C.word_time("p4", "third"), \
    C.word_time("p4", "fifth"), C.word_time("p4", "seventh")
T_FOREVER, T_REACH = C.word_time("p4", "forever"), C("reach")
T_MAD, T_1400, T_MORE, T_GREG, T_LEIB = C("madhava"), C.word_time("p5", "fourteen"), C.word_time("p5", "more"), \
    C("gregory"), C.word_time("p5", "leibniz")
T_SLOW, T_SUM, T_YIELD, T_T3 = C("slow"), C.word_time("p6", "summing"), C.word_time("p6", "yields"), C("t3")
T_END = C("x1") - 3.0 + 0.9

# the graph of 1/(1 + x²)
GO, GS = (300.0, 830.0), 400.0


def G(x, y):
    return (GO[0] + GS * x, GO[1] - GS * y)


def f(x):
    return 1.0 / (1.0 + x * x)


# the number line of partial sums
NL_Y, NL0, NL1, NX0, NX1 = 760.0, 0.6, 1.02, 180.0, 1740.0


def nx(v):
    return NX0 + (NX1 - NX0) * (v - NL0) / (NL1 - NL0)


PS = [sum((-1) ** k / (2 * k + 1) for k in range(n)) for n in range(1, 12)]
# the timeline
TL_Y, Y0, Y1 = 760.0, 1300.0, 1750.0


def yx(year):
    return 180.0 + (1740.0 - 180.0) * (year - Y0) / (Y1 - Y0)


# the counter: 4 × partial sums, 1..1000 terms
CNT = [0.0]
_s = 0.0
for k in range(1000):
    _s += (-1) ** k / (2 * k + 1)
    CNT.append(4 * _s)

PH1 = T_EXP - 0.6                          # p3 -> p4: the graph leaves, the number line arrives
PH2 = T_MAD - 0.5                          # -> the timeline
PH3 = T_SLOW - 0.3                         # -> the counter

# ---- Pip with the key, then the roller (on the graph's x-axis)
pip = R.pip(165.0, 300.0 - 120.0, GO[1], 1.0, seed=8.2)
pip.key(T0, POSES["stand"])
pip.key(T_KEY - 0.1, POSES["hold_up"], hold=1.4)
pip.key(T_RIDDLE + 0.6, POSES["think"], hold=1.2)
pip.key(T_REM + 0.4, POSES["stand"])
ROLL0, ROLL1 = T_AREA + 0.1, T_ONE + 0.2


def roller(t):
    xr = (pip.root(t)[0] + 62.0 - GO[0]) / GS
    xr = clamp(xr, 0.0, 1.0)
    return G(xr, f(xr)), xr


def pole_grip(t):
    (rx, ry), _ = roller(t)
    px = pip.root(t)[0]
    return (lerp(px + 20.0, rx, 0.25), lerp(GO[1] - 105.0, ry, 0.25))


pip.key(ROLL0 - 0.4, POSES["carry"])
pip.walk(ROLL0, GO[0] + GS * 1.0 - 62.0, pace="walk", cadence=(400.0 / (0.44 * 165.0)) * 60.0 / (ROLL1 - ROLL0))
pip.grip_w(ROLL0 - 0.3, PH1 - 0.1, "N", pole_grip)
pip.grip_w(ROLL0 - 0.3, PH1 - 0.1, "F", lambda t: (pole_grip(t)[0] - 18.0, pole_grip(t)[1] + 34.0))
pip.key(T_QUART + 0.15, POSES["cheer"], hold=0.6)
pip.look_w(T0, T_KEY, (960.0, 230.0))
pip.look_w(T_KEY, T_REM + 0.3, (300.0 - 80.0, GO[1] - 330.0))
pip.look_w(T_REM + 0.3, ROLL0, (960.0, 380.0))
pip.look_w(ROLL0, T_EQ, lambda t: roller(t)[0])
pip.look_w(T_EQ, PH1, (1500.0, 480.0))
pip.expr(T0, "neutral")
pip.expr(T_KEY, "grin")
pip.mark(T_KEY + 0.1, "spark", 1.0)
pip.expr(T_RIDDLE, "think")
pip.expr(ROLL0, "determined")
pip.expr(T_QUART, "grin")
pip.mark(T_QUART + 0.1, "!", 0.9)
pip.bake(t_end=PH1 + 1.0)

# ---- Pip on the number line: leaps between partial sums
pipN = R.pip(140.0, nx(1.0), NL_Y, -1.0, seed=8.9)
pipN.key(PH1, POSES["stand"])
HOPS = [T_W3 - 0.15, T_W5 - 0.15, T_W7 - 0.15, T_FOREVER - 0.3, T_FOREVER + 0.25, T_FOREVER + 0.75, T_REACH - 0.2]
for i, th in enumerate(HOPS):
    a_, b_ = PS[i], PS[i + 1]
    dur = 0.5 + 0.35 * abs(b_ - a_) / 0.333
    pipN.turn(th - 0.25, 1.0 if b_ > a_ else -1.0)
    pipN.hop(th, h=50.0 + 150.0 * abs(b_ - a_) / 0.333, dx=nx(b_) - nx(a_), dur=dur)
pipN.key(T_REACH + 0.9, POSES["cheer"], hold=0.6)
pipN.expr(PH1, "determined")
pipN.expr(T_FOREVER, "happy")
pipN.expr(T_REACH + 0.8, "grin")
pipN.mark(T_REACH + 0.9, "spark", 1.0)
pipN.look_w(PH1, PH2, (nx(math.pi / 4), NL_Y - 160))
pipN.bake(t_end=PH2 + 1.0)

# ---- Pip on the timeline: a walk through 271 years
pipT = R.pip(150.0, yx(1400.0) - 60.0, TL_Y, 1.0, seed=9.4)
pipT.key(PH2, POSES["stand"])
pipT.walk(T_MORE, yx(1671.0) - 70.0, pace="run")
pipT.key(T_GREG + 0.2, POSES["point_up"], hold=0.8)
pipT.key(T_LEIB + 0.3, POSES["point"], hold=0.8)
pipT.look_w(PH2, T_MORE, (yx(1390.0), TL_Y - 200))
pipT.look_w(T_MORE + 1.6, PH3, (yx(1672.0), TL_Y - 260))
pipT.expr(PH2, "think")
pipT.expr(T_MORE, "determined")
pipT.expr(T_GREG, "surprised")
pipT.bake(t_end=PH3 + 1.0)

# ---- Pip and the slow counter
pipC = R.pip(170.0, 1440.0, 880.0, -1.0, seed=10.1)
pipC.key(PH3, POSES["stand"])
pipC.key(T_SLOW + 0.5, POSES["yawn"], hold=1.0)
pipC.key(T_SLOW + 2.0, POSES["hands_hips"], hold=0.8)
pipC.key(T_T3 + 0.1, POSES["cheer"], hold=0.6)
pipC.look_w(PH3, T_END, (900.0, 420.0))
pipC.expr(PH3, "neutral")
pipC.expr(T_SLOW + 0.4, "yawn")
pipC.mark(T_SLOW + 0.9, "zz", 1.6)
pipC.expr(T_SLOW + 1.9, "tired")
pipC.expr(T_T3, "grin")
pipC.mark(T_T3 + 0.1, "spark", 1.0)
pipC.bake(t_end=T_END + 1.0)


def key_prop(ctx, x, y, a):
    if a <= 0.003:
        return
    c = ctx.c
    gold = R.hx("#FFC53D")
    c.drawCircle(x, y - 26, 20, R.paint(gold, a, 8))
    c.drawLine(x, y - 6, x, y + 52, R.paint(gold, a, 9))
    c.drawLine(x, y + 34, x + 16, y + 34, R.paint(gold, a, 8))
    c.drawLine(x, y + 48, x + 12, y + 48, R.paint(gold, a, 8))
    ctx.g.drawCircle(x, y - 26, 26, R.paint(gold, 0.5 * a, 12))


def draw_PI(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.3, 0.4)
    f2 = R.Row(R.Frac(R.r("d"), R.Row(R.r("d"), R.v("x"))), R.Sp(0.15), R.inv("tan", None), R.v("x"), R.op("="),
               R.Frac(R.r("1"), R.Row(R.r("1"), R.op("+"), R.x2())))
    # ---- phase 0-1: the key, the riddle, the area under 1/(1 + x²)
    ga = vis(t, T0 - 1.0, PH1 + 0.2, 0.3, 0.5) * a
    if ga > 0.003:
        R.mbox(ctx, f2, 960, 200, 62, WHITE, YEL, t, T0, ga)
        qa = vis(t, T_RIDDLE - 0.1, T_AREA, 0.3, 0.4) * ga
        R.pop_chip(ctx, "the riddle: how does the circle calculate π?", 960, 380, 46, t, T_RIDDLE, WHITE, MAGENTA, qa)
        if t > T_REM:
            R.big(ctx, "π", 960, 560, 160, MAGENTA, qa * appear(t, T_REM + 0.2), "c", glow=0.6)
        # the graph
        pa = vis(t, T_AREA - 0.4, PH1 + 0.2, 0.4, 0.5) * ga
        if pa > 0.003:
            c.drawLine(GO[0] - 30, GO[1], G(2.7, 0)[0], GO[1], R.paint(WHITE, 0.55 * pa, 2.4))
            c.drawLine(GO[0], GO[1] + 30, GO[0], G(0, 1.15)[1], R.paint(WHITE, 0.55 * pa, 2.4))
            for xv in (1, 2):
                c.drawLine(G(xv, 0)[0], GO[1] - 8, G(xv, 0)[0], GO[1] + 8, R.paint(WHITE, 0.6 * pa, 2.4))
                kit.text(ctx, str(xv), G(xv, 0)[0], GO[1] + 44, 34, DIM, pa, "c", "disp_sb")
            kit.text(ctx, "0", GO[0] - 10, GO[1] + 44, 34, DIM, pa, "r", "disp_sb")
            kit.text(ctx, "1", GO[0] - 14, G(0, 1)[1] + 12, 34, DIM, pa, "r", "disp_sb")
            pth = skia.Path()
            for i in range(161):
                x = 2.65 * i / 160
                q = G(x, f(x))
                pth.moveTo(*q) if i == 0 else pth.lineTo(*q)
            c.drawPath(pth, R.paint(YEL, pa, 6)); ctx.g.drawPath(pth, R.paint(YEL, 0.5 * pa, 12))
            R.mlabel(ctx, R.Row(R.r("y ="), R.Sp(0.2), R.Frac(R.r("1"), R.Row(R.r("1"), R.op("+"), R.x2()))),
                     G(1.9, 0.62)[0], G(1.9, 0.62)[1], 54, YEL, t, T_AREA - 0.3, pa)
            # the painted area
            (rx, ry), xr = roller(t) if t > ROLL0 - 0.4 else ((GO[0], GO[1]), 0.0)
            xr = xr if t < PH1 else 1.0
            if xr > 0.003:
                ar = skia.Path(); ar.moveTo(*G(0, 0))
                for i in range(61):
                    x = xr * i / 60
                    ar.lineTo(*G(x, f(x)))
                ar.lineTo(*G(xr, 0)); ar.close()
                c.drawPath(ar, R.paint(MAGENTA, 0.45 * pa))
                ctx.g.drawPath(ar, R.paint(MAGENTA, 0.15 * pa))
            if ROLL0 - 0.4 < t < PH1:
                pg = pole_grip(t)
                c.drawLine(pg[0] - 30, pg[1] + 60, rx, ry, R.paint(R.hx("#C9B48A"), pa, 6))
                c.save(); c.translate(rx, ry)
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-34, -14, 34, 14), 12, 12)
                c.drawRRect(rr, R.paint(MAGENTA, pa)); c.drawRRect(rr, R.paint(WHITE, 0.7 * pa, 2.5))
                c.restore()
            if t > T_ONE - 0.2:
                c.drawLine(*G(1, 0), *G(1, f(1)), R.paint(WHITE, 0.6 * pa * appear(t, T_ONE - 0.2), 3))
            row = R.Row(R.r("area"), R.op("="), R.Row(R.inv("tan", "(1)"), a=lambda tt: appear(tt, T_EQ)),
                        R.Row(R.op("="), R.r("π/4", MAGENTA), a=lambda tt: appear(tt, T_QUART)))
            R.mbox(ctx, row, 1500, 395, 60, WHITE, MAGENTA, t, T_ZERO, pa)
            # the small circle: tan⁻¹(1) is the 45° arc
            if t > T_EQ - 0.1:
                ca = appear(t, T_EQ - 0.1, 0.5) * pa
                Uc = R.Circ(1500.0, 680.0, 150.0)
                R.axes(ctx, Uc, ca, 30.0)
                R.circle(ctx, Uc, ca, 4)
                R.glow_line(ctx, (Uc.X(1), Uc.cy + 40), (Uc.X(1), Uc.Y(1.25)), CYAN, 0.6 * ca, 3, 0)
                R.glow_line(ctx, (Uc.cx, Uc.cy), (Uc.X(1), Uc.Y(1)), WHITE, 0.7 * ca, 3, 0)
                R.dot(ctx, Uc.X(1), Uc.Y(1), 9, CYAN, ca)
                R.arc(ctx, Uc, 0, 45, MAGENTA, 12, ca, 0.6)
                kit.text(ctx, "slope 1", Uc.X(1) + 16, Uc.Y(1) + 8, 32, CYAN, ca, "l", "disp_sb")
                if t > T_QUART - 0.1:
                    kit.text(ctx, "45° = π/4", Uc.P(22, 1.25)[0] + 10, Uc.P(22, 1.25)[1] + 30, 40, MAGENTA,
                             ca * appear(t, T_QUART - 0.1), "l", "disp_sb")
                    kit.ring(ctx, Uc.cx, Uc.cy, t, T_QUART, MAGENTA, 30, 260, 0.9)
        pip.draw(c, t, alpha=ga)
        if T_KEY - 0.1 < t < T_KEY + 1.7:
            hx_, hy_ = pip.hand_w(t)
            key_prop(ctx, hx_, hy_ - 30, ga * vis(t, T_KEY - 0.1, T_KEY + 1.7, 0.2, 0.3))
    # ---- phase 2: the series and the number line
    na = vis(t, PH1, PH2, 0.4, 0.4) * a
    if na > 0.003:
        e1 = R.Row(R.Frac(R.r("1"), R.Row(R.r("1"), R.op("+"), R.x2())), R.op("="), R.r("1"), R.op("−"), R.x2(),
                   R.op("+"), R.Sup(R.v("x"), R.r("4")), R.op("−"), R.Sup(R.v("x"), R.r("6")), R.op("+"), R.r("…"))
        R.mlabel(ctx, e1, 960, 165, 54, WHITE, t, PH1 + 0.1, na)
        parts = [(R.r("area:  1"), T_W1), (R.Row(R.op("−"), R.Frac(R.r("1"), R.r("3"))), T_W3),
                 (R.Row(R.op("+"), R.Frac(R.r("1"), R.r("5"))), T_W5), (R.Row(R.op("−"), R.Frac(R.r("1"), R.r("7"))), T_W7),
                 (R.Row(R.op("+"), R.r("…")), T_FOREVER), (R.Row(R.op("="), R.r("π/4", MAGENTA)), T_REACH)]
        row = R.Row(*[R.Row(n_, a=(lambda tt, t0=t0: appear(tt, t0))) for n_, t0 in parts])
        R.mbox(ctx, row, 960, 300, 58, YEL, YEL, t, T_W1 - 0.2, na)
        # the number line
        c.drawLine(NX0 - 40, NL_Y, NX1 + 40, NL_Y, R.paint(WHITE, 0.6 * na, 3))
        for v in (0.6, 0.7, 0.8, 0.9, 1.0):
            c.drawLine(nx(v), NL_Y - 10, nx(v), NL_Y + 10, R.paint(WHITE, 0.6 * na, 2.4))
            kit.text(ctx, f"{v:.1f}", nx(v), NL_Y + 46, 32, DIM, na, "c", "disp_sb")
        q = nx(math.pi / 4)
        c.drawLine(q, NL_Y + 14, q, NL_Y - 190, R.paint(MAGENTA, 0.8 * na, 4))
        ctx.g.drawLine(q, NL_Y + 14, q, NL_Y - 190, R.paint(MAGENTA, 0.4 * na, 10))
        kit.text(ctx, "π/4 = 0.785…", q, NL_Y - 205, 38, MAGENTA, na, "c", "disp_sb")
        for i, th in enumerate([T_W1 - 0.2] + HOPS):
            if t > th + (0.0 if i == 0 else 0.55) and i < len(PS):
                v = PS[i]
                R.dot(ctx, nx(v), NL_Y, 9, YEL, na * appear(t, th + (0.0 if i == 0 else 0.55)))
                if i < 4:
                    kit.text(ctx, f"{v:.3f}", nx(v), NL_Y + 84, 30, YEL, na * appear(t, th + 0.55), "c", "disp_sb")
        pipN.draw(c, t, alpha=na)
    # ---- phase 3: the timeline
    ta = vis(t, PH2, PH3, 0.4, 0.4) * a
    if ta > 0.003:
        c.drawLine(yx(1300), TL_Y, yx(1750), TL_Y, R.paint(WHITE, 0.6 * ta, 3))
        for yr in range(1300, 1751, 50):
            c.drawLine(yx(yr), TL_Y - 8, yx(yr), TL_Y + 8, R.paint(WHITE, 0.5 * ta, 2))
            kit.text(ctx, str(yr), yx(yr), TL_Y + 46, 30, DIM, ta, "c", "disp_sb")
        if t > T_MAD - 0.1:
            ma = appear(t, T_MAD - 0.1) * ta
            band = skia.Rect.MakeLTRB(yx(1350), TL_Y - 14, yx(1425), TL_Y + 14)
            c.drawRect(band, R.paint(MAGENTA, 0.85 * ma))
            kit.text(ctx, "Madhava of Sangamagrama", yx(1388), TL_Y - 400, 46, MAGENTA, ma, "c", "disp_sb")
            kit.text(ctx, "Kerala, c. 1350–1425", yx(1388), TL_Y - 345, 38, WHITE, ma, "c", "disp_sb")
            kit.text(ctx, "credited by later Kerala texts", yx(1388), TL_Y - 295, 32, DIM, ma * appear(t, T_1400), "c",
                     "disp_m")
            c.drawLine(yx(1388), TL_Y - 275, yx(1388), TL_Y - 20, R.paint(MAGENTA, 0.6 * ma, 2.5))
        if t > T_MORE - 0.1:
            u = smooth(clamp((t - T_MORE) / 1.6)) * ta
            y = TL_Y - 215
            c.drawLine(yx(1400), y, lerp(yx(1400), yx(1671), u / max(ta, 1e-6)), y, R.paint(YEL, ta, 4))
            kit.text(ctx, "more than 250 years", (yx(1400) + yx(1671)) / 2, y - 22, 40, YEL, ta * appear(t, T_MORE + 0.6),
                     "c", "disp_sb")
        for yr, name, t0, dy in ((1671, "Gregory 1671", T_GREG, 330), (1673, "Leibniz 1673", T_LEIB, 250)):
            if t > t0 - 0.1:
                ka = appear(t, t0 - 0.1) * ta
                c.drawLine(yx(yr), TL_Y - 16, yx(yr), TL_Y - dy + 18, R.paint(WHITE, 0.6 * ka, 2.5))
                R.dot(ctx, yx(yr), TL_Y, 9, WHITE, ka)
                kit.text(ctx, name, yx(yr) + 14, TL_Y - dy, 42, WHITE, ka, "l", "disp_sb")
        pipT.draw(c, t, alpha=ta)
    # ---- phase 4: the slow counter
    ka = vis(t, PH3, T_END, 0.4, 0.4) * a
    if ka > 0.003:
        n = int(round(lerp(1, 1000, clamp((t - T_SUM) / (T_YIELD - T_SUM)) ** 2.2))) if t > T_SUM else 1
        val = CNT[n]
        e = R.Row(R.r("4 × "), R.r("("), R.r("1"), R.op("−"), R.Frac(R.r("1"), R.r("3")), R.op("+"),
                  R.Frac(R.r("1"), R.r("5")), R.op("−"), R.r("…"), R.r(")"))
        R.mlabel(ctx, e, 760, 230, 58, WHITE, t, PH3 + 0.1, ka)
        kit.text(ctx, "terms", 560, 420, 40, DIM, ka, "r", "disp_sb")
        kit.text(ctx, f"{n:,}", 600, 430, 84, YEL, ka, "l", "black")
        kit.text(ctx, "sum", 560, 570, 40, DIM, ka, "r", "disp_sb")
        kit.text(ctx, f"{val:.4f}", 600, 580, 84, MAGENTA, ka, "l", "black", glow=0.3)
        kit.text(ctx, "π = 3.14159…", 600, 680, 44, WHITE, ka * appear(t, T_YIELD), "l", "disp_sb")
        if t > T_T3 - 0.1:
            kit.ring(ctx, 760, 555, t, T_T3, MAGENTA, 40, 360, 1.0)
            R.word(ctx, "1,000 terms: still only 3 digits right", 760, 790, 38, YEL, t, T_T3 + 0.8, ka)
        pipC.draw(c, t, alpha=ka)
    R.chapter_card(ctx, t, T0, C("p1") - 0.05, "5", "The arc that finds π")
