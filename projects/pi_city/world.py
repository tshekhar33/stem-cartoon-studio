"""The world of film 1 ("Walk a Circle in This City and π Comes Out as 4"): the hub's grid city, seen from above at a
slant, and everything built on its ground plane.

- World units are blocks: (i, j) maps to the screen as (CX + i SX, CY + j SY), the hub's city (sh_geo.py), so the
  cold open matches the thumbnails and the hub's geometry stop. North is up the screen (negative j).
- The city's blocks can grow from the fountain, and flatten into a chessboard (the king's rule).
- `Walker`: Pip walking any route on the ground plane, the legs matched to the distance he covers (two baked walks,
  one each way, drawn at the route point).
- The rules: blocks (taxicab), a king's moves (chessboard), ordinary distance, the L^p slide between them
  (`pi_p`, Adler and Tanton) and triangle streets (the hexagon), all checked in verify_city.py.
- The series map: in the corner from "keep an eye on the map", one sixth of a turn on from the hub's.
"""
import bisect
import math
import random

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD

CX, CY, SX, SY = 1110.0, 640.0, 86.0, 46.0
N = 5
BLOCK_TOP, BLOCK_SIDE, BLOCK_EDGE = kit.hx("#1E3158"), kit.hx("#0D1833"), kit.hx("#36507F")
CHESS_L, CHESS_D = kit.hx("#3A5486"), kit.hx("#142445")
FOUNT = kit.hx("#5FD3E0")
HEXC = kit.hx("#8FA8FF")
SKY = A.SKY
PANEL_X = 330.0                       # the left column: the definition, the counters, the rule card


def Pt(i, j):
    return (CX + i * SX, CY + j * SY)


def poly(pts, closed=True):
    pth = skia.Path()
    pth.moveTo(*pts[0])
    for p in pts[1:]:
        pth.lineTo(*p)
    if closed:
        pth.close()
    return pth


def stroke(ctx, pth, rgb, a, w, glow=0.5):
    if a <= 0.003:
        return
    if glow:
        ctx.g.drawPath(pth, kit.paint(rgb, glow * a, w * 2.4))
    ctx.c.drawPath(pth, kit.paint(rgb, a, w))


# ================================================================================================ the city
def blocks(ctx, a, grow=1.0, chess=0.0, dim=0.0):
    """the city's 10 x 10 blocks round the fountain; grow 0-1 raises them outward from the fountain; chess 0-1
    flattens them into a chessboard (cells keep their places)"""
    if a <= 0.003:
        return
    c = ctx.c
    for j in range(-N, N):
        for i in range(-N, N):
            d = abs(i + 0.5) + abs(j + 0.5)
            ga = a * smooth(clamp(grow * 7.0 - d * 0.6)) * (1 - 0.6 * dim)
            if ga <= 0.003:
                continue
            x0, y0 = Pt(i, j)
            x1, y1 = Pt(i + 1, j + 1)
            ins = 9.0 * (1 - chess)
            hgt = (10.0 + 6.0 * ((i * 7 + j * 3) % 3)) * (1 - chess)
            top = skia.Rect.MakeLTRB(x0 + ins, y0 + ins * 0.6 - hgt, x1 - ins, y1 - ins * 0.6 - hgt)
            side = skia.Rect.MakeLTRB(x0 + ins, y1 - ins * 0.6 - hgt, x1 - ins, y1 - ins * 0.6)
            sq = CHESS_L if (i + j) % 2 == 0 else CHESS_D
            col = tuple(lerp(u, v, chess) for u, v in zip(BLOCK_TOP, sq))
            if hgt > 0.5:
                c.drawRect(side, kit.paint(BLOCK_SIDE, ga))
            r = 5.0 * (1 - chess)
            c.drawRoundRect(top, r, r, kit.paint(col, ga))
            c.drawRoundRect(top, r, r, kit.paint(BLOCK_EDGE, 0.8 * ga * (1 - chess), 1.5))


