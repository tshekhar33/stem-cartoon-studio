"""Dusk Railway kit for "What Is Calculus, Really?": palette, type, the railway world (sky, catenary, rails,
platform, EMU, speedometer, odometer), and the maths layer (plots, tables, strips, magnifier).
The world and the maths share one cream line language so one can turn into the other (design/VISUAL-BIBLE.md)."""
import math
import random

import skia

from mograph import typo
from mograph.ease import clamp, lerp, smooth, smoother, out_cubic, out_back
from mograph.stickrig3 import Actor3, POSES

typo.FONT_FILES.update({
    "disp_l": "/usr/share/fonts/opentype/inter/InterDisplay-Light.otf",
    "disp_m": "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf",
    "disp_sb": "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf",
    "serif_i": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSerif-Italic.ttf",
    "serif_mi": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSerif-MediumItalic.ttf",
    "num": "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf",
})


def hx(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


NAVY_T, NAVY, NAVY_D = hx("#0E1A2C"), hx("#16243A"), hx("#0B1422")
CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE = (hx("#F7F3E8"), hx("#18A6A6"), hx("#56B881"), hx("#F4C542"),
                                           hx("#EF6A67"), hx("#5B6B82"))
PIP, COACH, SEPIA, INK = hx("#FF9E69"), hx("#1C2A44"), hx("#C9B48A"), hx("#06101F")
W, H = 1920.0, 1080.0
RAIL_Y, ROOF_Y, WIRE_Y = 700.0, 336.0, 268.0


# ------------------------------------------------------------------ paint and type
def paint(rgb, a=1.0, stroke=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(rgb[0], rgb[1], rgb[2], clamp(a)))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def text(ctx, s, x, y, size, rgb, a=1.0, align="l", key="disp_m", glow=0.0, tracking=0.0):
    if a <= 0.003:
        return (x, x)
    return typo.draw_text(ctx, s, x, y, key, size, rgb, a, align, tracking=tracking, glow=glow, reg=False)


def width(s, size, key="disp_m"):
    return typo.width(s, key, size)


def runs(ctx, parts, x, y, size, a=1.0, align="l", glow=0.0):
    """[(string, rgb, key)] drawn side by side; align applies to the whole run."""
    tot = sum(typo.width(s, k, size) for s, _, k in parts)
    x0 = x - (tot if align == "r" else tot / 2 if align == "c" else 0)
    for s, rgb, k in parts:
        text(ctx, s, x0, y, size, rgb, a, "l", k, glow)
        x0 += typo.width(s, k, size)
    return x0


def card(ctx, x, y, w, h, a=1.0, border=CREAM, fill=NAVY_D, r=18):
    if a <= 0.003:
        return
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    ctx.c.drawRRect(rr, paint(fill, 0.86 * a))
    ctx.c.drawRRect(rr, paint(border, 0.28 * a, 1.6))


def underline(ctx, x0, x1, y, a, rgb=YELLOW):
    if a <= 0.003:
        return
    xm = lerp(x0, x1, smoother(a))
    ctx.c.drawLine(x0, y, xm, y, paint(rgb, 1.0, 5))
    ctx.g.drawLine(x0, y, xm, y, paint(rgb, 0.7, 6))


def saturation_filter(s):
    lr, lg, lb = 0.2126, 0.7152, 0.0722
    m = [lr * (1 - s) + s, lg * (1 - s), lb * (1 - s), 0, 0,
         lr * (1 - s), lg * (1 - s) + s, lb * (1 - s), 0, 0,
         lr * (1 - s), lg * (1 - s), lb * (1 - s) + s, 0, 0.02 * (1 - s),
         0, 0, 0, 1, 0]
    return skia.ColorFilters.Matrix(m)


# ------------------------------------------------------------------ backgrounds
_STARS = [(random.Random(i).random() * W, random.Random(i + 999).random() * 560, 0.5 + random.Random(i + 77).random() * 1.4,
           random.Random(i + 5).random()) for i in range(190)]


def sky(c, horizon=720.0, glow=0.13, stars=1.0, t=0.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, horizon + 40)], [skia.Color4f(*NAVY_T, 1), skia.Color4f(*NAVY, 1)])
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), skia.Paint(Shader=sh))
    if glow > 0:
        g = skia.GradientShader.MakeLinear([(0, horizon - 160), (0, horizon)],
                                           [skia.Color4f(*TEAL, 0.0), skia.Color4f(*TEAL, glow)])
        c.drawRect(skia.Rect(-400, horizon - 160, W + 400, horizon), skia.Paint(Shader=g))
    if stars > 0:
        for i, (x, y, r, b) in enumerate(_STARS):
            tw = 0.75 + 0.25 * math.sin(t * (0.6 + b) + i)
            c.drawCircle(x, y, r, paint(CREAM, stars * tw * (0.12 + 0.45 * b * (1 - y / 620))))


