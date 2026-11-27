"""The Flipping Sheet kit for "Determinants Are Way Weirder Than You Think" (design/STORYBOARD.md).

The cover's world: a dark slate board with soft bokeh; the plane is a sheet with a straight cyan grid that a 3D view
can tilt, spin and turn over (the climax). Vectors are blue and orange (chapter 2 names them); their parallelogram
glows yellow; the flipped side is orange; red marks only "this flipped". Flat Pip is printed on the sheet and drawn
through the matrix and the view with one homography, so every shear, stretch, flip and collapse is his true image.
Every number comes from tools/verify_math.py.
"""
import math

import numpy as np
import skia

from film_base import *
import kit
import labels_base as L
from labels_base import (chip, pop_chip, word, big, mlabel, mbox, stamp, question, shake, glow_line, dot, xform,
                         lerp_col, Row, Frac, Sp, Sup, T, r, v, op, mdraw, mwidth)
from kit import paint, text, hx
from pip2 import Pip, POSES, OnLine, OnGround, Mounts

SLATE0, SLATE1, INK0 = hx("#12191F"), hx("#2A3640"), hx("#0A0F14")
CYAN, BLUE, ORANGE, YEL = hx("#2EE6FF"), hx("#4D8DFF"), hx("#FF8A2A"), hx("#FFE01B")
RED, WHITE, DIM, MINT = hx("#FF2E3D"), hx("#F4F6FA"), hx("#8A9BBF"), hx("#DDF7E6")
GREEN, LILAC, AXIS = hx("#3DFF6E"), hx("#B39DFF"), hx("#BFF4FF")
L.INK0 = INK0
SAFE = 940.0

_BOKEH = [(70, 600, 34, 0.18), (150, 690, 22, 0.14), (40, 420, 18, 0.12), (1810, 60, 30, 0.16), (1720, 960, 26, 0.12),
          (1440, 40, 20, 0.12), (930, 980, 16, 0.10), (1880, 500, 14, 0.10), (780, 60, 24, 0.10), (450, 1040, 28, 0.12),
          (300, 120, 20, 0.10), (1600, 760, 18, 0.10)]


# ================================================================================================ background
def bg(c, t):
    sh = skia.GradientShader.MakeRadial((W * 0.55, H * 0.45), W * 0.8,
                                        [skia.Color4f(*SLATE1, 1.0), skia.Color4f(*SLATE0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    for k, (x, y, rr, a) in enumerate(_BOKEH):
        dx = 14 * math.sin(2 * math.pi * (t / (17 + 3 * k)) + k)
        dy = 10 * math.cos(2 * math.pi * (t / (21 + 2 * k)) + 2 * k)
        aa = a * (0.75 + 0.25 * math.sin(2 * math.pi * t / (7 + k) + k))
        c.drawCircle(x + dx, y + dy, rr * 1.5, kit.paint((0.62, 0.71, 0.75), aa, blur=rr * 0.5))
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.45)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))


# ================================================================================================ the 3D view of the sheet
class View:
    """plane point (x, y) [y up] -> the sheet turned by `flip` degrees about its x-axis, spun by `yaw` about the
    screen normal, tilted back by `tilt` (top away), projected with a pinhole at distance D (pixels); origin at
    (cx, cy), s pixels per unit."""

    def __init__(self, cx, cy, s, tilt=0.0, yaw=0.0, flip=0.0, D=2600.0):
        self.cx, self.cy, self.s, self.D = cx, cy, s, D
        self.tilt, self.yaw, self.flip = tilt, yaw, flip
        f, y_, t_ = math.radians(flip), math.radians(yaw), math.radians(tilt)
        self.cf, self.sf = math.cos(f), math.sin(f)
        self.cy_, self.sy_ = math.cos(y_), math.sin(y_)
        self.ct, self.st = math.cos(t_), math.sin(t_)

    def p3(self, x, y, z=0.0):
        # the sheet's own half-turn about its x-axis
        y, z = y * self.cf - z * self.sf, y * self.sf + z * self.cf
        # spin about the screen normal
        x, y = x * self.cy_ - y * self.sy_, x * self.sy_ + y * self.cy_
        # tilt back about the screen x-axis (top goes away)
        y, z = y * self.ct + z * self.st, -y * self.st + z * self.ct
        X, Y, Z = x * self.s, y * self.s, z * self.s
        k = self.D / max(1.0, self.D - Z)
        return (self.cx + X * k, self.cy - Y * k)

    def P(self, x, y):
        return self.p3(x, y, 0.0)

    def facing(self):
        """+1 when the sheet's front faces the viewer, -1 when its back does"""
        return 1.0 if self.cf >= 0 else -1.0

    def homography(self, src_pts, plane_pts):
        """skia matrix mapping src_pts (e.g. Pip's pixel box) to the screen images of plane_pts"""
        m = skia.Matrix()
        ok = m.setPolyToPoly([skia.Point(*p) for p in src_pts], [skia.Point(*self.P(*q)) for q in plane_pts])
        return m if ok else None


