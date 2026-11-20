"""Gear Works kit for "The Chain Rule Is Way Weirder Than You Think" (design/STORYBOARD.md).

The cover's look: a matte black canvas with a faint grid, cyan gears with a glow, white type, yellow for what the voice
names, orange for the x10 and the open question, green for du, amber for the multiplication dot, red for every cross.
Adds: spur gears that mesh while they turn (one module per train, phases from the rolling condition), the elliptical
pair of gears.py with teeth spaced by arc length, chips, rulers that shatter, the white rubber sheet of chapter 1, a
flat-lying gear for the gearbox, a bevel differential and a curved grid for the close.
"""
import math

import skia

from film_base import *
import kit
import hk
from kit import paint, text, hx
from hk import Row, Frac, Sp, Sup, v, r, op, mdraw, mwidth
import gears as Gm

INK0, INK1 = hx("#07080B"), hx("#171A22")
CYAN, YEL, WHITE, ORANGE = hx("#2EE6FF"), hx("#FFE01B"), hx("#F4F6FA"), hx("#FF7A1A")
GREEN, AMBER, CRIM, DIM = hx("#3DFF6E"), hx("#FFB330"), hx("#FF2E4D"), hx("#8A9BBF")
LILAC, TEAL = hx("#B39DFF"), hx("#22C9BD")
PAPER, PAPER_INK, PAPER_GRID = hx("#EEF1F5"), hx("#1B2230"), hx("#9FB0C8")