def maths_floor(c, y=900.0, a=1.0):
    """The lit floor the maths stands on (a soft cream glow, no hard edge)."""
    c.drawOval(skia.Rect.MakeLTRB(120, y - 40, W - 120, y + 60), paint(CREAM, 0.035 * a, blur=40))


# ------------------------------------------------------------------ railway world
MASTS = [130 + 560 * i for i in range(-1, 6)]


def catenary(c, ox=0.0, a=1.0):
    xs = [x + ox for x in MASTS]
    for x in xs:
        c.drawLine(x, 150, x, RAIL_Y - 4, paint(CREAM, 0.28 * a, 5))
        c.drawLine(x, 196, x + 80, 196, paint(CREAM, 0.25 * a, 3))
        c.drawLine(x, 196, x + 80, WIRE_Y, paint(CREAM, 0.2 * a, 2))
    c.drawLine(-400, WIRE_Y, W + 400, WIRE_Y, paint(CREAM, 0.45 * a, 2))
    msg = skia.Path()
    msg.moveTo(xs[0], 196)
    for p, q in zip(xs[:-1], xs[1:]):
        msg.quadTo((p + q) / 2, 246, q, 196)
    c.drawPath(msg, paint(CREAM, 0.30 * a, 1.6))
    for p, q in zip(xs[:-1], xs[1:]):
        for k in range(1, 6):
            x = p + (q - p) * k / 6
            uu = k / 6
            c.drawLine(x, 196 + 100 * uu * (1 - uu), x, WIRE_Y, paint(CREAM, 0.18 * a, 1.0))


def rails(c, ox=0.0, a=1.0, y=RAIL_Y):
    c.drawLine(-400, y, W + 400, y, paint(CREAM, 0.55 * a, 3))
    c.drawLine(-400, y + 12, W + 400, y + 12, paint(CREAM, 0.35 * a, 2))
    off = ox % 52
    for k in range(-2, 42):
        x = k * 52 + off
        c.drawLine(x, y + 4, x + 16, y + 16, paint(CREAM, 0.12 * a, 4))


def platform(c, a=1.0, top=760.0, edge_line=True):
    sh = skia.GradientShader.MakeLinear([(0, top), (0, H)], [skia.Color4f(*hx("#1B2B44"), a), skia.Color4f(*NAVY_D, a)])
    c.drawRect(skia.Rect(-400, top, W + 400, H + 400), skia.Paint(Shader=sh))
    c.drawLine(-400, top, W + 400, top, paint(CREAM, 0.7 * a, 3))
    if edge_line:
        c.drawLine(-400, top + 16, W + 400, top + 16, paint(YELLOW, 0.85 * a, 6))
    for k in range(-6, 28):
        x = 80 * k
        c.drawLine(x, top + 30, x * 1.25 - 240, H, paint(CREAM, 0.05 * a, 1.2))
    for y in (top + 80, top + 145, top + 230):
        c.drawLine(-400, y, W + 400, y, paint(CREAM, 0.04 * a, 1.2))


def km_post(ctx, x, label="12", a=1.0, top=760.0):
    c = ctx.c
    c.drawLine(x, top, x, top - 120, paint(CREAM, 0.8 * a, 5))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 34, top - 180, 68, 64), 8, 8)
    c.drawRRect(r, paint(CREAM, 0.95 * a))
    text(ctx, label, x, top - 133, 36, NAVY, a, "c", "disp_b")


