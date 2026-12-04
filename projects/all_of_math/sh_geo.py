"""GEOMETRY (chapter 1, 0:59-1:59, "the city where pi = 4"). A city of square blocks seen from above at a tilt, a
fountain in the middle. Pip walks the streets (three blocks out, three back: distance is counted in blocks), then the
sixteen corners exactly 4 blocks from the fountain get flags and the flags line up as a diamond. "pi = around ÷ across":
a taxi drives the 32 blocks round the diamond while the 'around' counter climbs, the 8 blocks across light up, and
32 ÷ 8 = 4 lands in the pi counter. An inset shows the famous staircase picture, crossed out as a mistake: here
nothing is wrong, the rule for distance changed. Back to straight-line distance: the flags slide out, the diamond
rounds into a circle and the counter slides to 3.14159; five small counters (the other regions) agree. Then the
digits run on: can you even write it down?"""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD

T0 = A.interlude(0)[0] + 0.35
T_BLOCKS, T_FOUNT, T_STREETS, T_FOURB = C("blocks"), C("fountain"), C("streets"), C("fourblocks")
T_DIAM, T_DEF, T_AR, T_AC, T_IS4 = C("diamond"), C("defined"), C("around32"), C("across8"), C("is4")
T_STAIR, T_RULE, T_STR, T_ROUND, T_314 = C("staircase"), C("rule"), C("straight"), C("round"), C("back314")
T_FIND, T_WRITE = C("finding"), C("writeit")
T_DEFLINE = C.start("g4")
T_END = A.interlude(1)[0] + 1.4

CX, CY, SX, SY = 1110.0, 640.0, 86.0, 46.0
N = 5                                   # streets from -5 to 5
CORNERS = sorted([(i, j) for i in range(-4, 5) for j in range(-4, 5) if abs(i) + abs(j) == 4],
                 key=lambda q: math.atan2(q[1], q[0]))
FLAG0 = T_FOURB - 0.4


def Pt(i, j):
    return (CX + i * SX, CY + j * SY)


def route_around():
    """the taxi's route: 32 blocks of streets round the diamond, through every flagged corner"""
    pts = [(4, 0)]
    for (si, sj) in [(-1, -1), (-1, 1), (1, 1), (1, -1)]:
        i, j = pts[-1]
        for _ in range(4):
            i += si; pts.append((i, j))
            j += sj; pts.append((i, j))
    return pts


ROUTE = route_around()
ACROSS = [(-4 + k, 0) for k in range(9)]
TAXI0, TAXI1 = T_AR - 0.3, T_AC - 0.4
ACR0, ACR1 = T_AC - 0.2, T_AC + 0.8


def taxi_pos(t):
    u = clamp((t - TAXI0) / (TAXI1 - TAXI0)) * 32
    k = min(31, int(u))
    f = u - k
    (i0, j0), (i1, j1) = ROUTE[k], ROUTE[k + 1]
    return (lerp(i0, i1, f), lerp(j0, j1, f)), (i1 - i0, j1 - j0)


def morph(t):
    """0 = the diamond (blocks), 1 = the circle (straight lines)"""
    return smoother(clamp((t - (T_ROUND - 1.6)) / 2.2))


def shape_pt(theta, m, r=4.0):
    rd = r / (abs(math.cos(theta)) + abs(math.sin(theta)))
    rr = lerp(rd, r, m)
    return (CX + rr * math.cos(theta) * SX, CY + rr * math.sin(theta) * SY)