class HView:
    """a fixed perspective view given by a plane-to-screen homography (the cover's view)"""

    def __init__(self, plane_pts, screen_pts):
        self.m = skia.Matrix()
        self.m.setPolyToPoly([skia.Point(*p) for p in plane_pts], [skia.Point(*q) for q in screen_pts])

    def P(self, x, y):
        q = self.m.mapXY(x, y)
        return (q.x(), q.y())

    def homography(self, src_pts, plane_pts):
        m = skia.Matrix()
        ok = m.setPolyToPoly([skia.Point(*p) for p in src_pts], [skia.Point(*self.P(*q)) for q in plane_pts])
        return m if ok else None


def lerp_view(A, B, u):
    return View(lerp(A.cx, B.cx, u), lerp(A.cy, B.cy, u), lerp(A.s, B.s, u), lerp(A.tilt, B.tilt, u),
                lerp(A.yaw, B.yaw, u), lerp(A.flip, B.flip, u), lerp(A.D, B.D, u))


def apply(M, x, y):
    a, b, c_, d = M
    return (a * x + b * y, c_ * x + d * y)


def lerp_m(A, B, u):
    return tuple(lerp(p, q, u) for p, q in zip(A, B))


def det(M):
    return M[0] * M[3] - M[1] * M[2]


I2 = (1.0, 0.0, 0.0, 1.0)


# ================================================================================================ drawing on the sheet
def seg(ctx, V, a, b, rgb, w, alpha=1.0, glow=0.0, dash=None):
    if alpha <= 0.003:
        return
    p0, p1 = V.P(*a), V.P(*b)
    if glow:
        ctx.g.drawLine(*p0, *p1, paint(rgb, glow * alpha, w * 2.6))
    p = paint(rgb, alpha, w)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
    ctx.c.drawLine(*p0, *p1, p)


def sheet_quad(V, xr, yr):
    pth = skia.Path()
    for i, q in enumerate(((xr[0], yr[0]), (xr[1], yr[0]), (xr[1], yr[1]), (xr[0], yr[1]))):
        x, y = V.P(*q)
        pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
    pth.close()
    return pth


def grid(ctx, V, xr, yr, a=1.0, M=I2, two_tone=True, fill=0.0, ghost=0.0, R=9):
    """the sheet's grid (the image of the square grid under M), clipped to the sheet rectangle; two_tone tints the
    lower half-plane orange; ghost draws the untransformed grid faintly under it"""
    if a <= 0.003:
        return
    c = ctx.c
    quad = sheet_quad(V, xr, yr)
    if fill > 0:
        c.drawPath(quad, paint(INK0, fill * a))
    c.save(); c.clipPath(quad, doAntiAlias=True)
    ctx.g.save(); ctx.g.clipPath(quad, doAntiAlias=True)
    if ghost > 0:
        for k in range(-R, R + 1):
            seg(ctx, V, (k, -R), (k, R), DIM, 1.2, 0.35 * ghost * a)
            seg(ctx, V, (-R, k), (R, k), DIM, 1.2, 0.35 * ghost * a)
    for k in range(-R, R + 1):
        if k == 0:
            continue
        for (p0, p1) in (((k, -R), (k, R)), ((-R, k), (R, k))):
            q0, q1 = apply(M, *p0), apply(M, *p1)
            if two_tone and M == I2:
                if p0[0] == p1[0]:                      # a vertical line: split at y = 0
                    seg(ctx, V, (q0[0], 0), q1, CYAN, 1.7, 0.55 * a, 0.25)
                    seg(ctx, V, q0, (q0[0], 0), ORANGE, 1.7, 0.6 * a, 0.25)
                else:
                    seg(ctx, V, q0, q1, CYAN if k > 0 else ORANGE, 1.7, (0.55 if k > 0 else 0.6) * a, 0.25)
            else:
                seg(ctx, V, q0, q1, CYAN, 1.7, 0.6 * a, 0.25)
    c.restore(); ctx.g.restore()


