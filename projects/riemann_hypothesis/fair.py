"""Pier Fair kit for the three-slopes film (design/VISUAL-BIBLE.md).

The world: a small fair on a pier at night (the deck is the x-axis, dark water below, festoon lights above). Props
that are the maths and that Pip handles: the slope plank, the Ferris-wheel ring and its gondola, the coaster track
and cart, formula cards that carry, fly and flip, a measuring tape, a flagpole, a stopwatch, the d/dx booth, and
reaction marks. Builds on kit.py (shared) and hk.py (formula engine, graphs, lake).
"""
import math
import random

import skia

from mograph.ease import clamp, lerp, smooth, smoother, out_cubic, in_out_cubic, out_back
import kit
import hk
from kit import paint, text, W, H, CREAM, YELLOW, CORAL, NAVY, NAVY_D, NAVY_T, hx
from hk import TEAL, LILAC, SKY, GOLD, mdraw, mwidth

PINK = hx("#F78FB3")
WOOD, WOOD_D = hx("#C98A4B"), hx("#8A5A2E")
BULB = hx("#FFD58A")
STEEL = hx("#9FB3C8")


# ================================================================================================ world
def festoon(ctx, t, a=1.0, y0=70.0, sag=46.0):
    """two strings of warm bulbs across the top of the frame; the bulbs breathe slowly"""
    if a <= 0.003:
        return
    c = ctx.c
    for k, (xa, xb, ya) in enumerate(((-80, 1000, y0), (920, 2000, y0 + 18))):
        path = skia.Path()
        n = 40
        pts = []
        for i in range(n + 1):
            u = i / n
            x = lerp(xa, xb, u)
            y = ya + sag * 4 * u * (1 - u)
            pts.append((x, y))
            (path.moveTo if i == 0 else path.lineTo)(x, y)
        c.drawPath(path, paint(hx("#2A3346"), a, 2))
        for i in range(1, 12):
            u = i / 12
            x = lerp(xa, xb, u); y = ya + sag * 4 * u * (1 - u) + 9
            br = 0.75 + 0.25 * math.sin(1.3 * t + 2.1 * i + k)
            c.drawCircle(x, y, 5.5, paint(BULB, 0.9 * a * br))
            ctx.g.drawCircle(x, y, 26, paint(BULB, 0.55 * a * br))


def skyline(c, wl, a=1.0):
    """far fair silhouettes standing on the horizon: tents, a tower, a far wheel"""
    if a <= 0.003:
        return
    col = hx("#18243A")
    for x, w_, h_ in ((140, 160, 70), (330, 120, 54), (1450, 180, 80), (1700, 130, 60)):
        p = skia.Path(); p.moveTo(x - w_ / 2, wl); p.lineTo(x, wl - h_); p.lineTo(x + w_ / 2, wl); p.close()
        c.drawPath(p, paint(col, a))
        c.drawLine(x, wl - h_, x, wl - h_ - 16, paint(col, a, 3))
    c.drawRect(skia.Rect.MakeLTRB(1180, wl - 150, 1210, wl), paint(col, a))
    c.drawCircle(1195, wl - 160, 18, paint(col, a))
    c.drawCircle(560, wl - 96, 80, paint(col, a, 3))
    for i in range(8):
        ang = i * math.pi / 4
        c.drawLine(560, wl - 96, 560 + 80 * math.cos(ang), wl - 96 + 80 * math.sin(ang), paint(col, a, 1.5))


def world(ctx, wl, t, a=1.0, lights=1.0, far=1.0):
    hk.lake(ctx, wl, t, a, moon=False)
    skyline(ctx.c, wl, 0.9 * far * a)
    hk.boardwalk(ctx.c, wl, a=a)
    festoon(ctx, t, lights * a)


# ================================================================================================ the slope plank
def slope_angle(s, sx=1.0, sy=1.0):
    """screen angle (radians, y down) of a line with data slope s on axes scaled sx, sy"""
    return -math.atan2(s * sy, sx)


