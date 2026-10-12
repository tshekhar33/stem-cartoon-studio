"""Scene kit for the Newton film: pop-in labels, maths runs, dimension marks, stopwatch, lab bench, lettered balls,
strobe lamp, Earth, Moon, space station, vacuum chamber, book, sheet, feather, bowling ball, balance, lens, graph.
All original line art in the Night Lab style (chalk outlines over dark fills)."""
import math
import numpy as np
import skia
from mograph import typo
from mograph.ease import clamp, lerp, smooth, out_back, out_cubic, in_out_cubic, window
import nl
from nl import paint, sk, text, CHALK, GREY, DIMG, PROP_FILL, PIP, NOVA, VEL, ACC, FORCE, GOLD, BG_TOP

BALL_A = nl.hx("#E9EEF5")
BALL_B = nl.hx("#F6B24A")
SHADE = nl.hx("#0B0E1A")


# ---- timing helpers ------------------------------------------------------------------------------------------------
def pop(t, t0, dur=0.24, k=2.0):
    """(scale, alpha) of a pop-in starting at t0."""
    u = clamp((t - t0) / dur)
    return (lerp(0.55, 1.0, out_back(u, k)) if u > 0 else 0.0), smooth(clamp((t - t0) / (dur * 0.6)))


def fade_io(t, t0, t1, fi=0.3, fo=0.3):
    return window(t, t0, t1, fi, fo)


# ---- text ----------------------------------------------------------------------------------------------------------
def width(s, key, size):
    return typo.width(s, key, size)


def run(c, parts, x, y, a=1.0, align="l"):
    """parts: [(text, key, size, rgb), ...] on one baseline. Returns total width."""
    ws = [typo.width(p[0], p[1], p[2]) for p in parts]
    tot = sum(ws)
    x0 = x if align == "l" else x - tot / 2 if align == "c" else x - tot
    for (s, key, size, rgb), wd in zip(parts, ws):
        text(c, s, x0, y, key, size, rgb, a)
        x0 += wd
    return tot


def label(c, s, x, y, t, t0, size=34, rgb=CHALK, key="sans_sb", align="c", a=1.0, dur=0.24):
    sc, al = pop(t, t0, dur)
    if al <= 0.003 or a <= 0.003:
        return
    w = typo.width(s, key, size)
    cx = x if align == "c" else x + w / 2 if align == "l" else x - w / 2
    c.save(); c.translate(cx, y - size * 0.35); c.scale(sc, sc); c.translate(-cx, -(y - size * 0.35))
    text(c, s, x, y, key, size, rgb, a * al, align)
    c.restore()


def pill(c, s, x, y, t, t0, size=28, rgb=GOLD, fg=None, a=1.0, key="sans_b"):
    """filled rounded tag centred at (x, y)."""
    sc, al = pop(t, t0)
    if al <= 0.003 or a <= 0.003:
        return
    w = typo.width(s, key, size) + size * 1.0
    h = size * 1.55
    c.save(); c.translate(x, y); c.scale(sc, sc)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), h / 2, h / 2)
    c.drawRRect(rr, paint(rgb, a * al))
    text(c, s, 0, size * 0.36, key, size, fg or nl.hx("#141A2C"), a * al, "c")
    c.restore()


def eyebrow(c, s, x, y, a=1.0, align="l", size=22, rgb=GREY):
    return nl.eyebrow(c, s, x, y, a, align, size, rgb)


# ---- marks -----------------------------------------------------------------------------------------------------------
def dim_v(c, x, y0, y1, s, rgb=CHALK, a=1.0, side=1, size=30, grow=1.0, tick=14):
    """vertical dimension line from y0 to y1 at x, label on `side` (+1 right, -1 left)."""
    if a <= 0.003 or grow <= 0.001:
        return
    ye = y0 + (y1 - y0) * grow
    p = paint(rgb, a, 2.6)
    c.drawLine(x, y0, x, ye, p)
    c.drawLine(x - tick / 2, y0, x + tick / 2, y0, p)
    if grow >= 0.999:
        c.drawLine(x - tick / 2, y1, x + tick / 2, y1, p)
    if s and grow > 0.6:
        al = a * smooth((grow - 0.6) / 0.4)
        text(c, s, x + side * 16, (y0 + y1) / 2 + size * 0.35, "sans_sb", size, rgb, al, "l" if side > 0 else "r")