def coach(c, x0, x1, cab_right, a=1.0, roof=ROOF_Y, rail=RAIL_Y):
    if cab_right:
        p = skia.Path()
        p.moveTo(x0 + 14, roof); p.lineTo(x1 - 120, roof)
        p.quadTo(x1 - 30, roof + 8, x1 - 8, roof + 110)
        p.lineTo(x1, rail - 50); p.quadTo(x1, rail - 26, x1 - 26, rail - 26)
        p.lineTo(x0 + 14, rail - 26); p.lineTo(x0, rail - 40); p.lineTo(x0, roof + 14); p.close()
        c.drawPath(p, paint(COACH, a)); c.drawPath(p, paint(CREAM, 0.75 * a, 2.5))
        win = skia.Path()
        win.moveTo(x1 - 175, roof + 40); win.lineTo(x1 - 70, roof + 40); win.lineTo(x1 - 26, roof + 140)
        win.lineTo(x1 - 175, roof + 140); win.close()
        c.drawPath(win, paint(YELLOW, 0.22 * a)); c.drawPath(win, paint(CREAM, 0.6 * a, 2))
    else:
        body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, roof, x1, rail - 26), 18, 18)
        c.drawRRect(body, paint(COACH, a)); c.drawRRect(body, paint(CREAM, 0.75 * a, 2.5))
    n = 10
    for k in range(n):
        wx = x0 + 70 + k * (x1 - x0 - 240) / (n - 1)
        if cab_right and wx > x1 - 230:
            continue
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(wx, roof + 60, 78, 74), 9, 9)
        c.drawRRect(r, paint(YELLOW, 0.20 * a)); c.drawRRect(r, paint(CREAM, 0.45 * a, 1.6))
    for dx in (0.28, 0.72):
        dxp = x0 + (x1 - x0) * dx
        c.drawRect(skia.Rect.MakeXYWH(dxp - 26, roof + 30, 52, rail - 26 - roof - 34), paint(CREAM, 0.35 * a, 1.6))
    c.drawLine(x0 + 8, roof + 205, x1 - (30 if cab_right else 8), roof + 205, paint(TEAL, 0.9 * a, 7))
    for bx in (x0 + 120, x1 - 150):
        for wx in (bx - 34, bx + 34):
            c.drawCircle(wx, rail - 18, 16, paint(NAVY_D, a)); c.drawCircle(wx, rail - 18, 16, paint(CREAM, 0.6 * a, 2))


def train(ctx, xf, a=1.0, coaches=3):
    """EMU running to the right with its nose at xf. Returns the pantograph x."""
    c = ctx.c
    L, gap = 1250.0, 18.0
    for i in range(coaches):
        x1 = xf - i * (L + gap)
        if x1 < -200 or x1 - L > W + 200:
            continue
        coach(c, x1 - L, x1, i == 0, a)
    px = xf - 520
    c.drawLine(px - 40, ROOF_Y, px, WIRE_Y + 6, paint(CREAM, 0.8 * a, 3))
    c.drawLine(px + 40, ROOF_Y, px, WIRE_Y + 6, paint(CREAM, 0.8 * a, 3))
    c.drawLine(px - 34, WIRE_Y + 4, px + 34, WIRE_Y + 4, paint(CREAM, 0.9 * a, 4))
    hl = (xf - 8, ROOF_Y + 240)
    c.drawCircle(*hl, 9, paint(CREAM, a))
    ctx.g.drawCircle(*hl, 26, paint(YELLOW, 0.9 * a))
    return px


def sparks(ctx, t_world, xf_of, a=1.0, every=0.045, since=0.2):
    for k in range(int(t_world / every) - 14, int(t_world / every) + 1):
        tb = k * every
        age = t_world - tb
        if age < 0 or age > 0.6 or tb < since:
            continue
        rnd = random.Random(k * 7919)
        x0 = xf_of(tb) - 520 + rnd.uniform(-10, 10)
        vx, vy = rnd.uniform(-160, 40) - 60, rnd.uniform(-220, -40)
        x = x0 + vx * age
        y = WIRE_Y + vy * age + 450 * age * age
        al = (1 - age / 0.6) * a
        ctx.c.drawCircle(x, y, 2.4, paint(YELLOW, al))
        ctx.g.drawCircle(x, y, 6, paint(YELLOW, 0.7 * al))


