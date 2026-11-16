"""Ledger Line kit for "The Calculus Secret That Drains Your Area" (design/STORYBOARD.md).

The covers' look: charcoal, a faint grid, the axis as a white floor, the curve neon cyan-white, above the axis green or
cyan, below it red, the running total yellow. One curve (curve.py) carries every number. Adds: a graph mapping, region
fills and signed strips, a sweep line with a running total, the exam paper and stamp, scissors, a lock, a car with
reverse lights, a tank with a start line, and a few icons.
"""
import math

import skia

from film_base import *
import kit
import board as B
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, TH, YEL, CYAN, LIME, RED, WHITE, AMBER, LILAC, INK, DIM
from kit import paint, text, CREAM, hx
from curve import f, running, W1, W2, H1, H2, X_END

GREEN, CRIM = hx("#2BF57A"), hx("#FF2E4D")
CHAR0, CHAR1 = hx("#0B0E13"), hx("#1A212B")
NEON = hx("#9AF3FF")


def bg(c, t, red=0.0):
    sh = skia.GradientShader.MakeRadial((W * 0.5, H * 0.45), W * 0.85,
                                        [skia.Color4f(*CHAR1, 1.0), skia.Color4f(*CHAR0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    if red > 0.003:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(hx("#3A0710"), 0.55 * red))
    p = paint(DIM if red < 0.5 else CRIM, 0.05, 1.2)
    off = (t * 3.0) % 64
    for i in range(-1, 32):
        c.drawLine(i * 64 + off, 0, i * 64 + off, H, p)
    for j in range(-1, 18):
        c.drawLine(0, j * 64 + off * 0.5, W, j * 64 + off * 0.5, p)


class Graph:
    """data (x, y) -> screen; x0 is the screen x of data 0, ay the axis y"""

    def __init__(self, x0=500.0, ay=470.0, sx=330.0, sy=70.0):
        self.x0, self.ay, self.sx, self.sy = x0, ay, sx, sy

    def X(self, x):
        return self.x0 + x * self.sx

    def Y(self, y):
        return self.ay - y * self.sy

    def P(self, x, y):
        return (self.X(x), self.Y(y))


def tail(x):
    if x < 0:
        return -0.9 * math.sin(math.pi * x / -0.9) * math.exp(0.9 * x)
    return 0.8 * math.sin(math.pi * (x - X_END) / 1.0) * math.exp(-0.6 * (x - X_END))


def g(x):
    return f(x) if 0 <= x <= X_END else tail(x)


def curve_pts(G, x0=-0.95, x1=None, n=420, fn_=None, flip=0.0, vscale=1.0):
    x1 = X_END + 1.0 if x1 is None else x1
    fn_ = fn_ or g
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = fn_(x)
        if W1 < x <= X_END:
            y *= vscale
            if flip:
                y = lerp(y, -y, flip)
        pts.append(G.P(x, y))
    return pts


def draw_curve(ctx, G, a=1.0, u=1.0, flip=0.0, w=5.0, rgb=NEON, vscale=1.0):
    if a <= 0.003 or u <= 0:
        return
    pts = curve_pts(G, flip=flip, vscale=vscale)
    pts = pts[:max(2, int(len(pts) * clamp(u)))]
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    ctx.c.drawPath(p, paint(rgb, a, w))
    ctx.g.drawPath(p, paint(hx("#2EC8FF"), 0.7 * a, w * 3))


def axis(ctx, G, a=1.0, x0=-1.2, x1=None):
    x1 = X_END + 1.4 if x1 is None else x1
    ctx.c.drawLine(G.X(x0), G.ay, G.X(x1), G.ay, paint(WHITE, 0.8 * a, 3))


def region(ctx, G, xa, xb, rgb, a=1.0, flip=0.0, fill=0.45, upto=None):
    """fill between the curve and the axis on [xa, xb] (optionally only up to x = upto)"""
    if a <= 0.003:
        return
    xb2 = xb if upto is None else min(xb, upto)
    if xb2 <= xa:
        return
    p = skia.Path()
    p.moveTo(G.X(xa), G.ay)
    for i in range(121):
        x = xa + (xb2 - xa) * i / 120
        y = f(x)
        if flip and x > W1:
            y = lerp(y, -y, flip)
        p.lineTo(*G.P(x, y))
    p.lineTo(G.X(xb2), G.ay)
    p.close()
    ctx.c.drawPath(p, paint(rgb, fill * a))


def strips(ctx, G, xa, xb, n, rgb, a=1.0, u=1.0, flip=0.0, hl=None):
    """n upright midpoint strips on [xa, xb], all one width; grow with u; hl: index to highlight"""
    if a <= 0.003 or u <= 0:
        return
    h = (xb - xa) / n
    for i in range(n):
        k = clamp(u * n - i)
        if k <= 0:
            continue
        xm = xa + (i + 0.5) * h
        y = f(xm) * smooth(k)
        if flip and xm > W1:
            y = lerp(y, -y, flip)
        x0, x1 = G.X(xa + i * h) + 2.5, G.X(xa + (i + 1) * h) - 2.5
        y0, y1 = sorted((G.ay, G.Y(y)))
        r_ = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        al = a * (0.35 if hl is not None and i != hl else 1.0)
        ctx.c.drawRect(r_, paint(rgb, 0.62 * al))
        ctx.c.drawRect(r_, paint(WHITE, 0.45 * al, 1.6))
        ctx.g.drawRect(r_, paint(rgb, 0.35 * al))


def x_at_height(y):
    """x on the hill where f = y (rising side), or in the valley where f = y (falling side) for y < 0"""
    if y >= 0:
        return W1 / math.pi * math.asin(clamp(y / H1))
    return W1 + W2 / math.pi * math.asin(clamp(-y / H2))


def sweep(ctx, G, x, a=1.0, rgb=YEL):
    """a vertical sweep line at data x with a dot on the curve"""
    if a <= 0.003:
        return
    px = G.X(x)
    ctx.c.drawLine(px, G.Y(H1 + 0.6), px, G.Y(-H2 - 0.6), paint(rgb, 0.7 * a, 3))
    B.dot(ctx, G.P(x, f(x)), rgb, a, 9)


def total_readout(ctx, x, y, val, a=1.0, size=64, label="running total", rgb=None):
    if a <= 0.003:
        return
    col = rgb or (GREEN if val >= 0 else CRIM)
    s = f"{val:+.1f}".replace("-", "−") if abs(val) > 0.049 else "0.0"
    text(ctx, label, x, y - size * 0.95, size * 0.45, CREAM, 0.8 * a, "c", "disp_m")
    text(ctx, s, x, y, size, col, a, "c", "num", glow=0.3)


# ================================================================================================ props
def stamp(ctx, x, y, t, t0, label="EXAM TRAP", a=1.0, size=80, rot=-8):
    """a red rubber-stamp mark that slams in at t0"""
    if t < t0 or a <= 0.003:
        return
    u = clamp((t - t0) / 0.18)
    sc = lerp(1.8, 1.0, out_cubic(u))
    al = a * u
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    w = kit.width(label, size, "disp_sb") + 50
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -size * 0.85, w, size * 1.2), 12, 12)
    c.drawRRect(rr, paint(CRIM, 0.12 * al))
    c.drawRRect(rr, paint(CRIM, al, 7))
    text(ctx, label, 0, size * 0.1, size, CRIM, al, "c", "disp_sb")
    c.restore()


