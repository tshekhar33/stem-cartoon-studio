"""CLOSE (3:33-4:00, Studio's "Next Video Pitch & Open Problem"): the glowing curve; 1/x stretches right without ever
dipping, its region filling toward infinity; "?"; "Click here": the end screen with the 1/x film's slot, Pip pointing."""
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
from curve import f, W1, W2, X_END
from mograph.stickrig3 import POSES, P


T0 = C("c1") - 0.6
T_NOW, T_NEVER, T_CLICK = C("now"), C("never"), C("click")
T_INF, T_CALC = C.word_time("c2", "infinity"), C.word_time("c2", "calculated")
T_ES = C.end("c3") + 0.2
G = Graph()
AX_Y, X0S, SXX, SYY = 820.0, 220.0, 150.0, 210.0         # 1/x on its own axes


def P1(x, y):
    return (X0S + x * SXX, AX_Y - y * SYY)


LEFT_SLOT = (150.0, 300.0, 870.0, 705.0)
RIGHT_SLOT = (1050.0, 300.0, 1770.0, 705.0)

pip = hk.pip_at(150.0, 300.0, AX_Y, 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.walk(T_NEVER + 0.4, 520.0, pace="walk")
pip.look(T_NEVER, T_CLICK, lambda t: (P1(4 + 6 * clamp((t - T_NEVER) / 4), 0.2)))
pip.key(T_CALC + 0.2, POSES["shrug"], hold=1.0)
pip.key(T_CLICK + 0.1, POSES["point"], hold=2.0)
pip.bake(t_end=T_ES + 1.0)

pipE = hk.pip_at(190.0, 960.0, 930.0, 1.0)
pipE.key(T_ES - 0.5, POSES["stand"])
pipE.key(T_ES + 0.8, POSES["point"], hold=4.0)
pipE.key(T_ES + 5.5, POSES["wave_a"]); pipE.key(T_ES + 5.8, POSES["wave_b"]); pipE.key(T_ES + 6.1, POSES["wave_a"])
pipE.key(T_ES + 6.6, POSES["point"], hold=6.0)
pipE.look(T_ES, C.duration, (1410.0, 500.0))
pipE.bake(t_end=C.duration + 0.5)


def draw_CLOSE(ctx, t):
    c = ctx.c
    es = smooth(clamp((t - T_ES) / 0.8))
    oa = 1.0 - smooth(clamp((t - T_NEVER) / 0.8))
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
        # the glowing curve from the climax
        if oa > 0:
            L.axis(ctx, G, oa)
            L.region(ctx, G, 0, W1, GREEN, oa, fill=0.4)
            L.region(ctx, G, W1, X_END, AMBER, oa, fill=0.45)
            ctx.g.drawCircle(G.X(W1 + W2 / 2), G.Y(-2.5), 150, kit.paint(AMBER, 0.45 * oa))
            L.draw_curve(ctx, G, oa)
        # 1/x, filling toward infinity
        na = appear(t, T_NEVER, 0.6) * (1 - 0.8 * es)
        if na > 0:
            c.drawLine(X0S - 40, AX_Y, 1880, AX_Y, kit.paint(WHITE, 0.8 * na, 3))
            c.drawLine(X0S, AX_Y + 30, X0S, 120, kit.paint(WHITE, 0.6 * na, 2.5))
            fu = smoother(clamp((t - T_NEVER - 0.4) / max(0.8, T_INF - T_NEVER + 0.4)))
            xr = 1.0 + (11.0 - 1.0) * fu
            path = skia.Path()
            path.moveTo(*P1(1.0, 0))
            for i in range(161):
                x = 1.0 + (xr - 1.0) * i / 160
                path.lineTo(*P1(x, 1 / x))
            path.lineTo(*P1(xr, 0)); path.close()
            c.drawPath(path, kit.paint(YEL, 0.35 * na))
            pts = [P1(x, 1 / x) for x in [0.28 + 11.0 * i / 400 for i in range(401)]]
            p = skia.Path(); p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            c.drawPath(p, kit.paint(L.NEON, na, 5)); ctx.g.drawPath(p, kit.paint(kit.hx("#2EC8FF"), 0.6 * na, 14))
            mdraw(ctx, Row(v("y"), op("="), Frac(r("1"), v("x"))), P1(1.4, 2.6)[0], P1(1.4, 2.6)[1], 60, L.NEON, na, "l")
            if t > T_INF:
                kit.arrow(ctx, (1500, AX_Y - 60), (1840, AX_Y - 60), YEL, na * appear(t, T_INF), 4, 18)
                mdraw(ctx, B.T("∞", "lmm"), 1860, AX_Y - 44, 60, YEL, na * appear(t, T_INF), "l")
            if t > T_CALC:
                sc, al = kit.pop(t, T_CALC)
                kit.text(ctx, "?", P1(3.0, 0.2)[0], AX_Y - 60, 130 * sc, YEL, al * na, "c", "disp_sb", glow=0.5)
        pip.draw(c, t, alpha=1 - es)
    # ---- end screen: the 1/x film in the right slot, best for viewer on the left
    if t > T_CLICK - 0.2:
        sa = appear(t, T_CLICK - 0.2, 0.5)
        for k, (x0, y0, x1, y1) in enumerate((LEFT_SLOT, RIGHT_SLOT)):
            a_ = es if k == 0 else max(es, sa * 0.9)
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
            c.drawRRect(rr, kit.paint(B.INK, 0.35 * a_))
            c.drawRRect(rr, kit.paint(kit.CREAM, 0.25 * a_, 2))
        kit.text(ctx, "Next: why calculus fails for 1/x", (RIGHT_SLOT[0] + RIGHT_SLOT[2]) / 2, 262, 44, YEL,
                 max(es, sa), "c", "disp_sb")
        kit.text(ctx, "Neutron & Numbers", (LEFT_SLOT[0] + LEFT_SLOT[2]) / 2, 262, 40, kit.CREAM, 0.8 * es, "c", "disp_m")
        pipE.draw(c, t, alpha=es)