# ================================================================================================ background
def bg(c, t, paper=0.0):
    sh = skia.GradientShader.MakeRadial((W * 0.55, H * 0.5), W * 0.85,
                                        [skia.Color4f(*INK1, 1.0), skia.Color4f(*INK0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    p = paint(DIM, 0.05, 1.2)
    off = (t * 3.0) % 64
    for i in range(-1, 32):
        c.drawLine(i * 64 + off, 0, i * 64 + off, H, p)
    for j in range(-1, 18):
        c.drawLine(0, j * 64 + off * 0.5, W, j * 64 + off * 0.5, p)


def paper(ctx, t, u, a=1.0):
    """the white grid sheet of chapter 1, sliding up from below (u: 0 -> 1)"""
    if u <= 0.003 or a <= 0.003:
        return
    c = ctx.c
    y0 = lerp(H + 40, 0.0, out_cubic(clamp(u)))
    c.drawRect(skia.Rect.MakeLTRB(0, y0, W, H + 40), paint(PAPER, a))
    p = paint(PAPER_GRID, 0.35 * a, 1.4)
    off = (t * 6.0) % 60
    for i in range(-1, 34):
        c.drawLine(i * 60 + off, y0, i * 60 + off, H, p)
    j = 0
    while y0 + j * 60 < H:
        c.drawLine(0, y0 + j * 60, W, y0 + j * 60, p)
        j += 1


# ================================================================================================ spur gears
def gear_path(cx, cy, n, m, phase, holes=0, sy=1.0):
    """a spur gear of n teeth, module m (pitch radius m n / 2), a tooth centred at angle `phase` (screen angle)"""
    rad = m * n / 2
    rt, rr = rad + m, rad - 1.25 * m
    pitch = 2 * math.pi / n
    p = skia.Path()
    first = True
    for k in range(n):
        a = phase + k * pitch
        for (rd, da) in ((rr, -0.5), (rr, -0.3), (rt, -0.15), (rt, 0.15), (rr, 0.3)):
            q = (cx + rd * math.cos(a + da * pitch), cy + sy * rd * math.sin(a + da * pitch))
            if first:
                p.moveTo(*q); first = False
            else:
                p.lineTo(*q)
    p.close()
    hub = max(5.0, 0.16 * rad)
    p.addOval(skia.Rect.MakeLTRB(cx - hub, cy - sy * hub, cx + hub, cy + sy * hub))
    if holes:
        ring = (hub + rr) / 2
        hr = min(0.34 * (rr - hub), 0.9 * ring * math.sin(math.pi / holes))
        for k in range(holes):
            a = phase + (k + 0.5) * 2 * math.pi / holes
            ox, oy = cx + ring * math.cos(a), cy + sy * ring * math.sin(a)
            p.addOval(skia.Rect.MakeLTRB(ox - hr, oy - sy * hr, ox + hr, oy + sy * hr))
    p.setFillType(skia.PathFillType.kEvenOdd)
    return p, rad


def shade(rgb, k):
    return tuple(v * k for v in rgb)


def fill_path(ctx, pth, cx, cy, rad, rgb, a=1.0, glow=0.5, edge=3.0, dark=0.3):
    if a <= 0.003:
        return
    c = ctx.c
    sh = skia.GradientShader.MakeRadial((cx - 0.3 * rad, cy - 0.35 * rad), 1.6 * rad + 8,
                                        [skia.Color4f(*rgb, 0.80 * a), skia.Color4f(*shade(rgb, dark), 0.95 * a)])
    c.drawPath(pth, skia.Paint(AntiAlias=True, Shader=sh))
    c.drawPath(pth, paint(rgb, a, edge))
    if glow:
        ctx.g.drawPath(pth, paint(rgb, glow * a, edge + 4))


def gear(ctx, cx, cy, n, m, phase, rgb=CYAN, a=1.0, holes=0, glow=0.5, sy=1.0, blur=0.0):
    """draw a spur gear; blur (radians a frame) adds a faint spin smear for fast gears"""
    if a <= 0.003:
        return 0.0
    if blur > 0.02:
        for k in range(1, 5):
            pth, _ = gear_path(cx, cy, n, m, phase - blur * k / 4, holes, sy)
            ctx.c.drawPath(pth, paint(rgb, 0.12 * a * (1 - k / 5)))
    pth, rad = gear_path(cx, cy, n, m, phase, holes, sy)
    fill_path(ctx, pth, cx, cy, rad, rgb, a, glow)
    return rad


def mesh_phase(phase_a, n_a, n_b, theta):
    """phase of gear b so that its gaps take gear a's teeth, b's centre in direction theta from a's centre.
    A tooth of a at angle theta + d meets b at theta + pi - d (n_a / n_b); b's gap sits there."""
    pa, pb = 2 * math.pi / n_a, 2 * math.pi / n_b
    delta = ((theta - phase_a) / pa) % 1.0
    return theta + math.pi + (0.5 - delta) * pb


class Train:
    """a simple train laid out by the directions between centres; angle(k, th) for driver angle th"""

    def __init__(self, x1, y1, m, dirs, teeth=Gm.TEETH, phase1=0.0):
        self.m, self.teeth = m, teeth
        self.c = [(x1, y1)]
        self.r = [Gm.pitch_r(n, m) for n in teeth]
        for k, th in enumerate(dirs):
            x, y = self.c[-1]
            d = self.r[k] + self.r[k + 1]
            self.c.append((x + d * math.cos(th), y + d * math.sin(th)))
        self.ph = [phase1]
        for k, th in enumerate(dirs):
            self.ph.append(mesh_phase(self.ph[k], teeth[k], teeth[k + 1], th))
        self.rate = Gm.train_rates(teeth)          # +1, -2, +10
        self.dirs = dirs

    def angle(self, k, th):
        return self.ph[k] + self.rate[k] * th

    def contact(self, k):
        """the pitch point between gear k and gear k + 1"""
        (x, y), th = self.c[k], self.dirs[k]
        return (x + self.r[k] * math.cos(th), y + self.r[k] * math.sin(th))

    def draw(self, ctx, th, a=1.0, rgb=CYAN, holes=(6, 5, 0), alphas=(1, 1, 1), omega=0.0, glow=0.5):
        for k, n in enumerate(self.teeth):
            blur = abs(self.rate[k] * omega) / 30.0
            gear(ctx, *self.c[k], n, self.m, self.angle(k, th), rgb, a * alphas[k], holes[k], glow, blur=blur)


# ================================================================================================ the elliptical pair
class EllipseGear:
    """an elliptical gear turning about one focus, teeth spaced evenly by arc length (gears.py: EA, EE)"""

    def __init__(self, n=30, scale=1.0, half_offset=False, samples=900):
        self.n, self.s = n, scale
        a_, e = Gm.EA * scale, Gm.EE
        pp = a_ * (1 - e * e)
        th = [2 * math.pi * i / samples for i in range(samples + 1)]
        pts = [(pp / (1 + e * math.cos(q)) * math.cos(q), pp / (1 + e * math.cos(q)) * math.sin(q)) for q in th]
        arc = [0.0]
        for i in range(samples):
            arc.append(arc[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
        L = arc[-1]
        pitch = L / n
        mod = pitch / math.pi
        add, ded = 0.95 * mod, 1.15 * mod
        out = []
        for i in range(samples):
            j = (i + 1) % samples
            k = (i - 1) % samples
            tx, ty = pts[j][0] - pts[k][0], pts[j][1] - pts[k][1]
            ln = math.hypot(tx, ty) or 1.0
            nx, ny = ty / ln, -tx / ln                 # outward for a counter-clockwise curve
            if nx * pts[i][0] + ny * pts[i][1] < 0:
                nx, ny = -nx, -ny
            s = (arc[i] / pitch + (0.5 if half_offset else 0.0)) % 1.0
            d = min(s, 1 - s)                          # distance to the nearest tooth centre, in pitches
            if d < 0.15:
                h = add
            elif d < 0.30:
                h = lerp(add, -ded, (d - 0.15) / 0.15)
            else:
                h = -ded
            out.append((pts[i][0] + nx * h, pts[i][1] + ny * h))
        self.outline, self.pitch_pts, self.L = out, pts, L

    def path(self, fx, fy, phi):
        cs, sn = math.cos(phi), math.sin(phi)
        p = skia.Path()
        for i, (x, y) in enumerate(self.outline):
            q = (fx + x * cs - y * sn, fy + x * sn + y * cs)
            (p.lineTo if i else p.moveTo)(*q)
        p.close()
        p.addCircle(fx, fy, 16.0 * self.s)
        p.setFillType(skia.PathFillType.kEvenOdd)
        return p

    def draw(self, ctx, fx, fy, phi, rgb=CYAN, a=1.0, glow=0.5):
        p = self.path(fx, fy, phi)
        ce = Gm.EA * Gm.EE * self.s                    # the ellipse's centre sits c behind the pivot focus
        fill_path(ctx, p, fx - ce * math.cos(phi), fy - ce * math.sin(phi), 170 * self.s, rgb, a, glow)
        # the pitch ellipse, faint, so the shape reads, and the pivot
        cs, sn = math.cos(phi), math.sin(phi)
        q = skia.Path()
        for i, (x, y) in enumerate(self.pitch_pts[::6]):
            (q.lineTo if i else q.moveTo)(fx + x * cs - y * sn, fy + x * sn + y * cs)
        q.close()
        ctx.c.drawPath(q, paint(WHITE, 0.35 * a, 2))
        ctx.c.drawCircle(fx, fy, 10 * self.s, paint(WHITE, a))
        ctx.c.drawCircle(fx, fy, 10 * self.s, paint(INK0, a, 3))


def ellipse_pair_angles(alpha):
    """driver turned so that its polar angle alpha faces the driven axle (+x); returns (phi1, phi2):
    the screen angle of each gear's nearest vertex direction"""
    beta = Gm.driven_angle(alpha)
    return -alpha, math.pi - beta


# ================================================================================================ labels and props
def chip(ctx, s, x, y, size, rgb=WHITE, border=CYAN, a=1.0, key="disp_sb", fill=INK0):
    if a <= 0.003:
        return
    w = kit.width(s, size, key) + size * 0.7
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.92, w, size * 1.28), size * 0.3, size * 0.3)
    ctx.c.drawRRect(rr, paint(fill, 0.92 * a))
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


def mlabel(ctx, node, x, y, size, rgb, t, t0, a=1.0, align="c"):
    if t < t0:
        return
    sc, al = kit.pop(t, t0)
    mdraw(ctx, node, x, y, size * sc, rgb, a * al, align)


def dfrac(num, den, rgb=None):
    """an upright Leibniz fraction: d-num over d-den, d roman and the variable italic"""
    return Frac(Row(r("d"), v(num)), Row(r("d"), v(den)), rgb=rgb)


def chain_rule(cols=(WHITE, WHITE, WHITE), dot=AMBER):
    return Row(dfrac("y", "x", cols[0]), op("="), dfrac("y", "u", cols[1]), op("·", dot), dfrac("u", "x", cols[2]))


def dot_x(S):
    """x of the multiplication dot in chain_rule(), from the formula's left edge"""
    return (mwidth(dfrac("y", "x"), S) + mwidth(op("="), S) + mwidth(dfrac("y", "u"), S) + mwidth(op("·"), S) / 2)


def crate(ctx, x, top, ground, a=1.0, w=150.0):
    """a wooden crate Pip stands on"""
    c = ctx.c
    rr = skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, ground)
    c.drawRect(rr, paint(hx("#6B4A2B"), a))
    c.drawRect(rr, paint(hx("#C9925A"), a, 3))
    c.drawLine(x - w / 2, top, x + w / 2, ground, paint(hx("#C9925A"), 0.8 * a, 3))
    c.drawLine(x + w / 2, top, x - w / 2, ground, paint(hx("#C9925A"), 0.8 * a, 3))


def ruler(ctx, x0, x1, y, units, a=1.0, rgb=YEL, h=34.0, label=None):
    """a wooden ruler with unit ticks"""
    if a <= 0.003:
        return
    c = ctx.c
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y - h / 2, x1, y + h / 2), 5, 5)
    c.drawRRect(rr, paint(shade(rgb, 0.55), a))
    c.drawRRect(rr, paint(rgb, a, 2.5))
    step = (x1 - x0) / units
    for k in range(units + 1):
        x = x0 + k * step
        c.drawLine(x, y - h / 2, x, y - h / 2 + (16 if k in (0, units) else 11), paint(INK0, a, 2.5))
        for q in (0.25, 0.5, 0.75):
            if k < units:
                c.drawLine(x + q * step, y - h / 2, x + q * step, y - h / 2 + (7 if q != 0.5 else 9), paint(INK0, 0.7 * a, 1.5))
    if label:
        text(ctx, label, (x0 + x1) / 2, y + 12, 30, INK0, a, "c", "disp_sb")