def paper(ctx, x, y, w, h, a=1.0, rot=0.0):
    if a <= 0.003:
        return
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 10, 10)
    c.drawRRect(rr, paint(hx("#F4F1E8"), 0.96 * a))
    for k in range(1, int(h // 46)):
        c.drawLine(-w / 2 + 24, -h / 2 + k * 46, w / 2 - 24, -h / 2 + k * 46, paint(hx("#A9C6E8"), 0.6 * a, 1.5))
    c.restore()


def scissors(ctx, x, y, open_=0.5, a=1.0, ang=90.0, s=1.0):
    if a <= 0.003:
        return
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for sg in (1, -1):
        c.save(); c.rotate(sg * 14 * open_)
        c.drawLine(0, 0, 70, 0, paint(WHITE, a, 6))
        c.drawCircle(-18, sg * 10, 12, paint(CRIM, a, 5))
        c.restore()
    c.drawCircle(0, 0, 4, paint(INK, a))
    c.restore()


def lock(ctx, x, y, a=1.0, s=1.0, shake=0.0):
    if a <= 0.003:
        return
    c = ctx.c
    c.save(); c.translate(x + shake, y); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-30, -6, 60, 46), 8, 8), paint(YEL, a))
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-20, -36, 40, 52), 180, 180)
    c.drawPath(p, paint(YEL, a, 7))
    c.drawCircle(0, 14, 6, paint(INK, a))
    c.restore()