def streets(ctx, a, rgb=None):
    """the streets glow (where distance runs)"""
    if a <= 0.003:
        return
    for k in range(-N, N + 1):
        x0, y0 = Pt(k, -N); x1, y1 = Pt(k, N)
        ctx.g.drawLine(x0, y0, x1, y1, kit.paint(rgb or A.TEAL, 0.35 * a, 5))
        x0, y0 = Pt(-N, k); x1, y1 = Pt(N, k)
        ctx.g.drawLine(x0, y0, x1, y1, kit.paint(rgb or A.TEAL, 0.35 * a, 5))


def fountain(ctx, t, a, x=CX, y=CY, s=1.0):
    if a <= 0.003:
        return
    c = ctx.c
    for k in range(3):
        ph = (t / 1.6 + k / 3) % 1.0
        rr = (34 + 50 * ph) * s
        c.drawOval(skia.Rect.MakeXYWH(x - rr, y - rr / 2, 2 * rr, rr), kit.paint(FOUNT, 0.5 * a * (1 - ph), 2))
    c.drawOval(skia.Rect.MakeXYWH(x - 34 * s, y - 17 * s, 68 * s, 34 * s), kit.paint(FOUNT, 0.85 * a))
    c.drawOval(skia.Rect.MakeXYWH(x - 34 * s, y - 17 * s, 68 * s, 34 * s), kit.paint(WHITE, a, 3))


def flag(ctx, x, y, t, t0, a, rgb=YEL, size=1.0):
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0)
    fa = a * al
    s = sc * size
    c = ctx.c
    c.drawLine(x, y, x, y - 46 * s, kit.paint(CREAM, fa, 3))
    pth = skia.Path(); pth.moveTo(x, y - 46 * s); pth.lineTo(x + 26 * s, y - 38 * s); pth.lineTo(x, y - 30 * s)
    pth.close()
    c.drawPath(pth, kit.paint(rgb, fa))
    c.drawCircle(x, y, 5, kit.paint(rgb, fa))


CORNERS4 = sorted([(i, j) for i in range(-4, 5) for j in range(-4, 5) if abs(i) + abs(j) == 4],
                  key=lambda q: math.atan2(q[1], q[0]))


def diamond_route(r=4):
    """the 32-block street route round the diamond, through every flagged corner, clockwise from the top corner;
    each pair of steps goes inside first (to a corner 3 blocks out), then out to the next flag"""
    pts = [(0, -r)]
    for (di, dj, first) in [(1, 1, "j"), (-1, 1, "i"), (-1, -1, "j"), (1, -1, "i")]:
        for _ in range(r):
            i, j = pts[-1]
            if first == "j":
                pts += [(i, j + dj), (i + di, j + dj)]
            else:
                pts += [(i + di, j), (i + di, j + dj)]
    return pts


def path_upto(pts_screen, u):
    """the first fraction u of a polyline (by length), and the point reached"""
    L = [0.0]
    for a_, b_ in zip(pts_screen[:-1], pts_screen[1:]):
        L.append(L[-1] + math.hypot(b_[0] - a_[0], b_[1] - a_[1]))
    s = clamp(u) * L[-1]
    pth = skia.Path(); pth.moveTo(*pts_screen[0])
    end = pts_screen[0]
    for k in range(1, len(pts_screen)):
        if L[k] <= s:
            pth.lineTo(*pts_screen[k]); end = pts_screen[k]
        else:
            f = (s - L[k - 1]) / max(1e-9, L[k] - L[k - 1])
            a_, b_ = pts_screen[k - 1], pts_screen[k]
            end = (lerp(a_[0], b_[0], f), lerp(a_[1], b_[1], f))
            pth.lineTo(*end)
            break
    return pth, end


