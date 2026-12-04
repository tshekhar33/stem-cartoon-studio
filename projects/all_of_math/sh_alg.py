"""ALGEBRA (chapter 3, 2:54-3:47, "the clock where 2 x 2 = -1"). The pond from the 1/2 = 3 film: five lily pads, 0 to
4, in a ring. The move is "times 2": Pip hops from pad 1 to 2, 4, then 8 (which wraps to 3), then 6 (which wraps to 1):
four hops and he is home. Two hops in a row is times 4, and on five pads 4 is one step short of 0, so 4 is -1:
2 x 2 = -1, and 2 is the square root of -1 here. Then the pond gives way to the number line: times -1 turns the
arrow half way round, the move that does half of that is a quarter turn (i), and Pip walks the half turn on a circle
of radius 1 while the counter measures the arc: exactly pi. The last line rolls a wheel in, and a three-cornered
shape behind it: does pi hide in things that roll?"""
import math

import skia

from film_base import *
import kit
import atlas as A
import pond as P
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD
from pip2 import Pip, OnCircle

T0 = A.interlude(2)[0] + 0.35
T_POND, T_X2 = C("pond"), C("times2")
LAND = [C("h2pad"), C("h4pad"), C("h3pad"), C("h1pad")]
T_X4, T_M1, T_SQRT = C("times4"), C("minus1"), C("sqrt")
T_HALF, T_QUART, T_I, T_HPI, T_ROLL = C("half"), C("quarter"), C("i"), C("halfpi"), C("roll")
T_A6 = C.start("a6")
T_LINE = C.start("a7") - 0.6                    # the pond gives way to the number line
T_A8 = C.start("a8")
T_END = A.interlude(3)[0] + 1.4

RING = P.RING5
ORDER = [1, 2, 4, 3, 1]
WRAP = {2: "8 → 3", 3: "6 → 1"}                 # the hop index whose landing wraps
NX, NY, UR = 960.0, 640.0, 300.0                 # the number line: origin and unit length

# ---- Pip on the pads
pip = A.host(200.0, *P.feet(RING.xy(1)), 1.0, seed=6.2)
hop = P.Hopper(pip, P.feet(RING.xy(1)))
pip.key(-1.0, POSES["stand"])
pip.key(T_POND + 0.3, POSES["present"], hold=1.0)
pip.key(T_X2 - 0.3, POSES["point_up"], hold=0.8)
for k, tl in enumerate(LAND):
    dur = 0.45 if k == 1 else 0.5
    hop.hop(tl - dur, dur, P.feet(RING.xy(ORDER[k + 1])), h=110.0, land_pose="point_up" if k == 3 else "stand")
pip.key(LAND[3] + 0.6, POSES["cheer"], hold=0.8)
pip.key(T_X4 - 0.2, POSES["point_up"], hold=1.0)
pip.key(T_M1 - 0.3, POSES["point"], hold=1.2)
pip.key(T_SQRT - 0.2, POSES["cheer"], hold=0.8)
pip.look_w(-1.0, T_X2, (960.0, 300.0))
pip.look_w(T_X2, LAND[3] + 0.4, lambda t: RING.xy(ORDER[min(4, 1 + sum(1 for tl in LAND if t > tl - 0.5))]))
pip.look_w(LAND[3] + 0.4, T_END, (960.0, 230.0))
pip.expr(-1.0, "happy")
pip.expr(T_X2, "determined")
pip.expr(LAND[3], "grin")
pip.mark(LAND[3] + 0.1, "spark", 1.0)
pip.expr(T_M1, "surprised")
pip.mark(T_M1 + 0.05, "!", 1.0)
pip.expr(T_SQRT, "grin")
pip.bake(t_end=T_LINE + 1.0)