def dial(ctx, cx, cy, r, kmh, a=1.0, label=True, vmax=120.0, needle=True):
    """Speedometer: 0-vmax over 260 degrees, teal arc, yellow needle, digital readout."""
    if a <= 0.003:
        return
    c, g = ctx.c, ctx.g
    sz = r / 108.0
    c.drawCircle(cx, cy, r + 6 * sz, paint(NAVY_D, 0.92 * a))
    c.drawCircle(cx, cy, r, paint(CREAM, 0.9 * a, 3 * sz))
    a0, a1 = math.radians(140), math.radians(400)
    for k in range(13):
        an = a0 + (a1 - a0) * k / 12
        r_in = r - (22 if k % 3 == 0 else 13) * sz
        c.drawLine(cx + r_in * math.cos(an), cy + r_in * math.sin(an), cx + (r - 6 * sz) * math.cos(an),
                   cy + (r - 6 * sz) * math.sin(an), paint(CREAM, 0.85 * a, (3 if k % 3 == 0 else 2) * sz))
    arc = skia.Path()
    arc.addArc(skia.Rect(cx - r + 14 * sz, cy - r + 14 * sz, cx + r - 14 * sz, cy + r - 14 * sz), math.degrees(a0),
               math.degrees(a1 - a0))
    c.drawPath(arc, paint(TEAL, 0.35 * a, 6 * sz))
    an = a0 + (a1 - a0) * clamp(kmh / vmax, 0, 1.05)
    tip = (cx + (r - 26 * sz) * math.cos(an), cy + (r - 26 * sz) * math.sin(an))
    if needle:
        c.drawLine(cx, cy, *tip, paint(YELLOW, a, 6 * sz))
        g.drawLine(cx, cy, *tip, paint(YELLOW, 0.7 * a, 8 * sz))
    c.drawCircle(cx, cy, 12 * sz, paint(CREAM, a))
    if label:
        text(ctx, f"{kmh:0.0f}", cx, cy + 52 * sz, 38 * sz, YELLOW, a, "c", "disp_b", glow=0.5)
        text(ctx, "km/h", cx, cy + 76 * sz, 19 * sz, CREAM, 0.7 * a, "c")


def odometer(ctx, x, y, metres, a=1.0, size=44, digits=5, label="m", roll=True):
    """Rolling-digit odometer centred at x; the last digit rolls continuously."""
    if a <= 0.003:
        return
    c = ctx.c
    cw = size * 0.78
    w = cw * digits + 24
    box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.95, w, size * 1.35), 10, 10)
    c.drawRRect(box, paint(NAVY_D, 0.95 * a)); c.drawRRect(box, paint(GREEN, 0.75 * a, 2))
    v = max(0.0, metres)
    c.save()
    c.clipRRect(box, skia.ClipOp.kIntersect, True)
    for i in range(digits):
        place = 10 ** (digits - 1 - i)
        dval = (v / place) % 10
        base = math.floor(dval)
        frac = dval - base if (i == digits - 1 and roll) else 0.0
        if i < digits - 1 and roll:                       # carry: roll the higher digit near the wrap
            low = (v % place) / place
            frac = clamp((low - 0.97) / 0.03) if low > 0.97 else 0.0
        cxp = x - w / 2 + 12 + cw * (i + 0.5)
        for k, dy in ((0, 0.0), (1, 1.0)):
            dig = int(base + k) % 10
            yy = y - (frac - dy) * size * 1.2 + (0 if k == 0 else 0)
            yy = y - frac * size * 1.2 + dy * size * 1.2
            text(ctx, str(dig), cxp, yy, size, CREAM if i < digits - 1 else GREEN, a, "c", "num")
    c.restore()
    text(ctx, label, x + w / 2 + 12, y, size * 0.55, CREAM, 0.75 * a)