def shatter(ctx, x0, x1, y, units, u, rgb=YEL, h=34.0, seed=3):
    """a ruler broken into pieces that fall and spin (u: 0 -> 1)"""
    if u >= 1:
        return
    c = ctx.c
    n = 7
    xs = [x0] + [lerp(x0, x1, (k + 0.5 + 0.35 * math.sin(seed * 7.1 + k * 3.3)) / n) for k in range(n - 1)] + [x1]
    for k in range(n):
        a_, b_ = xs[k], xs[k + 1]
        mx = (a_ + b_) / 2
        vx = 160 * math.sin(seed * 1.7 + k * 2.3)
        vy = -260 - 120 * math.cos(k * 1.9 + seed)
        tt = u * 1.1
        dx, dy = vx * tt, vy * tt + 900 * tt * tt
        rot = (40 + 30 * k) * tt * (1 if k % 2 else -1)
        c.save(); c.translate(mx + dx, y + dy); c.rotate(rot)
        rr = skia.Rect.MakeLTRB(a_ - mx, -h / 2, b_ - mx, h / 2)
        c.drawRect(rr, paint(shade(rgb, 0.55), 1 - u)); c.drawRect(rr, paint(rgb, 1 - u, 2.5))
        c.restore()


def red_cross(ctx, x, y, s, u, a=1.0, w=10.0):
    if u <= 0 or a <= 0.003:
        return
    c = ctx.c
    k1, k2 = clamp(u * 2), clamp(u * 2 - 1)
    if k1 > 0:
        c.drawLine(x - s, y - s, lerp(x - s, x + s, k1), lerp(y - s, y + s, k1), paint(CRIM, a, w))
    if k2 > 0:
        c.drawLine(x + s, y - s, lerp(x + s, x - s, k2), lerp(y - s, y + s, k2), paint(CRIM, a, w))