def plank(ctx, cx, cy, ang, L=170.0, a=1.0, val=None, val_rgb=GOLD, lift=9.0, slope=None, tag_up=True):
    """a wooden board laid along a line through (cx, cy) at screen angle ang; a spirit level on it shows the slope"""
    if a <= 0.003:
        return
    c = ctx.c
    nx, ny = math.sin(ang), -math.cos(ang)              # the board's upward normal
    ox, oy = cx + nx * lift, cy + ny * lift
    c.save(); c.translate(ox, oy); c.rotate(math.degrees(ang))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L / 2, -7, L / 2, 7), 4, 4)
    c.drawRRect(rr, paint(WOOD, a))
    c.drawRRect(rr, paint(WOOD_D, a, 2))
    for k in (-0.3, 0.05, 0.33):
        c.drawLine(L * k - 10, -2, L * k + 18, -1, paint(WOOD_D, 0.5 * a, 1.2))
    # the level vial and bubble
    vr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-26, -17, 26, -7), 5, 5)
    c.drawRRect(vr, paint(hx("#BFE8D4"), 0.9 * a))
    c.drawRRect(vr, paint(CREAM, a, 1.5))
    s = math.tan(-ang) if slope is None else slope
    bx = clamp(-18 * math.tanh(1.4 * s), -18, 18)
    c.drawCircle(bx, -12, 4, paint(CREAM, a))
    c.drawLine(-5, -17, -5, -7, paint(WOOD_D, 0.6 * a, 1)); c.drawLine(5, -17, 5, -7, paint(WOOD_D, 0.6 * a, 1))
    c.restore()
    if val is not None:
        tx, ty = ox + nx * 42, oy + ny * 42
        if not tag_up:
            tx, ty = ox - nx * 30, oy - ny * 30 + 30
        w = kit.width(val, 36, "disp_sb") + 28
        kit.card(ctx, tx - w / 2, ty - 30, w, 44, a, border=val_rgb, r=20)
        text(ctx, val, tx, ty + 2, 36, val_rgb, a, "c", "disp_sb")


# ================================================================================================ the wheel and gondola
def wheel(ctx, cx, cy, R, th, a=1.0, t=0.0, rim_rgb=SKY):
    """the unit circle as a Ferris-wheel ring: rim, spokes turning with th, hub, rim bulbs"""
    if a <= 0.003:
        return
    c = ctx.c
    for i in range(10):
        ang = th + i * 2 * math.pi / 10
        c.drawLine(cx, cy, cx + R * math.cos(ang), cy - R * math.sin(ang), paint(STEEL, 0.28 * a, 2))
    c.drawCircle(cx, cy, R, paint(rim_rgb, a, 5.5))
    ctx.g.drawCircle(cx, cy, R, paint(rim_rgb, 0.35 * a, 9))
    c.drawCircle(cx, cy, R - 12, paint(rim_rgb, 0.25 * a, 2))
    for i in range(20):
        ang = th + i * 2 * math.pi / 20
        x, y = cx + (R + 1) * math.cos(ang), cy - (R + 1) * math.sin(ang)
        br = 0.6 + 0.4 * math.sin(2 * t + i)
        c.drawCircle(x, y, 3, paint(BULB, 0.8 * a * br))
    c.drawCircle(cx, cy, 13, paint(STEEL, a)); c.drawCircle(cx, cy, 13, paint(CREAM, a, 2))


def gondola_back(ctx, x, y, a=1.0):
    """the hanger and the back wall of the cabin hanging from the point (x, y); returns the cabin floor y"""
    c = ctx.c
    c.drawLine(x, y, x, y + 16, paint(STEEL, a, 3))
    c.drawRect(skia.Rect.MakeLTRB(x - 34, y + 16, x + 34, y + 22), paint(STEEL, a))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 30, y + 22, x + 30, y + 64), 8, 8)
    c.drawRRect(rr, paint(hx("#1D2C45"), 0.9 * a))
    return y + 62


def gondola_front(ctx, x, y, a=1.0):
    c = ctx.c
    p = skia.Path()
    p.moveTo(x - 36, y + 40); p.lineTo(x + 36, y + 40); p.lineTo(x + 30, y + 66); p.lineTo(x - 30, y + 66); p.close()
    c.drawPath(p, paint(CORAL, a))
    c.drawPath(p, paint(CREAM, 0.8 * a, 2))
    c.drawCircle(x, y, 7, paint(YELLOW, a)); ctx.g.drawCircle(x, y, 22, paint(YELLOW, 0.8 * a))


# ================================================================================================ coaster track and cart
def track(ctx, pts, a=1.0, rgb=YELLOW, ties=True):
    """a coaster track along a point list: the top rail is the curve, a lower rail, cross-ties"""
    if a <= 0.003 or len(pts) < 2:
        return
    c = ctx.c
    low = []
    for i, p in enumerate(pts):
        q = pts[min(i + 1, len(pts) - 1)]; o = pts[max(i - 1, 0)]
        dx, dy = q[0] - o[0], q[1] - o[1]
        n = math.hypot(dx, dy) or 1.0
        low.append((p[0] - dy / n * -12, p[1] + dx / n * 12))
    if ties:
        acc = 0.0
        for i in range(1, len(pts)):
            acc += math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])
            if acc > 26:
                acc = 0.0
                c.drawLine(*pts[i], *low[i], paint(WOOD_D, 0.9 * a, 4))
    hk.draw_pts(ctx, low, STEEL, 0.6 * a, 3, 0.0)
    hk.draw_pts(ctx, pts, rgb, a, 5.5, 0.4)