# ---- Pip: at the fountain, three blocks out and back, then watching the taxi
pip = A.host(178.0, CX, CY, 1.0, seed=8.8)
pip.key(-1.0, POSES["stand"])
pip.key(T_FOUNT - 0.2, POSES["present"], hold=0.8)
t_out = pip.walk(T_STREETS - 0.3, CX + 3 * SX, pace="walk")
pip.turn(t_out + 0.25, -1.0)
t_back = pip.walk(t_out + 0.45, CX, pace="walk")
pip.turn(t_back + 0.2, 1.0)
pip.key(T_FOURB - 0.3, POSES["point"], hold=2.0)
pip.key(T_DIAM - 0.2, POSES["gasp"], hold=0.8)
pip.key(T_AR - 0.4, POSES["point"], hold=2.4)
pip.key(T_IS4 - 0.1, POSES["cheer"], hold=0.8)
pip.key(T_STAIR, POSES["shrug"], hold=1.4)
pip.key(T_RULE - 0.2, POSES["point_up"], hold=1.0)
pip.key(T_ROUND - 0.4, POSES["present"], hold=1.2)
pip.key(T_314 - 0.1, POSES["cheer"], hold=0.6)
pip.key(T_WRITE - 0.3, POSES["think"], hold=1.6)
pip.look_w(-1.0, T_FOURB - 0.4, (CX + 300, CY - 60))
pip.look_w(T_FOURB - 0.4, TAXI0, (CX, CY - 4 * SY))
pip.look_w(TAXI0, ACR1, lambda t: Pt(*taxi_pos(t)[0]) if t < TAXI1 else Pt(0, 0))
pip.look_w(ACR1, T_END, (520.0, 300.0))
pip.expr(-1.0, "happy")
pip.expr(T_STREETS, "determined")
pip.expr(T_DIAM, "surprised")
pip.mark(T_DIAM + 0.05, "!", 1.0)
pip.expr(T_IS4, "grin")
pip.mark(T_IS4 + 0.1, "spark", 1.1)
pip.expr(T_STAIR, "think")
pip.expr(T_314, "happy")
pip.expr(T_WRITE, "think")
pip.mark(T_WRITE + 0.1, "?", 1.4)
pip.bake(t_end=T_END + 1.0)


# ---- the city
def city(ctx, t, a):
    c = ctx.c
    grow = smooth(clamp((t - (T_BLOCKS - 1.0)) / 1.4))
    for j in range(-N, N):
        for i in range(-N, N):
            d = abs(i + 0.5) + abs(j + 0.5)
            ga = a * smooth(clamp(grow * 7.0 - d * 0.6))
            if ga <= 0.003:
                continue
            x0, y0 = Pt(i, j)
            x1, y1 = Pt(i + 1, j + 1)
            ins = 9.0
            hgt = 10.0 + 6.0 * ((i * 7 + j * 3) % 3)
            r_top = skia.Rect.MakeLTRB(x0 + ins, y0 + ins * 0.6 - hgt, x1 - ins, y1 - ins * 0.6 - hgt)
            r_side = skia.Rect.MakeLTRB(x0 + ins, y1 - ins * 0.6 - hgt, x1 - ins, y1 - ins * 0.6)
            c.drawRect(r_side, kit.paint(kit.hx("#0D1833"), ga))
            c.drawRoundRect(r_top, 5, 5, kit.paint(kit.hx("#1E3158"), ga))
            c.drawRoundRect(r_top, 5, 5, kit.paint(kit.hx("#36507F"), 0.8 * ga, 1.5))
    # the fountain
    fa = a * appear(t, T_FOUNT - 0.3, 0.5)
    if fa > 0.003:
        c.drawOval(skia.Rect.MakeXYWH(CX - 34, CY - 17, 68, 34), kit.paint(kit.hx("#5FD3E0"), 0.85 * fa))
        c.drawOval(skia.Rect.MakeXYWH(CX - 34, CY - 17, 68, 34), kit.paint(WHITE, fa, 3))
        for k in range(3):
            ph = (t / 1.6 + k / 3) % 1.0
            rr = 34 + 50 * ph
            c.drawOval(skia.Rect.MakeXYWH(CX - rr, CY - rr / 2, 2 * rr, rr), kit.paint(kit.hx("#5FD3E0"), 0.5 * fa * (1 - ph), 2))
        if t > T_FOUNT - 0.3:
            kit.ring(ctx, CX, CY, t, T_FOUNT, kit.hx("#5FD3E0"), 20, 160, 0.9)