def car(ctx, x, y, a=1.0, rev=0.0, wheel=0.0, rgb=None, idle=None):
    """a side-view car with its base on y; rev lights the reverse lamps; wheel is the wheel angle;
    idle = t makes the engine shake it gently and puff exhaust"""
    if a <= 0.003:
        return
    c = ctx.c
    if idle is not None:
        y = y - 1.8 * abs(math.sin(2 * math.pi * 6.0 * idle))
        for k in range(3):
            ph = (idle * 0.9 + k / 3) % 1.0
            c.drawCircle(x - 92 - 50 * ph, y - 24 - 18 * ph, 6 + 10 * ph, paint(CREAM, 0.35 * a * (1 - ph)))
    rgb = rgb or hx("#EF6A67")
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 78, y - 52, x + 78, y - 18), 14, 14)
    cab = skia.Path()
    cab.moveTo(x - 46, y - 52); cab.lineTo(x - 30, y - 84); cab.lineTo(x + 30, y - 84); cab.lineTo(x + 52, y - 52); cab.close()
    c.drawPath(cab, paint(rgb, a))
    win = skia.Path()
    win.moveTo(x - 34, y - 56); win.lineTo(x - 24, y - 78); win.lineTo(x + 26, y - 78); win.lineTo(x + 42, y - 56); win.close()
    c.drawPath(win, paint(hx("#BFE6FF"), 0.55 * a))
    c.drawRRect(body, paint(rgb, a))
    c.drawRRect(body, paint(WHITE, 0.5 * a, 2))
    c.drawRect(skia.Rect.MakeLTRB(x + 70, y - 46, x + 80, y - 36), paint(YEL, a))            # headlight
    c.drawRect(skia.Rect.MakeLTRB(x - 80, y - 46, x - 70, y - 36), paint(WHITE if rev > 0.5 else CRIM, a))
    if rev > 0.5:
        ctx.g.drawCircle(x - 80, y - 41, 26, paint(WHITE, 0.8 * a * rev))
    for wx in (x - 46, x + 46):
        c.drawCircle(wx, y - 14, 16, paint(INK, a))
        c.drawCircle(wx, y - 14, 16, paint(CREAM, 0.7 * a, 3))
        for k in range(3):
            an = wheel + k * 2 * math.pi / 3
            c.drawLine(wx, y - 14, wx + 12 * math.cos(an), y - 14 + 12 * math.sin(an), paint(CREAM, 0.7 * a, 2.5))


def tank(ctx, x, y, w, h, level, start, a=1.0, t=0.0, flow=0.0):
    """a glass tank (top-left x, y) holding `level` (0..1 of its height); `start` marks the starting level;
    flow > 0 pours in from the left pipe, flow < 0 drains from the bottom"""
    if a <= 0.003:
        return
    c = ctx.c
    yl = y + h * (1 - level)
    c.drawRect(skia.Rect.MakeLTRB(x, yl, x + w, y + h), paint(hx("#2E8BFF"), 0.45 * a))
    c.drawLine(x, yl, x + w, yl, paint(hx("#8FD3FF"), 0.9 * a, 3))
    ys = y + h * (1 - start)
    kit.dashed(c, x - 20, ys, x + w + 20, ys, YEL, 0.85 * a, 3, 12, 8)
    text(ctx, "start", x + w + 28, ys + 10, 30, YEL, 0.85 * a, "l", "disp_m")
    c.drawRect(skia.Rect.MakeLTRB(x, y, x + w, y + h), paint(WHITE, 0.75 * a, 4))
    # intake pipe and faucet (top left), drain (bottom)
    c.drawLine(x - 90, y + 40, x + 10, y + 40, paint(CREAM, 0.8 * a, 14))
    c.drawLine(x + w / 2, y + h, x + w / 2, y + h + 50, paint(CREAM, 0.8 * a, 14))
    if flow > 0.02:
        for k in range(8):
            yy = y + 48 + ((t * 300 + k * 40) % (max(20, yl - y - 48)))
            c.drawCircle(x + 14 + 4 * math.sin(k), yy, 5, paint(hx("#8FD3FF"), a * flow))
    if flow < -0.02:
        for k in range(6):
            yy = y + h + 6 + ((t * 260 + k * 30) % 120)
            c.drawCircle(x + w / 2 + 3 * math.sin(k), yy, 5, paint(CRIM, -a * flow))


def icon_orbit(ctx, x, y, t, a=1.0):
    ctx.c.drawCircle(x, y, 14, paint(YEL, a))
    ctx.c.drawOval(skia.Rect.MakeLTRB(x - 60, y - 28, x + 60, y + 28), paint(CREAM, 0.7 * a, 2.5))
    an = t * 2.2
    B.dot(ctx, (x + 60 * math.cos(an), y + 28 * math.sin(an)), CYAN, a, 7)


def icon_battery(ctx, x, y, t, a=1.0):
    ctx.c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 26, y - 46, x + 26, y + 46), 6, 6), paint(CREAM, a, 3))
    ctx.c.drawRect(skia.Rect.MakeLTRB(x - 10, y - 54, x + 10, y - 46), paint(CREAM, a))
    lvl = 0.25 + 0.6 * (0.5 + 0.5 * math.cos(t * 1.5))
    ctx.c.drawRect(skia.Rect.MakeLTRB(x - 20, y + 40 - 80 * lvl, x + 20, y + 40), paint(GREEN if lvl > 0.4 else CRIM, a))


def icon_drop(ctx, x, y, t, a=1.0):
    p = skia.Path()
    p.moveTo(x, y - 44); p.cubicTo(x + 34, y - 4, x + 30, y + 36, x, y + 36); p.cubicTo(x - 30, y + 36, x - 34, y - 4, x, y - 44)
    ctx.c.drawPath(p, paint(hx("#2E8BFF"), 0.8 * a))
    ctx.c.drawPath(p, paint(CREAM, 0.6 * a, 2.5))
