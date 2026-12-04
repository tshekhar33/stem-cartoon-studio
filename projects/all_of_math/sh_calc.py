"""CALCULUS (chapter 5, 4:39-5:23, "the infinite tower of squares"). Pip stacks square tiles of side 1, 1/2, 1/3 ...
(areas 1, 1/4, 1/9 ...); the total-area counter climbs and a plot of the running total flattens just under 1.65.
Euler's card (1734). The sine wave crosses zero at pi, 2pi, 3pi: Pip hops from crossing to crossing on the words.
One over each crossing, squared, added up: the counter settles on 1/6 exactly; times pi squared, the tiles total
pi^2/6; and sqrt(6 x total) lands on pi. The last line carries the total (1.64493) off to the next chapter."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD
from pip2 import Pip

T0 = A.interlude(4)[0] + 0.35
T_TILES, T_Q4, T_SETTLE, T_NAME, T_WAVE = C("tiles"), C("quarter4"), C("settle"), C("name"), C("wave")
T_SIXTH, T_P26, T_LANDS, T_WAVES = C("sixth"), C("pi2over6"), C("lands"), C("waves")
T_EULER = C.word_time("c3", "oiler")
T_C5, T_C6, T_C7, T_C8 = C.start("c5"), C.start("c6"), C.start("c7"), C.start("c8")
HOPS = [C.word_time("c4", "pi", 0), C.word_time("c4", "two"), C.word_time("c4", "three")]
T_END = A.interlude(5)[0] + 1.4

TX, TB, A0 = 420.0, 900.0, 210.0          # the tower: x, base, side of the first tile
NT = 22
TILE_T = [T_TILES, T_Q4, C.word_time("c1", "ninth"), C.word_time("c1", "sixteenth")]
F0 = C.word_time("c1", "forever")
TILE_T += [F0 + 0.12 * (k - 4) for k in range(4, NT)]
ZETA2 = math.pi ** 2 / 6

# ---- Pip stacks the tiles
pip = A.host(240.0, 700.0, TB, -1.0, seed=1.3)
pip.key(-1.0, POSES["stand"])
for tk in TILE_T[:4]:
    pip.key(tk - 0.55, POSES["carry"], hold=0.15)
    pip.key(tk - 0.15, POSES["hold_up"], hold=0.1)
pip.key(TILE_T[4] - 0.2, POSES["cheer"], hold=0.6)
pip.key(T_SETTLE - 0.3, POSES["point"], hold=1.2)
pip.key(T_NAME - 0.3, POSES["think"], hold=1.4)
pip.look_w(-1.0, F0, (TX, TB - 300))
pip.look_w(F0, T_C7 - 0.5, (1300.0, 400.0))
pip.look_w(T_C7 - 0.5, T_END, (1200.0, 380.0))
pip.key(T_LANDS - 0.2, POSES["cheer"], hold=0.8)
pip.key(T_C8 - 0.1, POSES["point"], hold=2.0)
pip.expr(-1.0, "determined")
pip.expr(F0, "surprised")
pip.expr(T_SETTLE, "happy")
pip.expr(T_NAME, "think")
pip.expr(T_LANDS, "grin")
pip.mark(T_LANDS + 0.1, "spark", 1.1)
pip.bake(t_end=T_END + 1.0)

# ---- Pip on the wave's axis, hopping crossing to crossing
WX0, WY, WU = 200.0, 600.0, 330.0          # the wave: x of 0, axis y, px per pi
hopper = Pip(170.0, WX0, WY, 1.0, seed=6.6)
hop = A.Hopper(hopper, (WX0, WY))
hopper.key(-1.0, POSES["stand"])
for k, th in enumerate(HOPS):
    hop.hop(th - 0.42, 0.42, (WX0 + (k + 1) * WU, WY), h=120.0, land_pose="point_up" if k == 2 else "stand")
hopper.key(T_SIXTH - 0.2, POSES["cheer"], hold=0.6)
hopper.key(T_LANDS - 0.2, POSES["cheer"], hold=0.6)
hopper.look_w(-1.0, T_END, (960.0, 250.0))
hopper.expr(-1.0, "happy")
hopper.expr(T_SIXTH, "grin")
hopper.mark(T_SIXTH + 0.1, "spark", 1.0)
hopper.bake(t_end=T_END + 1.0)


def n_tiles(t):
    return sum(1 for tk in TILE_T if t >= tk)


def total(t):
    """the tiles' total area: the placed tiles, then (after the last one) the rest of the series sped up"""
    n = n_tiles(t)
    s = sum(1 / k ** 2 for k in range(1, n + 1))
    if t > TILE_T[-1]:
        u = clamp((t - TILE_T[-1]) / (T_SETTLE - TILE_T[-1] + 0.4))
        s = lerp(s, ZETA2, smoother(u))
    return s