def loop(ctx, cx, cy, rx, ry, rgb, a=1.0, w=6.0, u=1.0):
    """a hand-drawn loop, drawn on over u"""
    if a <= 0.003 or u <= 0:
        return
    p = skia.Path()
    n = int(160 * u) + 2
    for i in range(n):
        q = 2 * math.pi * 1.06 * (i / 160) - 0.5
        k = 1 + 0.03 * math.sin(3 * q) + 0.04 * i / 160
        pt = (cx + rx * k * math.cos(q), cy + ry * k * math.sin(q))
        (p.lineTo if i else p.moveTo)(*pt)
    ctx.c.drawPath(p, paint(rgb, a, w))
    ctx.g.drawPath(p, paint(rgb, 0.6 * a, w + 4))


def question(ctx, x, y, size, t, t0, a=1.0, rgb=ORANGE):
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0, 0.4)
    pulse = 1.0 + 0.06 * math.sin(2 * math.pi * 1.1 * (t - t0))
    text(ctx, "?", x, y, size * sc * pulse, rgb, a * al, "c", "disp_sb", glow=0.6)


def stamp(ctx, s, x, y, size, t, t0, rgb=YEL, a=1.0, rot=-6.0):
    """a stamp that lands with a thump: big and faint, then down"""
    if t < t0 or a <= 0.003:
        return
    u = clamp((t - t0) / 0.28)
    sc = lerp(1.9, 1.0, out_cubic(u))
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    w = kit.width(s, size, "disp_sb") + size * 0.8
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -size * 1.0, w, size * 1.4), 12, 12)
    c.drawRRect(rr, paint(rgb, a * u, 6))
    text(ctx, s, 0, 0, size, rgb, a * u, "c", "disp_sb")
    c.restore()
    kit.ring(ctx, x, y - size * 0.3, t, t0 + 0.2, rgb, 30, 240, 0.7)


