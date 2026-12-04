"""Lantern Lake kit for the hyperbolic functions film (design/VISUAL-BIBLE.md).

Adds to the shared kit (kit.py, inherited from the calculus film):
  - a small Latin Modern formula engine (rows, superscripts, fractions) with per-node colour and alpha, so formulas
    look like a textbook and can build term by term;
  - the lake world: night sky, moon, water band, the boardwalk x-axis, the glass mirror y-axis;
  - flip transforms (a card turn about the mirror, a dip through the water) for any drawn curve;
  - Pip's elastic with its halfway bead, the lantern beam that paints swept area, a chalkboard and a coin.
"""
import math
import random

import skia

from mograph import typo
from mograph.ease import clamp, lerp, smooth, smoother, out_cubic, in_out_cubic
import kit
from kit import paint, text, W, H, CREAM, YELLOW, CORAL, NAVY, NAVY_D, NAVY_T, hx

LM = "/usr/share/texmf/fonts/opentype/public/lm/"
typo.FONT_FILES.update({
    "lm": LM + "lmroman10-regular.otf",
    "lmi": LM + "lmroman10-italic.otf",
    "lmb": LM + "lmroman10-bold.otf",
    "lmm": "/usr/share/texmf/fonts/opentype/public/lm-math/latinmodern-math.otf",
})

TEAL = hx("#2CC7C0")
LILAC, SKY, GOLD, VIOLET = hx("#B39DFF"), hx("#6EC6FF"), hx("#FFB347"), hx("#C792EA")
WATER_T, WATER_B = hx("#0C1B2E"), hx("#060E19")
CHALK_BG = hx("#1E3A31")
SAFE_BOTTOM = H * 0.87           # keep key text above this line (captions, progress bar)


# ================================================================================================ formula engine
class Node:
    rgb = None
    a = 1.0

    def col(self, rgb):
        return self.rgb if self.rgb is not None else rgb


class T(Node):
    """a run of text in one font: key lm (roman), lmi (italic), lmm (math symbols), lmb (bold)"""

    def __init__(self, s, key="lm", rgb=None, a=1.0, k=1.0):
        self.s, self.key, self.rgb, self.a, self.k = s, key, rgb, a, k

    def size(self, S):
        S = S * self.k
        return typo.width(self.s, self.key, S), 0.70 * S, 0.22 * S

    def draw(self, ctx, x, y, S, rgb, a):
        al = a * (self.a(ctx.t) if callable(self.a) else self.a)
        if al > 0.003:
            typo.draw_text(ctx, self.s, x, y, self.key, S * self.k, self.col(rgb), al, "l", reg=False)


class Sp(Node):
    def __init__(self, em):
        self.em = em

    def size(self, S):
        return self.em * S, 0.0, 0.0

    def draw(self, ctx, x, y, S, rgb, a):
        pass


class Row(Node):
    def __init__(self, *items, rgb=None, a=1.0):
        self.items, self.rgb, self.a = list(items), rgb, a

    def size(self, S):
        w, asc, desc = 0.0, 0.0, 0.0
        for it in self.items:
            iw, ia, idd = it.size(S)
            w += iw; asc = max(asc, ia); desc = max(desc, idd)
        return w, asc, desc

    def offsets(self, S):
        xs, x = [], 0.0
        for it in self.items:
            xs.append(x); x += it.size(S)[0]
        return xs

    def draw(self, ctx, x, y, S, rgb, a):
        al = a * (self.a(ctx.t) if callable(self.a) else self.a)
        if al <= 0.003:
            return
        rgb = self.col(rgb)
        for it, ox in zip(self.items, self.offsets(S)):
            it.draw(ctx, x + ox, y, S, rgb, al)


class Sup(Node):
    def __init__(self, base, sup, rgb=None, a=1.0):
        self.base, self.sup, self.rgb, self.a = base, sup, rgb, a

    def size(self, S):
        bw, ba, bd = self.base.size(S)
        sw, sa, sd = self.sup.size(0.64 * S)
        return bw + sw + 0.02 * S, max(ba, 0.42 * S + sa), bd

    def draw(self, ctx, x, y, S, rgb, a):
        al = a * (self.a(ctx.t) if callable(self.a) else self.a)
        if al <= 0.003:
            return
        rgb = self.col(rgb)
        bw = self.base.size(S)[0]
        self.base.draw(ctx, x, y, S, rgb, al)
        self.sup.draw(ctx, x + bw + 0.02 * S, y - 0.42 * S, 0.64 * S, rgb, al)