def dim_h(c, y, x0, x1, s, rgb=CHALK, a=1.0, side=1, size=30, grow=1.0, tick=14):
    """horizontal dimension; label below (side=+1) or above (side=-1)."""
    if a <= 0.003 or grow <= 0.001:
        return
    xe = x0 + (x1 - x0) * grow
    p = paint(rgb, a, 2.6)
    c.drawLine(x0, y, xe, y, p)
    c.drawLine(x0, y - tick / 2, x0, y + tick / 2, p)
    if grow >= 0.999:
        c.drawLine(x1, y - tick / 2, x1, y + tick / 2, p)
    if s and grow > 0.6:
        al = a * smooth((grow - 0.6) / 0.4)
        yy = y + size * 1.25 if side > 0 else y - size * 0.55
        text(c, s, (x0 + x1) / 2, yy, "sans_sb", size, rgb, al, "c")


def dashed(c, pts, rgb=CHALK, a=1.0, w=3.0, on=12, off=10, phase=0.0):
    if a <= 0.003 or len(pts) < 2:
        return
    pth = skia.Path(); pth.moveTo(*pts[0])
    for p in pts[1:]:
        pth.lineTo(*p)
    pp = paint(rgb, a, w)
    pp.setPathEffect(skia.DashPathEffect.Make([on, off], phase))
    c.drawPath(pth, pp)


def poly(c, pts, rgb=CHALK, a=1.0, w=3.0, grow=1.0):
    if a <= 0.003 or len(pts) < 2 or grow <= 0:
        return
    n = max(2, int(round(len(pts) * clamp(grow))))
    pth = skia.Path(); pth.moveTo(*pts[0])
    for p in pts[1:n]:
        pth.lineTo(*p)
    c.drawPath(pth, paint(rgb, a, w))


def check(c, x, y, s=26, rgb=ACC, a=1.0, p=1.0):
    if a <= 0.003 or p <= 0:
        return
    pts = [(x - s * 0.5, y), (x - s * 0.12, y + s * 0.38), (x + s * 0.55, y - s * 0.45)]
    L1 = math.dist(pts[0], pts[1]); L2 = math.dist(pts[1], pts[2]); L = (L1 + L2) * clamp(p)
    pth = skia.Path(); pth.moveTo(*pts[0])
    if L <= L1:
        u = L / L1; pth.lineTo(lerp(pts[0][0], pts[1][0], u), lerp(pts[0][1], pts[1][1], u))
    else:
        u = (L - L1) / L2; pth.lineTo(*pts[1]); pth.lineTo(lerp(pts[1][0], pts[2][0], u), lerp(pts[1][1], pts[2][1], u))
    c.drawPath(pth, paint(rgb, a, s * 0.16))


def cross(c, x, y, s=24, rgb=FORCE, a=1.0):
    p = paint(rgb, a, s * 0.16)
    c.drawLine(x - s / 2, y - s / 2, x + s / 2, y + s / 2, p); c.drawLine(x - s / 2, y + s / 2, x + s / 2, y - s / 2, p)


def ring(c, x, y, t, t0, r0=8, r1=70, dur=0.5, rgb=CHALK, w=3.0):
    """impact ring that expands and fades."""
    u = (t - t0) / dur
    if u < 0 or u > 1:
        return
    c.drawCircle(x, y, lerp(r0, r1, out_cubic(u)), paint(rgb, 0.8 * (1 - u), w * (1 - 0.5 * u)))


def flash(c, t, t0, a=0.35, dur=0.25, rect=(0, 0, 1920, 1080)):
    u = (t - t0) / dur
    if u < 0 or u > 1:
        return
    c.drawRect(skia.Rect.MakeLTRB(*rect), paint((1, 1, 1), a * (1 - u) ** 2))


# ---- props -------------------------------------------------------------------------------------------------------------
def bench(c, x0, x1, top, floor, a=1.0):
    """lab bench, side view: thick top and two legs."""
    th = 18
    nl.chalk_rect(c, x0, top, x1 - x0, th, a, r=4)
    for lx in (x0 + 22, x1 - 22 - 14):
        nl.chalk_rect(c, lx, top + th, 14, floor - top - th, a, r=3)


def lettered_ball(c, x, y, r, letter, rgb, a=1.0, label_up=True):
    if a <= 0.003:
        return
    c.drawCircle(x, y, r, paint(rgb, a))
    c.drawCircle(x - r * 0.28, y - r * 0.3, r * 0.28, paint((1, 1, 1), 0.35 * a))
    if letter:
        text(c, letter, x, y + r * 0.38, "sans_b", r * 1.05, nl.hx("#141A2C"), a, "c")


