"""METER (2:46-3:33, Studio's chapter 4 "The Climax & The Final Answer"): an integral is not an area calculator, it is
a net accumulation meter; area is the picture; rate times change; the tank beside the curve: the faucet pours while
the curve is above zero (+3), the drain opens below (−5), the level settles at −2 from the start line; Studio's
three-part summary card; it collapses and the red valley glows warmly instead of looking like an error."""
import math

import skia

from film_base import *
import kit
import hk
import fair
import board as B
import ledger as L
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, YEL, CYAN, RED, WHITE, AMBER
from ledger import GREEN, CRIM, Graph
from curve import f, running, W1, W2, H1, H2, X_END
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


G = Graph(x0=290.0, ay=560.0, sx=275.0, sy=58.0)
TANK = (1420.0, 300.0, 300.0, 440.0)
T0 = C("k1") - 0.6
T_TRUTH, T_METER, T_PIC, T_RATE = C("truth"), C("meter"), C("picture"), C("rate")
T_GREEN, T_RED, T_BAL = C("green"), C("red"), C("balance")
T_NEXT, T_PANIC, T_GIVE, T_REASON = C("nexttime"), C("panic"), C("giving"), C("reason")
T_END = C("c1")
S0, S1, S2, S3 = T_GREEN + 0.1, T_RED, T_RED + 0.05, T_BAL + 0.2


def sweep_x(t):
    return kf(t, [(S0, 0.0), (S1, W1), (S2, W1), (S3, X_END)], lambda u: u)


def level(t):
    return 0.5 + running(sweep_x(t)) / 10.0


VALVE = (1355.0, 600.0)
pip = hk.pip_at(150.0, 1300.0, 760.0, 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.look(T_TRUTH, T_RATE + 2, (900.0, 300.0))
pip.grip(S0 - 0.3, S3 + 0.3, "N", VALVE)
pip.add(S0, S3, lambda t: {"eN": 18 * math.sin(2 * math.pi * 1.2 * (t - S0))})
pip.look(S0, T_BAL + 2, lambda t: (TANK[0] + 150, TANK[1] + TANK[2] * (1 - level(t))))
pip.key(T_BAL + 0.4, POSES["point"], hold=1.6)
pip.key(T_NEXT - 0.2, POSES["stand"])
pip.look(T_NEXT, T_REASON, (600.0, 200.0))
for k, tt in enumerate((T_NEXT + 0.2, T_PANIC + 0.1, T_GIVE + 0.1)):
    pip.key(tt, POSES["point"], hold=0.8)
    pip.key(tt + 1.3, POSES["stand"])
pip.key(T_REASON + 1.6, POSES["hands_hips"], hold=1.5)
pip.add(T_REASON + 1.8, T_REASON + 6.0, lambda t: {"head": 7 * math.sin(2 * math.pi * 0.9 * (t - T_REASON))})
pip.bake(t_end=T_END + 1.0)


def card_box(ctx, x, y, w, h, rgb, a):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 18, 18)
    ctx.c.drawRRect(rr, kit.paint(L.CHAR0, 0.92 * a)); ctx.c.drawRRect(rr, kit.paint(rgb, a, 3))


