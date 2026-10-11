"""Night Lab kit: palette, fonts, the stage (deep indigo with a faint dot grid; the floor is a ruled number line),
chalk-line props, colour-coded vectors and labels. Original designs for the Newtonian mechanics film."""
import math
import numpy as np
import skia
from mograph import typo
from mograph.ease import clamp, lerp, smooth, out_back, out_cubic

typo.FONT_FILES.update({
    "sans_sb": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-SemiBold.ttf",
    "sans_m": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Medium.ttf",
    "sans_b": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Bold.ttf",
    "cond_sb": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSansCondensed-SemiBold.ttf",
    "mono": "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-Medium.ttf",
    "stx_i": "/usr/share/fonts/opentype/stix/STIXGeneral-Italic.otf",
    "stx_r": "/usr/share/fonts/opentype/stix/STIXGeneral-Regular.otf",
})


def hx(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


BG_TOP, BG_BOT, BG_FLOOR = hx("#151B30"), hx("#0D1122"), hx("#0A0D19")
DOT = hx("#2A3356")
CHALK, GREY, DIMG = hx("#ECE9E2"), hx("#8D93A6"), hx("#4A5170")
PROP_FILL = hx("#1C2340")
PIP, NOVA = hx("#FF9F68"), hx("#A78BFA")
VEL, ACC, FORCE, GOLD = hx("#4CC9F0"), hx("#A3E635"), hx("#F25F5C"), hx("#FFD166")


def sk(rgb, a=1.0):
    return skia.Color4f(rgb[0], rgb[1], rgb[2], max(0.0, min(1.0, a)))


def paint(rgb, a=1.0, stroke=None):
    p = skia.Paint(AntiAlias=True, Color=sk(rgb, a))
    if stroke is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


# ---- stage -------------------------------------------------------------------------------------------------------
_bg = {}


def bg_image(w, h):
    k = (w, h)
    if k in _bg:
        return _bg[k]
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    top, bot = np.array(BG_TOP, np.float32), np.array(BG_BOT, np.float32)
    img = top + (bot - top) * yy ** 0.8
    img = np.broadcast_to(img, (h, w, 3)).copy()
    rng = np.random.default_rng(7)
    img *= 1 + rng.standard_normal((h, w, 1)).astype(np.float32) * 0.010
    rgba = np.concatenate([np.clip(img, 0, 1), np.ones((h, w, 1), np.float32)], -1)
    im = skia.Image.fromarray((rgba * 255).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType)
    _bg[k] = im
    return im


def draw_bg(ctx):
    c = ctx.c
    c.save(); c.resetMatrix(); c.drawImage(bg_image(ctx.w, ctx.h), 0, 0); c.restore()


def dot_grid(c, cam_x=0.0, cam_y=0.0, step=48.0, a=1.0, x0=-60, x1=1980, y0=-60, y1=1140):
    """faint lab-notebook dot grid, scrolls with the camera (parallax 1)."""
    p = paint(DOT, 0.55 * a)
    ox, oy = (-cam_x) % step, (-cam_y) % step
    pts = []
    y = y0 + oy
    while y < y1:
        x = x0 + ox
        while x < x1:
            pts.append(skia.Point(x, y)); x += step
        y += step
    p.setStrokeWidth(2.6); p.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)


def floor_line(c, gy, x0=-40, x1=1960, cam_x=0.0, a=1.0, tick=60.0, major=5, labels=False, origin=0.0, unit=1.0):
    """the floor is a ruled number line: chalk line, minor ticks, taller major ticks (optional labels)."""
    c.drawRect(skia.Rect.MakeLTRB(x0, gy, x1, gy + 400), paint(BG_FLOOR, 0.85 * a))
    c.drawLine(x0, gy, x1, gy, paint(CHALK, 0.62 * a, 2.4))
    k0 = math.floor((x0 + cam_x - origin) / tick); k1 = math.ceil((x1 + cam_x - origin) / tick)
    for k in range(k0, k1 + 1):
        x = origin + k * tick - cam_x
        big = k % major == 0
        c.drawLine(x, gy + 3, x, gy + (16 if big else 8), paint(CHALK, (0.42 if big else 0.22) * a, 2.0 if big else 1.6))
        if labels and big:
            text(c, f"{k * unit:g}", x, gy + 44, "mono", 22, GREY, 0.7 * a, "c")


# ---- text --------------------------------------------------------------------------------------------------------
def text(c, s, x, y, key, size, rgb, a=1.0, align="l", tracking=0.0):
    if a <= 0.004 or not s:
        return 0.0
    f = typo.font(key, size)
    w = typo.width(s, key, size, tracking)
    x0 = x if align == "l" else x - w / 2 if align == "c" else x - w
    if tracking == 0:
        c.drawString(s, x0, y, f, paint(rgb, a))
    else:
        cx = x0
        for ch in s:
            c.drawString(ch, cx, y, f, paint(rgb, a)); cx += f.measureText(ch) + tracking
    return w