# ---- Pip on the circle: he walks the half turn while the arc is measured
WALK0, WALK1 = T_A8 + 1.4, T_HPI - 0.15
pip2 = Pip(150.0, 0.0, 0.0, -1.0, mount=OnCircle(NX, NY, UR, 0.0, 0.0, outside=True), seed=5.1)
pip2.key(-1.0, POSES["stand"])
pip2.walk(WALK0, -math.pi * UR, pace="run")
pip2.key(T_HPI + 0.1, POSES["cheer"], hold=0.8)
pip2.key(T_ROLL - 0.4, POSES["point"], hold=1.2)
pip2.expr(-1.0, "determined")
pip2.expr(T_HPI, "grin")
pip2.mark(T_HPI + 0.1, "spark", 1.0)
pip2.bake(t_end=T_END + 1.0)


def arc_len(t):
    """the arc Pip has walked, in units of the radius"""
    x, _ = pip2.root(t)
    return clamp(-x / UR, 0.0, math.pi)


def pond(ctx, t, a):
    if a <= 0.003:
        return
    with kit.layer(ctx, a):
        P.bg(ctx.c, t)
    pa = [a * appear(t, T_POND - 0.3 + 0.15 * k, 0.35) for k in range(5)]
    lit = {}
    for i, tl in enumerate(LAND):
        lit[ORDER[i + 1]] = max(lit.get(ORDER[i + 1], 0.0), 0.9 * vis(t, tl - 0.05, tl + 1.2, 0.1, 0.5))
    if t > T_M1 - 0.2:
        lit[4] = max(lit.get(4, 0.0), vis(t, T_M1 - 0.2, T_LINE, 0.3, 0.5))
    labels = {}
    pts = [(k, *RING.xy(k), pa[k]) for k in range(5)]
    P.draw_ring(ctx, pts, t, a, lit=lit, labels=labels, scale_fn=RING.scale, ring=RING,
                num_rgb={4: ODD} if t > T_M1 else None)
    # the hops' trails, and the wraps
    for i, tl in enumerate(LAND):
        if t < tl - 0.5:
            continue
        ta = a * vis(t, tl - 0.4, T_X4 - 0.3, 0.2, 0.5)
        p0, p1 = P.feet(RING.xy(ORDER[i])), P.feet(RING.xy(ORDER[i + 1]))
        pth = skia.Path(); pth.moveTo(*p0)
        for j in range(1, 21):
            u = j / 20
            pth.lineTo(lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - 4 * 110 * 0.8 * u * (1 - u))
        p = kit.paint(RCOL[2], ta, 5)
        p.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
        ctx.c.drawPath(pth, p)
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - 150
        A.word(ctx, "× 2", mx, my, 40, RCOL[2], t, tl - 0.4, ta, "c", "disp_sb")
        if i in WRAP:
            A.pop_chip(ctx, WRAP[i], p1[0], p1[1] + 130, 38, t, tl, WHITE, ODD, ta)
    if t > LAND[0] - 0.6:
        n = sum(1 for tl in LAND if t > tl)
        A.counter(ctx, 300, 200, 220, f"hops: {n}", YEL, a * vis(t, LAND[0] - 0.6, T_X4 - 0.3, 0.3, 0.4), h=80, size=42)
    if t > LAND[3] + 0.2:
        A.word(ctx, "home", 960 - 300, 330, 46, GOOD, t, LAND[3] + 0.2, a * vis(t, LAND[3], T_X4 - 0.3, 0.2, 0.4))
    # 4 is one step short of 0
    if t > C.start("a5") - 0.2:
        sa = a * vis(t, C.start("a5") - 0.2, T_LINE, 0.3, 0.4)
        p0, p1 = RING.xy(4), RING.xy(0)
        q0, q1 = (p0[0] + 30, p0[1] - 50), (p1[0] - 80, p1[1] - 10)
        mid = ((q0[0] + q1[0]) / 2 - 20, min(q0[1], q1[1]) - 90)
        u_ = smooth(clamp((t - C.start("a5")) / 0.6))
        pth = skia.Path(); pth.moveTo(*q0)
        pts_ = []
        for j in range(1, 25):
            v = u_ * j / 24
            x_ = (1 - v) ** 2 * q0[0] + 2 * v * (1 - v) * mid[0] + v * v * q1[0]
            y_ = (1 - v) ** 2 * q0[1] + 2 * v * (1 - v) * mid[1] + v * v * q1[1]
            pth.lineTo(x_, y_); pts_.append((x_, y_))
        ctx.c.drawPath(pth, kit.paint(A.TEAL, sa, 6))
        if u_ > 0.9 and len(pts_) > 2:
            kit.arrow(ctx, pts_[-3], pts_[-1], A.TEAL, sa, 6, 22)
        lx = 0.25 * q0[0] + 0.5 * mid[0] + 0.25 * q1[0]
        ly = 0.25 * q0[1] + 0.5 * mid[1] + 0.25 * q1[1]
        A.text(ctx, "+1", lx, ly - 22, 44, A.TEAL, sa, "c", "black")
        if t > T_M1 - 0.2:
            A.pop_chip(ctx, "4 = −1", p0[0] - 10, p0[1] + 150, 50, t, T_M1, WHITE, ODD, sa)
    # the sums at the top
    ea = a * vis(t, T_X2 - 0.3, LAND[0] - 0.7, 0.3, 0.3)
    A.fm(ctx, "× 2", 960, 190, 110, YEL, ea)
    xa = a * vis(t, T_X4 - 0.4, T_A6 - 0.3, 0.3, 0.3)
    A.fm(ctx, "× 2 × 2 = × 4", 960, 190, 96, WHITE, xa, cols={8: YEL, 9: YEL, 10: YEL})
    ba = a * vis(t, T_A6 - 0.2, T_LINE, 0.3, 0.4)
    if ba > 0.003:
        P.big_eq(ctx, 960, 200, 120, "−1", ba, underline=clamp((t - T_A6) / 0.5), lhs="2 × 2", rhs_rgb=ODD)
        if t > T_SQRT - 0.3:
            A.pop_chip(ctx, "√−1 = 2  (and 3: 3 × 3 = 9 → 4)", 960, 320, 46, t, T_SQRT - 0.2, WHITE, YEL, ba)