def draw_METER(ctx, t):
    c = ctx.c
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
        L.axis(ctx, G, 1.0, -0.4, X_END + 0.5)
        x = sweep_x(t)
        pa = 0.35 + 0.65 * appear(t, T_PIC, 0.5)
        warm = smooth(clamp((t - T_REASON - 0.4) / 1.0))
        L.region(ctx, G, 0, W1, GREEN, pa, fill=0.3)
        L.region(ctx, G, W1, X_END, CRIM if warm < 0.5 else AMBER, pa, fill=0.3 + 0.25 * warm)
        if warm > 0:
            br = 0.75 + 0.25 * math.sin(2 * math.pi * 0.8 * (t - T_REASON))
            ctx.g.drawCircle(G.X(W1 + W2 / 2), G.Y(-2.5), (150 + 25 * br) * warm, kit.paint(AMBER, 0.5 * warm * br))
        if t > S0:
            L.region(ctx, G, 0, W1, GREEN, 1.0, fill=0.55, upto=x)
            L.region(ctx, G, W1, X_END, CRIM, 1.0, fill=0.55, upto=x)
            if t < T_BAL + 1.5:
                L.sweep(ctx, G, x, 1.0)
        L.draw_curve(ctx, G, 1.0)
        if T_PIC < t < T_RATE + 4:
            B.word(ctx, "the picture", G.X(W1 / 2), G.Y(H1 + 0.7), 38, CYAN, t, T_PIC + 0.3,
                   1 - smooth(clamp((t - T_RATE - 3.5) / 0.5)))
        # rate x change: one strip
        ra = vis(t, T_RATE, S0, 0.4, 0.4)
        if ra > 0:
            xm = 0.55
            r_ = skia.Rect.MakeLTRB(G.X(xm - 0.08), G.Y(f(xm)), G.X(xm + 0.08), G.ay)
            c.drawRect(r_, kit.paint(YEL, 0.7 * ra)); c.drawRect(r_, kit.paint(WHITE, ra, 2.5))
            kit.text(ctx, "rate", G.X(xm) - 70, (G.ay + G.Y(f(xm))) / 2, 36, YEL, ra, "r", "disp_sb")
            kit.text(ctx, "change", G.X(xm), G.ay + 50, 36, YEL, ra, "c", "disp_sb")
            mdraw(ctx, Row(r("rate"), op("×"), r("change")), G.X(1.7), G.Y(4.8), 50, YEL, ra, "c")
        # the tank
        ta = appear(t, T0 + 0.2, 0.6)
        flow = 1.0 if S0 < t < S1 else (-1.0 if S2 < t < S3 else 0.0)
        L.tank(ctx, TANK[0], TANK[1], TANK[2], TANK[3], level(t), 0.5, ta, t, flow)
        c.drawCircle(*VALVE, 18, kit.paint(CRIM, ta, 5))
        c.drawLine(VALVE[0] - 14, VALVE[1], VALVE[0] + 14, VALVE[1], kit.paint(CRIM, ta, 4))
        c.drawLine(VALVE[0], VALVE[1] - 14, VALVE[0], VALVE[1] + 14, kit.paint(CRIM, ta, 4))
        if t > S0:
            net = running(x)
            col = GREEN if net >= 0 else CRIM
            kit.text(ctx, f"{net:+.1f}".replace("-", "−"), TANK[0] + TANK[2] / 2, TANK[1] - 30, 56, col,
                     appear(t, S0), "c", "num", glow=0.3)
        if t > T_BAL:
            ba = appear(t, T_BAL, 0.4) * (1 - smooth(clamp((t - T_NEXT + 0.3) / 0.5)))
            kit.text(ctx, "net change: −2", TANK[0] + TANK[2] / 2, TANK[1] + TANK[3] + 120, 44, CRIM, ba, "c", "disp_sb")
        # the meter card and the truth line
        if T_TRUTH < t < T_METER + 0.2:
            kit.text(ctx, "an integral is not an area calculator", 820, 120, 52, kit.CREAM, appear(t, T_TRUTH + 0.2),
                     "c", "disp_sb")
        if T_METER < t < T_NEXT:
            sa = appear(t, T_METER, 0.3) * (1 - smooth(clamp((t - T_NEXT + 0.4) / 0.4)))
            L.stamp(ctx, 820, 135, t, T_METER, "AN INTEGRAL IS A NET ACCUMULATION METER", sa, 44, rot=-2)
        # Studio's three-part card
        if t > T_NEXT:
            col_ = smoother(clamp((t - T_REASON) / 0.7))
            ca = appear(t, T_NEXT, 0.4) * (1 - col_)
            if ca > 0:
                card_box(ctx, 120, 60, 1180, 230, YEL, ca)
                lines = [("1", "Geometry: multiply signed heights", T_NEXT + 0.2),
                         ("2", "Exam rule: split at the root for physical area", T_PANIC),
                         ("3", "Reality: signed area measures net change", T_GIVE)]
                for k, (n, s, tt) in enumerate(lines):
                    la = ca * appear(t, tt, 0.35)
                    kit.text(ctx, n, 175, 130 + 66 * k, 42, YEL, la, "c", "num")
                    kit.text(ctx, s, 220, 130 + 66 * k, 40, kit.CREAM, la, "l", "disp_m")
        pip.draw(c, t)
