"""CLOCK (chapter 1, 0:27-1:21, "The hidden clockwork"). A wall clock: the hour hand at 10 moves five hours and stops on
3 (10 + 5 = 15, which the clock shows as 3); Pip hops once per hour. Then the pond's five pads: Pip jumps on, hops
three pads and three more, and lands on 1 (six steps). The wrap from 4 back to 0 glows; the two groups of three give
2 x 3 = 1, drawn as the cover's equation; and the sum turns round into the question 1 / 2 = ?"""
import math

import skia

from film_base import *
import kit
import pond as R
from pond import WHITE, DIM, YEL, ORANGE, RED, CREAM, TEAL, CORAL, EMERALD, POSES

T0 = C.end("h6") + 0.05
T_WALL, T_ADD5, T_15, T_GET3 = C("wall"), C("add5"), C("fifteen"), C("get3")
T_FIVE, T_FOUR = C("five_nums"), C("four")
T_W3A, T_W3B, T_SIX, T_S1 = C("walk3a"), C("walk3b"), C("six"), C("six_one")
T_WRAP, T_L1, T_NOT6, T_EQ1, T_START, T_BACK = C("wraps"), C("lands1"), C("isnt6"), C("equals1"), C("start"), C("backwards")
T_END = C.end("k11") + 0.05 + 0.9

CLOCK = (700.0, 480.0, 270.0)
RING = R.RING5
POND0 = T_FIVE - 1.4                     # the clock gives way to the pond
JETTY = (1250.0, 1000.0)


def hour(t):
    """the hour hand: 10, then one hour per hop, ending on 3 (15)"""
    keys = [(HOURS[0] - 0.05, 10.0)] + [(h + 0.42, 11.0 + i) for i, h in enumerate(HOURS)]
    return kf(t, keys, smooth)


HOURS = [T_ADD5 + 0.25 + 0.62 * i for i in range(5)]

# ---- the host: on the jetty, then on the pads
pip = R.host(240.0, *JETTY, -1.0, seed=5.5)
hop = R.Hopper(pip, JETTY)
pip.key(-1.0, POSES["stand"])
pip.key(T_WALL, POSES["point"], hold=1.0)
for h in HOURS:
    hop.hop(h, 0.4, JETTY, h=46.0, land_pose="point_up")
pip.key(T_15, POSES["gasp"], hold=0.8)
pip.key(T_GET3, POSES["cheer"], hold=0.6)
pip.key(C.start("k3") + 0.2, POSES["yawn"], hold=1.3)
pip.key(C.end("k3") - 0.1, POSES["stand"])
hop.hop(POND0 + 0.1, 0.9, R.feet(RING.xy(0)), h=210.0, land_pose="stand")
pip.key(T_FIVE + 0.1, POSES["point"], hold=2.2)
GROUP_A = [(T_W3A - 0.2 + 0.5 * i, i, i + 1) for i in range(3)]
GROUP_B = [(T_W3B - 0.05 + 0.5 * i, (3 + i) % 5, (4 + i) % 5) for i in range(3)]
for th, k0, k1 in GROUP_A + GROUP_B:
    hop.hop(th, 0.42, R.feet(RING.xy(k1)), h=95.0)
pip.key(T_SIX, POSES["point_up"], hold=1.0)
pip.key(T_S1 - 0.05, POSES["gasp"], hold=1.0)
pip.key(T_WRAP, POSES["point"], hold=1.4)
pip.key(T_L1 - 0.2, POSES["think"], hold=1.2)
pip.key(T_NOT6, POSES["shrug"], hold=0.8)
pip.key(T_EQ1 + 0.05, POSES["cheer"], hold=0.8)
pip.key(T_START - 0.3, POSES["present"], hold=1.2)
pip.turn(T_BACK - 0.1, 1.0)
pip.key(T_BACK, POSES["think"], hold=1.2)
pip.look_w(-1.0, POND0, (CLOCK[0], CLOCK[1]))
pip.look_w(POND0, T_FIVE + 0.2, R.feet(RING.xy(0)))
pip.look_w(T_FIVE + 0.2, T_W3A - 0.3, (960.0, 500.0))
pip.look_w(T_SIX, T_END, (960.0, 200.0))
pip.expr(-1.0, "neutral")
pip.expr(T_WALL, "happy")
pip.expr(T_15, "surprised")
pip.expr(T_GET3, "grin")
pip.expr(C.start("k3"), "tired")
pip.expr(POND0, "determined")
pip.expr(T_FIVE, "happy")
pip.expr(T_S1, "surprised")
pip.mark(T_S1 + 0.05, "!", 1.0)
pip.expr(T_L1, "think")
pip.expr(T_EQ1, "grin")
pip.mark(T_EQ1 + 0.1, "spark", 1.1)
pip.expr(T_BACK, "think")
pip.mark(T_BACK + 0.2, "?", 1.3)
pip.bake(t_end=T_END + 1.0)