def number_line(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    c.drawLine(NX - 520, NY, NX + 520, NY, kit.paint(CREAM, 0.8 * a, 4))
    for k in (-1, 0, 1):
        x = NX + k * UR
        c.drawLine(x, NY - 14, x, NY + 14, kit.paint(CREAM, a, 4))
        A.fm(ctx, {-1: "−1", 0: "0", 1: "1"}[k], x, NY + 66, 50, WHITE, a)
    # the arrow: times -1 turns it half way, a quarter turn is i
    ang = 0.0
    if t > T_HALF - 0.4:
        ang = 180.0 * smoother(clamp((t - (T_HALF - 0.4)) / 1.0))
    if t > T_QUART - 0.6:
        ang = 180.0 - 180.0 * smoother(clamp((t - (T_QUART - 0.6)) / 0.6)) + 90.0 * smoother(clamp((t - (T_QUART - 0.1)) / 0.9))
    aa = a * (1 - appear(t, T_A8 + 0.6, 0.5))
    tip = (NX + UR * math.cos(math.radians(ang)), NY - UR * math.sin(math.radians(ang)))
    kit.arrow(ctx, (NX, NY), tip, YEL, aa, 10, 34, glow=0.5)
    if t > T_HALF - 0.4:
        ha = aa * vis(t, T_HALF - 0.4, T_QUART - 0.6, 0.3, 0.3)
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(NX - 120, NY - 120, 240, 240), 0, -180 * smoother(clamp((t - (T_HALF - 0.4)) / 1.0)))
        c.drawPath(pth, kit.paint(ODD, ha, 5))
        A.pop_chip(ctx, "× (−1): a half turn", NX, NY - 380, 48, t, T_HALF, WHITE, ODD, ha)
    if t > T_QUART - 0.1:
        qa = aa * vis(t, T_QUART - 0.1, T_A8 + 0.4, 0.3, 0.3)
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(NX - 120, NY - 120, 240, 240), 0, -90 * smoother(clamp((t - (T_QUART - 0.1)) / 0.9)))
        c.drawPath(pth, kit.paint(RCOL[2], qa, 5))
        A.pop_chip(ctx, "a quarter turn", NX + 330, NY - 250, 44, t, T_QUART, WHITE, RCOL[2], qa)
        if t > T_I - 0.2:
            A.fm(ctx, "i", NX - 40, NY - UR - 10, 80, RCOL[2], qa * appear(t, T_I - 0.2, 0.3))
            A.pop_chip(ctx, "i × i = −1", NX - 330, NY - 250, 44, t, T_I + 0.2, WHITE, RCOL[2], qa)


