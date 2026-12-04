"""The Lily-Pad Clock kit for "1/2 = 3 (And It's Not A Trick)" (design/STORYBOARD.md).

A night pond seen from above at a tilt. The clock is the set: numbered lily pads in a ring, joined by a faint glowing
path in order; one hop is one step, and after the last pad the path returns to pad 0. Pip's body is the maths: he
hops the steps (Hopper), by ones for adding and by twos for "times two". The hook's dial scale has the same ring of
marks, so its dial can lift off and land as the pond's ring. The cover's look carries through: a white Latin Modern
equation with the "=" underlined twice in orange, and the emerald "100% PROVEN" badge.

Every number on screen comes from tools/verify_math.py.
"""
import math

import skia

from film_base import *
import kit
import labels_base as L
from labels_base import chip, pop_chip, word, big, mlabel, mbox, stamp, question, shake, dot, lerp_col
from hk import Row, Frac, Sp, Sup, T, op, mdraw, mwidth
from kit import paint, text, hx
from pip2 import Pip, POSES

NAVY0, NAVY1, INK0 = hx("#07122A"), hx("#123058"), hx("#050B18")
WATER_HI, TEAL, CREAM = hx("#5FD3E0"), hx("#22C9BD"), hx("#F4F1E6")
PAD, PAD_D, PAD_HI = hx("#2FB36E"), hx("#16784A"), hx("#7FE0A0")
YEL, ORANGE, EMERALD, RED = hx("#FFE01B"), hx("#FF7A1A"), hx("#12C76E"), hx("#FF2E3D")
WHITE, DIM, LILAC, CORAL, SKY = hx("#F6F7F9"), hx("#8A9BBF"), hx("#B39DFF"), hx("#FF6F61"), hx("#6EC6FF")
WOOD, WOOD_D = hx("#8A5A34"), hx("#5B3A22")
L.INK0 = INK0
SAFE = 940.0

_FLIES = [(120, 300), (260, 820), (1760, 240), (1650, 900), (980, 140), (420, 120), (1500, 520), (60, 620),
          (1860, 640), (720, 980), (1290, 980), (1880, 90)]


# ================================================================================================ background
def bg(c, t):
    sh = skia.GradientShader.MakeRadial((W * 0.5, H * 0.62), W * 0.85,
                                        [skia.Color4f(*NAVY1, 1.0), skia.Color4f(*NAVY0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    # the moon's reflection: broken cream strokes that wobble
    for k in range(16):
        y = 60 + k * 62
        w = 120 * (1 - abs(k - 6) / 12.0) + 30
        x = 1540 + 14 * math.sin(2 * math.pi * (t / 3.1 + k * 0.37))
        c.drawLine(x - w / 2, y, x + w / 2, y, kit.paint(CREAM, 0.05 + 0.03 * math.sin(t * 1.3 + k), 5.0))
    # slow ripples
    for k in range(4):
        ph = (t / 9.0 + k / 4.0) % 1.0
        cx, cy = (300, 760, 1650, 1100)[k], (880, 220, 420, 1000)[k]
        rr = 40 + 260 * ph
        c.drawOval(skia.Rect.MakeXYWH(cx - rr, cy - rr * 0.42, 2 * rr, 0.84 * rr),
                   kit.paint(WATER_HI, 0.10 * (1 - ph), 2.0))
    # fireflies
    for k, (x, y) in enumerate(_FLIES):
        dx = 22 * math.sin(2 * math.pi * t / (11 + k) + k)
        dy = 16 * math.cos(2 * math.pi * t / (13 + 2 * k) + 2 * k)
        blink = 0.5 + 0.5 * math.sin(2 * math.pi * t / (3.0 + 0.4 * k) + k)
        c.drawCircle(x + dx, y + dy, 9, kit.paint(hx("#D8FF7A"), 0.25 * blink, blur=7))
        c.drawCircle(x + dx, y + dy, 2.5, kit.paint(hx("#F2FFB0"), 0.6 * blink))
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.5)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))