# ================================================================================================ Pip walking a route
class Walker:
    """Pip walking a route of screen points between t0 and t1 (eased), legs matched to the distance covered. Draws Pip
    standing at the route's end after t1 (the walk's own stop)."""

    def __init__(self, pts, t0, t1, height=170.0, seed=8.8, expr="determined", pace="brisk", ease=None):
        self.pts, self.t0, self.t1, self.ease = pts, t0, t1, ease or smoother
        self.L = [0.0]
        for a_, b_ in zip(pts[:-1], pts[1:]):
            self.L.append(self.L[-1] + math.hypot(b_[0] - a_[0], b_[1] - a_[1]))
        total = self.L[-1]
        self.pips, self.tabs = {}, {}
        for face in (1.0, -1.0):
            x0, x1 = (0.0, total) if face > 0 else (total, 0.0)
            p = A.host(height, x0, 500.0, face, seed=seed)
            p.key(-1.0, POSES["stand"]); p.expr(-1.0, expr)
            end = p.walk(0.0, x1, pace=pace)
            p.bake(t_end=end + 2.0)
            ts = [k / 240.0 for k in range(int((end + 0.6) * 240))]
            xs = [p.root(tt)[0] for tt in ts]
            if face < 0:
                xs = [total - x for x in xs]
            for k in range(1, len(xs)):                   # monotone for the lookup
                xs[k] = max(xs[k], xs[k - 1])
            self.pips[face], self.tabs[face] = p, (ts, xs, end)

    def s_at(self, t):
        return self.L[-1] * self.ease(clamp((t - self.t0) / (self.t1 - self.t0)))

    def where(self, s):
        k = max(1, min(len(self.pts) - 1, bisect.bisect_left(self.L, s)))
        a_, b_ = self.pts[k - 1], self.pts[k]
        f = clamp((s - self.L[k - 1]) / max(1e-9, self.L[k] - self.L[k - 1]))
        return (lerp(a_[0], b_[0], f), lerp(a_[1], b_[1], f)), (b_[0] - a_[0], b_[1] - a_[1])

    def face_at(self, s):
        k = max(1, min(len(self.pts) - 1, bisect.bisect_left(self.L, s)))
        for kk in range(k, 0, -1):                        # the last east-west step decides which way he faces
            dx = self.pts[kk][0] - self.pts[kk - 1][0]
            if abs(dx) > 1e-6:
                return 1.0 if dx > 0 else -1.0
        for kk in range(1, len(self.pts)):
            dx = self.pts[kk][0] - self.pts[kk - 1][0]
            if abs(dx) > 1e-6:
                return 1.0 if dx > 0 else -1.0
        return 1.0

    def point(self, t):
        return self.where(self.s_at(t))[0]

    def draw(self, ctx, t, a=1.0):
        if a <= 0.003:
            return
        s = self.s_at(t)
        (px, py), _ = self.where(s)
        face = self.face_at(s)
        p = self.pips[face]
        ts, xs, end = self.tabs[face]
        if t >= self.t1:
            tau = end + min(0.5, t - self.t1)
        elif t <= self.t0:
            tau = 0.0
        else:
            k = min(len(xs) - 1, bisect.bisect_left(xs, s))
            tau = ts[k]
        rx, ry = p.root(tau)
        c, g = ctx.c, ctx.g
        dx = px - (rx if face > 0 else rx)
        c.save(); c.translate(px - rx, py - p.ground)
        A.draw_pip(ctx, p, tau, a)
        c.restore()


# ================================================================================================ the rules
taxi = lambda v: abs(v[0]) + abs(v[1])
king = lambda v: max(abs(v[0]), abs(v[1]))


def lp_point(theta, q):
    """the point at angle theta on the unit circle of the L^p rule, with q = 1/p (q = 1 blocks, 1/2 straight lines,
    0 a king's moves)"""
    c, s_ = math.cos(theta), math.sin(theta)
    m = max(abs(c), abs(s_))
    if q <= 1e-4:
        r = 1.0 / m
    else:                                        # scaled, or cos^p + sin^p underflows to 0 for large p
        p = 1.0 / q
        r = 1.0 / (m * ((abs(c) / m) ** p + (abs(s_) / m) ** p) ** q)
    return r * c, r * s_


