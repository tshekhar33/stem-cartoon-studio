"""SHAPES (chapter 4, 3:49-4:37, "wheels that aren't round"). Side view: Pip pushes a plank over round logs (the logs
roll at half the plank's speed) and it stays level. The logs become three-cornered rollers of the same width; Pip hops
on and rides, and the plank still rides flat while the rollers' centres bob (their traced path waves, the plank's
stays a straight line). Then one roller, big: two parallel bars turn round it and the width never changes (Reuleaux
triangle). It rolls one full turn beside a round log of the same width and both stop at pi x the width. Its three
arcs light up; Barbier's card (1860) brings a five-sided and a seven-sided roller and a smooth one with no arcs at all,
each "around = pi x width". A seven-sided 50p rolls between a coin machine's two jaws. Then the edge glows: pi hides in
edges; 1 + 1/4 + 1/9 + ... appears for the next chapter."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD
from pip2 import Pip
import mograph.stickrig3 as rig

T0 = A.interlude(3)[0] + 0.35
T_PLANK, T_THESE, T_FLAT, T_WIDTH, T_REUL = C("plank"), C("these"), C("flat"), C("width"), C("reuleaux")
T_PIW, T_ARCS, T_EVERY, T_POCKET, T_FOREVER = C("piw"), C("arcs"), C("every"), C("pocket"), C("forever")
T_S5, T_S6, T_S8 = C.start("s5"), C.start("s6"), C.start("s8")
T_BARB = C.word_time("s6", "eighteen")
T_END = A.interlude(4)[0] + 1.4

GROUND = 800.0
WR = 160.0                                # the rollers' width (round logs: diameter 160)
V = 52.0                                  # the plank's speed (px/s); the rollers move at half of it
rig.PACES["push"] = (V, 0.30)
MOVE0 = T_PLANK - 0.4
MOVE1 = T_WIDTH - 0.6
SWAP0, SWAP1 = T_THESE - 0.5, T_THESE + 0.4
PL0 = 120.0                               # the plank's left end at the start
PLEN = 940.0
ROLL_REL = [360.0, 640.0, 920.0]          # the rollers' starting x, relative to the plank's left end


def travel(t):
    return V * (clamp(t, MOVE0, MOVE1) - MOVE0)


def plank_x(t):
    return PL0 + travel(t)


def roller_x(k, t):
    return PL0 + ROLL_REL[k] + travel(t) / 2


def roller_rot(k, t):
    """turn of a roller in degrees: rolled distance over half the width"""
    return math.degrees((travel(t) / 2) / (WR / 2)) + 37.0 * k


# ---- Pip: pushes, hops on, rides; then the host beside the big roller
pip = A.host(200.0, PL0 - 40.0, GROUND, 1.0, seed=2.2)
pip.key(-1.0, POSES["stand"])
pip.key(MOVE0 - 0.3, POSES["push"])
t_push = pip.walk(MOVE0, PL0 - 40.0 + V * (T_THESE + 0.9 - MOVE0), pace="push")
pip.key(T_THESE + 0.9, POSES["stand"])
pip.bake(t_end=T_THESE + 1.2)

rider = Pip(170.0, 0.0, 0.0, 1.0, seed=9.4)
rider.key(-1.0, POSES["stand"])
rider.key(T_FLAT - 0.3, POSES["cheer"], hold=0.8)
rider.key(T_FLAT + 1.0, POSES["hands_hips"], hold=1.0)
rider.expr(-1.0, "happy")
rider.expr(T_FLAT, "grin")
rider.mark(T_FLAT + 0.1, "spark", 1.0)
rider.bake(t_end=MOVE1 + 2.0)
RIDE0 = T_THESE + 1.0                     # Pip hops on

host = A.host(230.0, 1810.0, 900.0, -1.0, seed=4.7)
host.key(-1.0, POSES["stand"])
host.key(T_WIDTH - 0.2, POSES["point"], hold=1.6)
host.key(T_REUL - 0.2, POSES["present"], hold=1.0)
host.key(T_PIW - 0.2, POSES["cheer"], hold=0.8)
host.key(T_ARCS - 0.2, POSES["point"], hold=1.2)
host.key(T_EVERY - 0.2, POSES["point_up"], hold=1.2)
host.key(T_POCKET - 0.4, POSES["hold_up"], hold=2.0)
host.key(T_FOREVER - 0.6, POSES["think"], hold=1.4)
host.look_w(-1.0, T_POCKET - 0.5, (760.0, 520.0))
host.look_w(T_POCKET - 0.5, T_END, (1300.0, 560.0))
host.expr(-1.0, "happy")
host.expr(T_PIW, "grin")
host.mark(T_PIW + 0.1, "spark", 1.0)
host.expr(T_FOREVER, "think")
host.mark(T_FOREVER + 0.1, "?", 1.2)
host.bake(t_end=T_END + 1.0)


def round_log(ctx, x, rot, a):
    c = ctx.c
    cy = GROUND - WR / 2
    c.drawCircle(x, cy, WR / 2, kit.paint(kit.hx("#8A5A34"), a))
    c.drawCircle(x, cy, WR / 2, kit.paint(kit.hx("#5B3A22"), a, 4))
    for r in (18, 36, 52):
        c.drawCircle(x, cy, r, kit.paint(kit.hx("#5B3A22"), 0.6 * a, 2))
    ang = math.radians(rot)
    c.drawLine(x, cy, x + WR / 2 * math.cos(ang), cy + WR / 2 * math.sin(ang), kit.paint(CREAM, 0.8 * a, 4))


def reul_roller(ctx, x, rot, a, rgb=None):
    top, bot = A.reuleaux_extent(WR, rot)
    cy = GROUND - bot
    c = ctx.c
    c.drawPath(A.reuleaux_path(x, cy, WR, rot), kit.paint(RCOL[3], 0.35 * a))
    c.drawPath(A.reuleaux_path(x, cy, WR, rot), kit.paint(rgb or WHITE, a, 5))
    c.drawCircle(x, cy, 6, kit.paint(A.SKY, a))
    return cy


def plank_scene(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    c.drawLine(0, GROUND + 2, W, GROUND + 2, kit.paint(DIM, a, 4))
    sw = smooth(clamp((t - SWAP0) / (SWAP1 - SWAP0)))
    cys = []
    for k in range(3):
        x, rot = roller_x(k, t), roller_rot(k, t)
        if sw < 1:
            round_log(ctx, x, rot, a * (1 - sw))
        if sw > 0:
            cys.append(reul_roller(ctx, x, rot, a * sw))
    # the centre's path waves, the plank's does not
    if t > T_FLAT - 1.5:
        ta = a * vis(t, T_FLAT - 1.5, MOVE1 + 0.6, 0.4, 0.4)
        k = 1
        pth = skia.Path()
        t_from = SWAP1
        n = 80
        for i in range(n + 1):
            tt = lerp(t_from, t, i / n)
            x, rot = roller_x(k, tt), roller_rot(k, tt)
            top, bot = A.reuleaux_extent(WR, rot)
            y = GROUND - bot
            pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
        c.drawPath(pth, kit.paint(A.SKY, ta, 3))
        A.text(ctx, "the roller's centre bobs", roller_x(1, t) - 40, GROUND - 160, 32, A.SKY, ta, "r", "disp_sb")
        y = GROUND - WR - 24
        p = kit.paint(YEL, ta, 3); p.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
        c.drawLine(PL0, y - 24, plank_x(t) + PLEN, y - 24, p)
        A.text(ctx, "the plank: dead level", plank_x(t) + PLEN - 10, y - 44, 34, YEL, ta, "r", "disp_sb")
    # the plank
    px = plank_x(t)
    r_ = skia.Rect.MakeLTRB(px, GROUND - WR - 22, px + PLEN, GROUND - WR)
    c.drawRoundRect(r_, 6, 6, kit.paint(kit.hx("#C89B62"), a))
    c.drawRoundRect(r_, 6, 6, kit.paint(kit.hx("#7A5530"), a, 3))
    # Pip: pushing, then riding
    if t < RIDE0:
        A.draw_pip(ctx, pip, t, a)
    else:
        u = clamp((t - RIDE0) / 0.5)
        x0, _ = pip.root(RIDE0)
        xr = lerp(x0, px + 120, u)
        yr = lerp(GROUND, GROUND - WR - 22, u) - 120 * 4 * u * (1 - u)
        c.save(); c.translate(xr, yr)
        ctx.g.save(); ctx.g.translate(xr, yr)
        rider.draw(c, t, alpha=a, shadow=False)
        c.restore(); ctx.g.restore()


def big_roller(ctx, t, a):
    """the width never changes; one full turn rolls pi x the width"""
    if a <= 0.003:
        return
    c = ctx.c
    w = 300.0
    cx, cy = 760.0, 520.0
    rot = 0.0
    roll_u = smooth(clamp((t - (T_S5 + 0.3)) / 4.0))
    gy = 860.0
    if t < T_S5:
        rot = 40.0 * (t - T_WIDTH)
        A.reuleaux_extent(w, rot)
        c.drawPath(A.reuleaux_path(cx, cy, w, rot), kit.paint(RCOL[3], 0.3 * a))
        c.drawPath(A.reuleaux_path(cx, cy, w, rot), kit.paint(WHITE, a, 6))
        # two parallel bars turning round it, always w apart
        ph = math.radians(30.0 * (t - T_WIDTH))
        top, bot = A.reuleaux_extent(w, rot - math.degrees(ph))
        nx, ny = math.sin(ph), -math.cos(ph)
        for d in (top, bot):
            px, py = cx - d * nx, cy - d * ny
            ux, uy = math.cos(ph), math.sin(ph)
            c.drawLine(px - 260 * ux, py - 260 * uy, px + 260 * ux, py + 260 * uy, kit.paint(YEL, a, 6))
        A.counter(ctx, 1260, 340, 330, "width w", YEL, a * appear(t, T_WIDTH - 0.2, 0.4), h=90, size=48)
        if t > T_REUL - 0.3:
            A.pop_chip(ctx, "Reuleaux triangle", cx, 140, 56, t, T_REUL - 0.2, WHITE, RCOL[3], a)
        return
    # rolling one full turn along the ground, beside a round log of the same width
    x0 = 300.0
    dist = math.pi * w * roll_u
    rot = math.degrees(dist / (w / 2))
    top, bot = A.reuleaux_extent(w, rot)
    x = x0 + dist
    c.drawLine(150, gy, 1500, gy, kit.paint(DIM, a, 4))
    c.drawCircle(x, gy - w / 2, w / 2, kit.paint(CREAM, 0.6 * a, 3))
    ang = math.radians(rot + 90)
    c.drawLine(x, gy - w / 2, x + w / 2 * math.cos(ang), gy - w / 2 + w / 2 * math.sin(ang), kit.paint(CREAM, 0.6 * a, 3))
    c.drawPath(A.reuleaux_path(x, gy - bot, w, rot), kit.paint(RCOL[3], 0.3 * a))
    c.drawPath(A.reuleaux_path(x, gy - bot, w, rot), kit.paint(WHITE, a, 6))
    c.drawLine(x0, gy + 30, x, gy + 30, kit.paint(YEL, a, 8))
    c.drawLine(x0, gy + 14, x0, gy + 46, kit.paint(YEL, a, 4))
    if roll_u > 0.99:
        c.drawLine(x, gy + 14, x, gy + 46, kit.paint(YEL, a, 4))
    A.counter(ctx, 1260, 340, 420, f"{dist / w:.5f}", YEL, a, label="distance ÷ width, one full turn", h=100, size=56)
    if t > T_PIW - 0.3:
        A.fm(ctx, "π × width", (x0 + x) / 2, gy + 100, 64, YEL, a * appear(t, T_PIW - 0.3, 0.4))


def family(ctx, t, a):
    """Barbier: every shape of constant width has perimeter pi x width"""
    if a <= 0.003:
        return
    c = ctx.c
    # the three arcs of the roller, each centred on the opposite corner
    w = 260.0
    cx, cy = 420.0, 520.0
    arcs = A._arcs(cx, cy, w, 0.0)
    v = A.reuleaux_vertices(cx, cy, w, 0.0)
    la = a * appear(t, T_ARCS - 0.2, 0.4)
    c.drawPath(A.reuleaux_path(cx, cy, w), kit.paint(RCOL[3], 0.25 * a))
    for k, (cen, a0, sw) in enumerate(arcs):
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(cen[0] - w, cen[1] - w, 2 * w, 2 * w), a0, sw)
        col = [YEL, ODD, A.SKY][k]
        c.drawPath(pth, kit.paint(lerp_c(WHITE, col, la), a, 7))
        if la > 0.01:
            c.drawCircle(*cen, 9, kit.paint(col, la))
    A.text(ctx, "three arcs", cx, cy + 230, 40, WHITE, la * vis(t, T_ARCS, T_EVERY - 0.3, 0.3, 0.3), "c", "disp_sb")
    # the others
    fa = a * appear(t, T_EVERY - 0.4, 0.5)
    shapes = [(900.0, "5-sided", lambda x, y: reuleaux_n(x, y, 5, 220.0, 0.3 * (t - T_EVERY))),
              (1250.0, "7-sided", lambda x, y: reuleaux_n(x, y, 7, 220.0, -0.25 * (t - T_EVERY))),
              (1600.0, "no arcs at all", lambda x, y: smooth_cw(x, y, 220.0, 0.2 * (t - T_EVERY)))]
    for k, (x, lab, fn) in enumerate(shapes):
        sc, al = kit.pop(t, T_EVERY - 0.4 + 0.25 * k)
        pa = fa * al
        if pa <= 0.003:
            continue
        pth = fn(x, cy)
        c.drawPath(pth, kit.paint(RCOL[3], 0.25 * pa))
        c.drawPath(pth, kit.paint(WHITE, pa, 6))
        A.text(ctx, lab, x, cy + 190, 36, DIM, pa, "c", "disp_sb")
    if t > T_EVERY + 0.6:
        A.fm(ctx, "around = π × width", 1250, 300, 64, YEL, a * appear(t, T_EVERY + 0.6, 0.5), cols={9: YEL})
    if t > T_BARB - 0.6:
        A.name_card(ctx, "Joseph-Émile Barbier", "1860", 1250, 180, t, T_BARB - 0.6, C.end("s6") + 0.2, RCOL[3])


def lerp_c(a_, b_, u):
    return tuple(lerp(x, y, u) for x, y in zip(a_, b_))


def reuleaux_n(cx, cy, n, w, rot):
    """a Reuleaux polygon with n (odd) corners and width w, turned by rot radians"""
    R = w / (2 * math.cos(math.pi / (2 * n)))
    v = [(cx + R * math.cos(rot - math.pi / 2 + 2 * math.pi * k / n), cy + R * math.sin(rot - math.pi / 2 + 2 * math.pi * k / n))
         for k in range(n)]
    h = (n - 1) // 2
    pth = skia.Path()
    for k in range(n):
        cen = v[k]
        p0, p1 = v[(k + h) % n], v[(k + h + 1) % n]
        a0 = math.degrees(math.atan2(p0[1] - cen[1], p0[0] - cen[0]))
        a1 = math.degrees(math.atan2(p1[1] - cen[1], p1[0] - cen[0]))
        sw = ((a1 - a0 + 180) % 360) - 180
        if k == 0:
            pth.moveTo(*p0)
        pth.arcTo(skia.Rect.MakeXYWH(cen[0] - w, cen[1] - w, 2 * w, 2 * w), a0, sw, False)
    pth.close()
    return pth


def smooth_cw(cx, cy, w, rot):
    """a smooth curve of constant width w with no circular arcs: support function h = w/2 + b cos 3(theta)"""
    b = w / 2 / 10.0
    pth = skia.Path()
    for i in range(241):
        th = 2 * math.pi * i / 240
        h = w / 2 + b * math.cos(3 * (th - rot))
        dh = -3 * b * math.sin(3 * (th - rot))
        x = cx + h * math.cos(th) - dh * math.sin(th)
        y = cy + h * math.sin(th) + dh * math.cos(th)
        pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
    pth.close()
    return pth


def coins(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    gx, gy = 1180.0, 560.0
    w = 210.0
    # the coin machine's gauge: two jaws w apart
    c.drawRect(skia.Rect.MakeXYWH(gx - 420, gy - w / 2 - 40, 840, 40), kit.paint(DIM, a))
    c.drawRect(skia.Rect.MakeXYWH(gx - 420, gy + w / 2, 840, 40), kit.paint(DIM, a))
    A.text(ctx, "coin machine: it measures width", gx, gy - w / 2 - 70, 38, DIM, a, "c", "disp_sb")
    u = t - T_POCKET
    x = gx - 300 + 120 * u
    rot = 70.0 * u
    pth = reuleaux_n(x, gy, 7, w, math.radians(rot))
    c.drawPath(pth, kit.paint(kit.hx("#C9CED6"), a))
    c.drawPath(pth, kit.paint(kit.hx("#8A939F"), a, 5))
    A.text(ctx, "50p", x, gy + 22, 64, kit.hx("#3A4250"), a, "c", "black")
    A.pop_chip(ctx, "the same width every way round", gx, gy + w / 2 + 110, 40, t, T_POCKET + 2.0, WHITE, GOOD, a)


def edge(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    cx, cy, w = 760.0, 520.0, 300.0
    u = smooth(clamp((t - (T_S8 - 0.2)) / 1.4))
    pth = A.reuleaux_path(cx, cy, w, 0.0)
    c.drawPath(pth, kit.paint(RCOL[3], 0.25 * a))
    meas = skia.PathMeasure(pth, False)
    seg = skia.Path()
    meas.getSegment(0, meas.getLength() * u, seg, True)
    ctx.g.drawPath(seg, kit.paint(YEL, 0.5 * a, 16))
    c.drawPath(pth, kit.paint(WHITE, a, 5))
    c.drawPath(seg, kit.paint(YEL, a, 9))
    A.pi_glyph(ctx, cx, cy + 40, 140, a * appear(t, T_S8 + 0.8, 0.4))
    if t > T_FOREVER - 0.8:
        A.fm(ctx, "1 + 1/4 + 1/9 + 1/16 + …", 1400, 540, 60, WHITE, a * appear(t, T_FOREVER - 0.8, 0.5))


def draw_SHAPES(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    pa = a * (1 - appear(t, MOVE1 + 0.2, 0.6))
    plank_scene(ctx, t, pa)
    ba = a * appear(t, MOVE1 + 0.5, 0.6) * (1 - appear(t, T_S6 - 0.6, 0.5))
    big_roller(ctx, t, ba)
    fa = a * appear(t, T_S6 - 0.3, 0.5) * (1 - appear(t, T_POCKET - 0.9, 0.5))
    family(ctx, t, fa)
    ca = a * appear(t, T_POCKET - 0.6, 0.5) * (1 - appear(t, T_S8 - 0.6, 0.5))
    coins(ctx, t, ca)
    ea = a * appear(t, T_S8 - 0.4, 0.5)
    edge(ctx, t, ea)
    if t > MOVE1:
        A.draw_pip(ctx, host, t, a * appear(t, MOVE1 + 0.4, 0.5))