# ================================================================================================ maths text
_SYM = set("×÷→≠−=√∅?+·")


def eq(s, bold=True, rgb=None, cols=None):
    """a formula from a plain string: numbers and letters in Latin Modern (bold), symbols from the maths font.
    cols: {index of token: rgb} to colour single tokens (tokens split on spaces)."""
    items = []
    for i, tok in enumerate(s.split(" ")):
        c_ = (cols or {}).get(i)
        if i:
            items.append(Sp(0.12))
        if tok in _SYM or (len(tok) == 1 and tok in _SYM):
            items.append(op(tok, c_, pad=0.1))
        else:
            items.append(T(tok, "lmb" if bold else "lm", c_))
    return Row(*items, rgb=rgb)


def eq_draw(ctx, s, x, y, size, rgb=WHITE, a=1.0, align="c", cols=None, bold=True):
    return mdraw(ctx, eq(s, bold, None, cols), x, y, size, rgb, a, align)


def big_eq(ctx, x, y, size, rhs="3", a=1.0, underline=1.0, rhs_rgb=WHITE, lhs="1/2", glow=0.5):
    """the cover's equation: lhs = rhs in white Latin Modern bold, the '=' underlined twice in glowing orange.
    Returns the rhs box (x0, x1)."""
    if a <= 0.003:
        return (x, x)
    gap = size * 0.2
    wl, we, wr = kit.width(lhs, size, "lmb"), kit.width("=", size, "lmb"), kit.width(rhs, size, "lmb")
    x0 = x - (wl + we + wr + 2 * gap) / 2
    text(ctx, lhs, x0, y, size, WHITE, a, "l", "lmb", glow=glow)
    text(ctx, "=", x0 + wl + gap, y, size, WHITE, a, "l", "lmb", glow=glow)
    text(ctx, rhs, x0 + wl + we + 2 * gap, y, size, rhs_rgb, a, "l", "lmb", glow=glow)
    if underline > 0.003:
        ex0, ex1 = x0 + wl + gap - size * 0.02, x0 + wl + gap + we + size * 0.02
        for dy in (0.04, 0.11):
            yy = y + size * dy
            xe = lerp(ex0, ex1, smooth(underline))
            ctx.g.drawLine(ex0, yy, xe, yy, paint(ORANGE, 0.7 * a, size * 0.05))
            ctx.c.drawLine(ex0, yy, xe, yy, paint(ORANGE, a, size * 0.03))
    return (x0 + wl + we + 2 * gap, x0 + wl + we + 2 * gap + wr)


def crossout(ctx, x0, y0, x1, y1, t, t0, a=1.0, w=9.0, rgb=RED):
    if t < t0 or a <= 0.003:
        return
    u = smooth(clamp((t - t0) / 0.3))
    xe, ye = lerp(x0, x1, u), lerp(y0, y1, u)
    ctx.g.drawLine(x0, y0, xe, ye, paint(rgb, 0.7 * a, w * 2.2))
    ctx.c.drawLine(x0, y0, xe, ye, paint(rgb, a, w))


def badge(ctx, x, y, size, t, t0, a=1.0, rot=-5.0):
    """the cover's emerald '100% PROVEN' badge, stamped on"""
    if t < t0 or a <= 0.003:
        return
    u = clamp((t - t0) / 0.24)
    sc = lerp(1.9, 1.0, out_cubic(u))
    s = "100% PROVEN"
    w = kit.width(s, size, "black")
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 0.4 * size, -size * 0.92, w + 0.8 * size, size * 1.28),
                               0.26 * size, 0.26 * size)
    c.drawRRect(rr, paint(EMERALD, a * u))
    c.drawRRect(rr, paint(WHITE, 0.9 * a * u, 4))
    text(ctx, s, 0, 0, size, WHITE, a * u, "c", "black")
    c.restore()
    if t > t0 + 0.16:
        kit.ring(ctx, x, y - size * 0.3, t, t0 + 0.16, EMERALD, 30, 300, 0.7)


