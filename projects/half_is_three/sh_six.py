"""SIX (chapter 3, 2:25-2:58, "The six-pad wheel"). Six pads. To find half, Pip needs a hop count that lands on 1. He
hops by twos and lands on each spoken number: two, four, zero, two, four, zero. He keeps going, slower and dizzier;
his trail is a closed triangle 0 -> 2 -> 4 -> 0, and pads 1, 3 and 5 are never touched. Dividing by 2 breaks here:
3 x 2 = 6 = 0, so half is not 3, and half is nothing. (The voice says division "completely breaks"; the screen says
precisely that dividing by 2 does.) Pip sits down, worn out."""
import math

import skia

from film_base import *
import kit
import pond as R
from pond import WHITE, DIM, YEL, ORANGE, RED, CREAM, TEAL, CORAL, EMERALD, SKY, POSES

T0 = C.end("d13") + 0.05
T_SIX, T_NEED = C("sixclock"), C("need1")
LANDS = [C("t2"), C("t4"), C("t0"), C("t2b"), C("t4b"), C("t0b")]
T_FOREVER, T_SKIPS, T_BREAKS, T_NOT3, T_ANY, T_IMP = (C("forever"), C("skips"), C("breaks"), C("not3"),
                                                      C("anything"), C("impossible"))
T_END = C.end("s9") + 0.05 + 0.9

RING = R.RING6
TARGETS = [2, 4, 0, 2, 4, 0]

# ---- the host: from pad 1 to pad 0, then hops by twos on the spoken numbers, then slower, dizzy, and he sits
START = R.feet(RING.xy(1))
pip = R.host(240.0, *START, -1.0, seed=7.3)
hop = R.Hopper(pip, START)
pip.key(-1.0, POSES["stand"])
hop.hop(T_SIX + 0.05, 0.55, R.feet(RING.xy(0)), h=110.0, land_pose="stand")
pip.key(T_NEED - 0.2, POSES["point"], hold=1.2)
HOPS = []
prev = T_SIX + 0.6
for k1, tl in zip(TARGETS, LANDS):
    dur = min(0.6, tl - prev - 0.06)
    HOPS.append((tl - dur, dur, k1))
    prev = tl
MORE = [(T_FOREVER - 0.9, 0.7, 2), (T_FOREVER + 0.25, 0.75, 4), (T_FOREVER + 1.45, 0.85, 0)]
k0 = 0
for ts, dur, k1 in HOPS + MORE:
    hop.hop(ts, dur, R.feet(RING.xy(k1)), h=150.0 if (k0, k1) != (4, 0) else 175.0,
            spin=0.0 if ts < MORE[1][0] else 0.0)
    k0 = k1
pip.key(T_SKIPS, POSES["point"], hold=1.0)
pip.key(T_BREAKS - 0.1, POSES["gasp"], hold=0.8)
pip.key(T_NOT3, POSES["shrug"], hold=0.9)
pip.key(T_ANY + 0.1, POSES["sit"], hold=6.0)
pip.look_w(-1.0, T_SIX, R.feet(RING.xy(0)))
pip.look_w(T_NEED - 0.4, LANDS[0] - 0.8, RING.xy(1))
pip.look_w(T_SKIPS, T_BREAKS - 0.2, RING.xy(1))
pip.look_w(T_BREAKS - 0.2, T_END, (520.0, 210.0))
pip.expr(-1.0, "neutral")
pip.expr(T_SIX, "determined")
pip.expr(T_NEED, "think")
pip.expr(LANDS[0] - 0.6, "determined")
pip.expr(LANDS[3], "surprised")
pip.expr(T_FOREVER, "dizzy")
pip.mark(T_FOREVER + 0.4, "dizzy", 2.6)
pip.expr(T_SKIPS, "worried")
pip.expr(T_BREAKS, "surprised")
pip.mark(T_BREAKS + 0.05, "!", 0.9)
pip.expr(T_ANY, "tired")
pip.mark(T_ANY + 0.3, "sweat", 1.6)
pip.bake(t_end=T_END + 1.0)


def trail(ctx, k0, k1, rgb, a, h=150.0, w=5.0):
    p0, p1 = R.feet(RING.xy(k0)), R.feet(RING.xy(k1))
    pth = skia.Path(); pth.moveTo(*p0)
    for i in range(1, 25):
        u = i / 24
        pth.lineTo(lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - 4 * h * 0.8 * u * (1 - u))
    p = R.paint(rgb, a, w)
    p.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
    ctx.c.drawPath(pth, p)
    ctx.g.drawPath(pth, R.paint(rgb, 0.5 * a, w * 2.5))


