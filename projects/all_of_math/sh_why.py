"""WHY (6:27-7:11, "why the same number keeps coming back"). The map returns big (atlas.overlay grows it from the
corner). Each region lights with the turn it hid: the city's walk around, the pond's half turn, the rollers' turning,
Euler's wave crossing zero every half turn, and an arrow from the wave to the dice (inherited). The fractions only
chase pi; a half-turn arc round the map is labelled pi. Then the map replays its six turns, one sixth each, to a full
turn: 2 pi. "It's about turning": the whole map spins once and Pip spins with it."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, BIG, GOOD

T0 = C.end("p9") + 0.05
WHY0 = A._acts()["WHY"][0]
T_FROM, T_AROUND, T_HALF, T_ROLL, T_INH = C("from"), C("around"), C("halfturn"), C("rollturn"), C("inherit")
T_EUL = C.word_time("w2", "oilers")
T_CHASE, T_W3HALF, T_WITH = C("chase"), C.word_time("w3", "half"), C("withit")
T_SIX, T_2PI, T_TURN = C("sixth_t"), C("twopi"), C("turning")
T_W4, T_W5, T_W6 = C.start("w4"), C.start("w5"), C.start("w6")
T_END = C.end("w6") + 0.9
HANDOVER = WHY0 + 0.5
REPLAY = [T_SIX + 0.3 + 0.62 * k for k in range(6)]     # the six turns replayed

pip = A.host(250.0, 230.0, 990.0, 1.0, seed=3.3)
pip.key(-1.0, POSES["stand"])
pip.key(T_FROM - 0.4, POSES["present"], hold=1.0)
for tk in (T_AROUND, T_HALF, T_ROLL, T_EUL, T_INH, T_CHASE):
    pip.key(tk - 0.25, POSES["point"], hold=0.9)
pip.key(T_WITH - 0.3, POSES["cheer"], hold=0.8)
pip.key(T_SIX - 0.2, POSES["point_up"], hold=3.0)
pip.key(T_2PI - 0.1, POSES["cheer"], hold=0.8)
pip.hop(T_TURN - 0.25, h=90.0, dur=0.7, land_pose="cheer", spin=1.0)
pip.look_w(-1.0, T_END, (BIG[0], BIG[1]))
pip.expr(-1.0, "happy")
pip.expr(T_WITH, "grin")
pip.expr(T_2PI, "surprised")
pip.mark(T_2PI + 0.05, "!", 1.0)
pip.expr(T_TURN, "grin")
pip.mark(T_TURN + 0.5, "spark", 1.2)
pip.bake(t_end=T_END + 1.0)


def rot(t):
    r = A.map_rot(t)
    r -= 60.0 * sum(smooth(clamp((t - tk) / 0.45)) for tk in REPLAY)
    r -= 360.0 * smoother(clamp((t - (T_TURN - 0.6)) / 1.6))
    return r


def turn_glyph(ctx, x, y, r, a0, sweep, rgb, a, u=1.0):
    """an arc with an arrowhead: the turn each region hid"""
    if a <= 0.003:
        return
    pth = skia.Path()
    pth.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), a0, sweep * u)
    ctx.g.drawPath(pth, kit.paint(rgb, 0.5 * a, 12))
    ctx.c.drawPath(pth, kit.paint(rgb, a, 6))
    if u > 0.15:
        e = math.radians(a0 + sweep * u)
        b = math.radians(a0 + sweep * u - (8 if sweep > 0 else -8))
        kit.arrow(ctx, (x + r * math.cos(b), y + r * math.sin(b)), (x + r * math.cos(e), y + r * math.sin(e)), rgb, a, 6, 22)


def draw_WHY(ctx, t):
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.5)
    rr = rot(t)
    cues = [T_AROUND, T_CHASE, T_HALF, T_ROLL, T_EUL, T_INH]        # region k lights on its cue
    lit = {}
    for k, tk in enumerate(cues):
        lit[k] = 0.9 * vis(t, tk - 0.2, tk + 1.8, 0.2, 0.6)
    if t > T_W4 - 0.2:
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * (t - T_W4) / 0.8)
        for k in range(6):
            lit[k] = max(lit[k], 0.8 * pulse * vis(t, T_W4 - 0.2, T_W5, 0.3, 0.5))
    visited = {k: 1.0 for k in range(6)}
    if t >= HANDOVER - 0.2:
        ma = a * appear(t, HANDOVER - 0.2, 0.3)
        A.draw_map(ctx, *BIG, rr, t, ma, lit=lit, visited=visited)
    else:
        ma = 0.0
    # the turn each region hid
    glyphs = [(0, T_AROUND, -90, 330), (2, T_HALF, 0, -180), (3, T_ROLL, -90, 300), (4, T_EUL, 180, 180)]
    for k, tk, a0, sw in glyphs:
        ga = ma * vis(t, tk - 0.2, tk + 2.2, 0.2, 0.5)
        x, y = A.region_centre(*BIG, rr, k, 0.6)
        turn_glyph(ctx, x, y, 95, a0, sw, YEL, ga, smooth(clamp((t - tk + 0.2) / 0.8)))
    # the dice inherit the wave's answer
    ia = ma * vis(t, T_INH - 0.4, T_CHASE - 0.3, 0.3, 0.4)
    if ia > 0.003:
        p0 = A.region_centre(*BIG, rr, 4, 0.75)
        p1 = A.region_centre(*BIG, rr, 5, 0.75)
        kit.arrow(ctx, p0, p1, YEL, ia, 7, 26, glow=0.5)
        A.pop_chip(ctx, "6/π²", (p0[0] + p1[0]) / 2 - 90, (p0[1] + p1[1]) / 2 - 40, 44, t, T_INH, WHITE, RCOL[5], ia)
    # the fractions only chase it; pi is how big a half turn is
    ca = ma * vis(t, T_CHASE - 0.3, T_W4, 0.3, 0.5)
    if ca > 0.003:
        x, y = A.region_centre(*BIG, rr, 1, 0.6)
        for j, (n, d) in enumerate(((22, 7), (333, 106), (355, 113))):
            ph = (t - T_CHASE) * 1.3 + j * 0.9
            A.fm(ctx, f"{n}/{d}", x + 260 + 40 * math.sin(ph), y - 90 + 70 * j, 40, WHITE, ca * 0.8, "l")
        A.text(ctx, "→ π, never there", x + 260, y + 150, 34, DIM, ca, "l", "disp_sb")
    ha = ma * vis(t, T_W3HALF - 0.4, T_W5 - 0.2, 0.3, 0.5)
    if ha > 0.003:
        R = BIG[2] * 1.2
        u = smooth(clamp((t - (T_W3HALF - 0.4)) / 1.0))
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(BIG[0] - R, BIG[1] - R, 2 * R, 2 * R), 0, -180 * u)
        ctx.g.drawPath(pth, kit.paint(YEL, 0.5 * ha, 16))
        ctx.c.drawPath(pth, kit.paint(YEL, ha, 8))
        if u > 0.9:
            A.pop_chip(ctx, "half a turn = π", BIG[0], BIG[1] - R - 60, 56, t, T_W3HALF + 0.6, WHITE, YEL, ha)
    # the six turns, replayed: one full turn
    sa = ma * vis(t, T_SIX - 0.3, T_TURN - 0.4, 0.3, 0.5)
    if sa > 0.003:
        R = BIG[2] * 1.2
        done = sum(smooth(clamp((t - tk) / 0.45)) for tk in REPLAY)
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(BIG[0] - R, BIG[1] - R, 2 * R, 2 * R), -90, -60 * done)
        ctx.g.drawPath(pth, kit.paint(GOOD, 0.5 * sa, 16))
        ctx.c.drawPath(pth, kit.paint(GOOD, sa, 8))
        for k in range(6):
            if t > REPLAY[k]:
                ang = math.radians(-90 - 60 * (k + 1))
                x, y = BIG[0] + (R + 50) * math.cos(ang), BIG[1] + (R + 50) * math.sin(ang)
                A.word(ctx, f"{k + 1}/6", x, y + 14, 40, GOOD, t, REPLAY[k], sa, "c", "disp_sb")
        if t > T_2PI - 0.3:
            A.pop_chip(ctx, "one full turn = 2π", 1560, 150, 60, t, T_2PI - 0.2, WHITE, GOOD, sa)
    A.draw_pip(ctx, pip, t, a)