# ================================================================================================ the ring of pads
def ring_xy(k, n, cx, cy, rx, ry):
    """pad k of an n-pad ring: 0 at the back (top), counting clockwise as seen from above"""
    ph = 2 * math.pi * k / n
    return (cx + rx * math.sin(ph), cy - ry * math.cos(ph))


class Ring:
    def __init__(self, n, cx=960.0, cy=600.0, rx=430.0, ry=200.0):
        self.n, self.cx, self.cy, self.rx, self.ry = n, cx, cy, rx, ry

    def xy(self, k):
        return ring_xy(k, self.n, self.cx, self.cy, self.rx, self.ry)

    def depth(self, y):
        return clamp((y - (self.cy - self.ry)) / (2 * self.ry))

    def scale(self, y):
        return 0.86 + 0.22 * self.depth(y)


RING5 = Ring(5, 960.0, 585.0, 520.0, 225.0)      # the pond's clock, shared by every shot so dissolves line up
RING6 = Ring(6, 960.0, 585.0, 520.0, 225.0)


def lily(ctx, x, y, s, a=1.0, lit=0.0, dim=0.0, notch=25.0, t=0.0, seed=0.0, lit_rgb=None):
    """one lily pad, seen from above at the pond's tilt"""
    if a <= 0.003:
        return
    c = ctx.c
    rx, ry = 84 * s, 36 * s
    bob = 2.0 * math.sin(2 * math.pi * t / 3.7 + seed)
    y = y + bob
    lc = lit_rgb or YEL
    if lit > 0.003:
        ctx.g.drawOval(skia.Rect.MakeXYWH(x - rx * 1.25, y - ry * 1.25, 2.5 * rx, 2.5 * ry), paint(lc, 0.8 * lit * a, 14))
        c.drawOval(skia.Rect.MakeXYWH(x - rx * 1.18, y - ry * 1.18, 2.36 * rx, 2.36 * ry), paint(lc, lit * a, 5))
    # shadow on the water
    c.drawOval(skia.Rect.MakeXYWH(x - rx, y - ry + 7, 2 * rx, 2 * ry), paint(INK0, 0.35 * a))
    pth = skia.Path()
    a0 = math.radians(90 + notch / 2)
    pth.moveTo(x, y)
    for i in range(41):
        th = a0 + math.radians(360 - notch) * i / 40
        pth.lineTo(x + rx * math.cos(th), y + ry * math.sin(th))
    pth.close()
    body = lerp_col(PAD, DIM, 0.55 * dim)
    c.drawPath(pth, paint(lerp_col(PAD_D, INK0, 0.4 * dim), a))
    c.save(); c.translate(0, -4 * s)
    c.drawPath(pth, paint(body, a))
    for k in range(5):
        th = a0 + math.radians(360 - notch) * (k + 0.5) / 5
        c.drawLine(x, y, x + 0.85 * rx * math.cos(th), y + 0.85 * ry * math.sin(th), paint(PAD_HI, 0.35 * a * (1 - dim), 2))
    c.restore()