def cart_back(ctx, x, y, ang, a=1.0):
    """the coaster cart's back half at the track point (x, y), tilted with the track; returns its floor point"""
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-42, -46, 42, -8), 8, 8), paint(hx("#1D2C45"), 0.95 * a))
    c.restore()
    nx, ny = math.sin(ang), -math.cos(ang)
    return (x + nx * 10, y + ny * 10)


def cart_front(ctx, x, y, ang, a=1.0, rgb=CORAL):
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang))
    p = skia.Path()
    p.moveTo(-46, -34); p.lineTo(40, -34); p.lineTo(52, -50); p.lineTo(52, -6); p.lineTo(-46, -6); p.close()
    c.drawPath(p, paint(rgb, a)); c.drawPath(p, paint(CREAM, 0.8 * a, 2))
    for wx in (-28, 28):
        c.drawCircle(wx, -2, 7, paint(STEEL, a)); c.drawCircle(wx, -2, 7, paint(NAVY_D, a, 2))
    c.restore()


# ================================================================================================ cards, marks, tools
def fcard(ctx, node, x, y, S, a=1.0, rgb=CREAM, border=CREAM, rot=0.0, sy=1.0, pad=22.0, back=None):
    """a formula card centred at (x, y): it can rotate (thrown) and turn over about its horizontal axis (sy from 1
    through 0 to -1). Past the turn it shows `back` (another node) the right way up."""
    if a <= 0.003:
        return
    c = ctx.c
    show = node if sy >= 0 or back is None else back
    nw = mwidth(show, S)
    _, asc, desc = show.size(S)
    w, h = nw + 2 * pad, asc + desc + 2 * pad
    for cv in (ctx.c, ctx.g):
        cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(1.0, max(abs(sy), 0.02))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), 14, 14)
    c.drawRRect(rr, paint(NAVY_D, 0.94 * a))
    c.drawRRect(rr, paint(border, a, 2.5))
    mdraw(ctx, show, -nw / 2, -h / 2 + pad + asc, S, rgb, a)
    for cv in (ctx.c, ctx.g):
        cv.restore()
    return w, h


def mark(ctx, s, x, y, t, t0, rgb=YELLOW, hold=1.1, size=64):
    """a reaction mark ("!" or "?") popping above Pip's head"""
    if t < t0 or t > t0 + hold + 0.4:
        return
    sc, al = kit.pop(t, t0)
    fade = 1.0 - smooth(clamp((t - t0 - hold) / 0.4))
    text(ctx, s, x, y - 6 * math.sin(clamp((t - t0) / 0.3) * math.pi), size * sc, rgb, al * fade, "c", "disp_sb", glow=0.4)


def tape(ctx, x0, y0, x1, y1, a=1.0, rgb=YELLOW, case=True):
    """a measuring tape from (x0, y0) to (x1, y1), with ticks, and its case at the start"""
    if a <= 0.003:
        return
    c = ctx.c
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1:
        return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    p = skia.Path()
    for i, (px, py) in enumerate(((x0 + nx * 7, y0 + ny * 7), (x1 + nx * 7, y1 + ny * 7), (x1 - nx * 7, y1 - ny * 7),
                                   (x0 - nx * 7, y0 - ny * 7))):
        (p.moveTo if i == 0 else p.lineTo)(px, py)
    p.close()
    c.drawPath(p, paint(rgb, 0.92 * a))
    k = 0.0
    while k < L:
        q = (x0 + ux * k, y0 + uy * k)
        ln = 7 if int(k / 17) % 5 == 0 else 4
        c.drawLine(q[0] + nx * 7, q[1] + ny * 7, q[0] + nx * (7 - ln), q[1] + ny * (7 - ln), paint(NAVY_D, a, 1.5))
        k += 17
    if case:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - 17, y0 - 17, x0 + 17, y0 + 17), 6, 6), paint(CORAL, a))
        c.drawCircle(x0, y0, 6, paint(CREAM, a))


def flag(ctx, x, y, a=1.0, t=0.0, rgb=CORAL):
    c = ctx.c
    p = skia.Path()
    p.moveTo(x, y)
    for i in range(1, 9):
        u = i / 8
        p.lineTo(x + 54 * u, y + 4 * math.sin(3 * t + 5 * u) * u)
    for i in range(8, -1, -1):
        u = i / 8
        p.lineTo(x + 54 * u, y + 32 + 4 * math.sin(3 * t + 5 * u) * u)
    p.close()
    c.drawPath(p, paint(rgb, a)); ctx.g.drawPath(p, paint(rgb, 0.4 * a))


