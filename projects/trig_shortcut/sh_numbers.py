"""NUMBERS (1:15-2:00): Pip throws six triangle tiles into a hexagon; one triangle has sides 1, 1 and a 60° corner, so
its third side is 1; the point at 30° tops that upright side, the floor halves it: height ½; Pythagoras gives the
floor shadow √3/2; Pip flips the picture across the 45° line and the shadows swap (60°); at 45° the shadows are
equal, two equal squares make one: √2/2 each; the table is ticked off; the tangent column waits."""
import math

from film_base import *
import kit
import hk
import fair
import board as B
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, TH, Sqrt, YEL, CYAN, LIME, RED, WHITE, AMBER, LILAC, O, R
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


T0 = C("n1") - 0.5
T_HEX, T_EQ = C("hex"), C("eq")
T_P30, T_CUT, T_HALF = C("p30"), C("cut"), C("half")
T_LEG, T_R3 = C("leg"), C("r3")
T_FLIP, T_SWAP = C("flip"), C("swap")
T_P45, T_SQ2, T_R2 = C("p45"), C("sq2"), C("r2")
T_FILL, T_B2 = C("filled"), C("bridge2")
T_END = C("t1")

V = [B.pt(-30 + 60 * k) for k in range(7)]
TILE_T = [T_HEX + 0.25 + 0.4 * k for k in range(6)]
M30 = (O[0] + R * math.cos(math.radians(30)), O[1])
P30, P60, P45 = B.pt(30), B.pt(60), B.pt(45)
TAB = (-40.0, 250.0, 620.0, 560.0)
LX = 1540.0                                   # labels column (right of the circle)

PIP_H = 140.0
pip = hk.pip_at(PIP_H, 520.0, O[1], 1.0)
pip.key(T0 - 0.5, POSES["stand"])
WIND = P(sN=-30, eN=80, lean=-6, head=-12, sF=12, eF=30)
TOSS = P(sN=128, eN=20, head=-16, lean=-4, sF=10, eF=30)
for tt in TILE_T:
    pip.key(tt - 0.2, WIND)
    pip.key(tt, TOSS, hold=0.05)
pip.key(TILE_T[-1] + 0.6, POSES["stand"])
pip.look(T_HEX, T_EQ + 4.0, (O[0], O[1] - 80))
t_cut = pip.walk(T_P30 + 0.1, M30[0] - 46, pace="brisk")
pip.key(T_HALF - 0.1, P(sN=158, eN=6, head=-30, lean=-4), hold=1.0)
pip.key(T_HALF + 1.6, POSES["stand"])
pip.look(T_CUT - 0.4, T_HALF + 1.5, P30)
pip.turn(T_LEG - 0.2, -1.0)
pip.walk(T_LEG + 0.05, 830.0, pace="walk")
pip.turn(T_FLIP - 0.5, 1.0)
pip.key(T_FLIP - 0.25, WIND)
pip.key(T_FLIP + 0.3, P(sN=170, eN=10, sF=150, eF=10, head=-28, lean=-6), hold=0.4)
pip.key(T_FLIP + 1.3, POSES["stand"])
pip.look(T_FLIP, T_SQ2 + 2.0, (O[0] + 150, O[1] - 150))
pip.key(T_SQ2 + 0.3, POSES["point"], hold=1.4)
pip.key(T_SQ2 + 2.1, POSES["stand"])
pip.add(T_P45 + 1.6, T_SQ2 + 0.2, lambda t: {"head": 8 * math.sin(2 * math.pi * 1.4 * (t - T_P45))})
t_mid = pip.walk(T_FILL + 0.1, 690.0, pace="brisk")
pip.turn(t_mid + 0.05, -1.0)
pip.key(T_FILL + 1.0, POSES["point"], hold=2.0)
pip.key(T_FILL + 3.4, POSES["stand"])
pip.look(T_FILL, T_B2 + 2.0, (300.0, 450.0))
pip.bake(t_end=T_END + 1.0)


