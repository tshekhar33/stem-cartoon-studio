"""LINEAR (0:24-1:07, Studio's chapter 1 "The Linear Illusion"): Pip walks 2 miles to a station and 3 miles on a trail,
5 miles, 2 + 3 = 5; two processes in sequence, and the guess that their rates add; the white grid sheet slides in and
Pip pulls a rubber strip to twice its length; dx stretched x2 is du, du stretched x3 is dy, 2 + 3 = 5 is crossed out
and x6 is stamped; the sheet slides away and Pip walks a strip whose stretch changes from square to square."""
import math

import skia

from film_base import *
import kit
import hk
import works as K
from works import CYAN, YEL, WHITE, ORANGE, GREEN, AMBER, CRIM, DIM, PAPER_INK
from hk import Row, Frac, v, r, op, mdraw
from mograph.stickrig3 import POSES, P

T0 = C("s1") - 0.5
T_STEPS, T_WALK, T_TRAIL, T_FIVE, T_ADDN = C("steps"), C("walk"), C("trail"), C("five"), C("addition")
T_SEQ, T_EXPECT = C("seq"), C("expect")
T_RUB, T_STR, T_FACT, T_LOCAL = C("rubber"), C("stretch"), C("factors"), C("local")
T_DBL, T_TRI, T_NOT, T_SCALED = C("double"), C("triple"), C("notadd"), C("scaled")
T_BR, T_VAR = C("bridge1"), C("varies")
T_END = C("g1")

LINE_Y, X0, MI = 700.0, 330.0, 250.0              # the walk: 250 px a mile
GROUND_P = 900.0                                    # Pip's floor on the sheet
STRIP_Y, STRIP_X0, STRIP_W0 = 790.0, 260.0, 640.0   # the rubber strip, at Pip's hand height
ROWS = (290.0, 460.0, 630.0)                        # dx, du, dy rows
RUB, RUB_D = kit.hx("#FF8A6B"), kit.hx("#B84A35")
T_PAPER_IN, T_PAPER_OUT = T_RUB - 0.3, T_BR - 0.2
BAND_Y = 600.0                                      # the varying strip of the bridge

pip = hk.pip_at(220.0, X0, LINE_Y, 1.0)
pip.key(T0, POSES["stand"])
pip.look(T_STEPS, T_WALK, (X0 + 2 * MI, LINE_Y - 120))
pip.add(T0, T_WALK, lambda t: {"head": 6 * math.sin(2 * math.pi * 1.1 * t), "sN": 10 * math.sin(2 * math.pi * 1.1 * t),
                               "sF": -10 * math.sin(2 * math.pi * 1.1 * t)})
t_a = pip.walk(T_WALK, X0 + 2 * MI, pace="brisk", cadence=230)
t_b = pip.walk(max(t_a + 0.05, T_TRAIL), X0 + 5 * MI, pace="brisk", cadence=230)
pip.key(t_b + 0.15, P(sN=165, eN=25, sF=160, eF=25, head=-12, lean=-3), hold=0.5)     # arrives: arms up
pip.key(t_b + 1.1, POSES["stand"])
pip.turn(T_SEQ - 0.2, -1.0)
pip.look(T_SEQ, T_RUB, (960.0, 450.0))
pip.key(T_EXPECT + 0.3, POSES["shrug"], hold=1.2)
pip.key(T_EXPECT + 2.0, POSES["stand"])
# the sheet: walk to the strip's handle, turn to it, then pull it out to twice its length
pip.walk(T_RUB + 0.1, STRIP_X0 + STRIP_W0 + 70, pace="brisk", cadence=230, x0=X0 + 5 * MI)
pip.turn(T_STR - 0.35, -1.0)
pip.key(T_STR - 0.1, P(sN=70, eN=20, sF=60, eF=25, lean=-10, head=-4))
t_p = pip.walk(T_STR, STRIP_X0 + 2 * STRIP_W0 + 70, pace="walk", cadence=150)
pip.turn(T_STR - 0.05, -1.0)
pip.key(t_p + 0.1, P(sN=70, eN=20, sF=60, eF=25, lean=-6, head=-4), hold=0.6)
pip.key(T_DBL - 0.2, POSES["stand"])
pip.look(T_DBL, T_NOT, lambda t: (700.0, ROWS[1]))
pip.walk(T_DBL + 0.2, 1330.0, pace="walk")
pip.turn(T_NOT - 0.6, -1.0)
pip.key(T_SCALED - 0.25, P(sN=95, eN=70, head=6, lean=8))
pip.key(T_SCALED + 0.05, P(sN=60, eN=5, head=10, lean=14), hold=0.5)
pip.key(T_SCALED + 1.0, POSES["stand"])
pip.offset(T_PAPER_IN, T_BR + 0.5, lambda t: (0.0, (GROUND_P - LINE_Y) * smooth(clamp((t - T_PAPER_IN) / 0.6))))
pip.bake(t_end=T_BR + 0.2)