def street_glow(ctx, t, a):
    """the streets light up on 'streets' (where distance runs)"""
    ga = a * vis(t, T_STREETS - 0.2, T_FOURB - 0.5, 0.3, 0.6)
    if ga <= 0.003:
        return
    for k in range(-N, N + 1):
        x0, y0 = Pt(k, -N); x1, y1 = Pt(k, N)
        ctx.g.drawLine(x0, y0, x1, y1, kit.paint(A.TEAL, 0.35 * ga, 5))
        x0, y0 = Pt(-N, k); x1, y1 = Pt(N, k)
        ctx.g.drawLine(x0, y0, x1, y1, kit.paint(A.TEAL, 0.35 * ga, 5))
    # the three blocks Pip walks, counted
    for k in range(3):
        tk = T_STREETS + 0.35 * (k + 1)
        if t > tk:
            x, y = Pt(k + 0.5, 0)
            A.word(ctx, str(k + 1), x, y - 40, 40, YEL, t, tk, ga, "c", "black")


def flags(ctx, t, a, m):
    for n, (i, j) in enumerate(CORNERS):
        tk = FLAG0 + 0.11 * n
        if t < tk:
            continue
        th = math.atan2(j, i)
        x, y = shape_pt(th, m) if m > 0 else Pt(i, j)
        sc, al = kit.pop(t, tk)
        fa = a * al
        c = ctx.c
        c.drawLine(x, y, x, y - 46 * sc, kit.paint(CREAM, fa, 3))
        pth = skia.Path(); pth.moveTo(x, y - 46 * sc); pth.lineTo(x + 26 * sc, y - 38 * sc); pth.lineTo(x, y - 30 * sc)
        pth.close()
        c.drawPath(pth, kit.paint(YEL, fa))
        c.drawCircle(x, y, 5, kit.paint(YEL, fa))
    # one corner's route: 3 east + 1 north = 4
    ra = a * vis(t, T_FOURB - 0.2, T_DEFLINE, 0.3, 0.5)
    if ra > 0.003:
        p0, p1, p2 = Pt(0, 0), Pt(3, 0), Pt(3, -1)
        ctx.c.drawLine(*p0, *p1, kit.paint(YEL, ra, 6))
        ctx.c.drawLine(*p1, *p2, kit.paint(YEL, ra, 6))
        A.chip(ctx, "3 + 1 = 4 blocks", p2[0] + 150, p2[1] - 60, 38, WHITE, YEL, ra)


def outline(ctx, t, a, m):
    """the diamond (later the circle) through the flags"""
    da = a * appear(t, T_DIAM - 0.4, 0.6)
    if da <= 0.003:
        return
    draw = smooth(clamp((t - (T_DIAM - 0.4)) / 0.8))
    pth = skia.Path()
    n = 160
    for k in range(int(n * draw) + 1):
        th = -math.pi / 2 + 2 * math.pi * k / n
        p = shape_pt(th, m)
        pth.moveTo(*p) if k == 0 else pth.lineTo(*p)
    col = lerp_c(WHITE, A.SKY, m)
    ctx.g.drawPath(pth, kit.paint(col, 0.5 * da, 12))
    ctx.c.drawPath(pth, kit.paint(col, da, 5))


def lerp_c(a_, b_, u):
    return tuple(lerp(x, y, u) for x, y in zip(a_, b_))


