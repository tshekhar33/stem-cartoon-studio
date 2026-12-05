"""CITY (0:31-1:20, "a circle is a rule"). A plain plane with the fountain: Pip walks an ordinary circle on a rope
(every point the same distance from the centre). A straight ruler from the fountain: distance is a rule too, and the
rule card reads "straight lines". The blocks rise, the streets glow, the ruler is crossed out and the card turns to
"blocks"; Pip walks back to the fountain, then four blocks east. Routes of four blocks (4 + 0, 3 + 1, 2 + 2, then
1 + 3 and 0 + 4) all end on one slanted line; flags go on all sixteen corners and the circle comes out as a diamond.
Around: the street route traced, 32 blocks; across: 8; pi = 4.00000. The staircase trick appears as an inset and is
crossed out ("a mistake"); "nothing is wrong here", and the rule card comes back: blocks."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd
from world import Pt, PANEL_X, SKY

W_ = C.word_time
T0 = C.end("h7") + 0.1
T_C1, T_DIST = C.start("c1"), C("distance")
T_C2, T_TOO = C.start("c2"), C("too")
T_C3, T_STREETS, T_BLOCKS = C.start("c3"), C("streets"), W_("c3", "blocks")
T_C4 = C.start("c4")
T_R31, T_R22 = W_("c4", "three"), C("twotwo")
T_EVERY, T_LINE = W_("c4", "every"), W_("c4", "slanted")
T_FOURB, T_DIAM = C("fourb"), C("diamond")
T_AROUND, T_ACROSS, T_IS4 = C("around"), C("across"), C("is4")
T_STAIR, T_MISTAKE = C("staircase"), W_("c6", "mistake")
T_NOTHING, T_CHANGED, T_PI_CH = W_("c7", "nothing"), C("changed"), W_("c7", "pi")
T_END = C.end("c7") + 0.9

R = 4.0
# Pip: the rope circle (ordinary distance), back to the fountain, then four blocks east
CIRCLE = [(Wd.CX + R * Wd.SX * math.cos(-math.pi / 2 + 2 * math.pi * k / 72),
           Wd.CY + R * Wd.SY * math.sin(-math.pi / 2 + 2 * math.pi * k / 72)) for k in range(73)]
walk_circle = Wd.Walker(CIRCLE, T_C1 + 0.3, T_DIST + 0.2, height=150.0, seed=8.8, expr="happy", pace="brisk")
walk_back = Wd.Walker([Pt(0, -4), Pt(0, 0)], T_STREETS + 0.2, T_BLOCKS - 0.2, height=150.0, seed=8.8, pace="brisk")
walk_east = Wd.Walker([Pt(0, 0), Pt(4, 0)], T_C4 - 0.05, W_("c4", "east") + 0.6, height=150.0, seed=8.8,
                      expr="determined", pace="brisk")

EX, EY = Pt(4, 0)
pip = A.host(150.0, EX, EY, 1.0, seed=8.8)
pip.key(-1.0, POSES["stand"])
pip.turn(T_R31 - 0.5, -1.0)
pip.key(T_R31 - 0.3, POSES["point"], hold=4.0)
pip.key(T_DIAM - 0.2, POSES["gasp"], hold=0.8)
pip.key(T_AROUND - 0.3, POSES["point"], hold=3.0)
pip.key(T_IS4 - 0.1, POSES["cheer"], hold=0.8)
pip.key(T_STAIR - 0.2, POSES["shrug"], hold=1.4)
pip.key(T_CHANGED - 0.3, POSES["point_up"], hold=1.0)
pip.look_w(-1.0, T_DIAM - 0.5, (Wd.CX + 120, Wd.CY - 120))
pip.look_w(T_DIAM - 0.5, T_END, (PANEL_X, 600.0))
pip.expr(-1.0, "happy")
pip.expr(T_DIAM, "surprised")
pip.mark(T_DIAM + 0.05, "!", 1.0)
pip.expr(T_IS4, "grin")
pip.mark(T_IS4 + 0.1, "spark", 1.1)
pip.expr(T_STAIR, "think")
pip.expr(T_CHANGED, "happy")
pip.bake(t_end=T_END + 1.0)

ROUTES = [((4, 0),), ((3, 0), (3, -1)), ((2, 0), (2, -2)), ((1, 0), (1, -3)), ((0, -4),)]
ROUTE_T = [T_C4 - 0.05, T_R31 - 0.1, T_R22 - 0.2, T_EVERY - 0.2, T_EVERY + 0.15]
AROUND = [Pt(*p) for p in Wd.diamond_route()]
AR0, AR1 = T_AROUND - 0.2, T_AROUND + 1.9
AC0, AC1 = T_ACROSS - 0.5, T_ACROSS + 0.4


def plane(ctx, t, a):
    """the plain plane: the fountain, the rope circle, the straight ruler"""
    Wd.fountain(ctx, t, a)
    ca = a * (1 - appear(t, T_C3, 0.6))
    u = walk_circle.s_at(t) / walk_circle.L[-1]
    if ca > 0.003 and t > T_C1:
        pth, end = Wd.path_upto(CIRCLE, u)
        Wd.stroke(ctx, pth, SKY, ca, 5)
        if t < T_DIST + 0.3:                                # the rope, fountain to Pip's hand
            px, py = walk_circle.point(t)
            ctx.c.drawLine(Wd.CX, Wd.CY, px, py - 70, kit.paint(CREAM, ca * 0.9, 2.5))
        ra = ca * appear(t, T_DIST - 0.2, 0.3)
        if ra > 0.003:                                      # the radius: the same distance everywhere
            x1, y1 = CIRCLE[9]
            ctx.c.drawLine(Wd.CX, Wd.CY, x1, y1, kit.paint(WHITE, ra, 4))
            A.text(ctx, "4", (Wd.CX + x1) / 2 + 22, (Wd.CY + y1) / 2 - 8, 44, WHITE, ra, "c", "black")


def ruler(ctx, t, a):
    """the straight ruler: as the crow flies (drawn over the blocks, which then cross it out)"""
    sa = a * vis(t, T_TOO - 0.5, T_BLOCKS + 0.8, 0.4, 0.5)
    if sa > 0.003:
        x1, y1 = Pt(3, -2.6)
        v = smooth(clamp((t - (T_TOO - 0.5)) / 0.6))
        xe, ye = lerp(Wd.CX, x1, v), lerp(Wd.CY, y1, v)
        ctx.c.drawLine(Wd.CX, Wd.CY, xe, ye, kit.paint(SKY, sa, 6))
        ctx.g.drawLine(Wd.CX, Wd.CY, xe, ye, kit.paint(SKY, 0.5 * sa, 12))
        for k in range(1, 9):                               # ruler ticks
            f = k / 9 * v
            tx, ty = lerp(Wd.CX, x1, f), lerp(Wd.CY, y1, f)
            ctx.c.drawLine(tx - 6, ty - 9, tx + 6, ty + 9, kit.paint(SKY, sa, 2.5))
        A.chip(ctx, "straight line", xe + 30, ye - 40, 34, WHITE, SKY, sa * appear(t, T_TOO, 0.3))
        if t > T_STREETS + 0.6:
            A.P.crossout(ctx, Wd.CX + 40, Wd.CY - 10, x1 - 40, y1 + 30, t, T_STREETS + 0.6, sa, 8, BAD)


def city(ctx, t, a):
    grow = smooth(clamp((t - (T_C3 - 0.3)) / 1.5))
    Wd.blocks(ctx, a, grow)
    Wd.streets(ctx, a * vis(t, T_STREETS - 0.2, T_C4 + 0.4, 0.3, 0.6))
    # routes of four blocks, all ending on the slanted line
    ra = a * (1 - appear(t, T_FOURB - 0.4, 0.5))
    for k, (pts, tk) in enumerate(zip(ROUTES, ROUTE_T)):
        if t < tk or ra <= 0.003:
            continue
        full = [Pt(0, 0)] + [Pt(*p) for p in pts]
        u = clamp((t - tk) / 0.7) if k > 0 else walk_east.s_at(t) / walk_east.L[-1]
        pth, end = Wd.path_upto(full, u)
        Wd.stroke(ctx, pth, YEL, ra * (0.95 - 0.1 * k), 5)
        if u >= 1:
            i, j = pts[-1]
            Wd.flag(ctx, *Pt(i, j), t, tk + 0.7, ra)
            if k < 3:
                A.word(ctx, f"{4 - k} + {k}", Pt(i, j)[0] + 52, Pt(i, j)[1] + 34, 30, YEL, t, tk + 0.7, ra, "c", "black")
    la = a * vis(t, T_LINE - 0.3, T_FOURB + 0.6, 0.3, 0.5)
    if la > 0.003:
        p0, p1 = Pt(4.6, 0.6), Pt(-0.6, -4.6)
        pe = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*WHITE, la), StrokeWidth=4, Style=skia.Paint.kStroke_Style)
        pe.setPathEffect(skia.DashPathEffect.Make([16, 12], -(t * 40) % 28))
        ctx.c.drawLine(*p0, *p1, pe)
        ctx.g.drawLine(*p0, *p1, kit.paint(WHITE, 0.4 * la, 10))
    # all sixteen corners, the diamond
    for n, (i, j) in enumerate(Wd.CORNERS4):
        Wd.flag(ctx, *Pt(i, j), t, T_FOURB - 0.1 + 0.09 * n, a)
    da = a * appear(t, T_DIAM - 0.4, 0.5)
    if da > 0.003:
        draw = smooth(clamp((t - (T_DIAM - 0.4)) / 0.8))
        pts = [Pt(0, -4), Pt(4, 0), Pt(0, 4), Pt(-4, 0), Pt(0, -4)]
        pth, _ = Wd.path_upto(pts, draw)
        Wd.stroke(ctx, pth, WHITE, da, 5)
    # around: the street route traced; across: eight blocks through the fountain
    if t > AR0:
        u = clamp((t - AR0) / (AR1 - AR0))
        pth, (x, y) = Wd.path_upto(AROUND, u)
        aa = a * (1 - appear(t, T_STAIR - 0.4, 0.5) * 0.5)
        Wd.stroke(ctx, pth, YEL, aa, 5)
        if u < 1:
            ctx.c.drawCircle(x, y, 10, kit.paint(YEL, aa))
    if t > AC0:
        v = clamp((t - AC0) / (AC1 - AC0)) * 8
        p0, p1 = Pt(-4, 0), Pt(-4 + v, 0)
        ctx.g.drawLine(*p0, *p1, kit.paint(ODD, 0.5 * a, 12))
        ctx.c.drawLine(*p0, *p1, kit.paint(ODD, a, 6))


def panel(ctx, t, a):
    x = PANEL_X
    da = a * vis(t, T_C1 - 0.1, T_TOO - 0.3, 0.4, 0.4)
    if da > 0.003:
        A.card(ctx, x - 250, 150, 500, 150, da, SKY, INK0, 18, 3)
        A.text(ctx, "a circle:", x, 205, 38, SKY, da, "c", "disp_sb")
        A.text(ctx, "every point the same", x, 248, 34, WHITE, da, "c", "disp_m")
        A.text(ctx, "distance from a centre", x, 286, 34, WHITE, da, "c", "disp_m")
    # the rule card: straight lines, then blocks
    ra = a * vis(t, T_TOO - 0.2, T_AROUND - 0.6, 0.3, 0.4)
    if ra > 0.003:
        m = smooth(clamp((t - (T_BLOCKS - 0.2)) / 0.5))
        A.card(ctx, x - 240, 380, 480, 190, ra, tuple(lerp(p, q, m) for p, q in zip(SKY, ODD)), INK0, 18, 3)
        A.text(ctx, "your rule for distance" if m < 0.5 else "this city's rule", x, 432, 34, DIM, ra, "c", "disp_sb")
        A.text(ctx, "straight lines", x, 510, 56, SKY, ra * (1 - m), "c", "disp_sb")
        A.text(ctx, "blocks", x, 510, 56, ODD, ra * m, "c", "disp_sb")
    fa = a * appear(t, T_AROUND - 0.5, 0.4)
    if fa > 0.003:
        A.fm(ctx, "π = around ÷ across", x, 250, 60, WHITE, fa, "c", cols={0: YEL})
    ca = a * vis(t, T_AROUND - 0.4, T_STAIR - 0.6, 0.3, 0.5)
    if ca > 0.003:
        n_ar = int(clamp((t - AR0) / (AR1 - AR0)) * 32 + 1e-6)
        n_ac = int(clamp((t - AC0) / (AC1 - AC0)) * 8 + 1e-6)
        A.counter(ctx, x - 120, 420, 210, f"{n_ar}", YEL, ca, label="around", h=88)
        A.counter(ctx, x + 120, 420, 210, f"{n_ac}" if t > AC0 else "-", ODD, ca, label="across", h=88)
        if t > T_IS4 - 1.6:
            A.fm(ctx, "32 ÷ 8 = 4", x, 560, 76, WHITE, ca * appear(t, T_IS4 - 1.6, 0.4), "c", cols={9: ODD})
    pa = a * appear(t, T_IS4 - 0.1, 0.25)
    if pa > 0.003:
        Wd.pi_counter(ctx, t, pa, "4.00000", ODD, ring_t=T_IS4)
        if t > T_PI_CH - 0.1:
            kit.ring(ctx, x, 760, t, T_PI_CH - 0.1, ODD, 40, 260, 0.7)
    # the staircase trick: the famous wrong picture, crossed out
    sa = a * vis(t, T_STAIR - 0.5, T_NOTHING + 0.3, 0.4, 0.4)
    if sa > 0.003:
        ix, iy, r = x, 470, 105
        A.card(ctx, ix - 220, iy - 160, 440, 330, sa, BAD, INK0, 18, 3)
        ctx.c.drawCircle(ix, iy, r, kit.paint(WHITE, sa, 3))
        pth = skia.Path()
        n = 24
        for k in range(n + 1):                       # a staircase hugging the circle
            th = 2 * math.pi * k / n
            px, py = ix + r * math.cos(th), iy + r * math.sin(th)
            th2 = 2 * math.pi * (k + 1) / n
            qx, qy = ix + r * math.cos(th2), iy + r * math.sin(th2)
            if k == 0:
                pth.moveTo(px, py)
            pth.lineTo(qx, py); pth.lineTo(qx, qy)
        ctx.c.drawPath(pth, kit.paint(ODD, sa, 2.5))
        A.text(ctx, "the staircase trick", ix, iy - 120, 32, WHITE, sa, "c", "disp_sb")
        A.text(ctx, "\"π = 4\" for a round circle", ix, iy + 150, 30, DIM, sa, "c", "disp_sb")
        if t > T_MISTAKE - 0.1:
            A.P.crossout(ctx, ix - 150, iy + 110, ix + 150, iy - 110, t, T_MISTAKE - 0.1, sa, 8, BAD)
            A.pop_chip(ctx, "a mistake", ix, iy + 10, 40, t, T_MISTAKE + 0.1, WHITE, BAD, sa)
    Wd.tick_chip(ctx, "nothing is wrong here", x, 900, 38, t, T_NOTHING - 0.1, a * (1 - appear(t, T_END - 1.0, 0.5)))
    ra2 = a * appear(t, T_CHANGED - 0.2, 0.4)
    if ra2 > 0.003:
        sc, al = kit.pop(t, T_CHANGED - 0.2)
        Wd.rule_card(ctx, ra2 * al, "blocks", ODD, x=x, y=380.0, sub="we changed the rule")


def draw_CITY(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    plane(ctx, t, a)
    city(ctx, t, a)
    Wd.fountain(ctx, t, a * appear(t, T_C3, 0.3))          # back on top of the new blocks
    ruler(ctx, t, a)
    panel(ctx, t, a)
    # Pip: round the rope circle, back to the fountain, four blocks east, then standing at the east corner
    if t < T_C3:
        walk_circle.draw(ctx, t, a)
    elif t < T_C4 - 0.05:
        walk_back.draw(ctx, t, a)
    elif t < walk_east.t1 + 0.45:
        walk_east.draw(ctx, t, a)
    else:
        A.draw_pip(ctx, pip, t, a)