def draw_ring(ctx, pts, t, a=1.0, lit=None, dim=None, labels=None, path_a=1.0, scale_fn=None, num_rgb=None,
              lit_rgb=None, ring=None):
    """pts: [(k, x, y, alpha)]; lit, dim: {k: amount}; labels: {k: text} (default the number k)"""
    if a <= 0.003:
        return
    c = ctx.c
    lit, dim, labels, num_rgb, lit_rgb = lit or {}, dim or {}, labels or {}, num_rgb or {}, lit_rgb or {}
    if ring is not None and path_a > 0.003:
        R_ = ring
        rect = skia.Rect.MakeXYWH(R_.cx - R_.rx, R_.cy - R_.ry, 2 * R_.rx, 2 * R_.ry)
        ctx.g.drawOval(rect, paint(TEAL, 0.25 * a * path_a, 10))
        p = paint(TEAL, 0.45 * a * path_a, 3)
        p.setPathEffect(skia.DashPathEffect.Make([14, 12], -(t * 40) % 26))
        c.drawOval(rect, p)
    for k, x, y, al in sorted(pts, key=lambda q: q[2]):
        s = scale_fn(y) if scale_fn else 1.0
        lily(ctx, x, y, s, a * al, lit.get(k, 0.0), dim.get(k, 0.0), t=t, seed=k * 1.7, lit_rgb=lit_rgb.get(k))
    for k, x, y, al in pts:
        s = scale_fn(y) if scale_fn else 1.0
        lab = labels.get(k, str(k))
        col = num_rgb.get(k, lerp_col(CREAM, YEL, lit.get(k, 0.0)))
        col = lerp_col(col, DIM, 0.6 * dim.get(k, 0.0))
        text(ctx, lab, x, y + 36 * s + 52, 52 * s, col, a * al, "c", "black")


def ripple(ctx, x, y, t, t0, a=1.0, n=3, size=1.0, rgb=None):
    if t < t0 or a <= 0.003:
        return
    for k in range(n):
        u = (t - t0 - 0.14 * k) / 1.1
        if 0 <= u <= 1:
            rr = (30 + 150 * out_cubic(u)) * size
            ctx.c.drawOval(skia.Rect.MakeXYWH(x - rr, y - rr * 0.42, 2 * rr, 0.84 * rr),
                           paint(rgb or WATER_HI, 0.55 * a * (1 - u), 3))


# ================================================================================================ Pip hopping pad to pad
class Hopper:
    """moves a Pip between world points with hops (arc, anticipation, stretch, landing squash) through one offset
    channel, so the rig's own walk is not used while he is on the pads"""

    def __init__(self, pip, start):
        self.pip = pip
        self.base = start               # the Pip must be built standing at `start`
        self.ev = []                     # (t0, dur, p0, p1, h)
        self.start = start
        self.face = pip.faces[0][1] if pip.faces else 1.0
        pip.offset(-1e4, 1e5, self._off)

    def at(self, t):
        cur = self.start
        for t0, dur, p0, p1, h in self.ev:
            if t < t0:
                return cur
            if t < t0 + dur:
                u = (t - t0) / dur
                e = smoother(u) if dur > 0.3 else u
                return (lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - 4.0 * h * u * (1 - u))
            cur = p1
        return cur

    def end(self):
        return self.ev[-1][3] if self.ev else self.start

    def ground(self, t):
        """the surface under him (no hop arc): where his shadow lies"""
        cur = self.start
        for t0, dur, p0, p1, h in self.ev:
            if t < t0:
                return cur
            if t < t0 + dur:
                u = (t - t0) / dur
                e = smoother(u) if dur > 0.3 else u
                return (lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e))
            cur = p1
        return cur

    def _off(self, t):
        x, y = self.at(t)
        return (x - self.base[0], y - self.base[1])

    def place(self, t, p):
        self.ev.append((t, 1e-3, self.end(), p, 0.0))

    def hop(self, t0, dur, p1, h=90.0, land_pose="stand", spin=0.0, turn=True, squash=1.0):
        p0 = self.end()
        pp = self.pip
        if turn and abs(p1[0] - p0[0]) > 4:
            f = 1.0 if p1[0] > p0[0] else -1.0
            if f != self.face:
                pp.turn(t0 - 0.16, f); self.face = f
        pp.key(t0 - 0.06, POSES["land"])
        pp.key(t0 + dur * 0.45, POSES["tuck"])
        pp.key(t0 + dur, POSES["land"])
        pp.key(t0 + dur + 0.24, POSES[land_pose])
        pp.squash(t0 - 0.14, 0.10 * squash, 0.14)
        pp.squash(t0, -0.12 * squash, min(0.22, dur * 0.5))
        pp.squash(t0 + dur, 0.18 * squash, 0.36)
        if spin:
            pp.spins.append((t0, dur, spin))
        self.ev.append((t0, dur, p0, p1, h))
        return t0 + dur

    def slide_to(self, t0, dur, p1):
        """move without a hop (a drift on the water, a sink)"""
        self.ev.append((t0, dur, self.end(), p1, 0.0))
        return t0 + dur


