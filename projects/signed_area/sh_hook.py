"""HOOK (0:00-0:21, Studio's option 2 "Exam Trap"): the cover as the first frame; "Calculate the area of this wave like a
normal shape": area 8; "fail your calculus exam": the EXAM TRAP stamp, the integral −2; "Geometry says area is always
positive"; "Calculus says area can be negative": +3 and −5, "cancel out your work": they meet at −2, "or vanish
entirely": a valley of 3 gives 0; the slider scrubs the running total; the valley locks; the question."""
import math

from film_base import *
import kit
import hk
import fair
import board as B
import ledger as L
from board import Row, Frac, Sp, v, r, op, mdraw, fn, YEL, CYAN, RED, WHITE
from ledger import GREEN, CRIM, Graph
from curve import f, running, W1, W2, X_END
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


G = Graph()
T_WAVE, T_SHAPE, T_FAIL, T_TIME = C("wave"), wt("h1", "shape"), wt("h1", "fail"), wt("h1", "time")
T_GEO, T_CALC, T_CANCEL, T_VANISH = C("geo"), C("calc"), C("cancel"), C("vanish")
T_Q, T_FLOOR = C("q"), wt("h4", "floor")
T_END = C("s1")
VAL_C = (G.X(W1 + W2 / 2), G.Y(-2.3))
HILL_C = (G.X(W1 / 2), G.Y(1.3))

pip = hk.pip_at(150.0, 320.0, G.ay, 1.0)
pip.key(-1.0, POSES["stand"])
pip.key(T_SHAPE - 0.2, POSES["point"], hold=1.2)
pip.key(T_FAIL + 0.2, POSES["stand"])
pip.offset(T_TIME - 0.05, T_TIME + 0.5, lambda t: (0.0, -40 * math.sin(math.pi * clamp((t - T_TIME + 0.05) / 0.45))))
pip.key(T_TIME + 0.05, POSES["shrug"], hold=0.5)
pip.key(T_GEO + 0.2, POSES["point"], hold=1.4)
pip.key(T_CALC - 0.2, POSES["stand"])
pip.key(T_CANCEL, P(sN=40, eN=20, sF=40, eF=20, lean=12, head=-6), hold=0.8)
pip.key(T_VANISH + 0.6, POSES["stand"])
pip.look(T_Q, T_END, lambda t: (G.X(0.5 + 2.2 * clamp((t - T_Q - 0.3) / 2.6)), G.Y(0.5)))
pip.key(T_FLOOR - 0.4, POSES["shrug"], hold=1.2)
pip.bake(t_end=T_END + 1.0)


def sweep_x(t):
    """the slider: across the whole curve, back into the valley"""
    return kf(t, [(T_Q + 0.3, 0.0), (T_Q + 2.6, X_END), (T_Q + 3.6, W1 + W2 / 2)], in_out_cubic)


def draw_HOOK(ctx, t):
    c = ctx.c
    dim = smooth(clamp((t - T_FLOOR + 0.8) / 0.6))
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
        # ---- the cover (frame 0): strips, circle, headline
        cov = 1.0 - smooth(clamp((t - 1.6) / 0.6))
        L.axis(ctx, G)
        vsc = 1.0 - 0.4 * vis(t, T_VANISH + 0.1, T_Q, 0.4, 0.4)          # "vanish": a valley of 3
        L.region(ctx, G, 0, W1, GREEN, 1.0 - dim * 0.6, fill=0.35 * (1 - cov) + 0.0)
        valley_a = 1.0
        if vsc < 0.999:
            import skia
            c.save(); c.translate(0, G.ay); c.scale(1, vsc); c.translate(0, -G.ay)
            ctx.g.save(); ctx.g.translate(0, G.ay); ctx.g.scale(1, vsc); ctx.g.translate(0, -G.ay)
        L.region(ctx, G, W1, X_END, CRIM, valley_a, fill=0.35 * (1 - cov) + 0.12 * dim)
        L.strips(ctx, G, W1, X_END, 10, CRIM, cov)
        if vsc < 0.999:
            c.restore(); ctx.g.restore()
        L.strips(ctx, G, 0, W1, 8, GREEN, cov)
        L.draw_curve(ctx, G, 1.0 - 0.5 * dim, vscale=vsc)
        if cov > 0:
            cx = G.X(W1 + W2 / 2)
            import covers_shape as CS
            CS.loop(ctx, cx, G.ay + 150, G.X(X_END) - G.X(W1) - 30, 210, cov)
            B.headline(ctx, [("AREA", WHITE), ("CAN DECREASE", YEL)], 270, 170, 150, cov)
        # ---- area 8 (left) and the integral -2 (right), the stamp
        if t > T_SHAPE:
            B.label(ctx, Row(r("area"), op("="), r("8")), 330, 170, 64, YEL, t, T_SHAPE, 1 - dim)
        if t > T_GEO + 0.3:
            B.word(ctx, "always positive", 330, 238, 38, GREEN, t, T_GEO + 0.3, 1 - dim)
        if t > T_FAIL:
            B.label(ctx, Row(T_int(), op("="), r("−2")), 1580, 170, 64, CRIM, t, T_FAIL, 1 - dim)
        L.stamp(ctx, 960, 120, t, T_TIME, "EXAM TRAP", (1 - dim) * (1 - 0.5 * smooth(clamp((t - T_CALC) / 0.5))), 84)
        # ---- +3 and -5, cancel, vanish
        if t > T_CALC:
            cu = smoother(clamp((t - T_CANCEL) / 0.7))
            mid = (G.X(W1) + 330, G.Y(2.6))
            p3 = (lerp(HILL_C[0], mid[0] - 150, cu), lerp(HILL_C[1], mid[1], cu))
            p5 = (lerp(VAL_C[0], mid[0], cu), lerp(VAL_C[1], mid[1], cu))
            fade = 1 - smooth(clamp((t - T_Q - 0.2) / 0.4))
            B.label(ctx, r("+3"), *p3, 70, GREEN, t, T_CALC + 0.1, fade)
            five = "−3" if T_VANISH + 0.2 < t < T_Q else "−5"
            B.label(ctx, r(five), *p5, 70, CRIM, t, T_CALC + 0.3, fade)
            if t > T_CANCEL + 0.7:
                res = "0" if T_VANISH + 0.3 < t < T_Q else "−2"
                sc, al = kit.pop(t, T_CANCEL + 0.7)
                kit.text(ctx, "= " + res, mid[0] + 170, mid[1] + 4, 76 * sc, YEL, al * fade, "c", "num", glow=0.4)
        # ---- the slider and the running total, then the lock
        if t > T_Q:
            sa = appear(t, T_Q + 0.2) * (1 - 0.6 * dim)
            x = sweep_x(t)
            L.region(ctx, G, 0, X_END, YEL, sa, fill=0.25, upto=x)
            L.sweep(ctx, G, x, sa)
            L.total_readout(ctx, 1620, 860, running(x), sa, 70)
        if dim > 0:
            pulse = 1 + 0.12 * math.sin(2 * math.pi * 1.6 * (t - T_FLOOR))
            L.lock(ctx, *VAL_C, dim, 1.6 * pulse, shake=3 * math.sin(40 * t) * dim)
        pip.draw(c, t)
        hx_, hy_ = pip.joints(t)["head"]
        fair.mark(ctx, "?", hx_, hy_ - 56, t, T_FLOOR - 0.3, YEL, hold=1.6, size=76)


def T_int():
    """∫ f dx"""
    return Row(B.T("∫", "lmm"), Sp(0.1), v("f"), Sp(0.15), v("dx"))
