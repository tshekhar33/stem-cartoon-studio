"""SLICE (0:21-1:08, Studio's chapter 1 "The Minus Sign in the Slice"): tiny rectangles fill both regions; on the
green hill a rectangle of width dx and height +3, (dx)(+3); the camera snaps beneath the axis, the grid turns crimson;
a rectangle in the valley, width still dx, a red tape measures −5, (dx)(−5); signed heights on every strip; the +3
and −5 rectangles collide to −2 ("HEIGHT IS SIGNED"); the exam paper with two highlighted questions."""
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
T0 = C("s1") - 0.5
T_RECTS, T_HILL, T_MULT = C("rects"), C("hill"), C("mult")
T_BELOW, T_GEOM, T_WIDTH, T_NEG5 = C("below"), C("geom"), C("width"), C("neg5")
T_NEGAREA, T_SIGNED, T_DELETE, T_EXAM = C("negarea"), C("signed"), C("delete"), C("exam")
T_END = C("e1")
DX = 0.2
X3 = L.x_at_height(3.0)
XV = W1 + W2 / 2
N = 18

pip = hk.pip_at(150.0, 320.0, G.ay, 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.look(T_RECTS, T_HILL, (G.X(1.2), G.Y(1.0)))
t_h = pip.walk(T_HILL - 0.3, G.X(X3) - 95, pace="brisk")
pip.key(T_HILL + 1.6, POSES["point"], hold=1.6)
pip.key(T_MULT + 0.4, POSES["stand"])
pip.look(T_HILL, T_BELOW, (G.X(X3), G.Y(1.5)))
t_v = pip.walk(T_BELOW + 0.4, G.X(XV) - 120, pace="brisk")
CROUCH = P(hN=60, kN=90, hF=50, kF=96, lean=40, curve=0.14, head=10, sN=40, eN=20, sF=30, eF=30)
pip.key(T_NEG5 - 0.3, CROUCH, hold=2.0)
pip.key(T_NEGAREA + 0.2, POSES["stand"])
pip.look(T_WIDTH, T_SIGNED, (G.X(XV), G.Y(-2.5)))
pip.key(T_DELETE + 0.5, P(hN=40, kN=60, hF=30, kF=60, lean=25, head=14, sN=150, eN=20, sF=140, eF=20), hold=0.6)
pip.key(T_DELETE + 1.6, POSES["stand"])
pip.turn(T_EXAM - 0.2, 1.0)
pip.key(T_EXAM + 0.6, POSES["think"], hold=4.0)
pip.look(T_EXAM, T_END, (1440.0, 330.0))
pip.bake(t_end=T_END + 1.0)


def rect(ctx, x, y_top, y_bot, w, rgb, a=1.0):
    r_ = skia.Rect.MakeLTRB(x - w / 2, min(y_top, y_bot), x + w / 2, max(y_top, y_bot))
    ctx.c.drawRect(r_, kit.paint(rgb, 0.7 * a))
    ctx.c.drawRect(r_, kit.paint(WHITE, 0.8 * a, 2.5))
    ctx.g.drawRect(r_, kit.paint(rgb, 0.4 * a))


def chip(ctx, s, x, y, rgb, a=1.0, size=48):
    if a <= 0.003:
        return
    w = kit.width(s, size, "num") + 40
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.9, w, size * 1.3), 14, 14)
    ctx.c.drawRRect(rr, kit.paint(L.CHAR0, 0.9 * a)); ctx.c.drawRRect(rr, kit.paint(rgb, a, 3))
    kit.text(ctx, s, x, y, size, rgb, a, "c", "num")


def camera(t):
    k_h = vis(t, T_HILL - 0.2, T_BELOW + 0.1, 0.9, 0.6)
    k_v = vis(t, T_BELOW, T_SIGNED, 0.7, 0.9)
    fx = 960.0 + (G.X(X3) + 120 - 960.0) * k_h + (G.X(XV) - 960.0) * k_v
    fy = 540.0 + (G.Y(1.6) - 540.0) * k_h + (G.Y(-2.3) - 540.0) * k_v
    z = 1.0 + 0.45 * k_h + 0.3 * k_v
    return fx, fy, z


