"""The Reverse Circle kit for "The Visual Proof That Makes Inverse Trig Obvious" (design/STORYBOARD.md).

The thumbnail's world: a navy board with a faint polar grid turning slowly, one white unit circle, a cyan beam for
the input (a height, a width, a slope) and a magenta arc for the output (the answer, an arc length). Yellow marks what
the voice names, teal the cosine side, green what is kept, red only the notation trap. Every number on screen comes
from tools/verify_math.py and research/compute_inverse_trig.py.
"""
import math

import skia

from film_base import *
import kit
import hk
from kit import paint, text, hx
from hk import Row, Frac, Sp, Sup, T, v, r, op, mdraw, mwidth
import pip2
from pip2 import Pip, OnCircle, OnLine, POSES

kit_fonts = __import__("mograph.typo", fromlist=["FONT_FILES"])
kit_fonts.FONT_FILES.update({"mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
                             "black": "/usr/share/fonts/opentype/inter/Inter-Black.otf"})

NAVY0, NAVY1, INK0 = hx("#0B132B"), hx("#162448"), hx("#070D1E")
CYAN, MAGENTA, WHITE, DIM = hx("#00E5FF"), hx("#E040FF"), hx("#F4F6FA"), hx("#8A9BBF")
YEL, TEAL, GREEN, RED, ORANGE = hx("#FFE01B"), hx("#22C9BD"), hx("#3DFF6E"), hx("#FF2E4D"), hx("#FF7A1A")
SAFE = 940.0                     # keep key text above this line


# ================================================================================================ background
def bg(c, t):
    sh = skia.GradientShader.MakeRadial((W * 0.62, H * 0.42), W * 0.8,
                                        [skia.Color4f(*NAVY1, 1.0), skia.Color4f(*NAVY0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    # a faint polar grid that turns slowly: the world is the circle
    cx, cy = W * 0.62, H * 0.50
    p = paint(DIM, 0.035, 1.3)
    for k in range(1, 12):
        rr = 150.0 * k + (t * 9.0) % 150.0
        c.drawCircle(cx, cy, rr, paint(DIM, 0.035 * clamp(1.6 - rr / 1300.0), 1.3))
    rot = t * 1.6
    for k in range(24):
        a = math.radians(rot + 15 * k)
        c.drawLine(cx + 120 * math.cos(a), cy + 120 * math.sin(a), cx + 1800 * math.cos(a), cy + 1800 * math.sin(a), p)
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.42)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))


# ================================================================================================ the circle
class Circ:
    """a unit circle drawn at centre (cx, cy) with radius r pixels; angles in degrees, counter-clockwise from +x"""

    def __init__(self, cx, cy, r):
        self.cx, self.cy, self.r = cx, cy, r

    def P(self, deg, k=1.0):
        a = math.radians(deg)
        return (self.cx + k * self.r * math.cos(a), self.cy - k * self.r * math.sin(a))

    def X(self, u):
        return self.cx + u * self.r

    def Y(self, u):
        return self.cy - u * self.r

    def rect(self, k=1.0):
        return skia.Rect.MakeLTRB(self.cx - k * self.r, self.cy - k * self.r, self.cx + k * self.r, self.cy + k * self.r)


def lerp_circ(A, B, u):
    return Circ(lerp(A.cx, B.cx, u), lerp(A.cy, B.cy, u), lerp(A.r, B.r, u))


def glow_line(ctx, p0, p1, rgb, a=1.0, w=4.0, g=0.5):
    if a <= 0.003:
        return
    ctx.c.drawLine(p0[0], p0[1], p1[0], p1[1], paint(rgb, a, w))
    if g:
        ctx.g.drawLine(p0[0], p0[1], p1[0], p1[1], paint(rgb, g * a, w * 2.6))


def circle(ctx, U, a=1.0, w=5.5, rgb=WHITE, draw=1.0, start=0.0):
    """the circle stroke; draw < 1 draws part of it from angle start"""
    if a <= 0.003:
        return
    if draw >= 0.999:
        ctx.c.drawCircle(U.cx, U.cy, U.r, paint(rgb, 0.9 * a, w))
        ctx.g.drawCircle(U.cx, U.cy, U.r, paint(rgb, 0.18 * a, w * 3))
    elif draw > 0:
        arc(ctx, U, start, start + 360 * draw, rgb, w, 0.9 * a, 0.18)


def axes(ctx, U, a=1.0, ext=60.0, labels=False, size=30):
    if a <= 0.003:
        return
    c = ctx.c
    p = paint(WHITE, 0.45 * a, 2.4)
    c.drawLine(U.cx - U.r - ext, U.cy, U.cx + U.r + ext, U.cy, p)
    c.drawLine(U.cx, U.cy + U.r + ext, U.cx, U.cy - U.r - ext, p)
    if labels:
        text(ctx, "1", U.cx + U.r + 14, U.cy + 36, size, DIM, a, "l")
        text(ctx, "1", U.cx - 16, U.cy - U.r - 14, size, DIM, a, "r")