def feet(pad_xy, s=1.0):
    """where Pip's feet stand on a pad (a little behind its centre)"""
    return (pad_xy[0], pad_xy[1] - 6 * s)


# ================================================================================================ props
def jetty(ctx, a=1.0, top=905.0):
    c = ctx.c
    c.drawRect(skia.Rect.MakeLTRB(0, top, W, H), paint(WOOD_D, a))
    for k in range(5):
        y = top + 8 + k * 36
        c.drawRect(skia.Rect.MakeLTRB(0, y, W, y + 30), paint(lerp_col(WOOD, WOOD_D, 0.15 * (k % 2)), a))
        c.drawLine(0, y + 30, W, y + 30, paint(INK0, 0.4 * a, 3))
    c.drawLine(0, top, W, top, paint(CREAM, 0.25 * a, 3))


def cake(ctx, x, y, R, split=0.0, a=1.0, half_only=None, crack=0.0):
    """a round cake seen from a little above; split moves the halves apart; half_only 'L'/'R' draws one half"""
    if a <= 0.003:
        return
    c = ctx.c
    ry, hgt = 0.42 * R, 0.42 * R
    sep = split * R * 0.55
    for side in (-1, 1):
        if half_only == "L" and side > 0 or half_only == "R" and side < 0:
            continue
        c.save()
        c.translate(side * sep, 0)
        clip = skia.Rect.MakeLTRB(x - R - 4, y - ry - 10, x, y + hgt + ry + 10) if side < 0 else \
            skia.Rect.MakeLTRB(x, y - ry - 10, x + R + 4, y + hgt + ry + 10)
        if split > 0.001 or half_only:
            c.clipRect(clip)
        # side
        c.drawRect(skia.Rect.MakeLTRB(x - R, y, x + R, y + hgt), paint(hx("#E8B27A"), a))
        c.drawOval(skia.Rect.MakeXYWH(x - R, y + hgt - ry, 2 * R, 2 * ry), paint(hx("#C98F57"), a))
        c.drawRect(skia.Rect.MakeLTRB(x - R, y + hgt * 0.45, x + R, y + hgt * 0.6), paint(hx("#FFF3E0"), 0.9 * a))
        # top
        c.drawOval(skia.Rect.MakeXYWH(x - R, y - ry, 2 * R, 2 * ry), paint(hx("#FFF3E0"), a))
        for k in range(6):
            th = 2 * math.pi * k / 6 + 0.3
            c.drawCircle(x + 0.62 * R * math.cos(th), y + 0.62 * ry * math.sin(th), 0.09 * R, paint(RED, a))
        if split > 0.001 or half_only:
            # the cut face
            c.drawRect(skia.Rect.MakeLTRB(x - 3, y, x + 3, y + hgt), paint(hx("#F7D3A6"), a))
        c.restore()
    if crack > 0.003:
        for side in (-1, 1):
            if half_only == "L" and side > 0 or half_only == "R" and side < 0:
                continue
            xx = x + side * (sep + R * 0.5)
            pth = skia.Path(); pth.moveTo(xx, y - ry)
            for k, (dx, dy) in enumerate(((-10, 14), (12, 30), (-8, 48), (10, 66))):
                pth.lineTo(xx + dx, y - ry + dy * crack * R / 70)
            c.drawPath(pth, paint(hx("#6B3E1E"), a, 4))


