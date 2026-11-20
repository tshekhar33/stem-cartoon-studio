"""Night Blackboard kit for "The Trig Shortcut That Feels Like Cheating" (design/STORYBOARD.md).

The colour roles come from the cover so film and thumbnail match: radius yellow, cosine cyan, sine lime, tangent
amber, every cross and every break red, the circle neon cyan-white. Adds to the shared kit: a square-root node for
the formula engine, the trig table, the red X, the cheat line, the neon unit circle and its legs, the wall and
ladder, the ruler, hexagon tiles and Pip's red marker.
"""
import math

import skia

from film_base import *
import kit
import hk
from kit import paint, text, CREAM, hx
from hk import T, Row, Sup, Frac, Sp, Node, v, r, op, mdraw, mwidth

NAVY0, NAVY1 = hx("#0A1229"), hx("#15234A")
YEL, CYAN, LIME = hx("#FFE01B"), hx("#2EE6FF"), hx("#7CFF4F")
AMBER, RED, RING = hx("#FFB347"), hx("#FF2E55"), hx("#9AF3FF")
LILAC, WHITE, DIM = hx("#B39DFF"), hx("#F4F6FA"), hx("#8A9BBF")
INK = hx("#050815")

O = (960.0, 560.0)          # the unit circle's centre in the main shots
R = 300.0                   # one unit in px


