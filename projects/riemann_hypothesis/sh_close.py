"""CLOSE (2:47-3:15, the outro, Studio's "next open problem"): the card in the music interlude; the machine (a column of
Lean) points at the Riemann Hypothesis, claimed, without human words; then at the twin primes: the pairs two apart
light up along the number line, and far out (1,000,037, 1,000,039); infinity with a question mark: still open (proved
in 2014: infinitely many prime pairs at most 246 apart). The end screen (15 s): the channel slot on the left, the next
video on the right, the critical line scrolling between them, Pip hosting. No wrap-up line, as Studio wrote it."""
import math

import skia

from film_base import *
import kit
import proofroom as R
from proofroom import YEL, WHITE, CYAN, ORANGE, GREEN, AMBER, RED, DIM, CODE
from mograph.stickrig3 import POSES

T0 = C("c1") - 3.0
T_MACH, T_RH, T_WITHOUT = C("machine"), C.word_time("c1", "riemann"), C.word_time("c1", "without")
T_POINT, T_TWIN, T_OPEN = C.word_time("c1", "point"), C("twin"), C("open")
T_ES = C.end("c2") + 0.25
LEFT_SLOT = (150.0, 300.0, 870.0, 705.0)
RIGHT_SLOT = (1050.0, 300.0, 1770.0, 705.0)
TWINS = [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31), (41, 43), (59, 61), (71, 73)]
LY = 560.0


def NX(n):
    return 140.0 + n * 17.0


pip = R.pip_on(190.0, 95.0, 1010.0, 1.0)
pip.key(T_MACH - 0.5, POSES["stand"])
pip.look(T_MACH, T_TWIN, (900.0, 420.0))
pip.walk(T_TWIN - 0.1, 330.0, pace="walk")
pip.look(T_TWIN, T_ES, (1500.0, 480.0))
pip.key(T_OPEN + 0.4, POSES["shrug"], hold=1.0)
pip.key(T_OPEN + 1.8, POSES["stand"])
pip.bake(t_end=T_ES + 1.0)

pipE = R.pip_on(190.0, 960.0, 975.0, 1.0)
pipE.key(T_ES - 0.5, POSES["stand"])
pipE.key(T_ES + 0.8, POSES["point"], hold=4.0)
pipE.key(T_ES + 5.5, POSES["wave_a"]); pipE.key(T_ES + 5.8, POSES["wave_b"]); pipE.key(T_ES + 6.1, POSES["wave_a"])
pipE.key(T_ES + 6.6, POSES["point"], hold=6.0)
pipE.look(T_ES, C.duration, (1410.0, 500.0))
pipE.bake(t_end=C.duration + 0.5)


def speech_bubble(ctx, x, y, w, h, a, strike):
    c = ctx.c
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 30, 30)
    c.drawRRect(rr, R.paint(R.INK0, 0.9 * a)); c.drawRRect(rr, R.paint(WHITE, 0.8 * a, 4))
    tail = skia.Path(); tail.moveTo(x - w / 4, y + h / 2 - 2); tail.lineTo(x - w / 4 - 30, y + h / 2 + 44)
    tail.lineTo(x - w / 4 + 26, y + h / 2 - 2)
    c.drawPath(tail, R.paint(WHITE, 0.8 * a, 4))
    kit.text(ctx, "human words", x, y + 14, 44, WHITE, a, "c", "disp_sb")
    if strike > 0:
        c.drawLine(x - w / 2 + 20, y + h / 2 - 20, lerp(x - w / 2 + 20, x + w / 2 - 20, strike),
                   lerp(y + h / 2 - 20, y - h / 2 + 20, strike), R.paint(ORANGE, a, 8))