# the bridge: Pip on the varying strip, as on a tightrope
pip2 = hk.pip_at(190.0, 380.0, BAND_Y - 45, 1.0)
pip2.key(T_BR - 0.5, P(sN=95, eN=15, sF=95, eF=15, lean=2))
pip2.walk(T_BR + 0.6, 1420.0, pace="stroll")
pip2.add(T_BR, T_END, lambda t: {"lean": 6 * math.sin(2 * math.pi * 0.7 * (t - T_BR)),
                                 "sN": 95 + 12 * math.sin(2 * math.pi * 0.7 * (t - T_BR)),
                                 "sF": 95 - 12 * math.sin(2 * math.pi * 0.7 * (t - T_BR))})
pip2.bake(t_end=T_END + 1.0)


def strip_end(t):
    """the strip's right end: fixed, then carried by Pip's pull"""
    if t < T_STR - 0.4:
        return STRIP_X0 + STRIP_W0
    return clamp(pip.root(t)[0] - 70, STRIP_X0 + STRIP_W0, STRIP_X0 + 2 * STRIP_W0)


pip.grip(T_STR - 0.3, T_DBL - 0.3, "N", lambda t: (strip_end(t) + 8, STRIP_Y))
pip.grip(T_STR - 0.3, T_DBL - 0.3, "F", lambda t: (strip_end(t) + 22, STRIP_Y + 6))


def rubber(ctx, x0, x1, y, h, n, a=1.0, hl=None, hl_rgb=YEL, dark=False):
    """a rubber strip of n squares between x0 and x1; hl = index of a highlighted square"""
    if a <= 0.003:
        return
    c = ctx.c
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y - h / 2, x1, y + h / 2), 8, 8)
    c.drawRRect(rr, kit.paint(RUB, a))
    w = (x1 - x0) / n
    for k in range(1, n):
        c.drawLine(x0 + k * w, y - h / 2, x0 + k * w, y + h / 2, kit.paint(RUB_D, 0.8 * a, 2.5))
    c.drawLine(x0, y, x1, y, kit.paint(RUB_D, 0.35 * a, 2))
    if hl is not None:
        q = skia.Rect.MakeLTRB(x0 + hl * w, y - h / 2, x0 + (hl + 1) * w, y + h / 2)
        c.drawRect(q, kit.paint(hl_rgb, 0.85 * a))
        c.drawRect(q, kit.paint(PAPER_INK if not dark else WHITE, a, 3))
    c.drawRRect(rr, kit.paint(RUB_D, a, 3))