# ================================================================================================ background
def bg(c, t):
    sh = skia.GradientShader.MakeRadial((W * 0.55, H * 0.45), W * 0.85,
                                        [skia.Color4f(*NAVY1, 1.0), skia.Color4f(*NAVY0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    p = paint(DIM, 0.045, 1.2)
    off = (t * 3.0) % 60
    for i in range(-1, 34):
        x = i * 60 + off
        c.drawLine(x, 0, x, H, p)
    for j in range(-1, 19):
        y = j * 60 + off * 0.5
        c.drawLine(0, y, W, y, p)


# ================================================================================================ maths nodes
class Sqrt(Node):
    """√ over a node, the bar spanning the radicand"""

    def __init__(self, inner, rgb=None, a=1.0):
        self.inner = inner if isinstance(inner, Node) else r(inner)
        self.rgb, self.a = rgb, a

    def size(self, S):
        iw, ia, idd = self.inner.size(S)
        return iw + 0.62 * S, ia + 0.16 * S, idd + 0.05 * S

    def draw(self, ctx, x, y, S, rgb, a):
        al = a * (self.a(ctx.t) if callable(self.a) else self.a)
        if al <= 0.003:
            return
        rgb = self.col(rgb)
        iw, ia, idd = self.inner.size(S)
        top = y - ia - 0.12 * S
        p = skia.Path()
        p.moveTo(x + 0.02 * S, y - 0.30 * S); p.lineTo(x + 0.13 * S, y - 0.36 * S)
        p.lineTo(x + 0.28 * S, y + 0.03 * S); p.lineTo(x + 0.47 * S, top); p.lineTo(x + 0.60 * S + iw, top)
        ctx.c.drawPath(p, paint(rgb, al, max(1.5, 0.055 * S)))
        self.inner.draw(ctx, x + 0.56 * S, y, S, rgb, al)


TH = T("\U0001D703", "lmm")             # math-italic theta


def th2():
    return Row(r("2"), TH)


def fn(name, arg=None, sq=False, rgb=None, a=1.0):
    nm = Sup(r(name), r("2")) if sq else r(name)
    return Row(nm, Sp(0.17), arg if arg is not None else TH, rgb=rgb, a=a)


def deg(n):
    return r(f"{n}°")


VAL = {"0": lambda: r("0"), "1": lambda: r("1"), "1/2": lambda: Frac(r("1"), r("2")),
       "√2/2": lambda: Frac(Sqrt("2"), r("2")), "√3/2": lambda: Frac(Sqrt("3"), r("2")),
       "√3/3": lambda: Frac(Sqrt("3"), r("3")), "√3": lambda: Sqrt("3"),
       "1/√3": lambda: Frac(r("1"), Sqrt("3")), "undef": lambda: T("undefined", "lmi")}
ANGLES = [0, 30, 45, 60, 90]
SIN = ["0", "1/2", "√2/2", "√3/2", "1"]
COS = ["1", "√3/2", "√2/2", "1/2", "0"]
TAN = ["0", "√3/3", "1", "√3", "undef"]


def root_over_2(n):
    return Frac(Sqrt(str(n)), r("2"))


# ================================================================================================ geometry
def pt(deg_, o=O, rad=R):
    a = math.radians(deg_)
    return (o[0] + rad * math.cos(a), o[1] - rad * math.sin(a))


def seg(ctx, p0, p1, rgb, a=1.0, w=8.0, glow=0.6, u=1.0):
    if a <= 0.003 or u <= 0:
        return
    q = (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u))
    ctx.c.drawLine(*p0, *q, paint(rgb, a, w))
    if glow:
        ctx.g.drawLine(*p0, *q, paint(rgb, glow * a, w * 2.4))


def dot(ctx, p, rgb, a=1.0, rad=10.0, glow=0.8):
    if a <= 0.003:
        return
    ctx.c.drawCircle(*p, rad, paint(rgb, a))
    if glow:
        ctx.g.drawCircle(*p, rad * 2.6, paint(rgb, glow * a))


def ncircle(ctx, o=O, rad=R, a=1.0, grow=1.0, start=0.0, rgb=RING, w=5.0):
    """the neon unit circle, drawn counter-clockwise from `start` degrees as grow goes 0 -> 1"""
    if a <= 0.003 or grow <= 0:
        return
    rect = skia.Rect.MakeLTRB(o[0] - rad, o[1] - rad, o[0] + rad, o[1] + rad)
    p = skia.Path()
    p.addArc(rect, -start, -360.0 * clamp(grow))
    ctx.c.drawPath(p, paint(rgb, a, w))
    ctx.g.drawPath(p, paint(hx("#2EC8FF"), 0.7 * a, w * 3.2))


def axes(ctx, o=O, rad=R, a=1.0, ext=1.3, labels=True, grow=1.0):
    if a <= 0.003:
        return
    c = ctx.c
    L = rad * ext * grow
    c.drawLine(o[0] - L, o[1], o[0] + L, o[1], paint(WHITE, 0.75 * a, 2.6))
    c.drawLine(o[0], o[1] + L * 0.95, o[0], o[1] - L, paint(WHITE, 0.75 * a, 2.6))
    for (x0, y0, x1, y1) in ((o[0] + L - 2, o[1], o[0] + L + 22, o[1]), (o[0], o[1] - L + 2, o[0], o[1] - L - 22)):
        kit.arrow(ctx, (x0, y0), (x1, y1), WHITE, 0.75 * a, 2.6, 16)
    if labels and grow > 0.95:
        mdraw(ctx, v("x"), o[0] + L + 40, o[1] + 12, 44, WHITE, 0.8 * a, "c")
        mdraw(ctx, v("y"), o[0] + 30, o[1] - L - 26, 44, WHITE, 0.8 * a, "c")


def arc_mark(ctx, o, r_, d0, d1, rgb, a=1.0, w=3.5):
    if a <= 0.003:
        return
    p = skia.Path()
    p.addArc(skia.Rect.MakeLTRB(o[0] - r_, o[1] - r_, o[0] + r_, o[1] + r_), -d0, -(d1 - d0))
    ctx.c.drawPath(p, paint(rgb, a, w))


def right_angle(ctx, corner, d1, d2, s, rgb, a=1.0):
    """a small square at `corner` between unit directions d1 and d2"""
    p = skia.Path()
    p.moveTo(corner[0] + d1[0] * s, corner[1] + d1[1] * s)
    p.lineTo(corner[0] + (d1[0] + d2[0]) * s, corner[1] + (d1[1] + d2[1]) * s)
    p.lineTo(corner[0] + d2[0] * s, corner[1] + d2[1] * s)
    ctx.c.drawPath(p, paint(rgb, a, 2.5))


def radius_arrow(ctx, o, p, a=1.0, label=True, u=1.0, size=40):
    if a <= 0.003 or u <= 0:
        return
    q = (lerp(o[0], p[0], u), lerp(o[1], p[1], u))
    kit.arrow(ctx, o, q, YEL, a, 7, 26, glow=0.5)
    if label and u > 0.95:
        ang = math.atan2(p[1] - o[1], p[0] - o[0])
        mx, my = (o[0] + p[0]) / 2, (o[1] + p[1]) / 2
        nx, ny = math.sin(ang), -math.cos(ang)
        side = -1 if p[0] >= o[0] else 1
        mdraw(ctx, Row(v("r"), op("="), r("1")), mx + side * nx * 46, my + side * ny * 46 + 12, size, YEL, a, "c")


def legs(ctx, o, p, a=1.0, cu=1.0, su=1.0, labels=True, size=40, rad=R):
    """the cosine shadow on the floor (cyan) and the sine height (lime) of the point p"""
    foot = (p[0], o[1])
    seg(ctx, o, foot, CYAN, a, 9, 0.6, cu)
    seg(ctx, foot, p, LIME, a, 9, 0.6, su)
    if labels:
        if cu > 0.95:
            below = 1 if p[1] <= o[1] else -1
            mdraw(ctx, fn("cos"), (o[0] + foot[0]) / 2, o[1] + below * 52 + (12 if below < 0 else 0), size, CYAN, a, "c")
        if su > 0.95 and abs(p[1] - o[1]) > 40:
            side = 1 if p[0] >= o[0] else -1
            mdraw(ctx, fn("sin"), p[0] + side * 22, (o[1] + p[1]) / 2 + 14, size, LIME, a, "l" if side > 0 else "r")


# ================================================================================================ the table, the X, the line
def table(ctx, x0, y0, w, h, a=1.0, col_a=(1.0, 1.0, 1.0), hl=None, ticks=None, size=44):
    """the trig table: θ | sin θ | cos θ | tan θ for 0..90°. hl: per-column highlight colours; ticks(i, j) -> 0..1"""
    if a <= 0.003:
        return []
    c = ctx.c
    cols = [0.19, 0.27, 0.27, 0.27]
    rh = h / 6
    xs = [x0]
    for f in cols:
        xs.append(xs[-1] + f * w)
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), paint(hx("#0A1022"), 0.6 * a))
    if hl:
        for j, rgb in enumerate(hl):
            if rgb is not None and rgb[1] > 0.003:
                c.drawRect(skia.Rect.MakeLTRB(xs[j + 1], y0, xs[j + 2], y0 + h), paint(rgb[0], 0.16 * rgb[1] * a))
    fr = paint(DIM, 0.6 * a, 1.8)
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), fr)
    for xv in xs[1:-1]:
        c.drawLine(xv, y0, xv, y0 + h, fr)
    for i in range(1, 6):
        c.drawLine(x0, y0 + i * rh, x0 + w, y0 + i * rh, fr)
    heads = [TH, fn("sin"), fn("cos"), fn("tan")]
    for j, nd in enumerate(heads):
        aa = a * (1.0 if j == 0 else col_a[j - 1])
        mdraw(ctx, nd, (xs[j] + xs[j + 1]) / 2, y0 + rh * 0.66, size * 0.86, WHITE, aa, "c")
    centres = []
    for i, ang in enumerate(ANGLES):
        cy = y0 + (i + 1) * rh + rh * 0.62
        mdraw(ctx, deg(ang), (xs[0] + xs[1]) / 2, cy, size * 0.86, WHITE, a, "c")
        row = []
        for j, vals in enumerate((SIN, COS, TAN)):
            cx = (xs[j + 1] + xs[j + 2]) / 2
            nd = VAL[vals[i]]()
            k = 0.62 if vals[i] == "undef" else 0.86
            yy = cy + (0.12 * size if isinstance(nd, Frac) else 0)
            mdraw(ctx, nd, cx, yy, size * k, WHITE, a * col_a[j], "c")
            row.append((cx, cy - 0.2 * size))
            if ticks:
                u = ticks(i, j)
                if u > 0:
                    tick(ctx, cx + 0.42 * (xs[j + 2] - xs[j + 1]), cy - 0.25 * size, u, (LIME, CYAN, AMBER)[j], a)
        centres.append(row)
    return centres