def ghost_ball(c, x, y, r, rgb, a=0.35):
    c.drawCircle(x, y, r, paint(rgb, a * 0.35))
    c.drawCircle(x, y, r, paint(rgb, a, 2.0))


def strobe_lamp(c, x, y, s=1.0, a=1.0, on=0.0):
    """a studio strobe: box + reflector; `on` 0..1 glow."""
    c.save(); c.translate(x, y); c.scale(s, s)
    nl.chalk_rect(c, -34, -24, 52, 48, a, r=6)
    pth = skia.Path(); pth.moveTo(18, -30); pth.lineTo(50, -48); pth.lineTo(50, 48); pth.lineTo(18, 30); pth.close()
    c.drawPath(pth, paint(PROP_FILL, a)); c.drawPath(pth, paint(CHALK, 0.85 * a, 3))
    c.drawLine(-8, 24, -8, 70, paint(CHALK, 0.7 * a, 4)); c.drawLine(-30, 70, 14, 70, paint(CHALK, 0.7 * a, 4))
    if on > 0.01:
        g = skia.Paint(AntiAlias=True, Color=sk((1, 1, 0.92), 0.85 * on * a),
                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
        c.drawCircle(56, 0, 40, g)
    c.restore()


def stopwatch(c, x, y, r, secs, a=1.0, label=None, rgb=CHALK, full=1.0):
    """dial with a hand at `secs` (full turn = `full` seconds) and an optional readout."""
    if a <= 0.003:
        return
    c.drawCircle(x, y, r, paint(PROP_FILL, a))
    c.drawCircle(x, y, r, paint(rgb, 0.9 * a, 3.2))
    c.drawRect(skia.Rect.MakeXYWH(x - 7, y - r - 14, 14, 12), paint(rgb, 0.9 * a))
    for k in range(12):
        an = k / 12 * 2 * math.pi
        c.drawLine(x + math.sin(an) * r * 0.78, y - math.cos(an) * r * 0.78, x + math.sin(an) * r * 0.9,
                   y - math.cos(an) * r * 0.9, paint(rgb, 0.55 * a, 2))
    an = (secs / full) * 2 * math.pi
    if secs > 0:
        pth = skia.Path(); pth.moveTo(x, y); pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.7, y - r * 0.7, r * 1.4, r * 1.4), -90,
                                                         math.degrees(an) % 360 if secs < full else 359.9, False)
        pth.close(); c.drawPath(pth, paint(GOLD, 0.25 * a))
    c.drawLine(x, y, x + math.sin(an) * r * 0.72, y - math.cos(an) * r * 0.72, paint(GOLD, a, 4))
    c.drawCircle(x, y, 5, paint(GOLD, a))
    if label:
        text(c, label, x, y + r + 40, "mono", 30, rgb, a, "c")


def earth(c, cx, cy, r, a=1.0, rot=0.0, land=True):
    """Earth as a chalk disc with simple continents (abstract blobs) and an atmosphere rim."""
    if a <= 0.003:
        return
    c.drawCircle(cx, cy, r * 1.035, paint(VEL, 0.10 * a))
    c.drawCircle(cx, cy, r, paint(nl.hx("#1B3A5C"), a))
    if land:
        c.save()
        clip = skia.Path(); clip.addCircle(cx, cy, r); c.clipPath(clip, doAntiAlias=True)
        rng = np.random.default_rng(11)
        for k in range(9):
            an = rng.uniform(0, 2 * math.pi) + rot; rr = r * rng.uniform(0.2, 0.85)
            bx, by = cx + math.cos(an) * rr, cy + math.sin(an) * rr * 0.9
            s = r * rng.uniform(0.12, 0.30)
            n = 12
            pts = []
            for i in range(n):
                th = i / n * 2 * math.pi
                rad = s * (0.75 + 0.35 * math.sin(3 * th + k) + 0.15 * math.cos(5 * th + 2 * k))
                pts.append((bx + math.cos(th) * rad * 1.3, by + math.sin(th) * rad))
            pth = skia.Path()                                  # smooth closed outline through segment midpoints
            mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
            pth.moveTo(*mids[-1])
            for i in range(n):
                pth.quadTo(pts[i][0], pts[i][1], mids[i][0], mids[i][1])
            pth.close()
            c.drawPath(pth, paint(nl.hx("#2E6B55"), 0.9 * a))
        c.restore()
    c.drawCircle(cx, cy, r, paint(CHALK, 0.75 * a, max(2.0, r * 0.006)))