# ------------------------------------------------------------------ the maths layer
class Plot:
    """Maps data (x right, y up) to the screen. Origin (ox, oy) in px; w, h the axis lengths in px."""

    def __init__(self, ox, oy, w, h, xmax, ymax, xmin=0.0, ymin=0.0):
        self.ox, self.oy, self.w, self.h = ox, oy, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax

    def X(self, x):
        return self.ox + (x - self.xmin) / (self.xmax - self.xmin) * self.w

    def Y(self, y):
        return self.oy - (y - self.ymin) / (self.ymax - self.ymin) * self.h

    def P(self, x, y):
        return (self.X(x), self.Y(y))

    def axes(self, ctx, a=1.0, xlabel="", ylabel="", xticks=(), yticks=(), grow=1.0, rgb=CREAM, fmt=str):
        if a <= 0.003:
            return
        c = ctx.c
        gx = self.ox + (self.w + 30) * smoother(grow)
        gy = self.oy - (self.h + 30) * smoother(grow)
        c.drawLine(self.ox - 10, self.oy, gx, self.oy, paint(rgb, 0.75 * a, 2.5))
        c.drawLine(self.ox, self.oy + 10, self.ox, gy, paint(rgb, 0.75 * a, 2.5))
        if grow > 0.98:
            for (x0, y0, dx, dy) in ((gx, self.oy, -12, -7), (gx, self.oy, -12, 7)):
                c.drawLine(x0, y0, x0 + dx, y0 + dy, paint(rgb, 0.75 * a, 2.5))
            for (x0, y0, dx, dy) in ((self.ox, gy, -7, 12), (self.ox, gy, 7, 12)):
                c.drawLine(x0, y0, x0 + dx, y0 + dy, paint(rgb, 0.75 * a, 2.5))
        for v in xticks:
            x = self.X(v)
            if x <= gx:
                c.drawLine(x, self.oy, x, self.oy + 10, paint(rgb, 0.6 * a, 2))
                text(ctx, fmt(v), x, self.oy + 42, 26, rgb, 0.7 * a, "c")
        for v in yticks:
            y = self.Y(v)
            if y >= gy:
                c.drawLine(self.ox - 10, y, self.ox, y, paint(rgb, 0.6 * a, 2))
                text(ctx, fmt(v), self.ox - 18, y + 9, 26, rgb, 0.7 * a, "r")
        if xlabel:
            text(ctx, xlabel, self.ox + self.w + 30, self.oy + 42, 28, rgb, 0.85 * a * smoother(grow), "r", "disp_m")
        if ylabel:
            text(ctx, ylabel, self.ox + 16, self.oy - self.h - 22, 28, rgb, 0.85 * a * smoother(grow), "l", "disp_m")

    def path(self, f, x0, x1, n=220):
        p = skia.Path()
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            q = self.P(x, f(x))
            (p.moveTo if i == 0 else p.lineTo)(*q)
        return p

    def curve(self, ctx, f, x0, x1, rgb=CREAM, a=1.0, width=4.5, glow=0.0, n=220):
        if a <= 0.003 or x1 <= x0:
            return
        p = self.path(f, x0, x1, n)
        ctx.c.drawPath(p, paint(rgb, a, width))
        if glow > 0:
            ctx.g.drawPath(p, paint(rgb, glow * a, width + 2))

    def area(self, ctx, f, x0, x1, rgb=GREEN, a=0.45, n=220):
        if a <= 0.003 or x1 <= x0:
            return
        p = self.path(f, x0, x1, n)
        p.lineTo(self.X(x1), self.Y(0)); p.lineTo(self.X(x0), self.Y(0)); p.close()
        ctx.c.drawPath(p, paint(rgb, a))

    def line(self, ctx, p0, p1, rgb, a=1.0, width=4, extend=0.0, glow=0.0):
        """Line through data points p0, p1, extended by `extend` (fraction of their distance) each way."""
        if a <= 0.003:
            return
        (x0, y0), (x1, y1) = self.P(*p0), self.P(*p1)
        dx, dy = x1 - x0, y1 - y0
        q0 = (x0 - dx * extend, y0 - dy * extend)
        q1 = (x1 + dx * extend, y1 + dy * extend)
        ctx.c.drawLine(*q0, *q1, paint(rgb, a, width))
        if glow:
            ctx.g.drawLine(*q0, *q1, paint(rgb, glow * a, width + 2))

    def dot(self, ctx, x, y, rgb=YELLOW, a=1.0, r=8, glow=0.6):
        if a <= 0.003:
            return
        q = self.P(x, y)
        ctx.c.drawCircle(*q, r, paint(rgb, a))
        if glow:
            ctx.g.drawCircle(*q, r * 1.8, paint(rgb, glow * a))

    def strips(self, ctx, f, x0, x1, n, side="left", rgb=GREEN, a=0.55, edge=CREAM, edge_a=0.5, upto=None, fill=True):
        """n strips on [x0, x1]; height from f at the left or right edge. upto (0..n, float) reveals progressively."""
        if a <= 0.003:
            return
        w = (x1 - x0) / n
        m = n if upto is None else upto
        for k in range(n):
            vis_k = clamp(m - k)
            if vis_k <= 0:
                break
            xa = x0 + k * w
            hgt = f(xa if side == "left" else xa + w)
            top = self.Y(hgt * smoother(vis_k))
            r = skia.Rect.MakeLTRB(self.X(xa), top, self.X(xa + w), self.oy)
            if fill:
                ctx.c.drawRect(r, paint(rgb, a))
            if edge_a > 0 and n <= 60:
                ctx.c.drawRect(r, paint(edge, edge_a * a / max(a, 1e-3) * clamp(a * 2), 1.6 if n < 30 else 1.0))