def station(ctx, x, y, a):
    c = ctx.c
    c.drawRect(skia.Rect.MakeLTRB(x - 80, y - 120, x + 80, y), kit.paint(kit.hx("#2A3550"), a))
    p = skia.Path(); p.moveTo(x - 100, y - 118); p.lineTo(x, y - 185); p.lineTo(x + 100, y - 118); p.close()
    c.drawPath(p, kit.paint(CRIM, a))
    c.drawRect(skia.Rect.MakeLTRB(x - 22, y - 64, x + 22, y), kit.paint(YEL, 0.8 * a))
    kit.text(ctx, "station", x, y - 205, 40, WHITE, a, "c", "disp_sb")


def trees(ctx, x0, x1, y, a):
    c = ctx.c
    for k in range(5):
        x = lerp(x0 + 60, x1 - 60, k / 4)
        p = skia.Path(); p.moveTo(x - 30, y - 30); p.lineTo(x, y - 110 - 15 * (k % 2)); p.lineTo(x + 30, y - 30); p.close()
        c.drawPath(p, kit.paint(GREEN, 0.55 * a))
        c.drawLine(x, y - 30, x, y - 4, kit.paint(kit.hx("#8C5A33"), a, 6))


def arc_arrow(ctx, x0, x1, y, h, label, a, rgb=YEL, u=1.0):
    if a <= 0.003 or u <= 0:
        return
    p = skia.Path()
    n = 40
    for i in range(int(n * u) + 1):
        q = i / n
        pt = (lerp(x0, x1, q), y - h * 4 * q * (1 - q))
        (p.lineTo if i else p.moveTo)(*pt)
    ctx.c.drawPath(p, kit.paint(rgb, a, 4))
    if u >= 1:
        kit.arrow(ctx, (x1 - 20, y - 18), (x1, y), rgb, a, 4, 16)
    kit.text(ctx, label, (x0 + x1) / 2, y - h - 22, 60, rgb, a * clamp(u * 2 - 1), "c", "disp_sb")


def machine(ctx, x, y, label, a, t, rgb=CYAN):
    """a process box with a small turning gear inside"""
    if a <= 0.003:
        return
    c = ctx.c
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 120, y - 70, 240, 140), 18, 18)
    c.drawRRect(rr, kit.paint(K.INK0, 0.9 * a)); c.drawRRect(rr, kit.paint(rgb, a, 4))
    K.gear(ctx, x - 60, y, 12, 6.0, 0.9 * t, rgb, a, 0, 0.3)
    kit.text(ctx, label, x + 35, y + 16, 46, WHITE, a, "c", "disp_sb")


def node_dot(ctx, x, y, s, a, rgb=WHITE):
    ctx.c.drawCircle(x, y, 34, kit.paint(K.INK0, a)); ctx.c.drawCircle(x, y, 34, kit.paint(rgb, a, 3))
    mdraw(ctx, v(s), x, y + 14, 50, rgb, a, "c")