def crank(ctx, cx, cy, ang, rad, a=1.0, rgb=WHITE):
    """a crank arm on a gear's hub with a knob at radius rad; returns the knob position"""
    kx, ky = cx + rad * math.cos(ang), cy + rad * math.sin(ang)
    ctx.c.drawLine(cx, cy, kx, ky, paint(shade(rgb, 0.8), a, 12))
    ctx.c.drawCircle(cx, cy, 13, paint(rgb, a))
    ctx.c.drawCircle(kx, ky, 15, paint(AMBER, a))
    ctx.c.drawCircle(kx, ky, 15, paint(INK0, a, 2.5))
    return kx, ky


def speed_arrow(ctx, x, y, ang, length, rgb, a=1.0, label=None, size=34):
    x1, y1 = x + length * math.cos(ang), y + length * math.sin(ang)
    kit.arrow(ctx, (x, y), (x1, y1), rgb, a, 5, 18, glow=0.4)
    if label:
        text(ctx, label, x1 + 18 * math.cos(ang), y1 + 18 * math.sin(ang) + 12, size, rgb, a, "c", "disp_sb")


# ================================================================================================ the gearbox (chapter 3)
def flat_gear(ctx, cx, cy, n, m, phase, rgb=CYAN, a=1.0, sy=0.5, depth=16.0, holes=4):
    """a gear lying on the table, seen from above at an angle: a squashed gear with a thickness"""
    if a <= 0.003:
        return
    side, _ = gear_path(cx, cy + depth, n, m, phase, 0, sy)
    ctx.c.drawPath(side, paint(shade(rgb, 0.35), a))
    pth, rad = gear_path(cx, cy, n, m, phase, holes, sy)
    fill_path(ctx, pth, cx, cy, rad, rgb, a, 0.45)