def eyebrow(c, s, x, y, a=1.0, align="l", size=20, rgb=GREY):
    return text(c, s.upper(), x, y, "cond_sb", size, rgb, a * 0.85, align, tracking=size * 0.16)


# ---- vectors -------------------------------------------------------------------------------------------------------
def arrow(c, x0, y0, x1, y1, rgb, a=1.0, w=4.0, head=16.0, grow=1.0):
    if a <= 0.004 or grow <= 0.001:
        return
    x1, y1 = x0 + (x1 - x0) * grow, y0 + (y1 - y0) * grow
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1:
        return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    hd = min(head, L * 0.6)
    bx, by = x1 - ux * hd * 0.8, y1 - uy * hd * 0.8
    c.drawLine(x0, y0, bx, by, paint(rgb, a, w))
    pth = skia.Path()
    pth.moveTo(x1, y1)
    pth.lineTo(x1 - ux * hd - uy * hd * 0.5, y1 - uy * hd + ux * hd * 0.5)
    pth.lineTo(x1 - ux * hd + uy * hd * 0.5, y1 - uy * hd - ux * hd * 0.5)
    pth.close()
    c.drawPath(pth, paint(rgb, a))


# ---- props (chalk outline over a dark fill) -------------------------------------------------------------------------
def chalk_rect(c, x, y, w, h, a=1.0, r=6.0, fill=PROP_FILL, line=CHALK, lw=3.0):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    c.drawRRect(rr, paint(fill, a))
    c.drawRRect(rr, paint(line, 0.85 * a, lw))


def ball(c, x, y, r=17.0, a=1.0, rgb=CHALK):
    c.drawCircle(x, y, r, paint(rgb, a))
    c.drawArc(skia.Rect.MakeXYWH(x - r * 0.62, y - r * 0.62, r * 1.24, r * 1.24), 200, 70, False,
              paint(PROP_FILL, 0.35 * a, r * 0.16))


def crate(c, x, y_floor, w=230, h=200, a=1.0):
    """heavy crate, bottom-left at (x, y_floor)."""
    chalk_rect(c, x, y_floor - h, w, h, a, r=5)
    p = paint(CHALK, 0.45 * a, 2.4)
    c.drawLine(x + 10, y_floor - h + 10, x + w - 10, y_floor - 10, p)
    c.drawLine(x + 10, y_floor - 10, x + w - 10, y_floor - h + 10, p)
    c.drawRect(skia.Rect.MakeLTRB(x + 8, y_floor - h + 8, x + w - 8, y_floor - 8), paint(CHALK, 0.30 * a, 2.0))


def chair(c, x, y_floor, seat_h, face=-1, a=1.0, w=120):
    """side-view chair; the sitter faces `face`; the back rises on the other side."""
    lw = 7.0
    p = paint(CHALK, 0.82 * a, lw)
    xb = x - face * w / 2; xf = x + face * w / 2
    sy = y_floor - seat_h
    c.drawLine(xb, sy, xf, sy, p)                    # seat
    c.drawLine(xb, sy, xb, y_floor, p); c.drawLine(xf, sy, xf, y_floor, p)
    c.drawLine(xb, sy, xb - face * 6, sy - seat_h * 0.95, p)   # back


def skateboard(c, x, y_floor, a=1.0, w=150, roll=0.0):
    y = y_floor - 20
    pth = skia.Path(); pth.moveTo(x - w / 2, y - 8); pth.quadTo(x - w / 2 - 10, y - 2, x - w / 2 + 2, y + 2)
    pth.lineTo(x + w / 2 - 2, y + 2); pth.quadTo(x + w / 2 + 10, y - 2, x + w / 2, y - 8)
    c.drawPath(pth, paint(CHALK, 0.85 * a, 5.0))
    for wx in (x - w * 0.32, x + w * 0.32):
        c.drawCircle(wx, y_floor - 9, 9, paint(CHALK, 0.85 * a))
        ang = roll / 9.0
        c.drawLine(wx, y_floor - 9, wx + 6 * math.cos(ang), y_floor - 9 + 6 * math.sin(ang), paint(PROP_FILL, a, 2.4))


def ledge(c, x0, x1, top, a=1.0, bottom=1200):
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, bottom), paint(PROP_FILL, a))
    c.drawLine(x0, top, x1, top, paint(CHALK, 0.8 * a, 3.0))
    c.drawLine(x1, top, x1, bottom, paint(CHALK, 0.6 * a, 3.0))
    for k in range(int((bottom - top) / 70)):
        yy = top + 40 + k * 70
        for j in range(int((x1 - x0 - 40) / 90)):
            xx = x1 - 70 - j * 90
            if xx > x0 + 20:
                c.drawRect(skia.Rect.MakeXYWH(xx, yy, 34, 26), paint(DIMG, 0.35 * a))


def label(c, s, x, y, rgb=CHALK, a=1.0, size=30, key="sans_sb", align="c"):
    return text(c, s, x, y, key, size, rgb, a, align)