def magnifier(ctx, cx, cy, r, a, content, ring_rgb=TEAL):
    """Draw content(c, g) clipped to a circle of radius r at (cx, cy), with a ring and a soft vignette."""
    if a <= 0.003:
        return
    c = ctx.c
    clip = skia.Path(); clip.addCircle(cx, cy, r)
    c.save()
    c.clipPath(clip, skia.ClipOp.kIntersect, True)
    c.drawCircle(cx, cy, r, paint(NAVY_D, 0.94 * a))
    c.saveLayerAlpha(None, int(255 * a))
    content(ctx)
    c.restore()
    v = skia.GradientShader.MakeRadial((cx, cy), r, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.45 * a)], [0.7, 1])
    c.drawCircle(cx, cy, r, skia.Paint(Shader=v))
    c.restore()
    c.drawCircle(cx, cy, r, paint(ring_rgb, 0.95 * a, 5))
    ctx.g.drawCircle(cx, cy, r, paint(ring_rgb, 0.5 * a, 6))


def arrow(ctx, p0, p1, rgb, a=1.0, width=4, head=16, glow=0.0, bend=0.0):
    if a <= 0.003:
        return
    c = ctx.c
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ctrl = (mx - dy * bend, my + dx * bend)
    path = skia.Path(); path.moveTo(*p0); path.quadTo(*ctrl, *p1)
    c.drawPath(path, paint(rgb, a, width))
    if glow:
        ctx.g.drawPath(path, paint(rgb, glow * a, width + 2))
    ang = math.atan2(p1[1] - ctrl[1], p1[0] - ctrl[0])
    for s in (1, -1):
        c.drawLine(p1[0], p1[1], p1[0] - head * math.cos(ang + s * 0.45), p1[1] - head * math.sin(ang + s * 0.45),
                   paint(rgb, a, width))


def make_pip(H_=230.0, x=900.0, ground=935.0, face=1.0):
    return Actor3(H=H_, x=x, ground=ground, face=face, color=PIP, cap=True)


# ------------------------------------------------------------------ camera and layers (both canvases)
class cam:
    """Map world point (fx, fy) to screen (sx, sy) at zoom z, on the main and glow canvases."""

    def __init__(self, ctx, fx=W / 2, fy=H / 2, sx=W / 2, sy=H / 2, z=1.0):
        self.ctx, self.a = ctx, (fx, fy, sx, sy, z)

    def __enter__(self):
        fx, fy, sx, sy, z = self.a
        for cv in (self.ctx.c, self.ctx.g):
            cv.save(); cv.translate(sx, sy); cv.scale(z, z); cv.translate(-fx, -fy)
        return self

    def __exit__(self, *e):
        self.ctx.c.restore(); self.ctx.g.restore()


class layer:
    """Group alpha and/or a colour filter over both canvases."""

    def __init__(self, ctx, a=1.0, cf=None):
        self.ctx, self.alpha, self.cf = ctx, clamp(a), cf
        self.on = self.alpha < 0.999 or cf is not None

    def __enter__(self):
        if self.on:
            p = skia.Paint(); p.setAlphaf(self.alpha)
            if self.cf is not None:
                p.setColorFilter(self.cf)
            self.ctx.c.saveLayer(None, p)
            pg = skia.Paint(); pg.setAlphaf(self.alpha)
            if self.cf is not None:
                pg.setColorFilter(self.cf)
            self.ctx.g.saveLayer(None, pg)
        return self

    def __exit__(self, *e):
        if self.on:
            self.ctx.c.restore(); self.ctx.g.restore()


def label(ctx, s, x, y, t, t0, size, rgb=CREAM, key="disp_m", align="l", a=1.0, glow=0.0, dur=0.35):
    """Text that rises 14 px into place from t0."""
    k = smooth(clamp((t - t0) / dur))
    if k <= 0 or a <= 0.003:
        return (x, x)
    return text(ctx, s, x, y + 14 * (1 - k), size, rgb, a * k, align, key, glow)


def pop(t, t0, dur=0.32):
    """(scale, alpha) for a pop-in with a small overshoot."""
    u = clamp((t - t0) / dur)
    return (0.6 + 0.4 * out_back(u), smooth(clamp(u * 1.6)))