def taxi(ctx, t, a):
    if not (TAXI0 - 0.3 < t < ACR1 + 0.6):
        return
    ta = a * vis(t, TAXI0 - 0.3, ACR1 + 0.6, 0.3, 0.4)
    # the route so far, drawn in yellow
    u = clamp((t - TAXI0) / (TAXI1 - TAXI0)) * 32
    pth = skia.Path(); pth.moveTo(*Pt(*ROUTE[0]))
    for k in range(1, int(u) + 1):
        pth.lineTo(*Pt(*ROUTE[k]))
    (pi_, pj), (di, dj) = taxi_pos(t)
    pth.lineTo(*Pt(pi_, pj))
    ctx.g.drawPath(pth, kit.paint(YEL, 0.5 * ta, 10))
    ctx.c.drawPath(pth, kit.paint(YEL, ta, 5))
    if t < TAXI1 + 0.3:
        x, y = Pt(pi_, pj)
        c = ctx.c
        horiz = abs(di) > 0
        w_, h_ = (54, 28) if horiz else (34, 40)
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w_ / 2, y - h_ / 2 - 12, w_, h_), 8, 8, kit.paint(kit.hx("#FFC21A"), ta))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w_ / 2, y - h_ / 2 - 12, w_, h_), 8, 8, kit.paint(INK0, ta, 2.5))
        c.drawRect(skia.Rect.MakeXYWH(x - 10, y - h_ / 2 - 22, 20, 9), kit.paint(WHITE, ta))
    # across: 8 blocks straight through the fountain
    aa = a * vis(t, ACR0, T_STAIR - 0.8, 0.2, 0.5)
    if aa > 0.003:
        v = clamp((t - ACR0) / (ACR1 - ACR0)) * 8
        p0 = Pt(-4, 0)
        p1 = Pt(-4 + v, 0)
        ctx.g.drawLine(*p0, *p1, kit.paint(ODD, 0.5 * aa, 12))
        ctx.c.drawLine(*p0, *p1, kit.paint(ODD, aa, 6))


