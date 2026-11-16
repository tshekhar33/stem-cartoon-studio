"""TWO (1:08-1:53, Studio's chapter 2 "The Two Different Questions"): the painter covers the hill and the valley, eight
liters; the definite integral lets the red valley cancel the green peak, negative two; cut the integral where the
curve hits zero, reflect the bottom half up with absolute value bars; forget the split and the negative half eats your
work; why signed area?; carpet in a house, and the road where something moves in time."""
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


G = Graph()
T0 = C("e1") - 0.4
T_PAINT, T_EIGHT = C("painter"), C("eight")
T_INT, T_M2, T_CUT = C("integral"), C("minus2"), C("cut")
T_REFL, T_FORGET, T_DEEP = C("reflect"), C("forget"), C("deeper")
T_CARPET, T_MOVING = C("carpet"), C("moving")
T_END = C("m1")
T_P0 = T_PAINT + 0.35

pip = hk.pip_at(150.0, G.X(0) - 70, G.ay, 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.key(T_P0 - 0.2, P(sN=120, eN=30, sF=110, eF=40, lean=-4, head=-10))
t_paint_end = pip.walk(T_P0, G.X(X_END) + 40, pace="brisk")
pip.key(t_paint_end + 0.2, POSES["stand"])
pip.turn(T_EIGHT - 0.3, -1.0)
pip.look(T_EIGHT, T_CUT, (G.X(1.4), G.Y(2.5)))
t_c = pip.walk(T_CUT - 0.1, G.X(W1) + 70, pace="brisk")
pip.turn(t_c + 0.05, -1.0)
pip.key(T_CUT + 1.6, POSES["point"], hold=2.0)
pip.key(T_REFL - 0.4, P(sN=-30, eN=80, lean=-6, head=-12))
pip.key(T_REFL + 0.3, P(sN=170, eN=10, sF=150, eF=10, head=-28, lean=-6), hold=0.4)
pip.key(T_REFL + 1.3, POSES["stand"])
pip.key(T_FORGET + 0.8, P(hN=40, kN=60, hF=30, kF=60, lean=20, head=12, sN=60, eN=90, sF=50, eF=90), hold=1.5)
pip.key(T_FORGET + 2.8, POSES["stand"])
pip.key(T_DEEP + 0.4, POSES["shrug"], hold=1.6)
pip.key(T_DEEP + 2.4, POSES["stand"])
pip.walk(T_CARPET + 0.2, G.X(0) - 80, pace="walk")
pip.bake(t_end=T_END + 1.0)


def roller_x(t):
    """the paint edge, carried just ahead of Pip"""
    if t < T_P0:
        return 0.0
    x = (pip.root(t)[0] + 55 - G.x0) / G.sx
    return clamp(x, 0.0, X_END)


def card(ctx, node, x, y, rgb, a=1.0, size=58):
    if a <= 0.003:
        return
    w = node.size(size)[0] + 60
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 1.0, w, size * 1.45), 16, 16)
    ctx.c.drawRRect(rr, kit.paint(L.CHAR0, 0.92 * a)); ctx.c.drawRRect(rr, kit.paint(rgb, a, 3))
    mdraw(ctx, node, x, y, size, rgb, a, "c")


def carpet(ctx, a):
    """a diamond carpet pattern clipped to the two regions"""
    if a <= 0.003:
        return
    c = ctx.c
    p = skia.Path()
    p.moveTo(G.X(0), G.ay)
    for i in range(241):
        x = X_END * i / 240
        p.lineTo(*G.P(x, f(x)))
    p.close()
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(-2, 40):
        for j in range(-8, 12):
            cx, cy = G.X(0) + i * 36 + (j % 2) * 18, G.ay + j * 36
            q = skia.Path(); q.moveTo(cx, cy - 16); q.lineTo(cx + 16, cy); q.lineTo(cx, cy + 16); q.lineTo(cx - 16, cy); q.close()
            c.drawPath(q, kit.paint(kit.hx("#B5651D") if (i + j) % 2 else kit.hx("#8C3B2B"), 0.75 * a))
    c.restore()