class Frac(Node):
    def __init__(self, num, den, rgb=None, a=1.0, bar_rgb=None):
        self.num, self.den, self.rgb, self.a, self.bar_rgb = num, den, rgb, a, bar_rgb

    def size(self, S):
        nw, na, nd = self.num.size(S)
        dw, da, dd = self.den.size(S)
        w = max(nw, dw) + 0.24 * S
        return w, 0.25 * S + 0.12 * S + nd + na, -0.25 * S + 0.14 * S + da + dd

    def draw(self, ctx, x, y, S, rgb, a):
        al = a * (self.a(ctx.t) if callable(self.a) else self.a)
        if al <= 0.003:
            return
        rgb = self.col(rgb)
        nw, na, nd = self.num.size(S)
        dw, da, dd = self.den.size(S)
        w = max(nw, dw) + 0.24 * S
        axis = y - 0.25 * S
        self.num.draw(ctx, x + (w - nw) / 2, axis - 0.12 * S - nd, S, rgb, al)
        self.den.draw(ctx, x + (w - dw) / 2, axis + 0.14 * S + da, S, rgb, al)
        brgb = self.bar_rgb or rgb
        ctx.c.drawRect(skia.Rect.MakeLTRB(x + 0.05 * S, axis - 0.028 * S, x + w - 0.05 * S, axis + 0.028 * S),
                       paint(brgb, al))


def v(s, rgb=None, a=1.0):
    return T(s, "lmi", rgb, a)


def r(s, rgb=None, a=1.0):
    return T(s, "lm", rgb, a)


def op(s, rgb=None, a=1.0, pad=0.22):
    return Row(Sp(pad), T(s, "lmm", rgb, a), Sp(pad))


def ex(exp, rgb=None, a=1.0):
    """e to the power exp (exp a Node or a string in italic)"""
    e = exp if isinstance(exp, Node) else v(exp)
    return Sup(v("e"), e, rgb, a)


def neg(s):
    return Row(T("−", "lmm"), v(s))


def fn(name, arg, rgb=None, a=1.0, sq=False):
    """cosh x, sinh a, cos θ: roman name, thin space, argument"""
    nm = Sup(r(name), r("2")) if sq else r(name)
    return Row(nm, Sp(0.17), arg if isinstance(arg, Node) else v(arg), rgb=rgb, a=a)


def mdraw(ctx, node, x, y, S, rgb=CREAM, a=1.0, align="l"):
    w = node.size(S)[0]
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    node.draw(ctx, x0, y, S, rgb, a)
    return x0, x0 + w


def mwidth(node, S):
    return node.size(S)[0]


# ================================================================================================ the lake world
_MOON = (1610.0, 170.0, 46.0)


def lake(ctx, wl=640.0, t=0.0, a=1.0, moon=True, stars=1.0, moon_xy=None):
    """sky down to the waterline wl, the water band below it, the moon and its broken reflection"""
    c = ctx.c
    mxy = _MOON if moon_xy is None else (moon_xy[0], moon_xy[1], _MOON[2])
    kit.sky(c, wl, 0.10, stars, t)
    if moon:
        mx, my, mr = mxy
        c.drawCircle(mx, my, mr, paint(CREAM, 0.92 * a))
        c.drawCircle(mx - 14, my - 8, mr * 0.9, paint(hx("#DDE3EA"), 0.25 * a))
        ctx.g.drawCircle(mx, my, mr * 1.4, paint(CREAM, 0.35 * a))
    sh = skia.GradientShader.MakeLinear([(0, wl), (0, H)], [skia.Color4f(*WATER_T, 1), skia.Color4f(*WATER_B, 1)])
    c.drawRect(skia.Rect(-400, wl, W + 400, H + 400), skia.Paint(Shader=sh))
    # shimmer lines drifting on the water
    rng = random.Random(7)
    for k in range(34):
        y = wl + 12 + (k * 23.7) % (H - wl - 10)
        x = (rng.random() * (W + 600) + 22 * t * (0.4 + rng.random())) % (W + 600) - 300
        ln = 40 + 140 * rng.random()
        c.drawLine(x, y, x + ln, y, paint(CREAM, 0.035 + 0.04 * rng.random(), 1.5))
    if moon:
        mx = mxy[0]
        for k in range(16):
            y = wl + 18 + k * 22
            wob = 10 * math.sin(t * 1.3 + k * 0.9)
            ln = 70 * (1 - k / 18) + 20
            c.drawLine(mx - ln / 2 + wob, y, mx + ln / 2 + wob, y, paint(CREAM, 0.20 * (1 - k / 16) * a, 3))