def axes(ctx, V, xr, yr, a=1.0, M=I2):
    if a <= 0.003:
        return
    for p0, p1 in (((xr[0], 0), (xr[1] + 0.25, 0)), ((0, yr[0]), (0, yr[1] + 0.25))):
        seg(ctx, V, p0, p1, AXIS, 2.6, 0.9 * a, 0.3)
        tip, back = V.P(*p1), V.P(p1[0] - (0.2 if p0[1] == 0 else 0), p1[1] - (0.2 if p0[0] == 0 else 0))
        arrow_head(ctx, back, tip, AXIS, 16, a)


def arrow_head(ctx, back, tip, rgb, size, a=1.0):
    dx, dy = tip[0] - back[0], tip[1] - back[1]
    Ln = math.hypot(dx, dy) or 1.0
    ux, uy = dx / Ln, dy / Ln
    hd = skia.Path(); hd.moveTo(tip[0] + 2 * ux, tip[1] + 2 * uy)
    hd.lineTo(tip[0] - size * ux + 0.5 * size * uy, tip[1] - size * uy - 0.5 * size * ux)
    hd.lineTo(tip[0] - size * ux - 0.5 * size * uy, tip[1] - size * uy + 0.5 * size * ux)
    hd.close()
    ctx.c.drawPath(hd, paint(rgb, a))


def vector(ctx, V, tip, rgb, a=1.0, w=9.0, origin=(0.0, 0.0), label=None, lsize=40):
    if a <= 0.003:
        return
    p0, p1 = V.P(*origin), V.P(*tip)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    Ln = math.hypot(dx, dy)
    if Ln < 3:
        return
    hl = min(34.0, 0.45 * Ln)
    q = (p1[0] - dx / Ln * hl * 0.8, p1[1] - dy / Ln * hl * 0.8)
    ctx.g.drawLine(*p0, *q, paint(rgb, 0.6 * a, w * 2.4))
    ctx.c.drawLine(*p0, *q, paint(rgb, a, w))
    arrow_head(ctx, p0, p1, rgb, hl, a)
    if label:
        text(ctx, label, p1[0] + 18, p1[1] - 12, lsize, rgb, a, "l", "disp_sb")


def para_pts(M, origin=(0.0, 0.0)):
    a, b, c_, d = M
    ox, oy = origin
    return [(ox, oy), (ox + a, oy + c_), (ox + a + b, oy + c_ + d), (ox + b, oy + d)]


def para(ctx, V, M, rgb_fill, a=1.0, fill=0.22, edge=YEL, glow=CYAN, w=5.5, dashed=False, origin=(0.0, 0.0)):
    if a <= 0.003:
        return
    pth = skia.Path()
    for i, q in enumerate(para_pts(M, origin)):
        x, y = V.P(*q)
        pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
    pth.close()
    if fill:
        ctx.c.drawPath(pth, paint(rgb_fill, fill * a))
    if dashed:
        p = paint(WHITE, 0.75 * a, 3.2)
        p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        ctx.c.drawPath(pth, p)
        return
    if glow:
        ctx.g.drawPath(pth, paint(glow, 0.8 * a, w * 3.0))
        ctx.c.drawPath(pth, paint(glow, a, w * 1.6))
    ctx.c.drawPath(pth, paint(edge, a, w))


# ================================================================================================ Flat Pip
FLAT_BOX = [(0.0, 0.0), (100.0, 0.0), (100.0, 100.0), (0.0, 100.0)]
UNIT = [(0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0)]


def flat_pip_actor(seed=3.3):
    p = Pip(80.0, 50.0, 96.0, 1.0, scarf=True, seed=seed)
    p.key(-5.0, POSES["stand"])
    return p