def knife(ctx, x, y, size, rot=0.0, a=1.0):
    if a <= 0.003:
        return
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot)
    pth = skia.Path(); pth.moveTo(0, 0); pth.lineTo(size, -0.05 * size); pth.quadTo(1.12 * size, 0.06 * size, size, 0.16 * size)
    pth.lineTo(0, 0.16 * size); pth.close()
    c.drawPath(pth, paint(hx("#D9E2EC"), a)); c.drawPath(pth, paint(hx("#8A97A6"), a, 2))
    c.drawRoundRect(skia.Rect.MakeLTRB(-0.42 * size, -0.01 * size, 0.0, 0.18 * size), 6, 6, paint(hx("#3B2A1E"), a))
    c.restore()


def scale_prop(ctx, x, y, size, val, n=5, a=1.0, face_a=1.0, t=0.0, nums=True):
    """a kitchen dial scale standing on the jetty: (x, y) is the base's bottom centre. val: the needle position in
    marks (0..n, wraps). Returns the plate's centre (where a load sits) and the dial's centre."""
    c = ctx.c
    bw, bh = 1.0 * size, 0.92 * size
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - bw / 2, y - bh, x + bw / 2, y), 0.16 * size, 0.16 * size)
    plate_y = y - bh - 0.1 * size
    dcx, dcy, dr = x, y - bh * 0.52, 0.36 * size
    if a > 0.003:
        c.drawRRect(body, paint(CORAL, a))
        c.drawRRect(body, paint(INK0, 0.5 * a, 4))
        c.drawRect(skia.Rect.MakeLTRB(x - 0.06 * size, y - bh - 0.1 * size, x + 0.06 * size, y - bh), paint(DIM, a))
        c.drawOval(skia.Rect.MakeXYWH(x - 0.5 * size, plate_y - 0.06 * size, size, 0.12 * size), paint(hx("#C9D3DE"), a))
        c.drawOval(skia.Rect.MakeXYWH(x - 0.5 * size, plate_y - 0.06 * size, size, 0.12 * size), paint(INK0, 0.4 * a, 3))
    dial_face(ctx, dcx, dcy, dr, val, n, a * face_a, t, nums)
    return (x, plate_y - 0.02 * size), (dcx, dcy, dr)


def dial_face(ctx, cx, cy, r, val, n=5, a=1.0, t=0.0, nums=True, hot=None):
    if a <= 0.003:
        return
    c = ctx.c
    c.drawCircle(cx, cy, r * 1.08, paint(INK0, a))
    c.drawCircle(cx, cy, r, paint(hx("#F2EFE6"), a))
    c.drawCircle(cx, cy, r * 1.08, paint(DIM, a, 4))
    k_hot = int(round(val)) % n if hot is None else hot
    for k in range(n):
        th = math.radians(-90 + 360 * k / n)
        c.drawLine(cx + r * 0.84 * math.cos(th), cy + r * 0.84 * math.sin(th), cx + r * 0.98 * math.cos(th),
                   cy + r * 0.98 * math.sin(th), paint(INK0, a, max(2.0, r * 0.04)))
        if nums:
            hot = abs(val - round(val)) < 0.04 and k == k_hot
            text(ctx, str(k), cx + r * 0.62 * math.cos(th), cy + r * 0.62 * math.sin(th) + r * 0.11, r * 0.32,
                 ORANGE if hot else INK0, a, "c", "black")
    th = math.radians(-90 + 360 * val / n)
    tip = (cx + r * 0.78 * math.cos(th), cy + r * 0.78 * math.sin(th))
    c.drawLine(cx, cy, *tip, paint(RED, a, max(3.0, r * 0.05)))
    c.drawCircle(cx, cy, r * 0.07, paint(RED, a))