def arc_path(U, d0, d1, k=1.0):
    pth = skia.Path()
    pth.arcTo(U.rect(k), -d0, -(d1 - d0), True)
    return pth


def arc(ctx, U, d0, d1, rgb, w=10.0, a=1.0, g=0.55, k=1.0):
    if a <= 0.003 or abs(d1 - d0) < 0.05:
        return
    pth = arc_path(U, d0, d1, k)
    ctx.c.drawPath(pth, paint(rgb, a, w))
    if g:
        ctx.g.drawPath(pth, paint(rgb, g * a, w * 2.2))


def arc_pulse(ctx, U, d0, d1, t, rgb=WHITE, a=1.0, w=10.0, speed=0.7, k=1.0):
    """a bright bead of light travelling along an arc: motion on a held picture"""
    if a <= 0.003 or abs(d1 - d0) < 1:
        return
    u = (t * speed) % 1.0
    lo, hi = min(d0, d1), max(d0, d1)
    d = lerp(d0, d1, u)
    span = 0.2 * (hi - lo)
    arc(ctx, U, max(lo, d - span / 2), min(hi, d + span / 2), rgb, w * 0.55, a * math.sin(math.pi * u), 0.9, k)


def sector(ctx, U, d0, d1, rgb, a=0.15):
    if a <= 0.003:
        return
    pth = skia.Path()
    pth.moveTo(U.cx, U.cy)
    pth.arcTo(U.rect(), -d0, -(d1 - d0), False)
    pth.close()
    ctx.c.drawPath(pth, paint(rgb, a))


def half_disc(ctx, U, d0, d1, rgb, a=0.12):
    """a filled part of the disc between two angles (a half kept or dimmed)"""
    sector(ctx, U, d0, d1, rgb, a)


def dot(ctx, x, y, rad, rgb, a=1.0, glow=1.0, hollow=False):
    if a <= 0.003:
        return
    if hollow:
        ctx.c.drawCircle(x, y, rad, paint(NAVY0, a))
        ctx.c.drawCircle(x, y, rad, paint(rgb, a, rad * 0.45))
    else:
        ctx.c.drawCircle(x, y, rad, paint(rgb, a))
    if glow:
        ctx.g.drawCircle(x, y, rad * 1.8, paint(rgb, 0.55 * a * glow))


def beam(ctx, p0, p1, t, rgb=CYAN, a=1.0, w=8.0, head=True, dash=(22.0, 13.0), speed=60.0):
    """a dashed beam with dashes flowing from p0 to p1 and an arrow head"""
    if a <= 0.003:
        return
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if L < 2:
        return
    ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    hl = 26.0 if head else 0.0
    q = (p1[0] - ux * hl * 0.8, p1[1] - uy * hl * 0.8)
    pp = paint(rgb, a, w)
    pp.setStrokeCap(skia.Paint.kButt_Cap)
    pp.setPathEffect(skia.DashPathEffect.Make(list(dash), -(t * speed) % (dash[0] + dash[1])))
    ctx.c.drawLine(p0[0], p0[1], q[0], q[1], pp)
    ctx.g.drawLine(p0[0], p0[1], q[0], q[1], paint(rgb, 0.5 * a, w * 2.4))
    if head:
        nx, ny = -uy, ux
        hd = skia.Path()
        hd.moveTo(p1[0], p1[1])
        hd.lineTo(p1[0] - ux * hl + nx * hl * 0.55, p1[1] - uy * hl + ny * hl * 0.55)
        hd.lineTo(p1[0] - ux * hl - nx * hl * 0.55, p1[1] - uy * hl - ny * hl * 0.55)
        hd.close()
        ctx.c.drawPath(hd, paint(rgb, a))


def lerp_col(a, b, u):
    return tuple(lerp(x, y, u) for x, y in zip(a, b))


class xform:
    """translate / scale about a point on both canvases (main and glow)"""

    def __init__(self, ctx, x, y, s=1.0, rot=0.0):
        self.ctx, self.a = ctx, (x, y, s, rot)

    def __enter__(self):
        x, y, s, rot = self.a
        for cv in (self.ctx.c, self.ctx.g):
            cv.save(); cv.translate(x, y)
            if rot:
                cv.rotate(rot)
            cv.scale(s, s); cv.translate(-x, -y)
        return self

    def __exit__(self, *e):
        self.ctx.c.restore(); self.ctx.g.restore()


def grow(p0, p1, u):
    return (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u))