def draw_LINEAR(ctx, t):
    c = ctx.c
    pin = smooth(clamp((t - T_PAPER_IN) / 0.6)) * (1 - smooth(clamp((t - T_PAPER_OUT) / 0.6)))
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
        # ---- the walk, in miles
        wa = (1 - pin) * (1 - smooth(clamp((t - T_BR) / 0.5)))
        la = wa * (1 - smooth(clamp((t - T_SEQ + 0.2) / 0.6)))        # the walk clears for the machines
        if wa > 0 and t < T_BR + 0.6:
            dr = smoother(clamp((t - T_STEPS + 0.3) / 2.2))          # the line draws in, mile by mile
            c.drawLine(X0 - 60, LINE_Y, lerp(X0 - 60, X0 + 5 * MI + 120, dr), LINE_Y, kit.paint(WHITE, 0.8 * la, 4))
            for k in range(6):
                if dr * (5 * MI + 180) < k * MI + 60:
                    continue
                x = X0 + k * MI
                sc_, al_ = kit.pop(t, T_STEPS - 0.3 + 2.2 * (k * MI + 60) / (5 * MI + 180))
                ctx.c.drawCircle(x, LINE_Y, 9 * sc_, kit.paint(YEL, 0.8 * al_ * la))
                c.drawLine(x, LINE_Y, x, LINE_Y + 22, kit.paint(WHITE, 0.8 * la, 3))
                kit.text(ctx, f"{k} mi", x, LINE_Y + 70, 42, WHITE, 0.8 * la, "c", "disp_m")
            # "steps": the mile segments light up one after another, then go quiet as Pip sets off
            sa_ = la * vis(t, T_STEPS - 0.2, T_WALK + 0.2, 0.3, 0.4)
            if sa_ > 0:
                for k in range(5):
                    ph = ((t - T_STEPS) * 2.4 - k) % 5.0
                    gl = math.exp(-ph * 2.2)
                    if dr * (5 * MI + 180) > (k + 1) * MI + 60:
                        r_ = skia.Rect.MakeLTRB(X0 + k * MI + 10, LINE_Y - 30, X0 + (k + 1) * MI - 10, LINE_Y - 6)
                        ctx.c.drawRoundRect(r_, 10, 10, kit.paint(YEL, sa_ * (0.15 + 0.75 * gl)))
                        ctx.g.drawRoundRect(r_, 10, 10, kit.paint(YEL, sa_ * 0.6 * gl, 14))
            station(ctx, X0 + 2 * MI, LINE_Y, la * appear(t, T_WALK - 0.4))
            trees(ctx, X0 + 2 * MI + 60, X0 + 5 * MI, LINE_Y, la * appear(t, T_TRAIL - 0.2))
            arc_arrow(ctx, X0, X0 + 2 * MI, LINE_Y - 290, 90, "+2 mi", la, YEL, clamp((t - T_WALK) / 1.6))
            arc_arrow(ctx, X0 + 2 * MI, X0 + 5 * MI, LINE_Y - 290, 90, "+3 mi", la, YEL, clamp((t - T_TRAIL) / 1.9))
            # a light runs along both hops as the total lands
            if T_FIVE - 0.2 < t < T_ADDN + 0.6:
                for k_, (xa, xb) in enumerate(((X0, X0 + 2 * MI), (X0 + 2 * MI, X0 + 5 * MI))):
                    q = clamp((t - T_FIVE + 0.2 - 0.45 * k_) / 0.7)
                    if 0 < q < 1:
                        px, py = lerp(xa, xb, q), LINE_Y - 290 - 90 * 4 * q * (1 - q)
                        ctx.c.drawCircle(px, py, 16, kit.paint(YEL, la))
                        ctx.g.drawCircle(px, py, 40, kit.paint(YEL, 0.8 * la))
            if t > T_FIVE:
                fa = la * appear(t, T_FIVE)
                y = LINE_Y + 130
                bu = smoother(clamp((t - T_FIVE) / 1.1))
                c.drawLine(X0, y, X0 + 5 * MI * bu, y, kit.paint(ORANGE, fa, 4))
                ctx.g.drawLine(X0, y, X0 + 5 * MI * bu, y, kit.paint(ORANGE, 0.5 * fa, 10))
                for x in (X0, X0 + 5 * MI):
                    c.drawLine(x, y - 14, x, y + 14, kit.paint(ORANGE, fa, 4))
                K.word(ctx, "5 mi", X0 + 2.5 * MI, y + 70, 60, ORANGE, t, T_FIVE, la)
            if t > T_ADDN:
                K.mlabel(ctx, Row(r("2"), op("+"), r("3"), op("="), r("5")), 960, 190, 110, YEL, t, T_ADDN, la)
                K.word(ctx, "addition", 1250, 190, 56, WHITE, t, T_ADDN + 0.2, la, "l")
            # two processes in sequence, and the guess that their rates add
            if t > T_SEQ:
                sa = wa * appear(t, T_SEQ, 0.5)
                ys = 420.0
                node_dot(ctx, 330, ys, "x", sa)
                kit.arrow(ctx, (370, ys), (470, ys), WHITE, sa, 4, 16)
                machine(ctx, 600, ys, "×2", sa * appear(t, T_SEQ + 0.3), t)
                kit.arrow(ctx, (730, ys), (830, ys), WHITE, sa, 4, 16)
                node_dot(ctx, 870, ys, "u", sa * appear(t, T_SEQ + 0.6))
                kit.arrow(ctx, (910, ys), (1010, ys), WHITE, sa, 4, 16)
                machine(ctx, 1140, ys, "×3", sa * appear(t, T_SEQ + 0.9), t)
                kit.arrow(ctx, (1270, ys), (1370, ys), WHITE, sa, 4, 16)
                node_dot(ctx, 1410, ys, "y", sa * appear(t, T_SEQ + 1.2))
                # tokens flow through the chain: each box stretches the gap between them
                for k in range(14):
                    ph = ((t - T_SEQ) * 0.35 + k / 14.0) % 1.0
                    xq = lerp(330, 1410, ph)
                    rad = 7 + 6 * clamp((xq - 600) / 200) + 9 * clamp((xq - 1140) / 200)
                    ctx.c.drawCircle(xq, ys + 110, rad, kit.paint(YEL, 0.85 * sa * appear(t, T_SEQ + 1.0)))
                for mx in (600, 1140):
                    g_ = 0.5 + 0.5 * math.sin(2 * math.pi * 0.8 * (t - T_SEQ) + mx)
                    ctx.g.drawRoundRect(skia.Rect.MakeXYWH(mx - 125, ys - 75, 250, 150), 20, 20,
                                        kit.paint(CYAN, 0.6 * g_ * sa, 10))
                if t > T_EXPECT:
                    K.mlabel(ctx, Row(r("2"), op("+"), r("3"), op("="), r("5")), 870, 640, 100, YEL, t, T_EXPECT, wa)
                    K.question(ctx, 1150, 655, 120, t, T_EXPECT + 0.3, wa)
            pip.draw(c, t, alpha=wa)
        # ---- the white sheet
        if pin > 0:
            K.paper(ctx, t, pin)
            ink = PAPER_INK
            # the strip Pip pulls
            sa = pin * (1 - smooth(clamp((t - T_DBL) / 0.5)))
            if sa > 0:
                x1 = strip_end(t)
                rubber(ctx, STRIP_X0, x1, STRIP_Y, 100, 10, sa)
                k = (x1 - STRIP_X0) / STRIP_W0
                if t > T_STR:
                    kit.text(ctx, f"stretch ×{k:.1f}".replace(".0", ""), (STRIP_X0 + x1) / 2, STRIP_Y - 100, 64,
                             ink, sa * appear(t, T_STR), "c", "disp_sb")
                if t > T_FACT:
                    K.word(ctx, "a stretch factor", 960, 270, 84, ink, t, T_FACT, sa)
                if t > T_LOCAL:
                    K.word(ctx, "derivative = local scaling ratio", 960, 410, 70, kit.hx("#C2410C"), t, T_LOCAL, sa)
            # dx, du = 2 dx, dy = 3 du
            ra = pin * appear(t, T_DBL, 0.5)
            if ra > 0:
                w0, X_R = 56.0, 140.0
                k2 = 1 + clamp((t - T_DBL - 0.3) / 1.0)
                k3 = 1 + 2 * clamp((t - T_TRI - 0.2) / 1.2)
                rubber(ctx, X_R, X_R + 5 * w0, ROWS[0], 80, 5, ra, hl=1)
                rubber(ctx, X_R, X_R + 5 * w0 * k2, ROWS[1], 80, 5, ra, hl=1)
                ya = ra * appear(t, T_TRI - 0.3)
                rubber(ctx, X_R, X_R + 5 * w0 * 2 * k3, ROWS[2], 80, 5, ya, hl=1)
                mdraw(ctx, Row(r("d"), v("x")), X_R + 1.5 * w0, ROWS[0] - 58, 56, ink, ra, "c")
                mdraw(ctx, Row(r("d"), v("u"), op("="), r("2"), r("d"), v("x")), X_R + 1.5 * w0 * k2 + 60, ROWS[1] - 58, 56,
                      ink, ra * appear(t, T_DBL + 1.0), "c")
                mdraw(ctx, Row(r("d"), v("y"), op("="), r("3"), r("d"), v("u")), X_R + 1.5 * w0 * 2 * k3 + 60,
                      ROWS[2] - 58, 56, ink, ya * appear(t, T_TRI + 1.2), "c")
                # dashed guides from each square's edges to its image
                for (ya_, yb_, ka, kb, al) in ((ROWS[0], ROWS[1], 1, k2, ra), (ROWS[1], ROWS[2], k2, 2 * k3, ya)):
                    for e in (1, 2):
                        kit.dashed(c, X_R + e * w0 * ka, ya_ + 40, X_R + e * w0 * kb, yb_ - 40, kit.hx("#5B6B82"), 0.8 * al,
                                   2.5, 8, 8)
                K.word(ctx, "×2", 70, (ROWS[0] + ROWS[1]) / 2 + 20, 60, kit.hx("#0E7490"), t, T_DBL + 0.3, pin)
                K.word(ctx, "×3", 70, (ROWS[1] + ROWS[2]) / 2 + 20, 60, kit.hx("#0E7490"), t, T_TRI + 0.2, pin)
                if t > T_NOT:
                    K.mlabel(ctx, Row(r("2"), op("+"), r("3"), op("="), r("5")), 1300, 320, 100, ink, t, T_NOT, pin)
                    K.red_cross(ctx, 1300, 290, 170, clamp((t - T_NOT - 0.6) / 0.5), pin, 12)
                if t > T_SCALED:
                    K.stamp(ctx, "×6", 1150, 840, 120, t, T_SCALED, kit.hx("#C2410C"), pin)
                    K.mlabel(ctx, Row(r("d"), v("y"), op("="), r("6"), r("d"), v("x")), 1620, 800, 96, ink, t,
                             T_SCALED + 0.5, pin)
            if t < T_BR:
                pip.draw(c, t, alpha=pin)
        # ---- the bridge: a strip whose stretch changes from square to square
        ba = smooth(clamp((t - T_BR + 0.2) / 0.6))
        if ba > 0:
            xs = [260.0]
            facs = []
            for i in range(26):
                fct = 1.15 + 0.75 * math.sin(0.62 * i + 0.9 * (t - T_BR)) + 0.25 * math.sin(1.7 * i)
                facs.append(fct)
                xs.append(xs[-1] + 26.0 * fct)
            scale = (1660.0 - 260.0) / (xs[-1] - 260.0)
            xs = [260.0 + (x - 260.0) * scale for x in xs]
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xs[0], BAND_Y - 45, xs[-1], BAND_Y + 45), 8, 8),
                        kit.paint(RUB, ba))
            for x in xs[1:-1]:
                c.drawLine(x, BAND_Y - 45, x, BAND_Y + 45, kit.paint(RUB_D, ba, 2.5))
            if t > T_VAR - 0.2:
                for j, i in enumerate((3, 9, 15, 21)):
                    xm = (xs[i] + xs[i + 1]) / 2
                    f_ = facs[i] * scale * 26.0 / 40.0
                    sc, al = kit.pop(t, T_VAR - 0.2 + 0.25 * j)
                    kit.text(ctx, f"×{f_:.1f}", xm, BAND_Y + 130, 56 * sc, YEL, al * ba, "c", "disp_sb")
                    c.drawLine(xm, BAND_Y + 50, xm, BAND_Y + 76, kit.paint(YEL, al * ba, 3))
            K.question(ctx, 960, 290, 150, t, T_BR + 1.0, ba)
            pip2.draw(c, t, alpha=ba)
