"""HOOK (0:00-0:31). The first frame is thumbnail B: the map of maths with pi at its centre and Pip pointing at it. The
six regions fly out into six tiles (thumbnail A's grid), each running its experiment over a live counter (thumbnail
C): the grid city's walk, the fraction machine, the half turn on the pond, the rolling roller, the tower of squares,
the dice. Five counters stop on 3.14159 at "pi"; the city's stops on 4.00000 at "four". At "hiding" a yellow pi pops in
every tile; at "split them up" the tiles drift apart; at "one map" they fly back into the map. The promise lights the
regions in turn and tags the city "pi = 4?"; at "turns" an arrow circles the map."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, RCOL, REGIONS, BIG, POSES

T_EXP, T_CIRC = C("experiments"), C("circles")
T_PI5, T_FOUR = C("pi5"), C("four")
T_HIDE, T_APART, T_MAP = C("hiding"), C("apart"), C("map")
T_EACH, T_R4, T_TURNS = C("each"), C("really4"), C("turns")
T_END = C.end("h7") + 0.9

OUT0, OUT1 = 0.9, 2.1                     # the map flies out into the tiles
IN0, IN1 = T_MAP - 0.9, T_MAP + 0.3       # the tiles fly back into the map
GX0, GY0, GW, GH, GAP = 330.0, 118.0, 500.0, 352.0, 26.0


def tile_rect(k, spread=0.0):
    col, row = k % 3, k // 3
    x = GX0 + col * (GW + GAP)
    y = GY0 + row * (GH + GAP)
    if spread:
        cx, cy = GX0 + 1.5 * GW + GAP, GY0 + GH + GAP / 2
        dx, dy = (x + GW / 2 - cx), (y + GH / 2 - cy)
        x += dx * 0.10 * spread
        y += dy * 0.22 * spread
    return x, y, GW, GH


def morph(t):
    """0 = the map, 1 = the tiles"""
    return smoother(clamp((t - OUT0) / (OUT1 - OUT0))) * (1 - smoother(clamp((t - IN0) / (IN1 - IN0))))


# ---- what each counter reads (every value is a real approximation of its experiment)
CONV = [3.0, 22 / 7, 333 / 106, 355 / 113]


def value(k, t):
    stop = T_FOUR if k == 0 else T_PI5 - 0.9 + 0.18 * k
    t0 = T_EXP - 0.6
    u = clamp((t - t0) / (stop - t0))
    if k == 0:                                     # around / across of the walk so far, climbing to 4
        return 4.0 * (0.62 + 0.38 * smoother(u)) + (0.05 * math.sin(23 * t) * (1 - u) if u < 1 else 0)
    if k == 1:                                     # the fraction machine's best fractions
        return CONV[min(3, int(u * 4))]
    if k == 2:                                     # the angle of a turn that grows to a half turn
        return math.pi * smoother(u)
    if k == 3:                                     # distance rolled per width, up to one full turn
        return math.pi * smooth(u)
    if k == 4:                                     # sqrt(6 x the tower's total), on an accelerated clock
        n = max(1, int(1 + 3000 * u ** 3))
        return math.sqrt(6 * sum(1 / j ** 2 for j in range(1, min(n, 400) + 1)) + 6 * max(0, 1 / 400 - 1 / n)) if u < 1 \
            else math.pi
    return math.pi + (0.35 * math.sin(17 * t + 1) * math.sin(5 * t) * (1 - u) ** 1.2 if u < 1 else 0.0)


def shown(k, t):
    v = value(k, t)
    if k == 0:
        return f"{v:.5f}" if t < T_FOUR else "4.00000"
    if t >= T_PI5 - 0.9 + 0.18 * k:
        return "3.14159"
    return f"{v:.5f}"


# ---- the host
pip = A.host(300.0, 165.0, 940.0, 1.0, seed=7.3)
pip.key(-1.0, POSES["point"])
pip.key(OUT0 + 0.2, POSES["stand"])
pip.key(T_EXP, POSES["present"], hold=1.2)
pip.key(T_PI5 - 0.4, POSES["point"], hold=0.8)
pip.key(T_FOUR, POSES["gasp"], hold=0.9)
pip.key(T_HIDE - 0.2, POSES["think"], hold=1.4)
pip.key(T_APART - 0.1, POSES["shrug"], hold=0.6)
pip.key(T_MAP, POSES["cheer"], hold=0.6)
pip.key(T_EACH - 0.3, POSES["point"], hold=2.0)
pip.key(T_R4 - 0.2, POSES["point_up"], hold=0.8)
pip.key(T_TURNS - 0.4, POSES["point"], hold=1.5)
pip.look_w(-1.0, OUT1, (BIG[0], BIG[1]))
pip.look_w(OUT1, T_PI5, (900.0, 300.0))
pip.look_w(T_PI5, T_FOUR + 1.5, (GX0 + GW / 2, GY0 + GH * 0.78))
pip.look_w(T_FOUR + 1.5, IN0, (1000.0, 480.0))
pip.look_w(IN0, T_END, (BIG[0], BIG[1]))
pip.expr(-1.0, "happy")
pip.expr(T_EXP, "determined")
pip.expr(T_PI5, "happy")
pip.expr(T_FOUR, "surprised")
pip.mark(T_FOUR + 0.05, "!", 1.1)
pip.expr(T_HIDE, "think")
pip.mark(T_HIDE + 0.1, "?", 1.3)
pip.expr(T_APART, "worried")
pip.expr(T_MAP, "grin")
pip.mark(T_MAP + 0.1, "spark", 1.0)
pip.expr(T_EACH, "happy")
pip.expr(T_R4, "surprised")
pip.bake(t_end=T_END + 1.0)


def draw_tile(ctx, k, t, x, y, w, h, a):
    name, rgb = REGIONS[k]
    A.card(ctx, x, y, w, h, a, rgb, A.TILE, 22, 4)
    A.text(ctx, name.upper(), x + 22, y + 44, 30, rgb, a, "l", "disp_sb")
    icx, icy, s = x + w * 0.5, y + h * 0.40, h * 0.44
    u = clamp((t - (T_EXP - 0.6)) / ((T_FOUR if k == 0 else T_PI5) - T_EXP + 0.6))
    if k == 0:
        A.city(ctx, icx, icy, s, a, draw=1.0)
        # the walker goes round the diamond
        ph = (4 * u) % 4 if t < T_FOUR else 0.0
        r = s / 2
        pts = [(icx, icy - r), (icx + r, icy), (icx, icy + r), (icx - r, icy)]
        i = int(ph) % 4
        f = ph - int(ph)
        px, py = lerp(pts[i][0], pts[(i + 1) % 4][0], f), lerp(pts[i][1], pts[(i + 1) % 4][1], f)
        A.dot(ctx, px, py, 9, YEL, a)
    elif k == 1:
        i = min(3, int(u * 4))
        num, den = ["3", "22", "333", "355"][i], ["1", "7", "106", "113"][i]
        A.fraction(ctx, icx, icy, s, a, num, den)
    elif k == 2:
        A.clock(ctx, icx, icy, s, a, hot=[1, 2, 4, 3, 1][int(u * 4.99) % 5] if t < T_PI5 else 4, arrows=1.0)
        # the half turn that the counter measures
        ang = 180.0 * smoother(clamp((t - (T_EXP - 0.6)) / (T_PI5 - T_EXP)))
        rr = s * 0.62
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(icx - rr, icy - rr, 2 * rr, 2 * rr), 0, -ang)
        ctx.c.drawPath(pth, kit.paint(YEL, 0.85 * a, 5))
    elif k == 3:
        A.roller(ctx, icx, icy, s, a, rot=360.0 * smooth(u) if t < T_PI5 else 0.0)
    elif k == 4:
        A.tower(ctx, icx, icy, s, a, n=8, grow=clamp(0.15 + u))
    else:
        A.dice(ctx, icx, icy, s, a, t, tumble=1.0 if 0 < u < 1 else 0.0)
    rgb_c = (ODD if k == 0 else YEL)
    hot = t >= (T_FOUR if k == 0 else T_PI5 - 0.9 + 0.18 * k)
    A.counter(ctx, x + w / 2, y + h * 0.80, w * 0.76, shown(k, t) if t > T_EXP - 0.7 else "0.00000",
              rgb_c if hot else A.CREAM, a, h=h * 0.24, frame=rgb_c if hot else None)
    ts = T_FOUR if k == 0 else T_PI5 - 0.9 + 0.18 * k
    if t > ts:
        kit.ring(ctx, x + w / 2, y + h * 0.80, t, ts, rgb_c, 30, w * 0.5, 0.8)
    if t > T_HIDE - 0.1:
        sc, al = kit.pop(t, T_HIDE + 0.07 * k)
        A.pi_glyph(ctx, x + w - 62, y + 104, 96 * sc, a * al)


def draw_HOOK(ctx, t):
    a = vis(t, -1.0, T_END, 0.3, 0.45)
    m = morph(t)
    spread = smooth(clamp((t - (T_APART - 0.5)) / 0.8)) * (1 - smooth(clamp((t - IN0) / 0.6)))
    rot = A.map_rot(t) + 8.0 * math.sin(math.pi * clamp((t - T_TURNS) / 1.2)) * (1 if t > T_TURNS else 0)
    # the map (out of the first frame, back in at "one map")
    ma = a * (1 - smooth(clamp((m - 0.05) / 0.5)))
    if ma > 0.003:
        lit = {}
        for k in range(6):
            lit[k] = 0.85 * vis(t, T_EACH + 0.22 * k, T_EACH + 0.22 * k + 0.7, 0.15, 0.35) if t > T_EACH else 0.0
        if t > T_R4 - 0.1:
            lit[0] = max(lit[0], vis(t, T_R4 - 0.1, T_END, 0.2, 0.4))
        A.draw_map(ctx, *BIG, rot, t, ma, lit=lit)
        if t > T_R4 - 0.1:
            x, y = A.region_centre(*BIG, rot, 0, 1.18)
            A.pop_chip(ctx, "π = 4 ?", x + 150, y - 10, 56, t, T_R4, WHITE, ODD, ma, key="disp_sb")
        if t > T_TURNS - 0.2:
            u = smooth(clamp((t - T_TURNS + 0.2) / 1.1))
            rr = BIG[2] * 1.16
            pth = skia.Path()
            pth.addArc(skia.Rect.MakeXYWH(BIG[0] - rr, BIG[1] - rr, 2 * rr, 2 * rr), -120, -300 * u)
            ctx.g.drawPath(pth, kit.paint(YEL, 0.5 * ma, 14))
            ctx.c.drawPath(pth, kit.paint(YEL, ma, 6))
            if u > 0.05:
                ang = math.radians(-120 - 300 * u)
                tip = (BIG[0] + rr * math.cos(ang), BIG[1] + rr * math.sin(ang))
                back = (BIG[0] + rr * math.cos(ang + 0.12), BIG[1] + rr * math.sin(ang + 0.12))
                kit.arrow(ctx, back, tip, YEL, ma, 6, 26)
    # the tiles, flying out of (and back into) the regions
    if m > 0.003:
        for k in range(6):
            x, y, w, h = tile_rect(k, spread)
            rx, ry = A.region_centre(*BIG, rot, k, 0.6)
            sc = lerp(0.26, 1.0, m)
            cx, cy = lerp(rx, x + w / 2, m), lerp(ry, y + h / 2, m)
            ta = a * smooth(clamp((m - 0.1) / 0.5)) * (1 - 0.35 * spread)
            for cv in (ctx.c, ctx.g):
                cv.save(); cv.translate(cx, cy); cv.scale(sc, sc); cv.rotate(-4.0 * spread * (1 if k % 2 else -1))
                cv.translate(-(x + w / 2), -(y + h / 2))
            draw_tile(ctx, k, t, x, y, w, h, ta)
            ctx.c.restore(); ctx.g.restore()
    A.draw_pip(ctx, pip, t, a)