def _pi_q(q, n=4000):
    if q <= 1e-4:
        return 4.0
    p = 1.0 / q
    pts = [lp_point(math.pi / 2 * k / n, q) for k in range(n + 1)]
    per = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        dx, dy = abs(b[0] - a[0]), abs(b[1] - a[1])
        m = max(dx, dy)
        if m > 0:                                # scaled, or tiny steps to a large power underflow to 0
            per += m * ((dx / m) ** p + (dy / m) ** p) ** q
    return 4 * per / 2


# pi along the slide, tabulated once (u = 0 blocks, 0.5 straight lines, 1 a king's moves)
SLIDE_U = [k / 120 for k in range(121)]
SLIDE_PI = []
for _u in SLIDE_U:
    _q = 1.0 - _u if _u <= 0.5 else 1.0 - _u        # q from 1 (blocks) to 0.5 (straight) to 0 (king)
    SLIDE_PI.append(_pi_q(_q))
SLIDE_PI[0], SLIDE_PI[60], SLIDE_PI[-1] = 4.0, math.pi, 4.0


def slide_q(u):
    return 1.0 - clamp(u)


def slide_pi(u):
    u = clamp(u)
    k = min(119, int(u * 120))
    f = u * 120 - k
    return lerp(SLIDE_PI[k], SLIDE_PI[k + 1], f)


def lp_outline(q, r, rot=0.0, n=240, cx=CX, cy=CY, sx=SX, sy=SY):
    pts = []
    for k in range(n):
        th = 2 * math.pi * k / n
        x, y = lp_point(th, q)
        xr = x * math.cos(rot) - y * math.sin(rot)
        yr = x * math.sin(rot) + y * math.cos(rot)
        pts.append((cx + r * xr * sx, cy + r * yr * sy))
    return poly(pts)


# triangle streets: three directions, 60 degrees apart, one step = TRI blocks of the square city
TRI = 2.0
HEX_V = [(math.cos(math.pi * k / 3), -math.sin(math.pi * k / 3)) for k in range(6)]


def tri_pt(a_, b_):
    """lattice point a e1 + b e2 (e1 east, e2 60 degrees north of east), on screen"""
    x = TRI * (a_ + 0.5 * b_)
    y = -TRI * (math.sqrt(3) / 2) * b_
    return Pt(x, y)