def tick(ctx, x, y, u, rgb, a=1.0, s=22):
    p = skia.Path()
    pts = [(x - s * 0.55, y), (x - s * 0.15, y + s * 0.42), (x + s * 0.65, y - s * 0.55)]
    L1 = math.dist(pts[0], pts[1]); L2 = math.dist(pts[1], pts[2])
    d = u * (L1 + L2)
    p.moveTo(*pts[0])
    if d <= L1:
        p.lineTo(lerp(pts[0][0], pts[1][0], d / L1), lerp(pts[0][1], pts[1][1], d / L1))
    else:
        p.lineTo(*pts[1]); k = (d - L1) / L2
        p.lineTo(lerp(pts[1][0], pts[2][0], k), lerp(pts[1][1], pts[2][1], k))
    ctx.c.drawPath(p, paint(rgb, a, 5))
    ctx.g.drawPath(p, paint(rgb, 0.6 * a, 10))


def red_x(ctx, x0, y0, x1, y1, u, a=1.0, w=56.0):
    """the cover's red X, drawn stroke by stroke as u goes 0 -> 1"""
    if a <= 0.003 or u <= 0:
        return
    for k, (ax, ay, bx, by) in enumerate(((x0, y0, x1, y1), (x0, y1, x1, y0))):
        uu = clamp(u * 2 - k)
        if uu <= 0:
            continue
        qx, qy = lerp(ax, bx, uu), lerp(ay, by, uu)
        ctx.c.drawLine(ax, ay, qx, qy, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*INK, a), StrokeWidth=w + 12,
                                                    Style=skia.Paint.kStroke_Style))
        ctx.c.drawLine(ax, ay, qx, qy, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*RED, a), StrokeWidth=w,
                                                    Style=skia.Paint.kStroke_Style))