def moon(c, x, y, r, a=1.0):
    if a <= 0.003:
        return
    c.drawCircle(x, y, r, paint(nl.hx("#C9CCD6"), a))
    rng = np.random.default_rng(5)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    for k in range(7):
        an = rng.uniform(0, 2 * math.pi); rr = r * rng.uniform(0.1, 0.75); s = r * rng.uniform(0.08, 0.22)
        c.drawCircle(x + math.cos(an) * rr, y + math.sin(an) * rr, s, paint(nl.hx("#9EA3B3"), 0.8 * a))
    c.drawCircle(x + r * 0.35, y + r * 0.3, r * 0.95, paint(SHADE, 0.28 * a))
    c.restore()
    c.drawCircle(x, y, r, paint(CHALK, 0.6 * a, max(1.5, r * 0.04)))


def iss(c, x, y, s=1.0, ang=0.0, a=1.0):
    """space station icon: truss, four solar wings, modules."""
    if a <= 0.003:
        return
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang)); c.scale(s, s)
    c.drawLine(-60, 0, 60, 0, paint(CHALK, 0.9 * a, 4))
    for sx in (-52, -30, 30, 52):
        for sy in (-1, 1):
            rr = skia.Rect.MakeXYWH(sx - 9, 4 if sy > 0 else -40, 18, 36)
            c.drawRect(rr, paint(nl.hx("#2C4A7A"), a)); c.drawRect(rr, paint(CHALK, 0.7 * a, 1.6))
    nl.chalk_rect(c, -16, -9, 32, 18, a, r=5, lw=2.0)
    nl.chalk_rect(c, -6, 9, 12, 16, a, r=3, lw=1.6)
    c.restore()


def chamber(c, x0, y0, w, h, air, t, a=1.0):
    """big vacuum chamber (rounded hall) with air particles; air 0..1 fraction remaining."""
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w, h), 60, 60)
    c.drawRRect(rr, paint(PROP_FILL, 0.55 * a))
    c.drawRRect(rr, paint(CHALK, 0.8 * a, 4))
    if air > 0.01:
        rng = np.random.default_rng(3)
        n = 140
        for i in range(n):
            if i / n > air:
                continue
            px0, py0 = rng.uniform(x0 + 30, x0 + w - 30), rng.uniform(y0 + 30, y0 + h - 30)
            ph = rng.uniform(0, 6.28); sp = rng.uniform(0.5, 1.4)
            px_ = px0 + 14 * math.sin(t * sp * 2 + ph); py_ = py0 + 14 * math.cos(t * sp * 1.7 + ph)
            c.drawCircle(px_, py_, 3.2, paint(GREY, 0.55 * a))
    # pump on the side
    nl.chalk_rect(c, x0 + w + 20, y0 + h - 140, 70, 120, a, r=8)
    c.drawLine(x0 + w, y0 + h - 80, x0 + w + 20, y0 + h - 80, paint(CHALK, 0.8 * a, 6))


def book(c, x, y, w=150, h=34, ang=0.0, a=1.0):
    """hardback, side view, centred at (x, y)."""
    if a <= 0.003:
        return
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 4, 4)
    c.drawRRect(rr, paint(nl.hx("#5B3A8C"), a)); c.drawRRect(rr, paint(CHALK, 0.85 * a, 2.6))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 5, w - 12, h - 10), paint(nl.hx("#F1ECE0"), 0.85 * a))
    for k in range(3):
        yy = -h / 2 + 9 + k * (h - 18) / 2
        c.drawLine(-w / 2 + 8, yy, w / 2 - 8, yy, paint(nl.hx("#B9B2A3"), 0.6 * a, 1))
    c.restore()


def sheet(c, x, y, w=120, ang=0.0, bend=0.0, a=1.0):
    """a sheet of paper seen edge-on: a thin, slightly curved stroke."""
    if a <= 0.003:
        return
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang))
    pth = skia.Path(); pth.moveTo(-w / 2, 0); pth.quadTo(0, -bend * w * 0.35, w / 2, 0)
    c.drawPath(pth, paint((1, 1, 1), a, 5))
    c.restore()


def feather(c, x, y, s=1.0, ang=0.0, a=1.0):
    if a <= 0.003:
        return
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang)); c.scale(s, s)
    c.drawLine(0, 40, 0, -40, paint(CHALK, a, 3))
    for k in range(9):
        yy = -34 + k * 8
        L = 18 * math.sin(math.pi * (k + 1) / 10)
        c.drawLine(0, yy + 4, -L, yy - 6, paint(CHALK, 0.75 * a, 2))
        c.drawLine(0, yy + 4, L, yy - 6, paint(CHALK, 0.75 * a, 2))
    c.restore()