def refl(p):
    """mirror across the 45° line through O (screen coordinates)"""
    x, y = (p[0] - O[0]) / R, (O[1] - p[1]) / R
    return (O[0] + R * y, O[1] - R * x)


def flip_pt(p, u):
    q = refl(p)
    return (lerp(p[0], q[0], u), lerp(p[1], q[1], u))


def side_label(ctx, node, p0, p1, size, rgb, t, t0, off=34, a=1.0):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    nx, ny = dy / L, -dx / L
    B.label(ctx, node, mx + nx * off, my + ny * off + size * 0.35, size, rgb, t, t0, a)


def draw_NUMBERS(ctx, t):
    c = ctx.c
    pan = in_out_cubic(clamp((t - T_FILL + 0.9) / 2.2)) * (1 - in_out_cubic(clamp((t - T_B2 - 0.6) / 2.4)))
    fx = lerp(1000.0, 620.0, pan)
    z = lerp(1.04, 0.92, pan)
    with kit.cam(ctx, fx, 560.0, 960.0, 540.0, z):
        B.axes(ctx, O, R, 1.0, 1.22)
        B.ncircle(ctx, O, R, 1.0)
        # ---- hexagon tiles
        hdim = 1.0 - 0.75 * smooth(clamp((t - T_EQ) / 0.5))
        hout = 1.0 - smooth(clamp((t - T_FLIP + 0.4) / 0.4))
        for k in range(6):
            tt = TILE_T[k]
            if t < tt:
                continue
            tri = [O, V[k], V[k + 1]]
            u = clamp((t - tt) / 0.45)
            cen = ((O[0] + V[k][0] + V[k + 1][0]) / 3, (O[1] + V[k][1] + V[k + 1][1]) / 3)
            h0 = pip.hand(tt, "N")
            e = out_back(u, 1.4) if u < 1 else 1.0
            px_, py_ = lerp(h0[0], cen[0], u), lerp(h0[1], cen[1], u) - 140 * 4 * u * (1 - u)
            sc = lerp(0.25, 1.0, e)
            pts = [(px_ + (q[0] - cen[0]) * sc, py_ + (q[1] - cen[1]) * sc) for q in tri]
            rgb = LILAC if k % 2 else hk.TEAL
            a = hout * (1.0 if k == 0 else hdim)
            B.tri(ctx, pts, YEL if (k == 0 and t > T_EQ) else rgb, a, 0.22, 3)
        # ---- the equilateral triangle: 1, 1, 60°, 1
        if T_EQ < t < T_FLIP:
            ea = hout
            side_label(ctx, r("1"), O, V[0], 46, YEL, t, wt("n2", "one"), -34, ea)
            side_label(ctx, r("1"), O, V[1], 46, YEL, t, wt("n2", "one") + 0.15, 34, ea)
            if t > wt("n2", "sixty-degree"):
                B.arc_mark(ctx, O, 62, -30, 30, YEL, ea * appear(t, wt("n2", "sixty-degree")) * (1 - smooth(clamp((t - T_P30) / 0.3))))
                B.label(ctx, B.deg(60), O[0] + 110, O[1] + 16, 40, YEL, t, wt("n2", "sixty-degree"),
                        ea * (1 - smooth(clamp((t - T_P30) / 0.3))))
            side_label(ctx, r("1"), V[0], V[1], 52, YEL, t, wt("n2", "too") - 0.3, -40, ea)
        # ---- 30°: top of the upright side, the floor cuts it in half, height ½
        a30 = vis(t, T_P30, T_FLIP + 0.2, 0.3, 0.3)
        if a30 > 0:
            B.dot(ctx, P30, YEL, a30, 12)
            B.seg(ctx, V[0], V[1], YEL, a30 * (0.5 + 0.5 * math.sin(6 * (t - T_P30)) ** 2), 6, 0.6)
            B.label(ctx, B.deg(30), O[0] + 105, O[1] - 18, 40, YEL, t, T_P30 + 0.3, a30)
            B.arc_mark(ctx, O, 70, 0, 30, YEL, a30 * appear(t, T_P30 + 0.3))
            if t > T_CUT:
                for (y0, y1) in ((M30[1], P30[1]), (V[0][1], M30[1])):
                    ym = (y0 + y1) / 2
                    ctx.c.drawLine(M30[0] - 14, ym, M30[0] + 14, ym, kit.paint(WHITE, a30 * appear(t, T_CUT), 4))
                B.label(ctx, Frac(r("1"), r("2")), M30[0] + 54, (M30[1] + P30[1]) / 2 + 24, 44, WHITE, t, T_CUT + 0.4, a30)
                B.label(ctx, Frac(r("1"), r("2")), M30[0] + 54, (M30[1] + V[0][1]) / 2 + 24, 44, WHITE, t, T_CUT + 0.6, a30)
                B.dot(ctx, M30, WHITE, a30 * appear(t, T_CUT), 7)
        hu = smoother(clamp((t - T_HALF) / 0.4))
        lu = smoother(clamp((t - T_LEG) / 0.5))
        fu = in_out_cubic(clamp((t - T_FLIP - 0.25) / 1.4))
        su = in_out_cubic(clamp((t - T_SWAP) / 0.9))
        a3060 = 1.0 - smooth(clamp((t - T_P45 + 0.3) / 0.4))
        if hu > 0 and a3060 > 0:
            if fu <= 0:
                B.seg(ctx, M30, P30, LIME, a3060, 10, 0.6, hu)
                B.seg(ctx, O, M30, CYAN, a3060, 10, 0.6, lu)
            elif su <= 0:
                # the flip: every point slides across the mirror
                B.tri(ctx, [flip_pt(O, fu), flip_pt(M30, fu), flip_pt(P30, fu)], YEL, 0.3 * a3060, 0.08, 2)
                B.seg(ctx, flip_pt(M30, fu), flip_pt(P30, fu), LIME, a3060, 10, 0.6)
                B.seg(ctx, O, flip_pt(M30, fu), CYAN, a3060, 10, 0.6)
                B.dot(ctx, flip_pt(P30, fu), YEL, a3060, 11)
            else:
                # the swap: the upright cyan becomes the green height at x = ½, the top green drops to the floor as cyan
                m60 = (P60[0], O[1])
                top = refl(M30)                                   # (0, √3/2)
                g0, g1 = O, top                                   # reflected cyan, on the y-axis
                h0, h1 = top, refl(P30)                           # reflected green, at the top
                n0 = (lerp(g0[0], m60[0], su), lerp(g0[1], m60[1], su))
                n1 = (lerp(g1[0], P60[0], su), lerp(g1[1], P60[1], su))
                f0 = (lerp(h0[0], O[0], su), lerp(h0[1], O[1], su))
                f1 = (lerp(h1[0], m60[0], su), lerp(h1[1], m60[1], su))
                mix = lambda a_, b_: tuple(lerp(x, y, su) for x, y in zip(a_, b_))
                B.tri(ctx, [O, m60, P60], YEL, 0.3 * a3060 * su, 0.08, 2)
                B.seg(ctx, n0, n1, mix(CYAN, LIME), a3060, 10, 0.6)
                B.seg(ctx, f0, f1, mix(LIME, CYAN), a3060, 10, 0.6)
                c.drawLine(*O, *P60, kit.paint(YEL, a3060 * su, 5))
                B.dot(ctx, P60, YEL, a3060, 11)
        if T_HALF < t < T_FLIP + 0.1:
            B.label(ctx, Row(fn("sin", B.deg(30)), op("="), Frac(r("1"), r("2"))), LX, 330, 56, LIME, t, T_HALF + 0.2)
        if T_LEG < t < T_FLIP + 0.1:
            B.label(ctx, Row(Sqrt(Row(r("1"), op("−"), Frac(r("1"), r("4")))), ), (O[0] + M30[0]) / 2, O[1] + 92, 46, CYAN,
                    t, T_LEG + 0.3, 1 - appear(t, T_R3))
            B.label(ctx, Row(fn("cos", B.deg(30)), op("="), Frac(Sqrt("3"), r("2"))), LX, 470, 56, CYAN, t, T_R3)
        if T_SWAP < t < T_P45:
            B.label(ctx, Row(fn("sin", B.deg(60)), op("="), Frac(Sqrt("3"), r("2"))), LX, 330, 56, LIME, t, T_SWAP + 0.7)
            B.label(ctx, Row(fn("cos", B.deg(60)), op("="), Frac(r("1"), r("2"))), LX, 470, 56, CYAN, t, T_SWAP + 0.9)
        # the 45° mirror
        ma = vis(t, T_FLIP, T_FILL, 0.3, 0.5)
        if ma > 0:
            a0, a1 = B.pt(225, O, R * 1.25), B.pt(45, O, R * 1.25)
            kit.dashed(c, a0[0], a0[1], a1[0], a1[1], LILAC, 0.85 * ma, 3.5, 16, 10)
            B.label(ctx, B.deg(45), a1[0] + 34, a1[1] - 4, 40, LILAC, t, T_FLIP + 0.2, ma)
        # ---- 45°: equal shadows, two equal squares
        a45 = vis(t, T_P45, T_FILL + 0.6, 0.4, 0.5)
        if a45 > 0:
            m45 = (P45[0], O[1])
            s_ = P45[0] - O[0]
            if t > T_SQ2:
                qa = a45 * appear(t, T_SQ2 + 0.1)
                br = 0.18 + 0.10 * math.sin(2 * math.pi * 0.9 * (t - T_SQ2)) ** 2
                B.tri(ctx, [O, m45, (m45[0], O[1] + s_), (O[0], O[1] + s_)], CYAN, qa, br, 3)
                B.tri(ctx, [m45, P45, (P45[0] + s_, P45[1]), (m45[0] + s_, O[1])], LIME, qa, br, 3)
            B.seg(ctx, O, m45, CYAN, a45, 10, 0.6, smoother(clamp((t - T_P45 - 0.3) / 0.4)))
            B.seg(ctx, m45, P45, LIME, a45, 10, 0.6, smoother(clamp((t - T_P45 - 0.5) / 0.4)))
            c.drawLine(*O, *P45, kit.paint(YEL, a45, 5))
            B.dot(ctx, P45, YEL, a45, 11)
            for (p0, p1) in ((O, m45), (m45, P45)):
                mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
                vert = abs(p1[0] - p0[0]) < 1
                for d in (-6, 6):
                    if vert:
                        c.drawLine(mx - 12, my + d, mx + 12, my + d, kit.paint(WHITE, a45 * appear(t, T_P45 + 1.4), 3))
                    else:
                        c.drawLine(mx + d, my - 12, mx + d, my + 12, kit.paint(WHITE, a45 * appear(t, T_P45 + 1.4), 3))
            if t > T_SQ2:
                B.label(ctx, Row(Sup(v("x"), r("2")), op("+"), Sup(v("x"), r("2")), op("="), r("1")), LX, 330, 56, WHITE, t,
                        T_SQ2 + 0.2, a45)
            if t > T_R2:
                B.label(ctx, Row(v("x"), op("="), Frac(Sqrt("2"), r("2"))), LX, 470, 56, YEL, t, T_R2, a45)
        # ---- the table, ticked off
        ta = appear(t, T_FILL - 0.1, 0.5)
        if ta > 0:
            dim = smooth(clamp((t - T_B2) / 0.5))
            amb = smooth(clamp((t - T_B2 - 0.3) / 0.5))

            def ticks(i, j):
                if j == 2:
                    return 0.0
                k = i * 2 + j
                return smoother(clamp((t - T_FILL - 0.3 - 0.22 * k) / 0.25))
            B.table(ctx, *TAB, a=ta, col_a=(1 - 0.6 * dim, 1 - 0.6 * dim, 1.0),
                    hl=[(LIME, 1 - dim), (CYAN, 1 - dim), (AMBER, amb * (0.7 + 0.3 * math.sin(5 * t)))],
                    ticks=ticks, size=42)
        pip.draw(c, t)
        B.marker(ctx, pip.hand(t, "N"), 1.0, ang=-0.9)