def boardwalk(c, wl, x0=-60.0, x1=W + 60.0, a=1.0):
    """the x-axis as a boardwalk on the water"""
    if a <= 0.003:
        return
    c.drawRect(skia.Rect.MakeLTRB(x0, wl, x1, wl + 10), paint(hx("#2B3A52"), a))
    c.drawLine(x0, wl, x1, wl, paint(CREAM, 0.85 * a, 3))
    for k in range(int((x1 - x0) / 46) + 1):
        x = x0 + k * 46
        c.drawLine(x, wl + 2, x, wl + 10, paint(CREAM, 0.18 * a, 2))
    for k in range(int((x1 - x0) / 230) + 1):
        x = x0 + 40 + k * 230
        c.drawLine(x, wl + 10, x, wl + 38, paint(CREAM, 0.14 * a, 4))


def mirror(ctx, x, y0, y1, a=1.0, glint=0.0):
    """the y-axis as a thin glass pane standing on the boardwalk"""
    if a <= 0.003:
        return
    c = ctx.c
    c.drawRect(skia.Rect.MakeLTRB(x - 7, y0, x + 7, y1), paint(LILAC, 0.10 * a))
    c.drawLine(x - 7, y0, x - 7, y1, paint(CREAM, 0.30 * a, 1.5))
    c.drawLine(x + 7, y0, x + 7, y1, paint(CREAM, 0.30 * a, 1.5))
    c.drawLine(x, y0, x, y1, paint(CREAM, 0.75 * a, 2.5))
    if glint > 0:
        gy = lerp(y0, y1, 0.5)
        sh = skia.GradientShader.MakeLinear([(x, y0), (x, y1)], [skia.Color4f(1, 1, 1, 0), skia.Color4f(1, 1, 1, 0.9 * glint * a),
                                                                skia.Color4f(1, 1, 1, 0)], [0.0, 0.5, 1.0])
        c.drawRect(skia.Rect.MakeLTRB(x - 9, y0, x + 9, y1), skia.Paint(Shader=sh))
        ctx.g.drawRect(skia.Rect.MakeLTRB(x - 10, gy - 160, x + 10, gy + 160), paint(CREAM, 0.6 * glint * a))


# ================================================================================================ curves and flips
class Graph:
    """data -> screen with separate x and y scales; origin (ox, oy) is where the axes cross"""

    def __init__(self, ox, oy, sx, sy):
        self.ox, self.oy, self.sx, self.sy = ox, oy, sx, sy

    def X(self, x):
        return self.ox + x * self.sx

    def Y(self, y):
        return self.oy - y * self.sy

    def P(self, x, y):
        return (self.X(x), self.Y(y))

    def pts(self, f, x0, x1, n=240, ymax=40.0):
        out = []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            y = f(x)
            if y is None or abs(y) > ymax:
                out.append(None)
            else:
                out.append(self.P(x, y))
        return out


def path_of(pts):
    p = skia.Path()
    pen = False
    for q in pts:
        if q is None:
            pen = False
            continue
        (p.lineTo if pen else p.moveTo)(*q)
        pen = True
    return p


def draw_pts(ctx, pts, rgb, a=1.0, w=5.0, glow=0.35, dash=None, tip=False):
    if a <= 0.003 or not pts:
        return
    p = path_of(pts)
    pa = paint(rgb, a, w)
    if dash:
        pa.setPathEffect(skia.DashPathEffect.Make(dash, 0))
    ctx.c.drawPath(p, pa)
    if glow > 0:
        ctx.g.drawPath(p, paint(rgb, glow * a, w + 3))
    if tip:
        last = next((q for q in reversed(pts) if q is not None), None)
        if last:
            ctx.c.drawCircle(*last, w * 1.3, paint(CREAM, a))
            ctx.g.drawCircle(*last, w * 4, paint(rgb, 0.9 * a))


def grown(pts, u):
    """the first fraction u of a point list (for drawing on)"""
    n = max(0, min(len(pts), int(round(len(pts) * clamp(u)))))
    return pts[:n]


def flip_y(pts, xc, phi, yc=None, persp=0.07):
    """card turn about the vertical line x = xc by angle phi (0 = unchanged, pi = mirrored)"""
    cphi, sphi = math.cos(phi), math.sin(phi)
    out = []
    for q in pts:
        if q is None:
            out.append(None); continue
        x, y = q
        yy = y if yc is None else yc + (y - yc) * (1 - persp * sphi)
        out.append((xc + (x - xc) * cphi, yy))
    return out