def headline(ctx, parts, x, y, size, a=1.0):
    """the cover's heavy headline (Inter Black, condensed, dark outline)"""
    if a <= 0.003:
        return
    tf = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf")
    f = skia.Font(tf, size)
    f.setScaleX(0.82); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True)
    for s, rgb in parts:
        ctx.c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*INK, a), StrokeWidth=size * 0.12,
                                                 Style=skia.Paint.kStroke_Style, StrokeJoin=skia.Paint.kRound_Join))
        ctx.c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*rgb, a)))
        x += f.measureText(s) + size * 0.22


def cheat_line(ctx, xs, y_ang, y_num, t, a, roots_t, bar_t, size=78, rgb=LIME, ang_t=None, ang_x=None,
               vals=None, val_u=0.0):
    """the one line: angles over √0 … √4, a long bar, and 2. roots_t: appearance time of each root.
    vals: simplified values drawn in place of the roots as val_u goes 0 -> 1."""
    if a <= 0.003:
        return
    for i, x in enumerate(xs):
        aa = a * (1.0 if ang_t is None else appear(t, ang_t[i]))
        xa = x if ang_x is None else ang_x[i]
        mdraw(ctx, deg(ANGLES[i]), xa, y_ang, size * 0.72, WHITE, 0.85 * aa, "c")
        ra = a * (appear(t, roots_t[i]) if roots_t else 1.0)
        if ra > 0:
            sc = 1.0 + 0.25 * (1 - smooth(clamp((t - roots_t[i]) / 0.3))) if roots_t else 1.0
            if vals is None or val_u < 1:
                mdraw(ctx, Sqrt(str(i)), x, y_num, size * sc, rgb, ra * (1 - val_u), "c")
            if vals is not None and val_u > 0:
                mdraw(ctx, VAL[vals[i]](), x, y_num + 0.15 * size, size * 0.9, rgb, ra * val_u, "c")
    ba = a * (smooth(clamp((t - bar_t) / 0.35)) if bar_t is not None else 1.0)
    if ba > 0 and (vals is None or val_u < 1):
        L0, L1 = xs[0] - 0.6 * size, xs[-1] + 0.6 * size
        u = smoother(clamp((t - bar_t) / 0.5)) if bar_t is not None else 1.0
        seg(ctx, (L0, y_num + 0.32 * size), (lerp(L0, L1, u), y_num + 0.32 * size), rgb, ba * (1 - val_u), 5, 0.5)
        mdraw(ctx, r("2"), (xs[0] + xs[-1]) / 2, y_num + 1.25 * size, size, rgb, ba * (1 - val_u) * smooth(clamp(u * 2 - 1)), "c")