def angle_mark(ctx, U, d0, d1, rr, rgb, a=1.0, w=3.0):
    """a small angle arc at the centre"""
    if a <= 0.003:
        return
    ctx.c.drawPath(arc_path(U, d0, d1, rr / U.r), paint(rgb, a, w))


_FONTS = {}


def text_on_arc(ctx, U, s, d0, d1, k, size, rgb, a=1.0, key="/usr/share/fonts/opentype/inter/Inter-Black.otf"):
    """letters set along an arc of the circle from angle d0 to d1 (d0 > d1 reads clockwise, tops outward)"""
    if a <= 0.003:
        return
    if key not in _FONTS:
        _FONTS[key] = skia.Typeface.MakeFromFile(key)
    font = skia.Font(_FONTS[key], size)
    meas = skia.PathMeasure(arc_path(U, d0, d1, k), False)
    widths = font.getWidths(font.textToGlyphs(s))
    pos = (meas.getLength() - sum(widths)) / 2
    c = ctx.c
    for ch, wd in zip(s, widths):
        p_, tan = meas.getPosTan(pos + wd / 2)
        c.save(); c.translate(p_.x(), p_.y()); c.rotate(math.degrees(math.atan2(tan.y(), tan.x())))
        c.drawString(ch, -wd / 2, size * 0.35, font, paint(rgb, a))
        c.restore()
        pos += wd


# ================================================================================================ labels
def chip(ctx, s, x, y, size, rgb=WHITE, border=CYAN, a=1.0, key="disp_sb", fill=INK0):
    if a <= 0.003:
        return
    w = kit.width(s, size, key) + size * 0.7
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.92, w, size * 1.28), size * 0.3, size * 0.3)
    ctx.c.drawRRect(rr, paint(fill, 0.9 * a))
    ctx.c.drawRRect(rr, paint(border, a, 3.5))
    text(ctx, s, x, y, size, rgb, a, "c", key)


def pop_chip(ctx, s, x, y, size, t, t0, rgb=WHITE, border=CYAN, a=1.0, key="disp_sb"):
    if t < t0:
        return
    sc, al = kit.pop(t, t0)
    chip(ctx, s, x, y, size * sc, rgb, border, a * al, key)


def word(ctx, s, x, y, size, rgb, t, t0, a=1.0, align="c", key="disp_sb", glow=0.0):
    if t < t0:
        return
    sc, al = kit.pop(t, t0)
    text(ctx, s, x, y, size * sc, rgb, a * al, align, key, glow)


def big(ctx, s, x, y, size, rgb, a=1.0, align="l", glow=0.0):
    text(ctx, s, x, y, size, rgb, a, align, "black", glow)


def mlabel(ctx, node, x, y, size, rgb, t, t0, a=1.0, align="c"):
    if t < t0:
        return (x, x)
    sc, al = kit.pop(t, t0)
    return mdraw(ctx, node, x, y, size * sc, rgb, a * al, align)


def mbox(ctx, node, x, y, size, rgb, border, t, t0, a=1.0, align="c", pad=0.45):
    """a formula on a dark plate with a coloured edge"""
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0)
    S = size * sc
    w, asc, desc = node.size(S)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - pad * S, y - asc - pad * S * 0.7, x0 + w + pad * S,
                                                  y + desc + pad * S * 0.7), 0.3 * S, 0.3 * S)
    ctx.c.drawRRect(rr, paint(INK0, 0.88 * a * al))
    ctx.c.drawRRect(rr, paint(border, a * al, 3.5))
    node.draw(ctx, x0, y, S, rgb, a * al)


def stamp(ctx, s, x, y, size, t, t0, rgb=RED, a=1.0, rot=-6.0):
    if t < t0 or a <= 0.003:
        return
    u = clamp((t - t0) / 0.24)
    sc = lerp(2.0, 1.0, out_cubic(u))
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    w = kit.width(s, size, "black") + size * 0.8
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -size * 1.0, w, size * 1.4), 12, 12)
    c.drawRRect(rr, paint(rgb, a * u, 7))
    text(ctx, s, 0, 0, size, rgb, a * u, "c", "black")
    c.restore()
    kit.ring(ctx, x, y - size * 0.3, t, t0 + 0.18, rgb, 30, 260, 0.7)


def question(ctx, x, y, size, t, t0, a=1.0, rgb=ORANGE):
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0, 0.4)
    pulse = 1.0 + 0.06 * math.sin(2 * math.pi * 1.1 * (t - t0))
    text(ctx, "?", x, y, size * sc * pulse, rgb, a * al, "c", "black", glow=0.6)


def shake(t, t0, amp=10.0, dur=0.35):
    """a small camera jolt (dx, dy) after t0"""
    u = (t - t0) / dur
    if not (0 <= u <= 1):
        return (0.0, 0.0)
    k = amp * (1 - u) ** 2
    return (k * math.sin(2 * math.pi * 7.1 * (t - t0)), k * math.cos(2 * math.pi * 5.3 * (t - t0)))