def booth(ctx, x, base, a=1.0, t=0.0, busy=0.0):
    """the d/dx machine: a fair booth with a hopper on top-left and a chute bottom-right; returns key points"""
    if a <= 0.003:
        return {}
    c = ctx.c
    sh = 3.0 * busy * math.sin(40 * t)
    x += sh
    w, h = 300.0, 250.0
    x0, y0 = x - w / 2, base - h
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x0 + w, base), 14, 14), paint(hx("#22324E"), a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x0 + w, base), 14, 14), paint(CREAM, 0.7 * a, 3))
    for i in range(12):                                    # stripes on the awning
        c.drawRect(skia.Rect.MakeLTRB(x0 - 10 + i * (w + 20) / 12, y0 - 40, x0 - 10 + (i + 1) * (w + 20) / 12, y0 - 8),
                   paint(CORAL if i % 2 == 0 else CREAM, 0.95 * a))
    for i in range(9):
        bx = x0 + 10 + i * (w - 20) / 8
        br = 0.6 + 0.4 * math.sin(3 * t + i + 6 * busy)
        c.drawCircle(bx, y0 - 48, 5, paint(BULB, a * br)); ctx.g.drawCircle(bx, y0 - 48, 20, paint(BULB, 0.6 * a * br))
    mdraw(ctx, hk.Frac(hk.v("d"), hk.Row(hk.v("d"), hk.v("x"))), x, y0 + 110, 76, YELLOW, a, "c")
    # gears
    for gx, gy, gr, sp in ((x - 70, y0 + 175, 26, 1.0), (x - 30, y0 + 200, 18, -1.4)):
        ang = sp * (t * 0.6 + busy * 6 * t)
        for k in range(8):
            u = ang + k * math.pi / 4
            c.drawLine(gx + gr * 0.6 * math.cos(u), gy + gr * 0.6 * math.sin(u), gx + gr * math.cos(u), gy + gr * math.sin(u),
                       paint(STEEL, 0.8 * a, 5))
        c.drawCircle(gx, gy, gr * 0.62, paint(STEEL, 0.8 * a, 3))
    # hopper (top left) and chute (bottom right)
    hp = skia.Path(); hp.moveTo(x0 + 10, y0 - 120); hp.lineTo(x0 + 110, y0 - 120); hp.lineTo(x0 + 80, y0 - 40)
    hp.lineTo(x0 + 40, y0 - 40); hp.close()
    c.drawPath(hp, paint(hx("#2E4166"), a)); c.drawPath(hp, paint(CREAM, 0.7 * a, 2.5))
    cp = skia.Path(); cp.moveTo(x0 + w, base - 90); cp.lineTo(x0 + w + 80, base - 40); cp.lineTo(x0 + w + 80, base - 20)
    cp.lineTo(x0 + w, base - 60); cp.close()
    c.drawPath(cp, paint(hx("#2E4166"), a)); c.drawPath(cp, paint(CREAM, 0.7 * a, 2.5))
    return {"hopper": (x0 + 60, y0 - 120), "mouth": (x0 + 60, y0 - 40), "chute": (x0 + w + 80, base - 40)}


def icon_wheel(ctx, x, y, r, t, a=1.0, rgb=SKY):
    c = ctx.c
    c.drawCircle(x, y, r, paint(rgb, a, 4))
    ang = 1.6 * t
    for k in range(4):
        u = ang + k * math.pi / 2
        c.drawLine(x, y, x + r * math.cos(u), y + r * math.sin(u), paint(rgb, 0.6 * a, 2))
    q = (x + r * math.cos(-ang), y + r * math.sin(-ang))
    c.drawCircle(*q, 7, paint(YELLOW, a))


def icon_steps(ctx, x, y, s, a=1.0, rgb=YELLOW):
    c = ctx.c
    h = s * 0.18
    xx = x - s / 2
    for k in range(4):
        w_ = s / 4
        c.drawRect(skia.Rect.MakeLTRB(xx, y - h, xx + w_, y), paint(rgb, 0.85 * a, 3))
        xx += w_
        h *= 1.65


def icon_flip(ctx, x, y, s, t, a=1.0, rgb=TEAL):
    kit.arrow(ctx, (x - s / 2, y + s / 4), (x + s / 2, y - s / 4), rgb, a, 5, 18, glow=0.3, bend=0.45)
    kit.arrow(ctx, (x + s / 2, y + s / 3), (x - s / 2, y - s / 6), CREAM, 0.6 * a, 3, 14, bend=0.45)


def base_root(actor, t):
    """the actor's root from its walk table alone (no offsets), for offsets that depend on where it walks"""
    if actor._table is None:
        actor.bake()
    t0, rate, xs, ys = actor._table
    f = (t - t0) * rate
    i = int(clamp(math.floor(f), 0, len(xs) - 2)); u = clamp(f - i, 0, 1)
    return xs[i] + (xs[i + 1] - xs[i]) * u, ys[i] + (ys[i + 1] - ys[i]) * u