def tower(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    c.drawLine(TX - 260, TB, TX + 420, TB, kit.paint(DIM, a, 4))
    y = TB
    for k in range(1, NT + 1):
        side = A0 / k
        tk = TILE_T[k - 1]
        if t < tk - 0.5:
            break
        # the first four fly from Pip's hands; the rest drop in
        if k <= 4 and t < tk:
            u = smooth(clamp((t - (tk - 0.5)) / 0.5))
            hx_, hy_ = 640.0, TB - 260.0
            x = lerp(hx_, TX, u)
            yy = lerp(hy_, y - side, u) - 80 * math.sin(math.pi * u)
        else:
            x, yy = TX, y - side - (30 * (1 - smooth(clamp((t - (tk - 0.15)) / 0.15))) if k > 4 else 0)
        al = a * (appear(t, tk - 0.5, 0.2) if k <= 4 else appear(t, tk - 0.15, 0.12))
        r_ = skia.Rect.MakeXYWH(x - side / 2, yy, side, side)
        c.drawRect(r_, kit.paint(RCOL[4], 0.35 * al))
        c.drawRect(r_, kit.paint(WHITE, al, max(1.5, 4.0 / math.sqrt(k))))
        if k <= 4 and t >= tk:
            A.fm(ctx, ["1", "1/4", "1/9", "1/16"][k - 1], TX - side / 2 - 18, y - side / 2 + 14, max(30.0, 44 - 4 * k), WHITE, al, "r")
        y -= side
    if t > F0:
        A.text(ctx, "…forever", TX + 140, y - 10, 38, RCOL[4], a * appear(t, F0, 0.4), "l", "disp_sb")


def plot(ctx, t, a):
    """the running total against the number of tiles: it flattens just under 1.65"""
    if a <= 0.003:
        return
    c = ctx.c
    ox, oy, w, h = 1000.0, 760.0, 780.0, 380.0
    ymax = 1.8
    A.card(ctx, ox - 60, oy - h - 70, w + 110, h + 150, a, DIM, INK0, 18, 2)
    c.drawLine(ox, oy, ox + w, oy, kit.paint(CREAM, a, 3))
    c.drawLine(ox, oy, ox, oy - h, kit.paint(CREAM, a, 3))
    yl = oy - h * 1.65 / ymax
    p = kit.paint(ODD, a, 3); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
    c.drawLine(ox, yl, ox + w, yl, p)
    A.text(ctx, "1.65", ox + w + 10, yl + 12, 34, ODD, a, "l", "disp_sb")
    A.text(ctx, "tiles", ox + w - 10, oy + 44, 32, DIM, a, "r", "disp_sb")
    A.text(ctx, "total area", ox + 10, oy - h - 20, 32, DIM, a, "l", "disp_sb")
    n = max(1, n_tiles(t))
    shown = 40 if t > TILE_T[-1] else n
    grow = 40 if t > TILE_T[-1] + 0.5 else shown
    pth = skia.Path()
    s = 0.0
    for k in range(1, grow + 1):
        s += 1 / k ** 2
        x = ox + w * (k - 1) / 39
        yy = oy - h * s / ymax
        pth.moveTo(x, yy) if k == 1 else pth.lineTo(x, yy)
        c.drawCircle(x, yy, 6, kit.paint(RCOL[4], a))
    c.drawPath(pth, kit.paint(RCOL[4], a, 4))


def wave(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    c.drawLine(80, WY, 1840, WY, kit.paint(CREAM, 0.8 * a, 3))
    draw = smooth(clamp((t - (T_WAVE - 0.6)) / 1.2))
    pth = skia.Path()
    n = 300
    for i in range(int(n * draw) + 1):
        x = 80 + 1760 * i / n
        y = WY - 170 * math.sin(math.pi * (x - WX0) / WU)
        pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
    ctx.g.drawPath(pth, kit.paint(A.SKY, 0.4 * a, 12))
    c.drawPath(pth, kit.paint(A.SKY, a, 6))
    labels = ["π", "2π", "3π", "4π"]
    for k in range(4):
        x = WX0 + (k + 1) * WU
        tk = HOPS[k] if k < 3 else HOPS[2] + 0.4
        if t > tk - 0.3:
            sc, al = kit.pop(t, tk - 0.3)
            A.dot(ctx, x, WY, 12 * sc, YEL, a * al)
            A.fm(ctx, labels[k], x, WY + 80, 60 * sc, YEL, a * al)
    A.text(ctx, "every half turn", WX0 + 2.5 * WU, WY + 170, 40, DIM, a * appear(t, HOPS[2] + 0.5, 0.5), "c", "disp_sb")
    A.draw_pip(ctx, hopper, t, a, hop)


def sums(ctx, t, a):
    if a <= 0.003:
        return
    # one over each crossing, squared, added up -> 1/6
    sa = a * vis(t, T_C5 - 0.3, T_P26 - 0.3, 0.4, 0.4)
    if sa > 0.003:
        A.fm(ctx, "1/π² + 1/(2π)² + 1/(3π)² + … = 1/6", 960, 200, 64, WHITE, sa)
        s = sum(1 / (k * math.pi) ** 2 for k in range(1, 1 + max(1, int(1 + 400 * clamp((t - T_C5) / (T_SIXTH - T_C5)) ** 2))))
        if t >= T_SIXTH:
            s = 1 / 6
        A.counter(ctx, 960, 330, 380, f"{s:.5f}", YEL if t >= T_SIXTH else CREAM, sa, h=90, size=52)
    ma = a * appear(t, T_C6 + 0.4, 0.5)
    if ma > 0.003:
        A.fm(ctx, "× π²", 1500, 330, 60, YEL, ma * vis(t, T_C6 + 0.4, T_P26 + 0.6, 0.3, 0.3))
        A.fm(ctx, "1 + 1/4 + 1/9 + 1/16 + … = π²/6", 960, 200, 70, WHITE, ma * appear(t, T_P26 - 0.4, 0.4))


def finale(ctx, t, a):
    if a <= 0.003:
        return
    v = math.sqrt(6 * lerp(1.6, ZETA2, smoother(clamp((t - (T_C7 - 0.2)) / (T_LANDS - T_C7 + 0.2)))))
    s = "3.14159" if t >= T_LANDS else f"{v:.5f}"
    tower(ctx, t, a)                               # the tower and Pip stay on stage
    A.draw_pip(ctx, pip, t, a)
    A.counter(ctx, 1240, 380, 560, s, YEL, a, label="√(6 × the total)", h=120, size=72)
    if t > T_LANDS:
        kit.ring(ctx, 1240, 380, t, T_LANDS, YEL, 40, 380, 0.9)
    if t > T_C8 - 0.2:
        ca = a * appear(t, T_C8 - 0.2, 0.4)
        A.counter(ctx, 1240, 620, 440, "1.64493", RCOL[4], ca, label="the total: remember it", h=100, size=58,
                  frame=RCOL[4])


def draw_CALCULUS(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    ta = a * (1 - appear(t, T_WAVE - 1.0, 0.6))
    tower(ctx, t, ta)
    if ta > 0.003:
        A.draw_pip(ctx, pip, t, ta)
        ca = ta * appear(t, T_TILES - 0.3, 0.4)
        A.counter(ctx, 1390, 200, 420, f"{total(t):.5f}", YEL if t > T_SETTLE else CREAM, ca, label="total area",
                  h=100, size=58)
    plot(ctx, t, ta * appear(t, F0 + 0.2, 0.5))
    if t > T_EULER - 0.6:
        A.name_card(ctx, "Leonhard Euler", "1734", 790, 170, t, T_EULER - 0.6, T_WAVE - 0.6, RCOL[4])
    wa = a * appear(t, T_WAVE - 0.8, 0.6) * (1 - appear(t, T_C7 - 0.6, 0.5))
    wave(ctx, t, wa)
    sums(ctx, t, a * (1 - appear(t, T_C7 - 0.6, 0.5)))
    finale(ctx, t, a * appear(t, T_C7 - 0.4, 0.5))