def draw_SIX(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.45)
    R.jetty(ctx, a, top=965.0)
    # ---- the pads: lit where he lands, dark where he never does
    lit, dim, lit_rgb = {}, {}, {}
    for ts, dur, k1 in HOPS + MORE:
        tl = ts + dur
        lit[k1] = max(lit.get(k1, 0.0), math.exp(-((t - tl) / 0.35) ** 2) if t < tl + 2 else 0.0)
    if t > T_NEED - 0.2:
        lit[1] = max(lit.get(1, 0.0), vis(t, T_NEED - 0.2, T_END, 0.3, 0.3))
        lit_rgb[1] = RED if t > T_SKIPS - 0.2 else YEL
    dk = smooth(clamp((t - (T_SKIPS - 0.2)) / 0.5))
    for k in (1, 3, 5):
        dim[k] = 0.8 * dk
    pts = [(k, *RING.xy(k), 1.0) for k in range(6)]
    R.draw_ring(ctx, pts, t, a, lit=lit, dim=dim, scale_fn=RING.scale, ring=RING, lit_rgb=lit_rgb)
    # ---- the trail: a closed triangle 0 -> 2 -> 4 -> 0
    k0 = 0
    for i, (ts, dur, k1) in enumerate(HOPS + MORE):
        if t > ts + 0.2:
            ta = a * appear(t, ts + 0.2, 0.25) * (0.55 + 0.45 * smooth(clamp((t - (T_FOREVER - 0.5)) / 1.5)))
            trail(ctx, k0, k1, YEL, ta * (1.0 if i < 3 else 0.5), h=150.0 if (k0, k1) != (4, 0) else 175.0)
        k0 = k1
    # ---- the board (left): the question, and the products as the voice says them
    ba = a * vis(t, T_SIX - 0.2, T_BREAKS - 0.4, 0.3, 0.4)
    R.eq_draw(ctx, "1 ÷ 2 = ?", 500, 200, 100, WHITE, ba * (1 - appear(t, T_NEED - 0.2, 0.3)), cols={4: YEL})
    R.eq_draw(ctx, "? × 2 = 1", 500, 200, 100, WHITE, ba * appear(t, T_NEED - 0.2, 0.3), cols={0: YEL, 4: YEL})
    if t > LANDS[0] - 0.1:
        for i, (tl, k1) in enumerate(zip(LANDS, TARGETS)):
            if t > tl - 0.05:
                xi = 250 + 92 * i
                la_ = ba * appear(t, tl - 0.05, 0.2)
                R.eq_draw(ctx, str(k1), xi, 305, 66, YEL if k1 else CORAL, la_)
                if i < len(LANDS) - 1:
                    R.eq_draw(ctx, ",", xi + 34, 305, 66, DIM, la_)
        if t > T_FOREVER - 0.1:
            R.eq_draw(ctx, "...", 250 + 92 * 6, 305, 66, DIM, ba * appear(t, T_FOREVER - 0.1, 0.3))
    R.pop_chip(ctx, "never lands on 1", 1500, 330, 44, t, T_FOREVER + 0.9, WHITE, RED,
               a * vis(t, T_FOREVER + 0.9, T_BREAKS - 0.3, 0.3, 0.3))
    R.pop_chip(ctx, "1, 3, 5: never touched", 1500, 330, 44, t, T_SKIPS, WHITE, DIM,
               a * vis(t, T_SKIPS, T_BREAKS - 0.3, 0.3, 0.3))
    # ---- the verdict
    if t > T_BREAKS - 0.1:
        va = a * vis(t, T_BREAKS - 0.1, T_END, 0.2, 0.4)
        R.stamp(ctx, "÷ 2 BREAKS", 520, 230, 76, t, T_BREAKS, RED, va, -5.0)
    if t > T_NOT3 - 0.2:
        na = a * vis(t, T_NOT3 - 0.2, T_END, 0.3, 0.4)
        x0, x1 = R.eq_draw(ctx, "3 × 2 = 6 = 0", 1430, 200, 80, WHITE, na, cols={6: CORAL})
        R.word(ctx, "so half is not 3", 1430, 280, 44, CORAL, t, T_NOT3, na)
    if t > T_ANY - 0.2:
        aa = a * vis(t, T_ANY - 0.2, T_END, 0.3, 0.4)
        R.eq_draw(ctx, "½ = nothing", 520, 360, 80, WHITE, aa, cols={2: RED}, bold=True)
    R.pop_chip(ctx, "no number × 2 gives 1 on 6 pads", 1430, 360, 40, t, T_IMP - 0.1, WHITE, RED, a)
    R.draw_pip(ctx, pip, t, a, hop)
    R.chapter_band(ctx, t, T0, C.start("s1") - 0.05, "3", "The six-pad wheel")