def draw_CLOSE(ctx, t):
    c = ctx.c
    R.chapter_card(ctx, t, T0 + 0.15, T_MACH - 0.1, "→", "One more open problem")
    es = smooth(clamp((t - T_ES) / 0.8))
    sa = 1.0 - es
    # ---- the machine and the claim
    ma = sa * vis(t, T_MACH - 0.3, T_TWIN - 0.1, 0.4, 0.45)
    if ma > 0.003:
        R.lean_column(ctx, 260.0, 230.0, 900.0, t, 420.0, ma, 24, 17_000_000, 0.9, width=560)
        R.pop_chip(ctx, "machine verification", 500, 170, 48, t, T_MACH + 0.1, WHITE, CYAN, ma)
        if t > T_RH - 0.2:
            k = appear(t, T_RH - 0.2)
            kit.arrow(ctx, (880.0, 420.0), (lerp(880.0, 1130.0, k), 420.0), YEL, ma * k, 5, 18)
            R.pop_chip(ctx, "Riemann Hypothesis", 1440, 400, 58, t, T_RH, YEL, YEL, ma)
            R.word(ctx, "claimed, checked by Lean", 1440, 480, 36, YEL, t, T_RH + 0.5, ma)
        if t > T_WITHOUT:
            speech_bubble(ctx, 1440, 690, 420, 130, ma * appear(t, T_WITHOUT),
                          smooth(clamp((t - T_WITHOUT - 0.5) / 0.4)))
        pip.draw(c, t, alpha=ma)
    # ---- the twin primes
    ta = sa * vis(t, T_TWIN - 0.25, 1e9, 0.35, 0.3)
    if ta > 0.003:
        R.big(ctx, "TWIN PRIMES", 960, 180, 96, YEL, ta * appear(t, T_TWIN, 0.3), "c", 0.25)
        kit.text(ctx, "primes two apart", 960, 240, 38, DIM, ta * appear(t, T_TWIN + 0.3), "c", "disp_sb")
        c.drawLine(NX(0), LY, NX(76), LY, R.paint(WHITE, 0.6 * ta, 3))
        kit.text(ctx, "…", NX(79), LY + 12, 50, WHITE, ta, "c", "disp_sb")
        for n in range(0, 76, 10):
            kit.text(ctx, str(n), NX(n), LY + 44, 26, DIM, ta, "c")
        for p in R.PRIMES:
            if p > 75:
                break
            c.drawCircle(NX(p), LY, 7, R.paint(WHITE, 0.6 * ta))
        for k, (p, q) in enumerate(TWINS):
            tk = T_TWIN + 0.1 + 0.11 * k
            if t < tk:
                continue
            u = smooth(clamp((t - tk) / 0.25))
            g = R.flicker(t, 0.8, k * 1.3)
            arc = skia.Path(); arc.moveTo(NX(p), LY)
            arc.quadTo((NX(p) + NX(q)) / 2, LY - 70 * u, NX(q), LY)
            c.drawPath(arc, R.paint(YEL, ta * u, 4)); ctx.g.drawPath(arc, R.paint(YEL, 0.6 * ta * u * g, 9))
            for x in (p, q):
                c.drawCircle(NX(x), LY, 10, R.paint(YEL, ta * u))
                ctx.g.drawCircle(NX(x), LY, 18, R.paint(YEL, 0.5 * ta * u * g))
        if t > T_TWIN + 1.1:
            k = appear(t, T_TWIN + 1.1)
            kp = R.paint(YEL, 0.7 * ta * k, 3); kp.setPathEffect(skia.DashPathEffect.Make([12, 9], -(t * 40) % 21))
            c.drawLine(NX(81), LY - 20, NX(81), 450, kp)
            R.pop_chip(ctx, "1,000,037 and 1,000,039", 1530, 420, 44, t, T_TWIN + 1.2, YEL, YEL, ta)
        if t > T_OPEN - 0.1:
            R.big(ctx, "∞", 900, 440, 150, WHITE, ta * appear(t, T_OPEN - 0.1), "c", 0.2)
            R.question(ctx, 1010, 420, 150, t, T_OPEN + 0.1, ta)
            R.pop_chip(ctx, "do the pairs go on forever?  still open", 960, 800, 50, t, T_OPEN + 0.3, WHITE, ORANGE,
                       ta)
            R.word(ctx, "proved in 2014: infinitely many prime pairs at most 246 apart", 960, 890, 34, DIM, t,
                   T_OPEN + 0.9, ta)
        pip.draw(c, t, alpha=ta)
    # ---- the end screen
    if es > 0:
        # the critical line scrolls between the slots: the zeros keep rising
        x_line, y_bot = 960.0, 730.0
        c.drawLine(x_line, 0, x_line, y_bot, R.paint(YEL, 0.5 * es, 4))
        ctx.g.drawLine(x_line, 0, x_line, y_bot, R.paint(YEL, 0.3 * es, 12))
        span = R.ZEROS[24] * 42.0 + 300.0
        scroll = (t - T_ES) * 38.0
        for k, g in enumerate(R.ZEROS[:25]):
            y = y_bot + 150 - ((g * 42.0 - scroll - 300.0) % span)      # the line climbs: zeros pass downwards
            fade = clamp((y_bot - y) / 60.0) * clamp(y / 60.0)
            if fade > 0:
                c.drawCircle(x_line, y, 9, R.paint(WHITE, 0.9 * es * fade))
                ctx.g.drawCircle(x_line, y, 18, R.paint(WHITE, 0.45 * es * fade))
        for k, (x0, y0, x1, y1) in enumerate((LEFT_SLOT, RIGHT_SLOT)):
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
            c.drawRRect(rr, R.paint(R.INK0, 0.75 * es))
            c.drawRRect(rr, R.paint(WHITE, 0.3 * es, 2))
        kit.text(ctx, "Neutron & Numbers", (LEFT_SLOT[0] + LEFT_SLOT[2]) / 2, 262, 44, WHITE, 0.85 * es, "c", "disp_m")
        kit.text(ctx, "Watch next", (RIGHT_SLOT[0] + RIGHT_SLOT[2]) / 2, 262, 48, YEL, es, "c", "disp_sb")
        br_ = 0.5 + 0.5 * math.sin(2 * math.pi * 0.6 * (t - T_ES))
        x0, y0, x1, y1 = RIGHT_SLOT
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
        ctx.g.drawRRect(rr, R.paint(YEL, (0.25 + 0.45 * br_) * es, 12))
        c.drawRRect(rr, R.paint(YEL, (0.35 + 0.4 * br_) * es, 3))
        pth = skia.Path(); pth.addRRect(rr)
        meas = skia.PathMeasure(pth, False)
        Lp = meas.getLength()
        seg = skia.Path()
        s0 = ((t - T_ES) * 520.0) % Lp
        meas.getSegment(s0, min(Lp, s0 + 260), seg, True)
        c.drawPath(seg, R.paint(YEL, es, 6)); ctx.g.drawPath(seg, R.paint(YEL, 0.8 * es, 16))
        R.lean_column(ctx, 260.0, 760.0, 1075.0, t, 60.0, 0.35 * es, 22, 1, width=520)
        pipE.draw(c, t, alpha=es)