def draw_SLICE(ctx, t):
    c = ctx.c
    red = vis(t, T_BELOW + 0.1, T_SIGNED + 0.4, 0.4, 0.6)
    if red > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), kit.paint(kit.hx("#3A0710"), 0.5 * red))
    fx, fy, z = camera(t)
    with kit.cam(ctx, fx, fy, 960.0, 540.0, z):
        L.axis(ctx, G)
        dim_regions = 0.25 if T_HILL < t < T_SIGNED else 1.0
        su = smoother(clamp((t - T_RECTS) / 1.4))
        h = X_END / N
        hl = None
        # the strips, coloured by the sign of their height
        for i in range(N):
            xm = (i + 0.5) * h
            rgb = GREEN if f(xm) >= 0 else CRIM
            k = clamp(su * N - i)
            if k <= 0:
                continue
            a_ = dim_regions * (1 - 0.6 * vis(t, T_EXAM, T_END + 1, 0.5, 0.1))
            yt = G.Y(f(xm) * smooth(k))
            r_ = skia.Rect.MakeLTRB(G.X(i * h) + 2.5, min(G.ay, yt), G.X((i + 1) * h) - 2.5, max(G.ay, yt))
            c.drawRect(r_, kit.paint(rgb, 0.55 * a_)); c.drawRect(r_, kit.paint(WHITE, 0.4 * a_, 1.5))
            if T_SIGNED < t < T_EXAM:
                sa = appear(t, T_SIGNED + 0.06 * i)
                kit.text(ctx, "+" if f(xm) >= 0 else "−", G.X(xm), yt + (-14 if f(xm) >= 0 else 44), 34, rgb, sa, "c",
                         "disp_sb")
        L.draw_curve(ctx, G, 1.0)
        # the hill rectangle: width dx, height +3
        ha = vis(t, T_HILL + 0.2, T_EXAM - 0.2, 0.4, 0.4)
        dl = in_out_cubic(clamp((t - T_DELETE) / 1.0))
        mid = (G.X(W1) + 430, 215.0)
        if ha > 0:
            xh = lerp(G.X(X3), mid[0] - 70, dl)
            yh = lerp(0.0, mid[1] - G.Y(1.5), dl)
            rect(ctx, xh, G.ay + yh, G.Y(3.0) + yh, DX * G.sx, GREEN, ha * (1 - smooth(clamp((dl - 0.85) / 0.15))))
            if dl < 0.05:
                kit.arrow(ctx, (xh - 33, G.ay + 34), (xh + 33, G.ay + 34), WHITE, ha, 3, 12)
                mdraw(ctx, v("dx"), xh, G.ay + 82, 40, WHITE, ha * appear(t, T_HILL + 1.2), "c")
                kit.arrow(ctx, (xh + 60, G.ay), (xh + 60, G.Y(3.0)), GREEN, ha * appear(t, T_HILL + 2.6), 3, 14)
                mdraw(ctx, r("+3"), xh + 78, (G.ay + G.Y(3.0)) / 2 + 14, 46, GREEN, ha * appear(t, T_HILL + 2.6), "l")
            if T_MULT < t < T_BELOW + 0.6:
                B.label(ctx, Row(r("("), v("dx"), r(")("), r("+3"), r(")"), op("="), r("+3"), Sp(0.1), v("dx")),
                        xh - 250, G.Y(1.9), 46, GREEN, t, T_MULT + 0.2, ha * (1 - smooth(clamp((t - T_BELOW) / 0.5))))
        # the valley rectangle: width still dx, the tape measures -5
        va = vis(t, T_WIDTH - 0.1, T_EXAM - 0.2, 0.4, 0.4)
        if va > 0:
            xv = lerp(G.X(XV), mid[0] + 70, dl)
            yv = lerp(0.0, mid[1] - G.Y(-2.5), dl)
            tu = smoother(clamp((t - T_NEG5) / 0.9))
            rect(ctx, xv, G.ay + yv, G.Y(-5.0 * max(tu, 0.02 if t < T_NEG5 else 1.0)) + yv, DX * G.sx, CRIM,
                 va * (1 - smooth(clamp((dl - 0.85) / 0.15))))
            if dl < 0.05:
                kit.arrow(ctx, (xv - 33, G.ay - 30), (xv + 33, G.ay - 30), WHITE, va, 3, 12)
                mdraw(ctx, v("dx"), xv, G.ay - 52, 40, WHITE, va * appear(t, T_WIDTH + 0.6), "c")
                if t > T_NEG5:
                    ty = lerp(G.ay, G.Y(-5.0), tu)
                    c.drawLine(xv + 52, G.ay, xv + 52, ty, kit.paint(YEL, va, 6))
                    k = 0
                    while G.ay + k * L.Graph().sy <= ty + 0.5:
                        c.drawLine(xv + 44, G.ay + k * G.sy, xv + 60, G.ay + k * G.sy, kit.paint(YEL, va, 3))
                        k += 1
                    mdraw(ctx, r("−5"), xv + 74, ty + 10, 52, CRIM, va * appear(t, T_NEG5 + 0.8), "l")
            if T_NEGAREA < t < T_SIGNED + 0.5:
                B.label(ctx, Row(r("("), v("dx"), r(")("), r("−5"), r(")"), op("="), r("−5"), Sp(0.1), v("dx")),
                        xv, G.Y(-5.0) + 80, 48, CRIM, t, T_NEGAREA + 0.2, va * (1 - smooth(clamp((t - T_SIGNED) / 0.5))))
        # the collision: +3 and -5 make -2
        if t > T_DELETE + 0.85:
            ca = vis(t, T_DELETE + 0.85, T_EXAM - 0.1, 0.2, 0.4)
            sc, al = kit.pop(t, T_DELETE + 0.85, 0.4)
            ctx.g.drawCircle(*mid, 120 * sc, kit.paint(YEL, 0.5 * al * ca))
            chip(ctx, "+3 − 5 = −2", mid[0], mid[1], YEL, ca * al, 54 * sc)
            B.word(ctx, "HEIGHT IS SIGNED", mid[0], mid[1] + 92, 44, YEL, t, T_DELETE + 1.3, ca)
        # the exam paper: two questions that sound the same
        if t > T_EXAM - 0.2:
            pu = out_cubic(clamp((t - T_EXAM + 0.2) / 0.6))
            px, py = lerp(2300, 1440, pu), 205.0
            L.paper(ctx, px, py, 760, 300, 1.0, -2)
            q1 = Row(r("1. Find "), B.T("∫", "lmm"), Sp(0.1), v("f"), r("("), v("x"), r(")"), Sp(0.15), v("dx"))
            for k, (yy, tt) in enumerate(((py - 70, T_EXAM + 0.9), (py + 40, T_EXAM + 1.8))):
                hl_ = appear(t, tt, 0.4)
                c.drawRect(skia.Rect.MakeLTRB(px - 340, yy - 44, px - 340 + 680 * hl_, yy + 16), kit.paint(YEL, 0.45))
            mdraw(ctx, q1, px - 320, py - 70, 46, L.CHAR0, 1.0, "l")
            kit.text(ctx, "2. Find the total area between", px - 320, py + 30, 38, L.CHAR0, 1.0, "l", "disp_m")
            kit.text(ctx, "    the curve and the x-axis", px - 320, py + 80, 38, L.CHAR0, 1.0, "l", "disp_m")
        pip.draw(c, t)
        if T_NEG5 - 0.1 < t < T_NEGAREA + 0.3:
            hx_, hy_ = pip.hand(t, "N")
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(hx_ - 16, hy_ - 14, 32, 28), 6, 6), kit.paint(YEL))