def trail(ctx, k0, k1, rgb, a, h=95.0, w=5.0):
    p0, p1 = R.feet(RING.xy(k0)), R.feet(RING.xy(k1))
    pth = skia.Path(); pth.moveTo(*p0)
    for i in range(1, 21):
        u = i / 20
        pth.lineTo(lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - 4 * h * 0.8 * u * (1 - u))
    p = R.paint(rgb, a, w)
    p.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
    ctx.c.drawPath(pth, p)
    ctx.g.drawPath(pth, R.paint(rgb, 0.5 * a, w * 2.5))
    R.kit.arrow(ctx, (lerp(p0[0], p1[0], 0.86), lerp(p0[1], p1[1], 0.86) - 4 * h * 0.8 * 0.86 * 0.14), p1, rgb, a, 0, 18)


def draw_CLOCK(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.45)
    R.jetty(ctx, a, top=965.0)
    # ---- the wall clock
    ca = a * (1 - smooth(clamp((t - POND0) / 0.8)))
    if ca > 0.003:
        hr = hour(t)
        R.wall_clock(ctx, *CLOCK, hr, ca, hot=3 if t > T_GET3 - 0.1 else (10 if t < HOURS[0] else None))
        c.drawRect(skia.Rect.MakeLTRB(CLOCK[0] - 14, CLOCK[1] + CLOCK[2] * 1.06, CLOCK[0] + 14, 912), R.paint(R.WOOD_D, ca))
        if t > T_ADD5 - 0.1:
            x0, x1 = R.eq_draw(ctx, "10 + 5 =", 1060, 300, 88, WHITE, ca * appear(t, T_ADD5 - 0.1), "l")
            y0, y1 = R.eq_draw(ctx, "15", x1 + 22, 300, 88, WHITE, ca * appear(t, T_ADD5 + 0.8), "l")
            R.crossout(ctx, y0 - 10, 310, y1 + 10, 240, t, T_15 + 0.1, ca)
            R.eq_draw(ctx, "→ 3", y1 + 30, 300, 88, ORANGE, ca * appear(t, T_GET3 - 0.05), "l")
            R.pop_chip(ctx, "on a 12-hour clock", 1420, 420, 44, t, T_GET3 + 0.4, WHITE, TEAL, ca)
    # ---- the pond's five pads
    pa = a * smooth(clamp((t - (POND0 - 0.2)) / 0.8))
    if pa > 0.003:
        lit = {}
        for k in range(5):
            tk = lerp(T_FIVE, T_FOUR, k / 4.0)
            lit[k] = 0.8 * vis(t, tk, T_FOUR + 0.9, 0.15, 0.4)
        if t > T_S1 - 0.1:
            lit[1] = max(lit.get(1, 0.0), 1.0 * vis(t, T_S1 - 0.1, T_START + 1.5, 0.2, 0.5))
        pts = [(k, *RING.xy(k), 1.0) for k in range(5)]
        R.draw_ring(ctx, pts, t, pa, lit=lit, scale_fn=RING.scale, ring=RING)
        # the two groups of three hops
        for gi, (grp, col) in enumerate(((GROUP_A, TEAL), (GROUP_B, CORAL))):
            pulse = 0.0
            if t > T_L1 - 1.6:
                tp = T_L1 - 1.1 + 0.6 * gi
                pulse = math.exp(-((t - tp) / 0.25) ** 2)
            for th, k0, k1 in grp:
                ta = pa * appear(t, th + 0.4, 0.2) * (1 - smooth(clamp((t - (T_BACK - 0.5)) / 0.6)))
                if ta > 0.003:
                    trail(ctx, k0, k1, col, ta * (0.7 + 0.3 * pulse), w=5.0 + 4.0 * pulse)
        # the step counter
        if T_W3A - 0.3 < t < T_NOT6:
            n = sum(1 for th, _, _ in GROUP_A + GROUP_B if t > th + 0.42)
            R.chip(ctx, f"steps: {n}", 300, 250, 52, WHITE, TEAL if n <= 3 else CORAL,
                   pa * vis(t, T_W3A - 0.3, T_NOT6, 0.3, 0.4))
        # the wrap: after 4 comes 0
        if t > T_WRAP - 0.2:
            wa = pa * vis(t, T_WRAP - 0.2, T_EQ1 - 0.5, 0.3, 0.5)
            pth = skia.Path()
            for i in range(25):
                ph = 2 * math.pi * (4 + i / 24) / 5
                q = (RING.cx + RING.rx * 1.12 * math.sin(ph), RING.cy - RING.ry * 1.18 * math.cos(ph))
                pth.moveTo(*q) if i == 0 else pth.lineTo(*q)
            ctx.g.drawPath(pth, R.paint(YEL, 0.6 * wa, 16)); c.drawPath(pth, R.paint(YEL, wa, 7))
            q1 = (RING.cx, RING.cy - RING.ry * 1.18)
            R.kit.arrow(ctx, (q1[0] - 40, q1[1] + 4), q1, YEL, wa, 0, 22)
            R.word(ctx, "after 4 comes 0", 470, 330, 46, YEL, t, T_WRAP, wa)
        # equations at the top
        if t > T_SIX - 0.1:
            fa = pa * vis(t, T_SIX - 0.1, T_NOT6 - 0.4, 0.3, 0.4)
            x0, x1 = R.eq_draw(ctx, "3 + 3 = 6", 960, 180, 100, WHITE, fa)
            R.eq_draw(ctx, "→ 1", x1 + 30, 180, 100, ORANGE, fa * appear(t, T_S1 - 0.05), "l")
        if t > T_NOT6 - 0.3:
            na = pa * vis(t, T_NOT6 - 0.3, T_EQ1 - 0.2, 0.3, 0.3)
            x0, x1 = R.eq_draw(ctx, "2 × 3 = 6", 960, 180, 100, WHITE, na)
            R.crossout(ctx, x1 - 70, 200, x1 + 10, 110, t, T_NOT6 + 0.1, na)
        if t > T_EQ1 - 0.25:
            ea = pa * (1 - smooth(clamp((t - (T_BACK - 0.2)) / 0.4)))
            R.big_eq(ctx, 960, 200, 130, "1", ea * appear(t, T_EQ1 - 0.2, 0.3), lhs="2 × 3",
                     underline=clamp((t - T_EQ1) / 0.5))
            R.pop_chip(ctx, "on 5 pads", 960, 300, 44, t, T_EQ1 + 0.4, WHITE, ORANGE,
                       ea * vis(t, T_EQ1 + 0.4, T_START - 0.3, 0.3, 0.3))
            R.pop_chip(ctx, "× 2, then × 3: back to 1", 960, 300, 44, t, T_START - 0.2, WHITE, EMERALD,
                       ea * vis(t, T_START - 0.2, T_BACK - 0.2, 0.3, 0.3))
        if t > T_BACK - 0.3:
            R.eq_draw(ctx, "1 ÷ 2 = ?", 960, 200, 130, WHITE, pa * appear(t, T_BACK - 0.1, 0.4), cols={4: YEL})
    R.draw_pip(ctx, pip, t, a, hop)
    R.chapter_band(ctx, t, T0, C.start("k1") - 0.05, "1", "The hidden clockwork")