def bowling(c, x, y, r=40, a=1.0):
    if a <= 0.003:
        return
    c.drawCircle(x, y, r, paint(nl.hx("#30364F"), a))
    c.drawCircle(x, y, r, paint(CHALK, 0.85 * a, 3))
    for dx, dy in ((-0.25, -0.35), (0.05, -0.42), (-0.05, -0.12)):
        c.drawCircle(x + dx * r, y + dy * r, r * 0.09, paint(SHADE, a))


def balance(c, x, y, tilt, a=1.0, wl=1.0, wr=1.0, ll="A", lr="B", rl=BALL_A, rr_=BALL_B):
    """beam balance with a ball on each pan; tilt in radians (+ = right side down)."""
    if a <= 0.003:
        return
    p = paint(CHALK, 0.85 * a, 4)
    c.drawLine(x, y, x, y + 160, p); c.drawLine(x - 60, y + 160, x + 60, y + 160, p)
    L = 170
    ex, ey = math.cos(tilt) * L, math.sin(tilt) * L
    c.drawLine(x - ex, y - ey, x + ex, y + ey, p)
    c.drawCircle(x, y, 7, paint(CHALK, a))
    for sgn, wgt, lab, col in ((-1, wl, ll, rl), (1, wr, lr, rr_)):
        px_, py_ = x + sgn * ex, y + sgn * ey
        c.drawLine(px_, py_, px_ - 40, py_ + 70, paint(CHALK, 0.6 * a, 2)); c.drawLine(px_, py_, px_ + 40, py_ + 70, paint(CHALK, 0.6 * a, 2))
        c.drawLine(px_ - 50, py_ + 70, px_ + 50, py_ + 70, p)
        rb = 26 * math.sqrt(wgt) ** 0.8
        lettered_ball(c, px_, py_ + 70 - rb - 2, rb, lab, col, a)


def lens(c, x, y, r, draw_fn, zoom_label=None, a=1.0, src=None):
    """magnifier: circle with clipped content drawn by draw_fn(c) in lens-local coordinates; optional leader line
    from the lens to a source point."""
    if a <= 0.003:
        return
    if src is not None:
        c.drawLine(src[0], src[1], x - (x - src[0]) * r / max(1, math.dist((x, y), src)),
                   y - (y - src[1]) * r / max(1, math.dist((x, y), src)), paint(CHALK, 0.5 * a, 2))
        c.drawCircle(src[0], src[1], 6, paint(CHALK, 0.8 * a, 2))
    c.drawCircle(x, y, r, paint(nl.hx("#0E1324"), 0.96 * a))
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r - 2); c.clipPath(clip, doAntiAlias=True)
    c.translate(x, y)
    draw_fn(c)
    c.restore()
    c.drawCircle(x, y, r, paint(CHALK, 0.9 * a, 4))
    if zoom_label:
        text(c, zoom_label, x + r * 0.72, y + r * 0.98, "mono", 22, GREY, a, "l")


def axes(c, x0, y0, w, h, a=1.0, xl="time", yl="speed"):
    p = paint(CHALK, 0.8 * a, 3)
    c.drawLine(x0, y0, x0 + w, y0, p); c.drawLine(x0, y0, x0, y0 - h, p)
    nl.arrow(c, x0 + w - 2, y0, x0 + w + 18, y0, CHALK, 0.8 * a, 3, 14)
    nl.arrow(c, x0, y0 - h + 2, x0, y0 - h - 18, CHALK, 0.8 * a, 3, 14)
    text(c, xl, x0 + w, y0 + 40, "sans_m", 26, GREY, a, "r")
    text(c, yl, x0 - 14, y0 - h - 8, "sans_m", 26, GREY, a, "r")


def brick_wall(c, x0, x1, top, bottom, a=1.0):
    """a plain brick wall, side view."""
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, bottom), paint(PROP_FILL, a))
    bh = 34.0
    row = 0
    y = top
    while y < bottom - 1:
        y2 = min(bottom, y + bh)
        c.drawLine(x0, y2, x1, y2, paint(DIMG, 0.55 * a, 1.6))
        off = 0 if row % 2 == 0 else 45
        x = x0 + off
        while x < x1:
            c.drawLine(x, y, x, y2, paint(DIMG, 0.55 * a, 1.6))
            x += 90
        y = y2; row += 1
    c.drawLine(x0, top, x1, top, paint(CHALK, 0.85 * a, 3))
    c.drawLine(x1, top, x1, bottom, paint(CHALK, 0.6 * a, 3))