def tri_grid(ctx, a, draw=(1.0, 1.0, 1.0), rgb=None, w=3.0, n=4):
    """the triangle city's streets, one family at a time (draw = how much of each family is drawn)"""
    if a <= 0.003:
        return
    rgb = rgb or DIM
    span = 9.0
    for fam, d in enumerate(draw):
        if d <= 0.003:
            continue
        for k in range(-n, n + 1):
            if fam == 0:                      # east-west streets
                p0, p1 = (-span, -TRI * math.sqrt(3) / 2 * k), (span, -TRI * math.sqrt(3) / 2 * k)
            else:
                ang = math.radians(60 if fam == 1 else 120)
                ox = TRI * k
                p0 = (ox - math.cos(ang) * span, math.sin(ang) * span)
                p1 = (ox + math.cos(ang) * span, -math.sin(ang) * span)
            q0, q1 = Pt(*p0), Pt(*p1)
            mx, my = (q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2
            hx_, hy_ = (q1[0] - q0[0]) / 2 * d, (q1[1] - q0[1]) / 2 * d
            ctx.c.save()
            ctx.c.clipRect(skia.Rect.MakeLTRB(CX - 5.2 * SX, CY - 5.2 * SY, CX + 5.2 * SX, CY + 5.2 * SY))
            ctx.c.drawLine(mx - hx_, my - hy_, mx + hx_, my + hy_, kit.paint(rgb, a, w))
            ctx.c.restore()


def hexagon_screen(r=1.0):
    return [Pt(TRI * r * x, TRI * r * y) for x, y in HEX_V]


# ================================================================================================ Gołąb's range
def _golab_values(n=2000, seed=1932):
    """the same 2,000 random rules as verify_city.py (symmetric convex polygons as unit circles)"""
    rnd = random.Random(seed)

    def pi_of(pts, norm):
        return sum(norm((b[0] - a[0], b[1] - a[1])) for a, b in zip(pts, pts[1:] + pts[:1])) / 2

    out = []
    for _ in range(n):
        m = rnd.randint(2, 9)
        angs = sorted(rnd.uniform(0, math.pi) for _ in range(m))
        radii = [rnd.uniform(0.5, 1.5) for _ in range(m)]
        pts = [(rr * math.cos(a_), rr * math.sin(a_)) for a_, rr in zip(angs, radii)]
        pts += [(-x, -y) for x, y in pts]
        pts = sorted(set(pts))

        def cross(o, a_, b_): return (a_[0] - o[0]) * (b_[1] - o[1]) - (a_[1] - o[1]) * (b_[0] - o[0])
        lo, up = [], []
        for p in pts:
            while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
            lo.append(p)
        for p in reversed(pts):
            while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
            up.append(p)
        hull = lo[:-1] + up[:-1]

        def gauge(v, hull=hull):
            best = 0.0
            for a_, b_ in zip(hull, hull[1:] + hull[:1]):
                nx, ny = b_[1] - a_[1], a_[0] - b_[0]
                h = a_[0] * nx + a_[1] * ny
                if h > 1e-12:
                    best = max(best, (v[0] * nx + v[1] * ny) / h)
            return best
        out.append(pi_of(hull, gauge))
    return out


GOLAB = _golab_values()


# ================================================================================================ panels and cards
def rule_card(ctx, a, name, rgb, x=PANEL_X, y=380.0, sub="the rule for distance"):
    if a <= 0.003:
        return
    A.card(ctx, x - 240, y, 480, 190, a, rgb, INK0, 18, 3)
    A.text(ctx, sub, x, y + 52, 34, DIM, a, "c", "disp_sb")
    A.text(ctx, name, x, y + 128, 56, rgb, a, "c", "disp_sb")


def pi_counter(ctx, t, a, s, rgb, x=PANEL_X, y=760.0, w=420.0, label="π in this city", ring_t=None, size=62):
    if a <= 0.003:
        return
    A.counter(ctx, x, y, w, s, rgb, a, label=label, h=110, size=size)
    if ring_t is not None and t > ring_t:
        kit.ring(ctx, x, y, t, ring_t, rgb, 40, 300, 0.9)


def tick_chip(ctx, s, x, y, size, t, t0, a=1.0, ok=True):
    """a chip with a drawn tick (or cross) before the words"""
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0)
    fa = a * al
    rgb = GOOD if ok else BAD
    w = kit.width(s, size * sc, "disp_sb") + size * 1.7
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.92 * sc, w, size * 1.28 * sc),
                               size * 0.3, size * 0.3)
    ctx.c.drawRRect(rr, kit.paint(INK0, 0.92 * fa))
    ctx.c.drawRRect(rr, kit.paint(rgb, fa, 3))
    cx, cy, r = x - w / 2 + size * 0.75, y - size * 0.28 * sc, size * 0.36 * sc
    if ok:
        pth = poly([(cx - r * 0.8, cy), (cx - r * 0.2, cy + r * 0.6), (cx + r * 0.9, cy - r * 0.7)], False)
    else:
        pth = poly([(cx - r * 0.7, cy - r * 0.7), (cx + r * 0.7, cy + r * 0.7)], False)
        pth.moveTo(cx + r * 0.7, cy - r * 0.7); pth.lineTo(cx - r * 0.7, cy + r * 0.7)
    ctx.c.drawPath(pth, kit.paint(rgb, fa, size * 0.13))
    A.text(ctx, s, x - w / 2 + size * 1.35, y, size * sc, WHITE, fa, "l", "disp_sb")


