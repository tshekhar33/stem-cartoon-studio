"""RULES (1:21-2:25, "every rule, its own pi"). The city flattens into a chessboard and Pip becomes the king (a crown):
one step any way, the four straight steps then the four diagonals. The cells he reaches in 1, 2, 3, 4 moves light ring
by ring and the fourth ring is a square; around it 32 king steps, across 8: pi = 4 again. Then the slide: a slider
from blocks through straight lines to a king's moves; the circle on the board morphs diamond, round, square while the
counter falls from 4 to 3.14159 (held while the voice reads it) and climbs back to 4, and a graph of pi along the
slide draws its U. Then triangle streets (three families of streets), the hexagon; Pip walks it, six steps round, two
across: pi = 3. Then Gołąb (1932): 2,000 random rules (verify_city.py's) drop onto a number line and every one lands
between 3 and 4; never below 3, never above 4; blocks at the top, triangle streets at the bottom, and ours, 3.14159,
just above the bottom."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd
from world import Pt, PANEL_X, SKY, HEXC

W_ = C.word_time
T0 = C.end("c7") + 0.1
T_R1, T_KING, T_STEPS, T_DIAG = C.start("r1"), C("king"), W_("r1", "steps"), W_("r1", "diagonals")
T_R2, T_REACH4, T_SQUARE = C.start("r2"), W_("r2", "four"), C("square")
T_R3, T_AROUND, T_ACROSS, T_FOUR2 = C.start("r3"), W_("r3", "around"), W_("r3", "across"), C("four2")
T_SLIDE, T_W_BLOCKS, T_W_STRAIGHT, T_W_KING = C("slide"), W_("r3b", "blocks"), W_("r3b", "straight"), W_("r3b", "kings")
T_FROM4, T_314, T_NINE, T_CLIMB, T_BACK4 = (W_("r3b", "four"), W_("r3b", "three"), W_("r3b", "nine"), C("climbs"),
                                           W_("r3b", "four", 2))
T_R4, T_THREEWAYS, T_TRI, T_HEX = C.start("r4"), W_("r4", "three"), C("triangle"), C("hexagons")
T_R5, T_SIX, T_HACROSS, T_THREE = C.start("r5"), W_("r5", "six"), W_("r5", "across"), C("three")
T_R6, T_GOLAB, T_PROVED, T_BELOW, T_ABOVE = C.start("r6"), C("golab"), W_("r6", "proved"), C("below"), W_("r6", "above")
T_MOST, T_LEAST, T_OURS, T_BOTTOM = W_("r7", "most"), W_("r7", "least"), W_("r7", "ours"), C("bottom")
T_END = C.end("r7") + 0.9

KC = (0.5, 0.5)                              # the king's cell (its centre, in blocks)
KX, KY = Pt(*KC)
GOLD = kit.hx("#FFC21A")
# the phases inside the shot
P_CHESS = (T0 - 0.5, T_SLIDE - 0.2)
P_SLIDE = (T_SLIDE - 0.4, T_R4 + 0.2)
P_TRI = (T_R4 - 0.3, T_R6 - 0.3)
P_GOLAB = (T_R6 - 0.6, T_END)

# ---- Pip: the king at the centre cell, then to the hexagon's east corner, round the hexagon, then aside for Gołąb
walk_in = Wd.Walker([Pt(4, 0), Pt(KC[0], 0), (KX, KY)], T0 + 0.3, T0 + 2.0, height=150.0, seed=8.8, pace="brisk",
                    expr="happy")
king = A.host(150.0, KX, KY, -1.0, seed=8.8)
king.key(-1.0, POSES["stand"])
king.turn(T_KING - 0.5, 1.0)
king.key(T_KING - 0.2, POSES["hands_hips"], hold=1.2)
king.key(T_STEPS - 0.1, POSES["point"], hold=1.0)
king.turn(T_DIAG - 0.3, -1.0)
king.key(T_DIAG - 0.1, POSES["point"], hold=0.6)
king.turn(T_R2, 1.0)
king.key(T_SQUARE - 0.2, POSES["gasp"], hold=0.7)
king.key(T_AROUND - 0.3, POSES["present"], hold=2.0)
king.key(T_FOUR2 - 0.1, POSES["cheer"], hold=0.8)
king.key(T_SLIDE, POSES["think"], hold=2.5)
king.key(T_314 - 0.1, POSES["gasp"], hold=1.0)
king.key(T_BACK4 - 0.2, POSES["shrug"], hold=1.0)
king.look_w(-1.0, T_R3, (KX + 200, KY + 60))
king.look_w(T_R3, P_SLIDE[1], (PANEL_X, 560.0))
king.expr(-1.0, "happy")
king.expr(T_KING, "grin")
king.expr(T_SQUARE, "surprised")
king.mark(T_SQUARE + 0.05, "!", 1.0)
king.expr(T_FOUR2, "grin")
king.expr(T_SLIDE, "think")
king.expr(T_314, "surprised")
king.expr(T_BACK4, "happy")
king.bake(t_end=P_SLIDE[1] + 2.0)

HEXP = Wd.hexagon_screen(1.0)                 # east, north-east, north-west, west, south-west, south-east
to_hex = Wd.Walker([(KX, KY), HEXP[0]], T_R4 + 0.1, T_R4 + 1.3, height=150.0, seed=8.8, pace="brisk", expr="happy")
round_hex = Wd.Walker(HEXP + [HEXP[0]], T_R5 + 0.3, T_SIX + 0.6, height=150.0, seed=8.8, pace="scurry",
                      expr="determined", ease=lambda u: u)
hexpip = A.host(150.0, HEXP[0][0], HEXP[0][1], -1.0, seed=8.8)
hexpip.key(-1.0, POSES["stand"])
hexpip.key(T_HACROSS - 0.2, POSES["point"], hold=1.6)
hexpip.key(T_THREE - 0.1, POSES["cheer"], hold=0.8)
hexpip.look_w(-1.0, P_TRI[1] + 1.0, (PANEL_X, 560.0))
hexpip.expr(-1.0, "happy")
hexpip.expr(T_THREE, "grin")
hexpip.mark(T_THREE + 0.1, "spark", 1.0)
hexpip.bake(t_end=P_TRI[1] + 2.0)

gpip = A.host(210.0, 1760.0, 960.0, -1.0, seed=8.8)
gpip.key(-1.0, POSES["stand"])
gpip.key(T_PROVED, POSES["present"], hold=1.6)
gpip.key(T_BELOW - 0.2, POSES["point"], hold=2.4)
gpip.key(T_MOST - 0.3, POSES["point"], hold=6.0)
gpip.key(T_BOTTOM - 0.2, POSES["cheer"], hold=0.8)
gpip.look_w(-1.0, T_END, (900.0, 600.0))
gpip.expr(-1.0, "happy")
gpip.expr(T_BELOW, "determined")
gpip.expr(T_BOTTOM, "grin")
gpip.mark(T_BOTTOM + 0.1, "spark", 1.0)
gpip.bake(t_end=T_END + 1.0)


def cheb_ring(i, j):
    return max(abs(i - 0), abs(j - 0))


# ================================================================================================ chess
def chess(ctx, t, a):
    if a <= 0.003:
        return
    ch = smooth(clamp((t - (T0 + 0.6)) / 1.4))
    fade = 1.0 - 0.75 * appear(t, T_SLIDE - 0.2, 0.6)
    Wd.blocks(ctx, a * fade, 1.0, ch)
    Wd.fountain(ctx, t, a * (1 - ch), *Pt(0, 0))
    # the cells the king reaches in 1, 2, 3, 4 moves
    ring_t = [T_R2 + 0.3, T_R2 + 0.65, T_R2 + 1.0, T_REACH4 - 0.05]
    ra = a * (1 - appear(t, T_SLIDE - 0.3, 0.5))
    for i in range(-4, 5):
        for j in range(-4, 5):
            d = max(abs(i), abs(j))
            if d == 0 or t < ring_t[d - 1]:
                continue
            sc, al = kit.pop(t, ring_t[d - 1])
            x0, y0 = Pt(i, j)
            x1, y1 = Pt(i + 1, j + 1)
            r = skia.Rect.MakeLTRB(x0 + 3, y0 + 2, x1 - 3, y1 - 2)
            hot = 0.34 if d == 4 else 0.15
            ctx.c.drawRect(r, kit.paint(YEL, hot * ra * al))
            if d == 4:
                ctx.g.drawRect(r, kit.paint(YEL, 0.10 * ra * al))
    # one step any way: four straight, then four diagonal
    aa = a * vis(t, T_STEPS - 0.2, T_R2 + 0.2, 0.2, 0.4)
    if aa > 0.003:
        for k, (di, dj) in enumerate([(1, 0), (0, -1), (-1, 0), (0, 1), (1, -1), (-1, -1), (-1, 1), (1, 1)]):
            tk = (T_STEPS + 0.12 * k) if k < 4 else (T_DIAG - 0.1 + 0.12 * (k - 4))
            if t < tk:
                continue
            u = smooth(clamp((t - tk) / 0.3))
            x1, y1 = Pt(KC[0] + di * 0.85 * u, KC[1] + dj * 0.85 * u)
            ctx.c.drawLine(KX, KY, x1, y1, kit.paint(GOLD, aa, 6))
            ang = math.atan2(y1 - KY, x1 - KX)
            for s_ in (2.5, -2.5):
                ctx.c.drawLine(x1, y1, x1 - 16 * math.cos(ang + s_ / 6), y1 - 16 * math.sin(ang + s_ / 6),
                               kit.paint(GOLD, aa, 6))
    # the square: every cell four moves away
    sa = a * appear(t, T_SQUARE - 0.3, 0.4) * (1 - appear(t, T_SLIDE + 0.6, 0.5))
    if sa > 0.003:
        sq = [Pt(KC[0] - 4, KC[1] - 4), Pt(KC[0] + 4, KC[1] - 4), Pt(KC[0] + 4, KC[1] + 4), Pt(KC[0] - 4, KC[1] + 4),
              Pt(KC[0] - 4, KC[1] - 4)]
        pth, _ = Wd.path_upto(sq, smooth(clamp((t - (T_SQUARE - 0.3)) / 0.7)))
        Wd.stroke(ctx, pth, WHITE, sa, 5)
        # around: 32 king steps round the square; across: 8 through the king
        if t > T_AROUND - 0.2:
            u = clamp((t - (T_AROUND - 0.2)) / 1.5)
            pth, (x, y) = Wd.path_upto(sq, u)
            Wd.stroke(ctx, pth, YEL, sa, 6)
            if u < 1:
                ctx.c.drawCircle(x, y, 10, kit.paint(YEL, sa))
        if t > T_ACROSS - 0.3:
            v = clamp((t - (T_ACROSS - 0.3)) / 0.8)
            p0, p1 = Pt(KC[0] - 4, KC[1]), Pt(KC[0] - 4 + 8 * v, KC[1])
            ctx.g.drawLine(*p0, *p1, kit.paint(ODD, 0.5 * sa, 12))
            ctx.c.drawLine(*p0, *p1, kit.paint(ODD, sa, 6))


def crown_on(ctx, pip, t, a):
    j = pip.joints(t)
    hx, hy = j["head"]
    Wd.crown(ctx, hx, hy - pip.H * 0.15 - 6, pip.H * 0.13, a)


# ================================================================================================ the slide
def slide_u(t):
    return kf(t, [(T_FROM4 - 0.1, 0.0), (T_314 - 0.05, 0.5), (T_NINE + 0.3, 0.5), (T_BACK4 - 0.05, 1.0)], smoother)


def slide_board(ctx, t, a):
    if a <= 0.003:
        return
    u = slide_u(t)
    pre = smooth(clamp((t - T_SLIDE) / 0.8))           # the king's square eases into the diamond as the slide begins
    q = Wd.slide_q(u)
    q = lerp(0.0, q, pre)
    pth = Wd.lp_outline(q, 4.0, cx=KX, cy=KY)
    Wd.stroke(ctx, pth, WHITE, a, 6)
    for k in range(16):                                   # sixteen points on the circle of the current rule
        x, y = Wd.lp_point(-math.pi / 2 + 2 * math.pi * k / 16, q)
        ctx.c.drawCircle(KX + 4 * x * Wd.SX, KY + 4 * y * Wd.SY, 6, kit.paint(YEL, a))


def slide_panel(ctx, t, a):
    if a <= 0.003:
        return
    x0, x1, ty = 110.0, 550.0, 600.0
    u = slide_u(t)
    # the track with its three rules
    ctx.c.drawRoundRect(skia.Rect.MakeLTRB(x0, ty - 6, x1, ty + 6), 6, 6, kit.paint(DIM, 0.6 * a))
    labels = [(0.0, "blocks", ODD, "diamond", T_W_BLOCKS), (0.5, "straight", SKY, "circle", T_W_STRAIGHT),
              (1.0, "king", GOLD, "square", T_W_KING)]
    for v, s, rgb, kind, tw in labels:
        la = a * appear(t, tw - 0.15, 0.3)
        x = lerp(x0, x1, v)
        A.text(ctx, s, x, ty + 56, 32, rgb, la, "c", "disp_sb")
        Wd.shape_icon(ctx, kind, x, ty + 100, 20, la, rgb, w=3)
    kx = lerp(x0, x1, u)
    ctx.c.drawCircle(kx, ty, 18, kit.paint(WHITE, a))
    ctx.c.drawCircle(kx, ty, 18, kit.paint(INK0, a, 3))
    # pi along the slide: the curve drawn as far as the knob has gone
    gx0, gx1, gy3, gy4 = x0, x1, 520.0, 330.0          # y for pi = 3 and pi = 4
    Y = lambda p: lerp(gy3, gy4, p - 3.0)
    ga = a * appear(t, T_FROM4 - 0.3, 0.4)
    if ga > 0.003:
        ctx.c.drawLine(gx0, Y(3.0), gx1, Y(3.0), kit.paint(DIM, 0.4 * ga, 1.5))
        ctx.c.drawLine(gx0, Y(4.0), gx1, Y(4.0), kit.paint(DIM, 0.4 * ga, 1.5))
        A.text(ctx, "4", gx0 - 26, Y(4.0) + 12, 30, DIM, ga, "c", "disp_sb")
        A.text(ctx, "3", gx0 - 26, Y(3.0) + 12, 30, DIM, ga, "c", "disp_sb")
        umax = clamp(u)
        n = max(2, int(umax * 120))
        pth = skia.Path()
        for k in range(n + 1):
            uu = umax * k / n
            x, y = lerp(gx0, gx1, uu), Y(Wd.slide_pi(uu))
            pth.moveTo(x, y) if k == 0 else pth.lineTo(x, y)
        Wd.stroke(ctx, pth, YEL, ga, 4)
        ctx.c.drawCircle(lerp(gx0, gx1, u), Y(Wd.slide_pi(u)), 9, kit.paint(YEL, ga))
    v = Wd.slide_pi(u)
    rgb = tuple(lerp(p_, q_, clamp((4.0 - v) / (4.0 - math.pi))) for p_, q_ in zip(ODD, YEL))
    Wd.pi_counter(ctx, t, a, f"{v:.5f}", rgb, label="π for this rule", y=860.0)


# ================================================================================================ triangle streets
def triangle_city(ctx, t, a):
    if a <= 0.003:
        return
    d = [smooth(clamp((t - (T_THREEWAYS - 0.6 + 0.35 * k)) / 0.6)) for k in range(3)]
    Wd.tri_grid(ctx, a * 0.85, d, rgb=kit.hx("#36507F"), w=10)
    Wd.tri_grid(ctx, a * appear(t, T_TRI - 0.2, 0.4), (1, 1, 1), rgb=A.TEAL, w=2.5)
    Wd.fountain(ctx, t, a * appear(t, T_R4 + 0.6, 0.4), *Pt(0, 0))
    ha = a * appear(t, T_HEX - 0.5, 0.5)
    if ha > 0.003:
        pth, _ = Wd.path_upto(HEXP + [HEXP[0]], smooth(clamp((t - (T_HEX - 0.5)) / 0.8)))
        Wd.stroke(ctx, pth, WHITE, ha, 6)
        for k, (x, y) in enumerate(HEXP):
            Wd.flag(ctx, x, y, t, T_HEX - 0.4 + 0.08 * k, ha)
    # around: six steps (Pip walks them); across: two
    if t > round_hex.t0:
        u = clamp(round_hex.s_at(t) / round_hex.L[-1])
        pth, _ = Wd.path_upto(HEXP + [HEXP[0]], u)
        Wd.stroke(ctx, pth, YEL, a, 6)
    if t > T_HACROSS - 0.2:
        v = clamp((t - (T_HACROSS - 0.2)) / 0.6)
        p0, p1 = HEXP[3], (lerp(HEXP[3][0], HEXP[0][0], v), HEXP[0][1])
        ctx.g.drawLine(*p0, *p1, kit.paint(ODD, 0.5 * a, 12))
        ctx.c.drawLine(*p0, *p1, kit.paint(ODD, a, 6))


# ================================================================================================ Gołąb
GX3, GX4, GLY = 380.0, 1500.0, 700.0         # the number line: x for pi = 3 and pi = 4, its height
GX = lambda v: lerp(GX3, GX4, v - 3.0)


def golab(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    # the line from 2.8 to 4.2, the band from 3 to 4
    c.drawLine(GX(2.75), GLY, GX(4.25), GLY, kit.paint(DIM, 0.8 * a, 3))
    for v in (3.0, 3.5, 4.0):
        c.drawLine(GX(v), GLY - 10, GX(v), GLY + 10, kit.paint(DIM, a, 3))
    A.text(ctx, "3", GX(3.0), GLY + 62, 48, HEXC, a, "c", "black")
    A.text(ctx, "4", GX(4.0), GLY + 62, 48, ODD, a, "c", "black")
    A.text(ctx, "3.5", GX(3.5), GLY + 52, 32, DIM, a, "c", "disp_sb")
    # 2,000 random rules drop in, all between 3 and 4
    d0, d1 = T_PROVED - 0.3, T_BELOW - 0.6
    rnd_y = [((k * 7919) % 997) / 997.0 for k in range(len(Wd.GOLAB))]
    n = int(len(Wd.GOLAB) * clamp((t - d0) / (d1 - d0)) ** 0.8)
    for k in range(n):
        v = Wd.GOLAB[k]
        age = t - (d0 + (d1 - d0) * (k / len(Wd.GOLAB)) ** 1.25)
        drop = smooth(clamp(age / 0.35))
        y = lerp(160.0, GLY - 26 - 300 * rnd_y[k], drop)
        c.drawCircle(GX(v), y, 3.2, kit.paint(CREAM, 0.75 * a))
    A.text(ctx, "2,000 random rules", GX(3.5), 150, 38, CREAM, a * appear(t, d0, 0.4) * (1 - appear(t, T_MOST - 0.5, 0.4)),
           "c", "disp_sb")
    # never below 3, never above 4
    for tk, x, side, s in ((T_BELOW - 0.2, GX(3.0), -1, "never below 3"), (T_ABOVE - 0.2, GX(4.0), 1, "never above 4")):
        la = a * appear(t, tk, 0.3)
        if la <= 0.003:
            continue
        r = skia.Rect.MakeLTRB(x if side > 0 else x - 260, 340, x + 260 if side > 0 else x, GLY + 18)
        c.drawRect(r, kit.paint(BAD, 0.16 * la))
        c.drawLine(x, 330, x, GLY + 18, kit.paint(BAD, la, 5))
        ctx.g.drawLine(x, 330, x, GLY + 18, kit.paint(BAD, 0.5 * la, 12))
        A.text(ctx, s, x + side * 130, 315, 36, BAD, la, "c", "disp_sb")
    # blocks at the top, triangle streets at the bottom, ours just above the bottom
    ma = [a * appear(t, T_MOST - 0.4, 0.4), a * appear(t, T_LEAST - 0.4, 0.4), a * appear(t, T_OURS - 0.3, 0.4)]
    yi = GLY + 150
    Wd.shape_icon(ctx, "diamond", GX(4.0) - 40, yi, 34, ma[0], ODD, w=4)
    Wd.shape_icon(ctx, "square", GX(4.0) + 40, yi, 26, ma[0], GOLD, w=4)
    A.text(ctx, "blocks, a king: the most", GX(4.0), yi + 75, 32, ODD, ma[0], "c", "disp_sb")
    Wd.shape_icon(ctx, "hexagon", GX(3.0), yi, 34, ma[1], HEXC, w=4)
    A.text(ctx, "triangle streets: the least", GX(3.0), yi + 75, 32, HEXC, ma[1], "c", "disp_sb")
    if ma[2] > 0.003:
        x = GX(math.pi)
        c.drawLine(x, GLY - 330, x, GLY + 18, kit.paint(YEL, ma[2], 4))
        ctx.g.drawLine(x, GLY - 330, x, GLY + 18, kit.paint(YEL, 0.5 * ma[2], 10))
        Wd.shape_icon(ctx, "circle", x + 150, yi + 10, 34, ma[2], YEL, w=4)
        A.text(ctx, "ours: 3.14159", x + 150, yi + 85, 36, YEL, ma[2], "c", "disp_sb")
        if t > T_BOTTOM - 0.3:
            A.pop_chip(ctx, "just above the bottom", x + 40, GLY - 360, 38, t, T_BOTTOM - 0.3, WHITE, YEL, ma[2])


# ================================================================================================ the panel
def panel(ctx, t, a):
    x = PANEL_X
    pa = a * (1 - appear(t, T_R6 - 0.6, 0.5))
    if pa <= 0.003:
        return
    A.fm(ctx, "π = around ÷ across", x, 250, 60, WHITE, pa * appear(t, T_R3 - 0.3, 0.4) * (1 - vis(t, T_SLIDE - 0.3, T_R4 + 0.2, 0.3, 0.3)), "c",
         cols={0: YEL})
    # the rule card: a king's moves, then triangle streets
    ka = pa * vis(t, T_KING - 0.2, T_AROUND - 0.5, 0.3, 0.4)
    Wd.rule_card(ctx, ka, "a king's moves", GOLD)
    ta = pa * vis(t, T_TRI - 0.2, T_R5 + 0.1, 0.3, 0.4)
    Wd.rule_card(ctx, ta, "triangle streets", HEXC)
    # the king's count
    ca = pa * vis(t, T_AROUND - 0.4, T_SLIDE - 0.3, 0.3, 0.4)
    if ca > 0.003:
        n_ar = int(clamp((t - (T_AROUND - 0.2)) / 1.5) * 32 + 1e-6)
        n_ac = int(clamp((t - (T_ACROSS - 0.3)) / 0.8) * 8 + 1e-6)
        A.counter(ctx, x - 120, 420, 210, f"{n_ar}", YEL, ca, label="around (king steps)", h=88)
        A.counter(ctx, x + 120, 420, 210, f"{n_ac}" if t > T_ACROSS - 0.3 else "-", ODD, ca, label="across", h=88)
        if t > T_FOUR2 - 0.6:
            A.fm(ctx, "32 ÷ 8 = 4", x, 560, 76, WHITE, ca * appear(t, T_FOUR2 - 0.6, 0.4), "c", cols={9: ODD})
    ka2 = pa * vis(t, T_FOUR2 - 0.1, T_SLIDE - 0.3, 0.25, 0.4)
    Wd.pi_counter(ctx, t, ka2, "4.00000", ODD, label="π for a king", ring_t=T_FOUR2)
    # the hexagon's count
    ha = pa * vis(t, T_R5 - 0.1, T_R6 - 0.6, 0.3, 0.4)
    if ha > 0.003:
        n_ar = int(clamp(round_hex.s_at(t) / round_hex.L[-1]) * 6 + 1e-6)
        n_ac = int(clamp((t - (T_HACROSS - 0.2)) / 0.6) * 2 + 1e-6)
        A.counter(ctx, x - 120, 420, 210, f"{n_ar}", YEL, ha, label="around (steps)", h=88)
        A.counter(ctx, x + 120, 420, 210, f"{n_ac}" if t > T_HACROSS - 0.2 else "-", ODD, ha, label="across", h=88)
        if t > T_THREE - 0.8:
            A.fm(ctx, "6 ÷ 2 = 3", x, 560, 76, WHITE, ha * appear(t, T_THREE - 0.8, 0.4), "c", cols={8: HEXC})
        if t > T_THREE - 0.1:
            Wd.pi_counter(ctx, t, ha * appear(t, T_THREE - 0.1, 0.25), "3.00000", HEXC, label="π for triangle streets",
                          ring_t=T_THREE)
    slide_panel(ctx, t, pa * vis(t, T_SLIDE - 0.2, T_R4 + 0.2, 0.4, 0.4))


def draw_RULES(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    chess(ctx, t, a * (1 - appear(t, T_R4 - 0.3, 0.6)))
    slide_board(ctx, t, a * vis(t, *P_SLIDE, 0.4, 0.5))
    triangle_city(ctx, t, a * vis(t, *P_TRI, 0.5, 0.6))
    panel(ctx, t, a)
    golab(ctx, t, a * vis(t, *P_GOLAB, 0.6, 0.5))
    A.name_card(ctx, "Stanisław Gołąb", "1932", 330, 200, t, T_GOLAB - 0.2, T_MOST - 0.6, CREAM, a)
    # Pip: the king (crowned), then to the hexagon, round it, then beside the number line
    if t < walk_in.t1 + 0.45:
        walk_in.draw(ctx, t, a)
    elif t < T_R4 + 0.1:
        A.draw_pip(ctx, king, t, a)
        crown_on(ctx, king, t, a * appear(t, T_KING - 0.15, 0.25) * (1 - appear(t, T_R4 - 0.4, 0.3)))
    elif t < T_R5 + 0.3:
        to_hex.draw(ctx, t, a * (1 - appear(t, T_R6 - 1.2, 0.4)))
    elif t < round_hex.t1 + 0.45:
        round_hex.draw(ctx, t, a)
    else:
        A.draw_pip(ctx, hexpip, t, a * (1 - appear(t, T_R6 - 0.9, 0.4)))
    A.draw_pip(ctx, gpip, t, a * appear(t, T_R6 - 0.5, 0.5))