def ring(ctx, x, y, t, t0, rgb=YELLOW, r0=20, r1=260, dur=0.9, w=5):
    """An expanding ripple ring that starts at t0."""
    u = (t - t0) / dur
    if 0 <= u <= 1:
        r = lerp(r0, r1, out_cubic(u)); al = (1 - u) ** 1.5
        ctx.c.drawCircle(x, y, r, paint(rgb, 0.9 * al, w))
        ctx.g.drawCircle(x, y, r, paint(rgb, 0.6 * al, w + 2))


def dashed(c, x0, y0, x1, y1, rgb, a=1.0, w=2.5, on=10, off=10):
    p = paint(rgb, a, w); p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawLine(x0, y0, x1, y1, p)


# ------------------------------------------------------------------ the two dials
def odo_dial(ctx, cx, cy, r, metres, a=1.0, label_txt="odometer", digits=5, blank=False, roll=True):
    """Odometer as a round instrument matching the speedometer: green bezel, rolling digits."""
    if a <= 0.003:
        return
    c = ctx.c
    sz = r / 108.0
    c.drawCircle(cx, cy, r + 6 * sz, paint(NAVY_D, 0.92 * a))
    c.drawCircle(cx, cy, r, paint(CREAM, 0.9 * a, 3 * sz))
    c.drawCircle(cx, cy, r - 14 * sz, paint(GREEN, 0.35 * a, 6 * sz))
    for k in range(24):
        an = 2 * math.pi * k / 24
        c.drawLine(cx + (r - 8 * sz) * math.cos(an), cy + (r - 8 * sz) * math.sin(an),
                   cx + (r - 18 * sz) * math.cos(an), cy + (r - 18 * sz) * math.sin(an), paint(CREAM, 0.35 * a, 1.5 * sz))
    if blank:
        cw = 30 * sz * 0.78
        w = cw * digits + 24 * sz
        box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - w / 2, cy - 28 * sz, w, 40 * sz), 8 * sz, 8 * sz)
        c.drawRRect(box, paint(NAVY_D, 0.95 * a)); c.drawRRect(box, paint(GREEN, 0.75 * a, 2 * sz))
        text(ctx, "? ? ? ? ?", cx, cy + 3 * sz, 28 * sz, GREEN, a, "c", "num")
    else:
        odometer(ctx, cx - 8 * sz, cy + 3 * sz, metres, a, size=30 * sz, digits=digits, label="", roll=roll)
    text(ctx, "metres", cx, cy + 40 * sz, 15 * sz, CREAM, 0.55 * a, "c")
    if label_txt:
        text(ctx, label_txt, cx, cy + 64 * sz, 17 * sz, CREAM, 0.7 * a, "c")


def speed_dial(ctx, cx, cy, r, kmh, a=1.0, ghost=None, label_txt=None, show_num=True, needle=True):
    """Speedometer plus optional ghost needles [(kmh, alpha, rgb)]."""
    if a <= 0.003:
        return
    dial(ctx, cx, cy, r, kmh, a, label=show_num, needle=needle)
    sz = r / 108.0
    if ghost:
        a0, a1 = math.radians(140), math.radians(400)
        for v, al, rgb in ghost:
            an = a0 + (a1 - a0) * clamp(v / 120.0, 0, 1.05)
            tip = (cx + (r - 30 * sz) * math.cos(an), cy + (r - 30 * sz) * math.sin(an))
            ctx.c.drawLine(cx, cy, *tip, paint(rgb, al * a, 4 * sz))
    if label_txt:
        text(ctx, label_txt, cx, cy + r + 34 * sz, 17 * sz * 1.4, CREAM, 0.7 * a, "c")


def glow_ring(ctx, cx, cy, r, rgb, a):
    if a <= 0.003:
        return
    ctx.c.drawCircle(cx, cy, r + 14, paint(rgb, 0.8 * a, 5))
    ctx.g.drawCircle(cx, cy, r + 14, paint(rgb, 0.8 * a, 12))