def draw_flat(ctx, V, actor, t, M, a=1.0, min_det=0.03):
    """draw Flat Pip (an actor living in a 100 x 100 box) on the unit square, through M and the view"""
    if a <= 0.003:
        return
    M = tuple(M)
    dd = det(M)
    if abs(dd) < min_det:                     # squashed flat: keep the homography solvable
        s = min_det if dd >= 0 else -min_det
        M = (M[0], M[1], M[2], M[3] + (s - dd) / (M[0] if abs(M[0]) > 1e-6 else 1.0))
    hm = V.homography(FLAT_BOX, [apply(M, *q) for q in UNIT])
    if hm is None:
        return
    c = ctx.c
    c.save()
    c.concat(hm)
    if a < 0.999:
        c.saveLayerAlpha(None, int(a * 255))
    actor.draw(c, t, shadow=False, marks=False)
    if a < 0.999:
        c.restore()
    c.restore()


# ================================================================================================ labels and props
def matrix_tex(M, x, y, size, rgb, a=1.0, ctx=None, cols=(WHITE, WHITE)):
    """[a b; c d] with drawn brackets; numbers in Latin Modern"""
    def fmt(v_):
        return f"{v_:g}".replace("-", "−")
    a_, b_, c_, d_ = M
    w = size * 2.6
    h = size * 2.3
    c = ctx.c
    for side in (-1, 1):
        xx = x + side * w / 2
        pth = skia.Path()
        pth.moveTo(xx - side * size * 0.25, y - h / 2); pth.lineTo(xx, y - h / 2)
        pth.lineTo(xx, y + h / 2); pth.lineTo(xx - side * size * 0.25, y + h / 2)
        c.drawPath(pth, paint(rgb, a, size * 0.07))
    for (val, cx_, cy_, col_) in ((a_, x - w * 0.22, y - h * 0.12, cols[0]), (b_, x + w * 0.22, y - h * 0.12, cols[1]),
                                  (c_, x - w * 0.22, y + h * 0.36, cols[0]), (d_, x + w * 0.22, y + h * 0.36, cols[1])):
        mdraw(ctx, r(fmt(val)), cx_, cy_, size, col_, a, "c")


def chapter_band(ctx, t, t0, t1, num, title, a=1.0):
    """a chapter title over the scene for the music interlude (the stage keeps moving behind it)"""
    ca = vis(t, t0, t1, 0.45, 0.6) * a
    if ca <= 0.003:
        return
    u = clamp((t - t0) / max(0.1, t1 - t0))
    c = ctx.c
    c.drawRect(skia.Rect.MakeWH(W, H), paint(INK0, 0.32 * ca))
    x = lerp(90, 150, smooth(u))
    text(ctx, num, x, 220, 150, YEL, 0.9 * ca, "l", "black")
    text(ctx, title, x + 120 + (40 if len(num) > 1 else 0), 205, 80, WHITE, ca, "l", "disp_sb")
    c.drawLine(x + 120, 240, x + 120 + 560 * smooth(clamp(u * 2.5)), 240, paint(ORANGE, ca, 6))
    ctx.g.drawLine(x + 120, 240, x + 120 + 560 * smooth(clamp(u * 2.5)), 240, paint(ORANGE, 0.5 * ca, 14))


def rope(ctx, p0, p1, sag, rgb=(0.86, 0.75, 0.55), a=1.0, w=5.0):
    if a <= 0.003:
        return
    mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + sag)
    pth = skia.Path(); pth.moveTo(*p0); pth.quadTo(*mid, *p1)
    ctx.c.drawPath(pth, paint(rgb, a, w))


def scissors(ctx, x, y, size, open_k, rot=0.0, a=1.0):
    """giant scissors: two blades opening by open_k (0-1), handles as rings"""
    if a <= 0.003:
        return
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot)
    ang = 6 + 22 * open_k
    for s_ in (-1, 1):
        c.save(); c.rotate(s_ * ang)
        blade = skia.Path(); blade.moveTo(0, -size * 0.06); blade.lineTo(size, 0); blade.lineTo(0, size * 0.06); blade.close()
        c.drawPath(blade, paint((0.86, 0.9, 0.95), a))
        c.drawPath(blade, paint((0.3, 0.35, 0.42), a, 2))
        c.drawCircle(-size * 0.28, 0, size * 0.13, paint(RED, a, size * 0.06))
        c.restore()
    c.drawCircle(0, 0, size * 0.04, paint((0.3, 0.35, 0.42), a))
    c.restore()


