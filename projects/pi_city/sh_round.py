"""ROUND (2:25-3:03, "the only round one"). The three circles of the three rules, flat and side by side, each over its
own ghost: blocks' diamond, ordinary distance's circle, triangle streets' hexagon. "Turn the city": all three turn.
The diamond matches its ghost again only after a quarter turn (tick on "quarter"), the hexagon after a sixth (tick on
"sixth"); the round circle matches at every angle (tick on "turn it"). The circle moves to the centre with Pip inside
it: twelve equal arrows (no favourite direction), and Pip turns to face this way and that while every arrow stays the
same length. Waves, wheels and chance pop up, each with 3.14159. Footnote: the block rule is real too, a robot on a
warehouse grid and the wiring inside a chip, both measured in blocks."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd
from world import SKY, HEXC

W_ = C.word_time
T0 = C.end("r7") + 0.1
T_O1, T_TURN = C.start("o1"), C("turnit")
T_QUARTER, T_SIXTH = C("quarter"), W_("o2", "sixth")
T_O3, T_ANY = C.start("o3"), C("anyturn")
T_O3B, T_DIR = C.start("o3b"), C("direction")
T_O4, T_FACE = C.start("o4"), C("face")
T_WAVES, T_WHEELS, T_CHANCE = W_("o4", "waves"), W_("o4", "wheels"), W_("o4", "chance")
T_O5, T_GRIDS, T_CHIP, T_MEAS = C.start("o5"), C("grids"), W_("o5", "chip"), W_("o5", "measured")
T_END = C.end("o5") + 0.9

XS = [520.0, 960.0, 1400.0]
SY0, SR = 470.0, 165.0
RULE_COL = [ODD, YEL, HEXC]
MOVE0, MOVE1 = T_O3B - 0.4, T_O3B + 0.6      # the circle to the centre, the others away

pip_a = A.host(210.0, 1760.0, 960.0, -1.0, seed=8.8)
pip_a.key(-1.0, POSES["stand"])
pip_a.key(T_O1 + 0.4, POSES["think"], hold=1.0)
pip_a.key(T_TURN - 0.2, POSES["point"], hold=2.0)
pip_a.key(T_QUARTER - 0.1, POSES["cheer"], hold=0.5)
pip_a.key(T_SIXTH - 0.1, POSES["cheer"], hold=0.5)
pip_a.key(T_ANY - 0.2, POSES["present"], hold=1.0)
pip_a.look_w(-1.0, T_END, (960.0, 470.0))
pip_a.expr(-1.0, "think")
pip_a.expr(T_TURN, "determined")
pip_a.expr(T_QUARTER, "happy")
pip_a.expr(T_ANY, "grin")
pip_a.bake(t_end=T_O3B + 2.0)

CXC, CYC = 960.0, 560.0                       # the round circle at the centre, Pip inside it
pip_b = A.host(200.0, CXC, CYC + 160.0, 1.0, seed=8.8)
pip_b.key(-1.0, POSES["stand"])
pip_b.key(T_DIR - 0.2, POSES["present"], hold=1.0)
for k, tk in enumerate([T_FACE - 0.9, T_FACE - 0.45, T_FACE, T_FACE + 0.45]):
    pip_b.turn(tk, -1.0 if k % 2 == 0 else 1.0)
pip_b.key(T_WAVES - 0.2, POSES["point_up"], hold=0.6)
pip_b.key(T_WHEELS - 0.2, POSES["point_up"], hold=0.6)
pip_b.key(T_CHANCE - 0.2, POSES["cheer"], hold=0.8)
pip_b.key(T_GRIDS - 0.3, POSES["point"], hold=1.6)
pip_b.turn(T_CHIP - 0.4, -1.0)
pip_b.key(T_CHIP - 0.2, POSES["point"], hold=1.6)
pip_b.look_w(-1.0, T_O5, (CXC, CYC - 120))
pip_b.look_w(T_O5, T_END, (960.0, 520.0))
pip_b.expr(-1.0, "happy")
pip_b.expr(T_FACE - 0.9, "determined")
pip_b.expr(T_WAVES, "grin")
pip_b.mark(T_CHANCE + 0.1, "spark", 1.0)
pip_b.bake(t_end=T_END + 1.0)


def angle(k, t):
    """degrees turned: the diamond a quarter by "quarter", the hexagon a sixth by "sixth", the circle keeps turning"""
    if k == 0:
        return 90.0 * smoother(clamp((t - T_TURN) / (T_QUARTER - T_TURN)))
    if k == 2:
        return 60.0 * smoother(clamp((t - T_TURN) / (T_SIXTH - T_TURN)))
    return 40.0 * max(0.0, t - T_TURN)


def three(ctx, t, a):
    if a <= 0.003:
        return
    mv = smoother(clamp((t - MOVE0) / (MOVE1 - MOVE0)))
    kinds = ["diamond", "circle", "hexagon"]
    names = ["blocks", "straight lines", "triangle streets"]
    for k in range(3):
        sc, al = kit.pop(t, T0 + 0.3 + 0.2 * k)
        ka = a * al * (1 - mv if k != 1 else 1.0)
        if ka <= 0.003:
            continue
        x = lerp(XS[k], CXC, mv) if k == 1 else XS[k] + (k - 1) * 300 * mv
        y = lerp(SY0, CYC, mv) if k == 1 else SY0
        r = lerp(SR, 300.0, mv) * sc if k == 1 else SR * sc
        rot = math.radians(angle(k, t))
        # the ghost: where the shape started
        pe = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*DIM, 0.8 * ka), StrokeWidth=3, Style=skia.Paint.kStroke_Style)
        pe.setPathEffect(skia.DashPathEffect.Make([12, 10], 0))
        if kinds[k] == "circle":
            ctx.c.drawCircle(x, y, r, pe)
        else:
            n = 4 if k == 0 else 6
            ctx.c.drawPath(Wd.poly([(x + r * math.cos(2 * math.pi * j / n), y - r * math.sin(2 * math.pi * j / n))
                                    for j in range(n)]), pe)
        Wd.shape_icon(ctx, kinds[k], x, y, r, ka, RULE_COL[k], rot=rot, w=6)
        # a marker on the outline shows the turn (the circle's own outline cannot)
        mx, my = x + r * math.cos(rot), y - r * math.sin(rot)
        ctx.c.drawCircle(mx, my, 11, kit.paint(WHITE, ka))
        if mv < 0.5:
            A.text(ctx, names[k], x, y + SR + 70, 36, RULE_COL[k], ka * (1 - 2 * mv), "c", "disp_sb")
    # does it match itself?
    if mv < 0.99:
        ca = a * (1 - mv)
        if t > T_TURN + 0.3:
            A.text(ctx, "matches itself again after", 960, SY0 + SR + 128, 32, DIM, ca * appear(t, T_TURN + 0.3, 0.4),
                   "c", "disp_sb")
        for k, (ok_t, msg) in enumerate([(T_QUARTER, "a quarter turn"), (T_ANY - 0.1, "any turn"),
                                         (T_SIXTH, "a sixth of a turn")]):
            if t < T_TURN + 0.3:
                continue
            y = SY0 + SR + 190
            if t < ok_t:
                if k != 1 or t > T_O3 - 0.2:
                    Wd.tick_chip(ctx, "not yet", XS[k], y, 34, t, T_TURN + 0.3, ca, ok=False)
            else:
                Wd.tick_chip(ctx, msg, XS[k], y, 34, t, ok_t, ca)


def round_centre(ctx, t, a):
    """the round circle at the centre: twelve equal arrows, the same however Pip faces"""
    da = a * appear(t, T_DIR - 0.5, 0.5) * (1 - appear(t, T_O5 - 0.6, 0.5))
    if da <= 0.003:
        return
    R = 300.0
    spin = math.radians(25.0 * max(0.0, t - T_DIR))
    for k in range(12):
        th = 2 * math.pi * k / 12 + spin
        tk = T_DIR - 0.4 + 0.05 * k
        u = smooth(clamp((t - tk) / 0.4))
        x1, y1 = CXC + R * 0.92 * u * math.cos(th), CYC - R * 0.92 * u * math.sin(th)
        ctx.c.drawLine(CXC, CYC, x1, y1, kit.paint(SKY, da, 4))
        for s_ in (2.6, -2.6):
            ctx.c.drawLine(x1, y1, x1 - 18 * math.cos(-th + s_ / 6), y1 - 18 * math.sin(-th + s_ / 6),
                           kit.paint(SKY, da * u, 4))
    A.text(ctx, "the same in every direction", CXC, CYC - R - 40, 40, SKY, da, "c", "disp_sb")
    # waves, wheels and chance: the pi that keeps turning up
    for k, (tk, name) in enumerate([(T_WAVES, "waves"), (T_WHEELS, "wheels"), (T_CHANCE, "chance")]):
        if t < tk - 0.2:
            continue
        sc, al = kit.pop(t, tk - 0.2)
        x, y = [(330.0, 560.0), (1590.0, 400.0), (1590.0, 760.0)][k]
        ka = da * al
        A.card(ctx, x - 150, y - 120, 300, 240, ka, YEL, A.TILE, 16, 3)
        icon_y = y - 30
        if name == "waves":
            pth = skia.Path()
            for j in range(61):
                xx = x - 110 + 220 * j / 60
                yy = icon_y - 40 * math.sin(2 * math.pi * j / 30 + 3 * t)
                pth.moveTo(xx, yy) if j == 0 else pth.lineTo(xx, yy)
            ctx.c.drawPath(pth, kit.paint(SKY, ka, 5))
        elif name == "wheels":
            rr = 62
            ctx.c.drawCircle(x, icon_y, rr, kit.paint(WHITE, ka, 6))
            for j in range(6):
                th = 2 * math.pi * j / 6 - 2.0 * t
                ctx.c.drawLine(x, icon_y, x + rr * math.cos(th), icon_y + rr * math.sin(th), kit.paint(WHITE, ka, 3))
        else:
            A.icon(ctx, 5, x, icon_y, 140, ka, t)
        A.text(ctx, "3.14159", x, y + 92, 40, YEL, ka, "c", "mono_sb")


def footnote(ctx, t, a):
    """the block rule is real too: a robot on a warehouse grid, the wiring inside a chip"""
    fa = a * appear(t, T_O5 - 0.3, 0.5)
    if fa <= 0.003:
        return
    c = ctx.c
    # the warehouse: shelves on a grid, a robot driving along the aisles
    x0, y0, cell = 170.0, 300.0, 58.0
    A.card(ctx, x0 - 30, y0 - 80, 11 * cell + 60, 8 * cell + 150, fa, ODD, INK0, 18, 3)
    A.text(ctx, "a warehouse grid", x0 + 5.5 * cell, y0 - 30, 36, WHITE, fa, "c", "disp_sb")
    for i in range(11):
        for j in range(8):
            if i % 2 == 1 and 0 < j < 7:
                c.drawRoundRect(skia.Rect.MakeXYWH(x0 + i * cell + 6, y0 + j * cell + 6, cell - 12, cell - 12), 6, 6,
                                kit.paint(kit.hx("#2A3F66"), fa))
    route = [(0, 0), (0, 7), (4, 7), (4, 0), (8, 0), (8, 7), (10, 7)]
    pts = [(x0 + i * cell + cell / 2, y0 + j * cell + cell / 2) for i, j in route]
    u = clamp((t - (T_GRIDS - 1.0)) / 3.6)
    pth, (rx, ry) = Wd.path_upto(pts, u)
    Wd.stroke(ctx, pth, YEL, fa, 5)
    c.drawRoundRect(skia.Rect.MakeXYWH(rx - 20, ry - 20, 40, 40), 8, 8, kit.paint(kit.hx("#FF9E69"), fa))
    c.drawCircle(rx, ry, 7, kit.paint(INK0, fa))
    # the chip: traces that only run along the grid
    ca = a * appear(t, T_CHIP - 0.6, 0.5)
    if ca > 0.003:
        cx, cy, s = 1480.0, 520.0, 330.0
        A.card(ctx, cx - s / 2 - 70, cy - s / 2 - 110, s + 140, s + 200, ca, ODD, INK0, 18, 3)
        A.text(ctx, "inside a chip", cx, cy - s / 2 - 60, 36, WHITE, ca, "c", "disp_sb")
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - s / 2, cy - s / 2, s, s), 12, 12, kit.paint(kit.hx("#1B2A4A"), ca))
        for k in range(7):
            d = -s / 2 + s * (k + 0.5) / 7
            for (px, py, qx, qy) in ((cx + d, cy - s / 2, cx + d, cy - s / 2 - 22), (cx + d, cy + s / 2, cx + d, cy + s / 2 + 22),
                                     (cx - s / 2, cy + d, cx - s / 2 - 22, cy + d), (cx + s / 2, cy + d, cx + s / 2 + 22, cy + d)):
                c.drawLine(px, py, qx, qy, kit.paint(kit.hx("#C9B48A"), ca, 5))
        traces = [[(-0.4, -0.4), (-0.4, 0.1), (0.2, 0.1), (0.2, 0.4)], [(-0.3, 0.4), (-0.3, 0.25), (0.35, 0.25), (0.35, -0.3)],
                  [(0.0, -0.45), (0.0, -0.2), (-0.2, -0.2), (-0.2, 0.0)]]
        for k, tr in enumerate(traces):
            v = clamp((t - (T_CHIP - 0.4 + 0.3 * k)) / 1.0)
            pth, _ = Wd.path_upto([(cx + s * px, cy + s * py) for px, py in tr], v)
            Wd.stroke(ctx, pth, YEL, ca, 4)
    if t > T_MEAS - 0.2:
        Wd.tick_chip(ctx, "measured in blocks", 960, 940, 42, t, T_MEAS - 0.2, a)


def draw_ROUND(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    mid = a * (1 - appear(t, T_O5 - 0.6, 0.5))
    three(ctx, t, mid)
    round_centre(ctx, t, a)
    footnote(ctx, t, a)
    A.draw_pip(ctx, pip_a, t, a * (1 - appear(t, MOVE0, 0.5)))
    A.draw_pip(ctx, pip_b, t, a * appear(t, MOVE1 - 0.3, 0.5) * (1 - appear(t, C.end("o5"), 0.4)))