# ------------------------------------------------------------------ props
def stopwatch(ctx, x, y, r, txt, a=1.0, rgb=CREAM):
    if a <= 0.003:
        return
    c = ctx.c
    c.drawRect(skia.Rect.MakeXYWH(x - r * 0.16, y - r * 1.32, r * 0.32, r * 0.24), paint(rgb, 0.9 * a))
    c.drawCircle(x, y, r, paint(NAVY_D, 0.95 * a)); c.drawCircle(x, y, r, paint(rgb, 0.9 * a, 4))
    for k in range(12):
        an = 2 * math.pi * k / 12
        c.drawLine(x + r * 0.78 * math.cos(an), y + r * 0.78 * math.sin(an), x + r * 0.9 * math.cos(an),
                   y + r * 0.9 * math.sin(an), paint(rgb, 0.5 * a, 2))
    c.drawLine(x, y, x, y - r * 0.7, paint(YELLOW, a, 4))
    text(ctx, txt, x, y + r * 0.45, r * 0.36, CORAL, a, "c", "num")


def calculator(ctx, x, y, a=1.0, shake=0.0, screen="Error"):
    if a <= 0.003:
        return
    c = ctx.c
    x += 6 * math.sin(shake * 60) * shake
    body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, 170, 230), 16, 16)
    c.drawRRect(body, paint(hx("#22324D"), 0.97 * a)); c.drawRRect(body, paint(CREAM, 0.6 * a, 2))
    scr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 16, y + 16, 138, 54), 8, 8)
    c.drawRRect(scr, paint(NAVY_D, a))
    text(ctx, screen, x + 146, y + 56, 30, CORAL, a, "r", "num", glow=0.4)
    for i in range(4):
        for j in range(3):
            k = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 18 + j * 46, y + 84 + i * 35, 38, 27), 6, 6)
            c.drawRRect(k, paint(CREAM, 0.16 * a))


def lantern(ctx, x, y, a=1.0, glow=1.0):
    """A small railway hand lantern hanging from (x, y)."""
    if a <= 0.003:
        return
    c = ctx.c
    c.drawLine(x, y, x, y + 10, paint(CREAM, 0.9 * a, 2.5))
    body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 13, y + 10, 26, 34), 5, 5)
    c.drawRRect(body, paint(YELLOW, 0.9 * a)); c.drawRRect(body, paint(CREAM, 0.9 * a, 2))
    c.drawLine(x - 15, y + 10, x + 15, y + 10, paint(CREAM, a, 3))
    c.drawLine(x - 15, y + 44, x + 15, y + 44, paint(CREAM, a, 3))
    ctx.g.drawCircle(x, y + 27, 40, paint(YELLOW, 0.9 * a * glow))
    c.drawCircle(x, y + 27, 70, paint(YELLOW, 0.06 * a * glow, blur=30))


def book(ctx, x, y, w, h, title, sub, rgb, a=1.0, open_k=0.0):
    """A textbook chapter card."""
    if a <= 0.003:
        return
    c = ctx.c
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 14, 14)
    c.drawRRect(r, paint(hx("#1A2A44"), 0.96 * a)); c.drawRRect(r, paint(rgb, 0.85 * a, 3))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2 + 14, 16, h - 28), paint(rgb, 0.7 * a))
    text(ctx, sub, x + 8, y - h / 2 + 52, 22, rgb, 0.85 * a, "c", "disp_sb", tracking=2)
    text(ctx, title, x + 8, y - h / 2 + 104, 40, CREAM, a, "c", "disp_sb")
    for k in range(4):
        yy = y - h / 2 + 140 + k * 26
        if yy < y + h / 2 - 20:
            c.drawLine(x - w / 2 + 50, yy, x + w / 2 - 40 - (k % 2) * 60, yy, paint(CREAM, 0.12 * a, 4))


def clip_plot(ctx, P, pad=0):
    """Clip both canvases to a plot's data rectangle (use with save/restore)."""
    r = skia.Rect.MakeLTRB(P.ox - pad, P.oy - P.h - pad, P.ox + P.w + pad, P.oy + pad)
    ctx.c.clipRect(r, True)


def pline(ctx, P, x0, y0, slope, xa, xb, rgb, a=1.0, width=4, glow=0.0):
    """Line through (x0, y0) with data slope, drawn over data x in [xa, xb]."""
    if a <= 0.003:
        return
    pa, pb = P.P(xa, y0 + slope * (xa - x0)), P.P(xb, y0 + slope * (xb - x0))
    ctx.c.drawLine(*pa, *pb, paint(rgb, a, width))
    if glow:
        ctx.g.drawLine(*pa, *pb, paint(rgb, glow * a, width + 2))