def flip_x(pts, yc, phi):
    """dip through the waterline y = yc by angle phi (pi = reflected)"""
    cphi = math.cos(phi)
    return [None if q is None else (q[0], yc + (q[1] - yc) * cphi) for q in pts]


def ripple(ctx, x, y, t, t0, rgb=CREAM, r1=220, dur=1.2):
    """an elliptical ring spreading on the water"""
    u = (t - t0) / dur
    if 0 <= u <= 1:
        rr = lerp(10, r1, out_cubic(u)); al = (1 - u) ** 1.4
        ctx.c.drawOval(skia.Rect.MakeLTRB(x - rr, y - rr * 0.16, x + rr, y + rr * 0.16), paint(rgb, 0.7 * al, 3))
        ctx.g.drawOval(skia.Rect.MakeLTRB(x - rr, y - rr * 0.16, x + rr, y + rr * 0.16), paint(rgb, 0.4 * al, 4))


def elastic(ctx, x, y_a, y_b, a=1.0, bead=TEAL):
    """Pip's elastic cord between two curve points, with the bead on its midpoint"""
    if a <= 0.003:
        return None
    c = ctx.c
    c.drawLine(x, y_a, x, y_b, paint(CREAM, 0.85 * a, 2.5))
    for yy in (y_a, y_b):
        c.drawCircle(x, yy, 6, paint(CREAM, a))
    my = (y_a + y_b) / 2
    c.drawCircle(x, my, 11, paint(bead, a))
    c.drawCircle(x, my, 11, paint(CREAM, a, 2))
    ctx.g.drawCircle(x, my, 26, paint(bead, 0.9 * a))
    return my


def beam_fill(ctx, origin, pts, a=1.0, rgb=YELLOW):
    """the lantern's light: the region from the origin over the curve points, filled warm"""
    if a <= 0.003 or len(pts) < 2:
        return
    p = skia.Path(); p.moveTo(*origin)
    for q in pts:
        if q is not None:
            p.lineTo(*q)
    p.close()
    sh = skia.GradientShader.MakeRadial(origin, 900, [skia.Color4f(*rgb, 0.55 * a), skia.Color4f(*rgb, 0.18 * a)])
    ctx.c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    ctx.g.drawPath(p, paint(rgb, 0.12 * a))


def beam_ray(ctx, origin, q, a=1.0, rgb=YELLOW):
    if a <= 0.003:
        return
    ctx.c.drawLine(*origin, *q, paint(rgb, 0.9 * a, 3.5))
    ctx.g.drawLine(*origin, *q, paint(rgb, 0.6 * a, 6))


# ================================================================================================ props
def chalkboard(ctx, x, y, w, h, a=1.0):
    c = ctx.c
    frame = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 18, y - 18, w + 36, h + 36), 10, 10)
    c.drawRRect(frame, paint(hx("#6B4A2F"), a))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(CHALK_BG, a))
    rng = random.Random(3)
    for k in range(70):                                  # chalk haze
        xx, yy = x + rng.random() * w, y + rng.random() * h
        c.drawCircle(xx, yy, 30 + 60 * rng.random(), paint(CREAM, 0.012 * a, blur=20))
    c.drawRect(skia.Rect.MakeXYWH(x + 30, y + h - 4, w - 60, 10), paint(hx("#8A6A4A"), a))


def coin(ctx, cx, cy, r, phi, face_a, face_b, a=1.0):
    """a coin turning about its vertical axis; face_a(ctx) / face_b(ctx) draw in a unit frame centred at 0
    with radius r. phi = 0 shows face a, pi shows face b."""
    c = ctx.c
    k = math.cos(phi)
    thick = 14 * abs(math.sin(phi))
    for cv in (ctx.c, ctx.g):
        cv.save(); cv.translate(cx, cy)
    c.drawOval(skia.Rect.MakeLTRB(-abs(k) * r - thick, -r, abs(k) * r + thick, r), paint(hx("#8A6A2A"), a))
    c.save(); c.scale(max(abs(k), 0.02), 1.0)
    c.drawCircle(0, 0, r, paint(hx("#2A2F3A"), a)); c.drawCircle(0, 0, r, paint(GOLD, a, 6))
    c.drawCircle(0, 0, r * 0.9, paint(GOLD, 0.4 * a, 2))
    ctx.g.save(); ctx.g.scale(max(abs(k), 0.02), 1.0)
    with kit.layer(ctx, a):
        (face_a if k >= 0 else face_b)(ctx)
    ctx.g.restore()
    c.restore()
    for cv in (ctx.c, ctx.g):
        cv.restore()


def pip_at(H_, x, ground, face=1.0):
    return kit.make_pip(H_, x, ground, face)