def fist(ctx, x, y, size, rot=0.0, a=1.0, rgb=None):
    """a right fist with the thumb up (rot 0) or down (rot 180): the right-hand rule"""
    if a <= 0.003:
        return
    rgb = rgb or (1.0, 0.62, 0.41)
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-size * 0.5, -size * 0.25, size * 0.5, size * 0.45), size * 0.18,
                                 size * 0.18)
    c.drawRRect(body, paint(rgb, a))
    for k in range(4):                                     # curled fingers
        cx_ = -size * 0.36 + k * size * 0.24
        c.drawCircle(cx_, size * 0.42, size * 0.13, paint(rgb, a))
        c.drawCircle(cx_, size * 0.42, size * 0.13, paint((0.55, 0.3, 0.2), 0.6 * a, 2))
    thumb = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-size * 0.48, -size * 0.85, -size * 0.18, -size * 0.1),
                                  size * 0.15, size * 0.15)
    c.drawRRect(thumb, paint(rgb, a))
    c.drawRRect(thumb, paint((0.55, 0.3, 0.2), 0.6 * a, 2))
    c.drawRRect(body, paint((0.55, 0.3, 0.2), 0.6 * a, 2))
    c.restore()


def dial(ctx, x, y, rr, frac, label, value, rgb, a=1.0, t=0.0):
    """a gauge: needle at frac (0-1 across 240°)"""
    if a <= 0.003:
        return
    c = ctx.c
    c.drawCircle(x, y, rr, paint(INK0, 0.85 * a))
    c.drawCircle(x, y, rr, paint(rgb, 0.7 * a, 4))
    pth = skia.Path(); pth.arcTo(skia.Rect.MakeLTRB(x - rr * 0.8, y - rr * 0.8, x + rr * 0.8, y + rr * 0.8), 150, 240, True)
    c.drawPath(pth, paint(DIM, 0.6 * a, 6))
    ang = math.radians(150 + 240 * clamp(frac) + 2.0 * math.sin(2 * math.pi * 1.3 * t))
    c.drawLine(x, y, x + rr * 0.72 * math.cos(ang), y + rr * 0.72 * math.sin(ang), paint(rgb, a, 7))
    c.drawCircle(x, y, rr * 0.08, paint(rgb, a))
    text(ctx, label, x, y + rr + 50, 38, DIM, a, "c", "disp_sb")
    text(ctx, value, x, y + rr * 0.55, 46, rgb, a, "c", "disp_sb")


def bell(ctx, x, y, size, t, t0, a=1.0):
    """an alarm bell that rings after t0"""
    if a <= 0.003:
        return
    c = ctx.c
    ring_ = math.sin(2 * math.pi * 7 * (t - t0)) * math.exp(-max(0.0, t - t0) * 1.2) * (t > t0)
    c.save(); c.translate(x, y); c.rotate(18 * ring_)
    pth = skia.Path()
    pth.moveTo(-size * 0.5, size * 0.4); pth.quadTo(-size * 0.45, -size * 0.55, 0, -size * 0.6)
    pth.quadTo(size * 0.45, -size * 0.55, size * 0.5, size * 0.4); pth.close()
    c.drawPath(pth, paint(YEL, a)); c.drawPath(pth, paint((0.5, 0.4, 0.0), a, 3))
    c.drawCircle(0, size * 0.48, size * 0.12, paint(YEL, a))
    c.restore()
    if t > t0 and abs(ring_) > 0.05:
        for s_ in (-1, 1):
            for k in (1, 2):
                c.drawArc(skia.Rect.MakeXYWH(x + s_ * size * (0.5 + 0.25 * k) - size * 0.2, y - size * 0.4, size * 0.4,
                                             size * 0.8), -40 if s_ > 0 else 140, 80, False,
                          paint(YEL, a * abs(ring_), 4))


def host(H_, x, ground, face=1.0, seed=2.3):
    return Pip(H_, x, ground, face, seed=seed)


def end_slots():
    return (150.0, 260.0, 870.0, 665.0), (1050.0, 260.0, 1770.0, 665.0)