def half_turn(ctx, t, a):
    """the half turn measured on a circle of radius 1: Pip walks it, the counter reads the arc"""
    ha = a * appear(t, T_A8 + 0.4, 0.6) * (1 - appear(t, T_ROLL - 1.0, 0.6))
    if ha <= 0.003:
        return
    c = ctx.c
    c.drawCircle(NX, NY, UR, kit.paint(DIM, 0.5 * ha, 3))
    c.drawLine(NX, NY, NX + UR, NY, kit.paint(A.SKY, ha, 4))
    A.text(ctx, "radius 1", NX + UR / 2, NY - 16, 36, A.SKY, ha, "c", "disp_sb")
    s = arc_len(t)
    pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(NX - UR, NY - UR, 2 * UR, 2 * UR), 0, -math.degrees(s))
    ctx.g.drawPath(pth, kit.paint(YEL, 0.5 * ha, 16))
    c.drawPath(pth, kit.paint(YEL, ha, 9))
    A.counter(ctx, NX, NY + 200, 460, f"{s:.5f}", YEL, ha, label="the half turn, measured along the arc", h=100, size=58)
    if t > T_HPI - 0.2:
        A.pop_chip(ctx, "half a turn = π", NX, NY - UR - 110, 60, t, T_HPI, WHITE, YEL, ha)
    A.draw_pip(ctx, pip2, t, ha)


def roll(ctx, t, a):
    ra = a * appear(t, T_ROLL - 1.2, 0.5)
    if ra <= 0.003:
        return
    u = (t - (T_ROLL - 1.2))
    gy = NY + 120
    ctx.c.drawLine(200, gy, 1720, gy, kit.paint(DIM, 0.8 * ra, 4))
    x = 300 + 260 * u
    r = 110
    ctx.c.drawCircle(x, gy - r, r, kit.paint(WHITE, ra, 6))
    ang = -math.degrees(260 * u / r)
    ctx.c.drawLine(x, gy - r, x + r * math.cos(math.radians(ang)), gy - r + r * math.sin(math.radians(ang)), kit.paint(YEL, ra, 5))
    x2 = x - 330
    rot = math.degrees(260 * u / (r * 1.0))
    top, bot = A.reuleaux_extent(2 * r, rot)
    ctx.c.drawPath(A.reuleaux_path(x2, gy - bot, 2 * r, rot), kit.paint(RCOL[3], 0.25 * ra))
    ctx.c.drawPath(A.reuleaux_path(x2, gy - bot, 2 * r, rot), kit.paint(WHITE, ra, 6))
    A.question(ctx, x2, gy - 2 * r - 60, 90, t, T_ROLL, ra)


def draw_ALGEBRA(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    pa = a * (1 - appear(t, T_LINE, 0.8))
    pond(ctx, t, pa)
    if pa > 0.003:
        P.draw_pip(ctx, pip, t, pa, hop)
        ca = pa * vis(t, T_POND + 0.6, T_X2 - 0.4, 0.4, 0.4)
        if ca > 0.003:
            A.card(ctx, 70, 120, 420, 150, ca, RCOL[2], INK0, 18, 3)
            A.text(ctx, "from the 1/2 = 3 video", 280, 180, 34, DIM, ca, "c", "disp_sb")
            A.text(ctx, "the same five pads", 280, 230, 38, WHITE, ca, "c", "disp_m")
    la = a * appear(t, T_LINE + 0.3, 0.6)
    number_line(ctx, t, la * (1 - appear(t, T_ROLL - 1.0, 0.5)))
    half_turn(ctx, t, a)
    roll(ctx, t, a)