def wall_clock(ctx, x, y, R, hour, a=1.0, hot=None):
    """a 12-hour clock: hour as a float (10.0 points at 10)"""
    if a <= 0.003:
        return
    c = ctx.c
    c.drawCircle(x, y + 10, R * 1.06, paint(INK0, 0.5 * a, blur=10))
    c.drawCircle(x, y, R * 1.06, paint(WOOD, a))
    c.drawCircle(x, y, R, paint(hx("#F7F3E8"), a))
    for k in range(1, 13):
        th = math.radians(-90 + 30 * k)
        hl = hot is not None and k == hot
        text(ctx, str(k), x + R * 0.78 * math.cos(th), y + R * 0.78 * math.sin(th) + R * 0.07, R * 0.17,
             ORANGE if hl else INK0, a, "c", "black")
    th = math.radians(-90 + 30 * hour)
    c.drawLine(x, y, x + R * 0.52 * math.cos(th), y + R * 0.52 * math.sin(th), paint(INK0, a, R * 0.05))
    thm = math.radians(-90 + 360 * (hour % 1.0))
    c.drawLine(x, y, x + R * 0.74 * math.cos(thm), y + R * 0.74 * math.sin(thm), paint(INK0, a, R * 0.025))
    c.drawCircle(x, y, R * 0.05, paint(RED, a))


def camera_icon(ctx, x, y, s, a=1.0):
    if a <= 0.003:
        return
    c = ctx.c
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 60 * s, y - 38 * s, 120 * s, 80 * s), 14 * s, 14 * s, paint(DIM, a))
    c.drawRect(skia.Rect.MakeXYWH(x - 22 * s, y - 52 * s, 44 * s, 16 * s), paint(DIM, a))
    c.drawCircle(x, y + 2 * s, 26 * s, paint(INK0, a))
    c.drawCircle(x, y + 2 * s, 17 * s, paint(SKY, a))


def door(ctx, x, y, w, h, open_k, a=1.0, t=0.0):
    """a door standing on the pond: (x, y) the bottom centre. open_k 0..1 swings it open onto light"""
    if a <= 0.003:
        return
    c = ctx.c
    x0, x1, y0 = x - w / 2, x + w / 2, y - h
    c.drawRect(skia.Rect.MakeLTRB(x0 - 14, y0 - 14, x1 + 14, y), paint(WOOD_D, a))
    glow = smooth(clamp(open_k * 1.4))
    sh = skia.GradientShader.MakeLinear([(x, y0), (x, y)], [skia.Color4f(1.0, 0.95, 0.6, 1.0), skia.Color4f(1.0, 0.7, 0.3, 1.0)])
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y), skia.Paint(Shader=sh, AntiAlias=True, Alphaf=a * glow))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y), paint(INK0, a * (1 - glow)))
    if glow > 0.01:
        ctx.g.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y), paint(YEL, 0.6 * a * glow, blur=30))
    # the panel turns on its left hinge
    k = math.cos(math.pi / 2 * smooth(clamp(open_k)))
    pw = w * k
    pth = skia.Path()
    pth.moveTo(x0, y0); pth.lineTo(x0 + pw, y0 + h * 0.06 * (1 - k)); pth.lineTo(x0 + pw, y - h * 0.06 * (1 - k))
    pth.lineTo(x0, y); pth.close()
    c.drawPath(pth, paint(WOOD, a)); c.drawPath(pth, paint(INK0, 0.5 * a, 3))
    if pw > 20:
        c.drawCircle(x0 + pw * 0.85, y0 + h * 0.55, 7, paint(YEL, a))