def panel(ctx, t, a):
    """the left column: the definition, the counters, the staircase inset, the rule"""
    x = 330.0
    # the definition of a circle, then of pi
    da = a * vis(t, T_DEFLINE - 0.1, T_DEF - 0.3, 0.4, 0.4)
    if da > 0.003:
        A.card(ctx, x - 250, 150, 500, 150, da, A.SKY, INK0, 18, 3)
        A.text(ctx, "a circle:", x, 205, 38, A.SKY, da, "c", "disp_sb")
        A.text(ctx, "every point the same", x, 248, 34, WHITE, da, "c", "disp_m")
        A.text(ctx, "distance from a centre", x, 286, 34, WHITE, da, "c", "disp_m")
    pa = a * vis(t, T_DEF - 0.2, T_END, 0.4, 0.4)
    if pa > 0.003:
        sc, al = kit.pop(t, T_DEF - 0.2)
        A.fm(ctx, "π = around ÷ across", x, 250, 60 * sc, WHITE, pa * al, "c", cols={0: YEL})
    # around and across counters
    ca = a * vis(t, T_AR - 0.6, T_STAIR - 0.6, 0.3, 0.5)
    if ca > 0.003:
        n_ar = int(clamp((t - TAXI0) / (TAXI1 - TAXI0)) * 32 + 1e-6)
        n_ac = int(clamp((t - ACR0) / (ACR1 - ACR0)) * 8 + 1e-6)
        A.counter(ctx, x - 120, 420, 210, f"{n_ar}", YEL, ca, label="around", h=88)
        A.counter(ctx, x + 120, 420, 210, f"{n_ac}" if t > ACR0 else "-", ODD, ca, label="across", h=88)
        if t > T_IS4 - 0.6:
            A.fm(ctx, "32 ÷ 8 = 4", x, 560, 76, WHITE, ca * appear(t, T_IS4 - 0.6, 0.4), "c", cols={9: ODD})
    # the pi counter: 4, then sliding to 3.14159, then the digits run on
    pc = a * vis(t, T_IS4 - 0.1, T_END, 0.2, 0.4)
    if pc > 0.003:
        m = morph(t)
        if t < T_ROUND - 1.6:
            s_, col = "4.00000", ODD
        else:
            v = lerp(4.0, math.pi, smoother(clamp((t - (T_ROUND - 1.0)) / (T_314 - T_ROUND + 1.0))))
            s_, col = f"{v:.5f}", lerp_c(ODD, YEL, m)
        if t > T_WRITE - 1.0:
            digits = "3.14159265358979323846"
            n = 7 + int(clamp((t - (T_WRITE - 1.0)) / 2.2) * 15)
            s_ = digits[:n] + ("…" if n > 7 else "")
        long_ = t >= T_WRITE - 1.0
        A.counter(ctx, x + (60 if long_ else 0), 740, 560 if long_ else 420, s_, col, pc,
                  label="π in this city", h=110, size=40 if long_ else 62)
        if t > T_IS4 - 0.1:
            kit.ring(ctx, x, 740, t, T_IS4, ODD, 40, 300, 0.9)
    # the staircase inset: the famous wrong picture, crossed out
    sa = a * vis(t, T_STAIR - 0.5, T_RULE + 0.1, 0.4, 0.4)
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
            pth.moveTo(px, py) if k == 0 else None
            pth.lineTo(qx, py); pth.lineTo(qx, qy)
        ctx.c.drawPath(pth, kit.paint(ODD, sa, 2.5))
        A.text(ctx, "the staircase trick", ix, iy - 120, 32, WHITE, sa, "c", "disp_sb")
        A.text(ctx, "a mistake", ix, iy + 150, 32, BAD, sa, "c", "disp_sb")
        A.P.crossout(ctx, ix - 150, iy + 110, ix + 150, iy - 110, t, T_STAIR + 0.6, sa, 8, BAD)
    oka = a * vis(t, T_STAIR + 2.6, T_STR - 0.4, 0.3, 0.5)
    if oka > 0.003:
        A.chip(ctx, "here: nothing is wrong", x, 880, 36, WHITE, GOOD, oka)
    # the rule card
    ra = a * vis(t, T_RULE + 0.15, T_FIND - 1.5, 0.3, 0.5)
    if ra > 0.003:
        m = morph(t)
        A.card(ctx, x - 240, 380, 480, 200, ra, lerp_c(ODD, A.SKY, m), INK0, 18, 3)
        A.text(ctx, "the rule for distance", x, 430, 34, DIM, ra, "c", "disp_sb")
        A.text(ctx, "blocks", x, 500, 56, ODD, ra * (1 - m), "c", "disp_sb")
        A.text(ctx, "straight line", x, 500, 56, A.SKY, ra * m, "c", "disp_sb")
    # the other five regions agree
    fa = a * vis(t, T_FIND - 2.0, T_WRITE - 0.6, 0.4, 0.5)
    if fa > 0.003:
        for k in range(5):
            xx = 765 + 205 * k
            sc, al = kit.pop(t, T_FIND - 2.0 + 0.15 * k)
            A.card(ctx, xx - 95, 90, 190, 130, fa * al, RCOL[k + 1], A.TILE, 14, 3)
            A.icon(ctx, k + 1, xx, 138, 66, fa * al, t)
            A.text(ctx, "3.14159", xx, 205, 32, YEL, fa * al, "c", "mono_sb")


def draw_GEOMETRY(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    m = morph(t)
    city(ctx, t, a)
    street_glow(ctx, t, a)
    outline(ctx, t, a, m)
    taxi(ctx, t, a)
    flags(ctx, t, a, m)
    if m > 0.05:
        # the straight-line radius from the fountain to one flag
        x, y = shape_pt(-0.6, m)
        ctx.c.drawLine(CX, CY, x, y, kit.paint(A.SKY, a * m, 4))
        A.text(ctx, "4", (CX + x) / 2 + 10, (CY + y) / 2 - 12, 40, A.SKY, a * m, "c", "black")
    A.draw_pip(ctx, pip, t, a)
    panel(ctx, t, a)