def crown(ctx, x, y, s, a=1.0):
    """a small gold crown, its base centred at (x, y)"""
    if a <= 0.003:
        return
    gold = kit.hx("#FFC21A")
    pth = poly([(x - s, y), (x - s, y - s * 0.9), (x - s * 0.5, y - s * 0.45), (x, y - s * 1.05),
                (x + s * 0.5, y - s * 0.45), (x + s, y - s * 0.9), (x + s, y)])
    ctx.g.drawPath(pth, kit.paint(gold, 0.4 * a))
    ctx.c.drawPath(pth, kit.paint(gold, a))
    ctx.c.drawPath(pth, kit.paint(INK0, a, 2.5))
    for k, xx in enumerate((x - s, x, x + s)):
        ctx.c.drawCircle(xx, y - (s * 1.05 if k == 1 else s * 0.9), s * 0.16, kit.paint(WHITE, a))


def shape_icon(ctx, kind, cx, cy, r, a=1.0, rgb=WHITE, rot=0.0, w=4.0, flat=True):
    """the circle of a rule, flat (not on the slanted ground): diamond, circle, square, hexagon"""
    if a <= 0.003:
        return
    if kind == "circle":
        pth = skia.Path(); pth.addCircle(cx, cy, r)
    else:
        n, off = {"diamond": (4, 0.0), "square": (4, 45.0), "hexagon": (6, 0.0)}[kind]
        if kind == "square":
            rr = r                                   # side 2r: a king's circle of radius r is a square of half-side r
            pts = [(cx + rr * x_, cy + rr * y_) for x_, y_ in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
            pts = [(cx + (px - cx) * math.cos(rot) - (py - cy) * math.sin(rot),
                    cy + (px - cx) * math.sin(rot) + (py - cy) * math.cos(rot)) for px, py in pts]
        else:
            pts = [(cx + r * math.cos(math.radians(off + 360 / n * k) + rot),
                    cy - r * math.sin(math.radians(off + 360 / n * k) + rot)) for k in range(n)]
        pth = poly(pts)
    ctx.g.drawPath(pth, kit.paint(rgb, 0.45 * a, w * 2.2))
    ctx.c.drawPath(pth, kit.paint(rgb, a, w))


# ================================================================================================ the series map
def map_overlay(ctx, t, t_map, t_end_hud, hide0=None, hide1=None):
    """from "keep an eye on the map": the map grows from the corner, turns one sixth (from the hub's orientation),
    lights geometry and goes back to the corner, where it stays"""
    t0, t1 = t_map - 0.5, t_map + 2.4
    if t < t0 or t > t_end_hud:
        return
    g = smooth(clamp((t - t0) / 0.6)) * (1 - smooth(clamp((t - (t1 - 0.6)) / 0.6)))
    rot = -60.0 * smooth(clamp((t - (t_map + 0.3)) / 1.0))
    lit = {0: smooth(clamp((t - (t_map + 0.9)) / 0.5))}
    a = 1.0
    if hide0 is not None:
        a *= 1 - vis(t, hide0, hide1, 0.4, 0.4)
    if a <= 0.003:
        return
    cx, cy, r = (lerp(A.HUD[i], A.BIG[i], g) for i in range(3))
    if g > 0.003:
        ctx.c.drawRect(skia.Rect.MakeWH(W, H), kit.paint(INK0, 0.5 * g))
    A.draw_map(ctx, cx, cy, r, rot, t, a, lit, {}, icons=1.0 if g > 0.2 else 0.0)
    if g > 0.003:
        A.text(ctx, "the map turns a sixth every episode", 960, 975, 40, CREAM, g, "c", "disp_sb")