def mini_dial(ctx, cx, cy, R, n, a=1.0, t=0.0, pairs_k=1.0, title=True, size=1.0):
    """a flat n-mark dial with each number joined to its partner (a x b = 1 on this dial); numbers with no partner in
    red with a cross. pairs_k grows the arcs."""
    if a <= 0.003:
        return
    c = ctx.c
    c.drawCircle(cx, cy, R * 1.12, paint(INK0, 0.85 * a))
    c.drawCircle(cx, cy, R * 1.12, paint(DIM, 0.8 * a, 3))
    P = {k: (cx + R * math.cos(math.radians(-90 + 360 * k / n)), cy + R * math.sin(math.radians(-90 + 360 * k / n)))
         for k in range(n)}
    partner = {}
    for k in range(1, n):
        for m in range(1, n):
            if (k * m) % n == 1:
                partner[k] = m
    prime = all(k in partner for k in range(1, n))
    pk = smooth(clamp(pairs_k))
    for k, m in partner.items():
        if k < m:
            q0, q1 = P[k], P[m]
            mx, my = (q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2
            ex = (lerp(q0[0], q1[0], pk), lerp(q0[1], q1[1], pk))
            pth = skia.Path(); pth.moveTo(*q0)
            ctrl = (lerp(mx, cx, 0.45), lerp(my, cy, 0.45))
            pth.quadTo(lerp(q0[0], ctrl[0], pk), lerp(q0[1], ctrl[1], pk), *ex)
            ctx.g.drawPath(pth, paint(GREEN_OK, 0.6 * a, 8))
            c.drawPath(pth, paint(GREEN_OK, a, 4))
        elif k == m:
            q = P[k]
            ox, oy = (q[0] - cx) / R, (q[1] - cy) / R
            c.drawCircle(q[0] - ox * 0.22 * R, q[1] - oy * 0.22 * R, 0.13 * R * pk, paint(GREEN_OK, a, 4))
    for k in range(n):
        q = P[k]
        alone = k > 0 and k not in partner
        col = RED if alone and pairs_k > 0.5 else (DIM if k == 0 else WHITE)
        c.drawCircle(q[0], q[1], 0.17 * R * size, paint(INK0, a))
        c.drawCircle(q[0], q[1], 0.17 * R * size, paint(col, a, 3))
        text(ctx, str(k), q[0], q[1] + 0.07 * R * size, 0.2 * R * size, col, a, "c", "black")
    if title:
        text(ctx, f"{n} pads", cx, cy - R * 1.12 - 26, 0.3 * R, GREEN_OK if prime else RED, a, "c", "black")
    return prime


GREEN_OK = hx("#3DFF6E")


# ================================================================================================ chapter cards, end screen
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


def end_slots():
    return (150.0, 260.0, 870.0, 665.0), (1050.0, 260.0, 1770.0, 665.0)


def host(H_, x, ground, face=1.0, seed=2.3):
    return Pip(H_, x, ground, face, seed=seed)


def draw_pip(ctx, pip, t, a=1.0, hopper=None):
    """Pip with a contact shadow on the surface under him (the rig's own shadow stays on its first ground line)"""
    if a <= 0.003:
        return
    x, y = pip.root(t)
    gx, gy = hopper.ground(t) if hopper is not None else (x, pip.ground)
    lift = max(0.0, gy - y)
    k = clamp(1.0 - lift / (0.9 * pip.H))
    w = 0.16 * pip.H * (0.6 + 0.4 * k)
    ctx.c.drawOval(skia.Rect.MakeLTRB(gx - w, gy - 0.025 * pip.H, gx + w, gy + 0.02 * pip.H),
                   paint(INK0, 0.42 * a * k, blur=0.015 * pip.H))
    pip.draw(ctx.c, t, alpha=a, shadow=False)


def water_cover(ctx, x, y, w, a=1.0, t=0.0):
    """the pond's surface in front of whatever is sunk at (x, y): hides it below the waterline"""
    if a <= 0.003:
        return
    c = ctx.c
    sh = skia.GradientShader.MakeLinear([(x, y), (x, y + 260)], [skia.Color4f(*NAVY1, 1.0), skia.Color4f(*NAVY0, 1.0)])
    pth = skia.Path()
    pth.moveTo(x - w, y)
    for i in range(13):
        xx = x - w + 2 * w * i / 12
        pth.lineTo(xx, y + 4 * math.sin(2 * math.pi * (i / 4.0 + t * 1.4)))
    pth.lineTo(x + w, y + 260); pth.lineTo(x - w, y + 260); pth.close()
    c.drawPath(pth, skia.Paint(Shader=sh, AntiAlias=True, Alphaf=a))
    c.drawOval(skia.Rect.MakeXYWH(x - w * 0.6, y - 8, 1.2 * w, 16), paint(WATER_HI, 0.5 * a, 3))