def draw_TWO(ctx, t):
    c = ctx.c
    road = smooth(clamp((t - T_MOVING) / 0.9))
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
        ga = 1.0 - 0.75 * road
        flip = in_out_cubic(clamp((t - T_REFL - 0.2) / 1.1)) * (1 - in_out_cubic(clamp((t - T_FORGET - 0.1) / 0.8)))
        L.axis(ctx, G, ga)
        # regions: painted yellow (area) or signed green/red (the integral)
        pa = vis(t, T_P0, T_INT + 0.2, 0.01, 0.6)
        sa = appear(t, T_INT, 0.5)
        L.region(ctx, G, 0, W1, GREEN, ga * (0.35 + 0.65 * sa), fill=0.45)
        L.region(ctx, G, W1, X_END, CRIM, ga * (0.35 + 0.65 * sa), flip=flip, fill=0.45)
        if pa > 0:
            L.region(ctx, G, 0, X_END, YEL, pa * ga, fill=0.65, upto=roller_x(t))
        # the negative half eats the positive work
        eat = vis(t, T_FORGET + 0.7, T_DEEP, 0.9, 0.6)
        if eat > 0:
            L.region(ctx, G, 0, W1, CRIM, eat * ga, fill=0.6, upto=W1 * eat)
        carpet(ctx, vis(t, T_CARPET, T_MOVING + 1.0, 0.5, 0.6) * ga)
        L.draw_curve(ctx, G, ga, flip=flip)
        # the paint roller on its pole
        if T_P0 < t < T_P0 + 6.5:
            xr = roller_x(t)
            hd = G.P(xr, f(xr))
            hnd = pip.hand(t, "N")
            c.drawLine(*hnd, *hd, kit.paint(kit.CREAM, 0.9, 4))
            c.drawRoundRect(skia.Rect.MakeLTRB(hd[0] - 10, hd[1] - 22, hd[0] + 10, hd[1] + 22), 6, 6, kit.paint(YEL))
        # eight liters, negative two
        if t > T_EIGHT:
            card(ctx, Row(r("3"), op("+"), r("5"), op("="), r("8")), 420, 150, YEL,
                 appear(t, T_EIGHT) * (1 - smooth(clamp((t - T_CUT + 0.4) / 0.5))) + 0 * ga)
            B.word(ctx, "liters of paint", 420, 225, 34, YEL, t, T_EIGHT + 0.2, 1 - smooth(clamp((t - T_CUT + 0.4) / 0.5)))
        if t > T_INT + 0.3:
            ia = 1 - smooth(clamp((t - T_CUT + 0.4) / 0.5))
            node = Row(r("3"), op("+"), r("("), r("−5"), r(")"))
            if t > T_M2:
                node = Row(r("3"), op("+"), r("("), r("−5"), r(")"), op("="), r("−2"))
            card(ctx, node, 1450, 150, CRIM, appear(t, T_INT + 0.3) * ia)
            B.word(ctx, "the definite integral", 1450, 225, 34, CRIM, t, T_INT + 0.5, ia)
        # cut where the curve hits zero
        cu = vis(t, T_CUT, T_DEEP + 0.4, 0.3, 0.5) * ga
        if cu > 0:
            xz = G.X(W1)
            kit.dashed(c, xz, G.Y(H1 + 0.5), xz, G.Y(-H2 - 0.5), WHITE, 0.8 * cu, 3, 14, 10)
            B.dot(ctx, (xz, G.ay), YEL, cu, 12)
            B.label(ctx, Row(v("f"), r("("), v("x"), r(")"), op("="), r("0")), xz + 30, G.ay - 30, 44, YEL, t, T_CUT + 0.9,
                    cu, "l")
            su = clamp((t - T_CUT - 1.6) / 1.4)
            if 0 < su < 1.0 or (t > T_CUT + 1.6 and t < T_REFL):
                yy = lerp(G.Y(H1 + 0.4), G.Y(-H2 - 0.4), smoother(su))
                L.scissors(ctx, xz, yy, 0.5 + 0.5 * math.sin(30 * t), cu, 90, 1.0)
        if t > T_REFL + 1.2 and t < T_FORGET + 0.2:
            fa = appear(t, T_REFL + 1.2)
            mdraw(ctx, Row(r("|"), v("f"), r("("), v("x"), r(")"), r("|")), G.X(W1 + W2 / 2), G.Y(5.6), 54, CRIM, fa, "c")
            card(ctx, Row(r("3"), op("+"), r("5"), op("="), r("8")), 1450, 150, YEL, appear(t, T_REFL + 1.8))
        if t > T_FORGET + 1.0:
            fa = vis(t, T_FORGET + 1.0, T_DEEP + 0.2, 0.3, 0.4)
            card(ctx, Row(r("−2"), op("≠"), r("8")), 1450, 150, CRIM, fa)
        if t > T_DEEP + 0.6:
            da = vis(t, T_DEEP + 0.6, T_CARPET, 0.3, 0.5)
            kit.text(ctx, "why signed area?", 960, 160, 70, YEL, da, "c", "disp_sb", glow=0.3)
        # the road appears: something moving in time
        if road > 0:
            y = 860.0
            c.drawLine(300, y, 1700, y, kit.paint(kit.CREAM, 0.8 * road, 4))
            for k in range(14):
                c.drawLine(320 + k * 100, y + 26, 370 + k * 100, y + 26, kit.paint(kit.CREAM, 0.4 * road, 3))
            c.drawLine(980, y, 980, y - 90, kit.paint(kit.CREAM, road, 3))
            c.drawRect(skia.Rect.MakeLTRB(980, y - 90, 1030, y - 62), kit.paint(GREEN, road))
            for k in range(14):
                xx = 320 + ((k * 100 + 40 * (t - T_MOVING)) % 1400)
                c.drawLine(xx, y + 26, xx + 50, y + 26, kit.paint(kit.CREAM, 0.25 * road, 3))
            u = smoother(clamp((t - T_MOVING - 0.2) / 2.6))
            L.car(ctx, lerp(150, 980, u), y, road, wheel=-u * 30.0, idle=t if u >= 1 else None)
        pip.draw(c, t, alpha=1 - road)