def shaft(ctx, p0, p1, a=1.0, rgb=DIM, w=10.0):
    ctx.c.drawLine(*p0, *p1, paint(shade(rgb, 0.7), a, w))
    ctx.c.drawLine(p0[0], p0[1] - w * 0.25, p1[0], p1[1] - w * 0.25, paint(rgb, 0.7 * a, w * 0.3))


def differential(ctx, cx, cy, ang_l, ang_r, ang_c, a=1.0, size=150.0):
    """a bevel differential drawn in 2.5D: the ring (carrier) with its teeth, the two side gears and a spider"""
    if a <= 0.003:
        return
    c = ctx.c
    rx, ry = size, size * 0.55
    # the ring gear (the carrier) as a tilted circle with moving teeth marks
    c.drawOval(skia.Rect.MakeLTRB(cx - rx, cy - ry + 18, cx + rx, cy + ry + 18), paint(shade(AMBER, 0.35), a))
    c.drawOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), paint(shade(AMBER, 0.55), a))
    c.drawOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), paint(AMBER, a, 4))
    for k in range(36):
        q = ang_c + k * 2 * math.pi / 36
        x0, y0 = cx + rx * math.cos(q), cy + ry * math.sin(q)
        x1, y1 = cx + (rx - 16) * math.cos(q), cy + (ry - 9) * math.sin(q)
        c.drawLine(x0, y0, x1, y1, paint(INK0, 0.8 * a, 3))
    ctx.g.drawOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), paint(AMBER, 0.4 * a, 8))
    # side gears (left and right inputs) as upright bevel discs
    for sx_, ang in ((-1, ang_l), (1, ang_r)):
        gx = cx + sx_ * size * 0.48
        gear(ctx, gx, cy, 12, 6.5, ang, CYAN, a, 0, 0.3, sy=1.0)
    # spider gear across the middle, turning with the carrier
    gear(ctx, cx, cy - size * 0.18, 10, 5.5, ang_c * 3.0, LILAC, a, 0, 0.3, sy=0.45)


# ================================================================================================ the close
def curved_grid(ctx, cx, cy, R, bend, t, a=1.0, rgb=CYAN):
    """a grid plane (bend 0) that curls into the cap of a sphere (bend 1), seen from above at an angle; returns the
    plane-to-screen map P(u, w) even when the grid itself is invisible"""
    c = ctx.c
    tilt = 0.42

    def P(u, w):
        # u, w in [-1, 1] on the plane
        x, z = u * R, w * R
        if bend > 0:
            k = bend * 1.25 / R
            rr = math.hypot(x, z)
            if rr > 1e-6:
                ang = rr * k
                s = math.sin(ang) / k / rr
                x, z = x * s, z * s
                yv = (1 - math.cos(ang)) / k
            else:
                yv = 0.0
        else:
            yv = 0.0
        return cx + x, cy + z * tilt + yv * 0.9

    if a <= 0.003:
        return P
    n = 12
    for i in range(n + 1):
        u = -1 + 2 * i / n
        p = skia.Path()
        for j in range(41):
            q = P(u, -1 + 2 * j / 40)
            (p.lineTo if j else p.moveTo)(*q)
        c.drawPath(p, paint(rgb, 0.35 * a, 2))
        p = skia.Path()
        for j in range(41):
            q = P(-1 + 2 * j / 40, u)
            (p.lineTo if j else p.moveTo)(*q)
        c.drawPath(p, paint(rgb, 0.35 * a, 2))
    return P