def chapter_card(ctx, t, t0, t1, num, title, a=1.0):
    """the music interlude: a big chapter number and title sweep in and out over a dimmed frame"""
    ca = vis(t, t0, t1, 0.5, 0.5) * a
    if ca <= 0.003:
        return
    u = clamp((t - t0) / (t1 - t0))
    c = ctx.c
    c.drawRect(skia.Rect.MakeWH(W, H), paint(INK0, 0.62 * ca))
    x = lerp(800, 1000, u)
    # a small circle with a magenta arc sweeping round it: the film's emblem
    U = Circ(x - 120, 470, 70)
    circle(ctx, U, ca * 0.7, 4)
    arc(ctx, U, 0, 40 + 300 * smooth(u), MAGENTA, 9, ca)
    text(ctx, num, U.cx, 500, 90, WHITE, ca, "c", "black")
    text(ctx, title, x, 500, 76, WHITE, ca, "l", "disp_sb")
    c.drawLine(x, 545, x + 460 * smooth(clamp(u * 3)), 545, paint(MAGENTA, ca, 5))
    ctx.g.drawLine(x, 545, x + 460 * smooth(clamp(u * 3)), 545, paint(MAGENTA, 0.5 * ca, 12))


# ================================================================================================ maths type
class Sqrt(hk.Node):
    """a radical sign with an overline over its body"""

    def __init__(self, body, rgb=None, a=1.0):
        self.body, self.rgb, self.a = body, rgb, a

    def size(self, S):
        bw, ba, bd = self.body.size(S)
        return bw + 0.62 * S, ba + 0.16 * S, bd + 0.06 * S

    def draw(self, ctx, x, y, S, rgb, a):
        al = a * self.a
        if al <= 0.003:
            return
        rgb = self.col(rgb)
        bw, ba, bd = self.body.size(S)
        top = y - ba - 0.10 * S
        pth = skia.Path()
        pth.moveTo(x + 0.04 * S, y - 0.30 * S)
        pth.lineTo(x + 0.16 * S, y - 0.36 * S)
        pth.lineTo(x + 0.30 * S, y + bd)
        pth.lineTo(x + 0.50 * S, top)
        pth.lineTo(x + 0.58 * S + bw, top)
        ctx.c.drawPath(pth, paint(rgb, al, 0.055 * S))
        self.body.draw(ctx, x + 0.56 * S, y, S, rgb, al)


MATHSYM = set("π≈≠θ")


def _runs(s, key, rgb, a):
    items, cur, sym = [], "", None
    for ch in s:
        m = ch in MATHSYM
        if cur and m != sym:
            items.append(T(cur, "lmm" if sym else key, rgb))
            cur = ""
        cur += ch; sym = m
    if cur:
        items.append(T(cur, "lmm" if sym else key, rgb))
    return items[0] if len(items) == 1 and a == 1.0 else Row(*items, rgb=rgb, a=a)


def r(s, rgb=None, a=1.0):
    """roman text; π, ≈, ≠ and θ come from the maths font (Latin Modern Roman lacks them)"""
    return _runs(s, "lm", rgb, a)


def v(s, rgb=None, a=1.0):
    return _runs(s, "lmi", rgb, a)


def inv(name, arg=None, rgb=None, mark=None):
    """sin⁻¹(arg): the -1 can be coloured (mark)"""
    base = Sup(r(name), T("−1", "lm", rgb=mark))
    if arg is None:
        return Row(base, rgb=rgb)
    return Row(base, r(arg) if isinstance(arg, str) else arg, rgb=rgb)


def M(*parts, rgb=None):
    """quick row: strings are roman, ('i', s) italic, nodes as given"""
    items = []
    for p_ in parts:
        if isinstance(p_, hk.Node):
            items.append(p_)
        elif isinstance(p_, tuple):
            items.append(v(p_[1]) if p_[0] == "i" else op(p_[1]))
        else:
            items.append(r(p_))
    return Row(*items, rgb=rgb)


def x2():
    return Sup(v("x"), r("2"))


# ================================================================================================ Pip
def pip(H_, x, ground, face=1.0, mount=None, seed=1.7):
    return Pip(H_, x, ground, face, mount=mount, seed=seed)


def prop_bead(ctx, x, y, rgb=CYAN, a=1.0, rad=15.0, t=0.0):
    """the input bead Pip carries"""
    if a <= 0.003:
        return
    br = 1.0 + 0.08 * math.sin(2 * math.pi * 1.3 * t)
    dot(ctx, x, y, rad * br, rgb, a, 1.2)


def end_slots():
    return (150.0, 250.0, 870.0, 655.0), (1050.0, 250.0, 1770.0, 655.0)