# ================================================================================================ props
def wall(ctx, x, y_top, y_bot, a=1.0, rungs=True):
    """the tangent wall: an upright line touching the circle, a ladder on its right"""
    if a <= 0.003:
        return
    c = ctx.c
    c.drawLine(x, y_top, x, y_bot, paint(AMBER, a, 6))
    ctx.g.drawLine(x, y_top, x, y_bot, paint(AMBER, 0.35 * a, 14))
    if rungs:
        c.drawLine(x + 46, y_top, x + 46, y_bot, paint(CREAM, 0.45 * a, 3))
        y = y_bot
        while y > y_top:
            c.drawLine(x + 3, y, x + 46, y, paint(CREAM, 0.35 * a, 3))
            y -= 34


def ruler(ctx, x0, x1, y, n, a=1.0, u=1.0, rgb=CREAM):
    """the floor as a ruler of n equal steps"""
    if a <= 0.003 or u <= 0:
        return
    c = ctx.c
    xe = lerp(x0, x1, u)
    c.drawRect(skia.Rect.MakeLTRB(x0, y - 6, xe, y + 18), paint(hx("#2A3A5E"), 0.9 * a))
    c.drawRect(skia.Rect.MakeLTRB(x0, y - 6, xe, y + 18), paint(rgb, 0.7 * a, 2))
    for k in range(n * 4 + 1):
        xx = x0 + (x1 - x0) * k / (n * 4)
        if xx > xe + 1:
            break
        hgt = 22 if k % 4 == 0 else 10
        c.drawLine(xx, y - 6, xx, y - 6 + hgt, paint(rgb, 0.8 * a, 2.5 if k % 4 == 0 else 1.5))


def tri(ctx, pts, rgb, a=1.0, fill=0.22, w=3.0):
    if a <= 0.003:
        return
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    ctx.c.drawPath(p, paint(rgb, fill * a))
    ctx.c.drawPath(p, paint(rgb, a, w))


def marker(ctx, hand, a=1.0, ang=-0.6, cap=True):
    """Pip's red marker in his hand"""
    if a <= 0.003:
        return
    x, y = hand
    dx, dy = math.cos(ang), math.sin(ang)
    ctx.c.drawLine(x - dx * 10, y - dy * 10, x + dx * 34, y + dy * 34, paint(RED, a, 11))
    ctx.c.drawLine(x - dx * 10, y - dy * 10, x - dx * 22, y - dy * 22, paint(WHITE, a, 11 if cap else 6))


def label(ctx, node, x, y, size, rgb, t, t0, a=1.0, align="c", dur=0.35):
    """a maths label that pops in at t0"""
    if t < t0:
        return
    sc, al = kit.pop(t, t0, dur)
    mdraw(ctx, node, x, y, size * sc, rgb, a * al, align)


def word(ctx, s, x, y, size, rgb, t, t0, a=1.0, align="c", key="disp_sb"):
    if t < t0:
        return
    sc, al = kit.pop(t, t0)
    text(ctx, s, x, y, size * sc, rgb, a * al, align, key)


def gondola(ctx, p, a=1.0, back=True):
    """the cabin hanging from the moving point p (callback to the three-slopes wheel)"""
    import fair
    if back:
        return fair.gondola_back(ctx, p[0], p[1], a)
    fair.gondola_front(ctx, p[0], p[1], a)
