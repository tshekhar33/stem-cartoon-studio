"""HALF (chapter 2, 1:21-2:25, "The inversion trap"). Division asks: what number, times the bottom, makes the top?
Normally half of 1 is 0.5 (a number line). On the pond there is no 0.5: Pip jumps for the gap between pads 0 and 1 and
lands in the water; decimals sink; only whole positions are left. So ask the dial: what, times 2, makes 1? Pip hops by
twos, 0 -> 2 -> 4 -> 1: three hops. 1 / 2 = 3, the cover's equation, and the badge. Then a sixth pad floats in."""
import math

import skia

from film_base import *
import kit
import pond as R
from pond import WHITE, DIM, YEL, ORANGE, RED, CREAM, TEAL, CORAL, EMERALD, SKY, POSES
from hk import Frac, T

T0 = C.end("k11") + 0.05
T_BOT, T_TOP, T_X2, T_NORM = C("bottom"), C("top"), C("times2"), C("normal")
T_NOEX, T_NODEC, T_POS = C("noexist"), C("nodecimal"), C("positions")
T_WHOLE, T_PROVED, T_WR5, T_LAND1 = C("whole"), C("proved"), C("wrap5"), C("land1")
T_DEF, T_BROKEN, T_G3, T_H3, T_MORE = C("definition"), C("broken"), C("gives3"), C("half3"), C("onemore")
T_END = C.end("d13") + 0.05 + 0.9
POS_WORDS = [C.word_time("d6", w) for w in ("zero", "one", "two", "three", "four")]

RING = R.RING5
GAP = ((RING.xy(0)[0] + RING.xy(1)[0]) / 2, (RING.xy(0)[1] + RING.xy(1)[1]) / 2)   # between pads 0 and 1: "0.5"
SPLASH, SUNK, CLIMB = T_NOEX - 0.62, T_NOEX - 0.1, T_NODEC + 0.9
MORPH0, MORPH1 = T_MORE - 0.1, T_MORE + 1.3
DECIMALS = [("2.7", 2, 3, T_NODEC - 0.1), ("1.25", 3, 4, T_NODEC + 0.25), ("3.5", 4, 0, T_NODEC + 0.6)]


def morph(t):
    return smoother(clamp((t - MORPH0) / (MORPH1 - MORPH0)))


def pad_xy(k, t):
    """pads 0-4 slide from the five-pad layout to the six-pad one; pad 5 floats in from the left"""
    u = morph(t)
    if k < 5:
        a, b = R.RING5.xy(k), R.RING6.xy(k)
        return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
    b = R.RING6.xy(5)
    return (lerp(-120.0, b[0], out_cubic(clamp((t - (MORPH0 - 0.5)) / (MORPH1 - MORPH0 + 0.3)))), b[1])


# ---- the host: on pad 1, into the water, back, then hops by twos
START = R.feet(RING.xy(1))
pip = R.host(240.0, *START, -1.0, seed=6.6)
hop = R.Hopper(pip, START)
pip.key(-1.0, POSES["stand"])
pip.key(C.start("d1") + 0.6, POSES["hold_up"], hold=1.6)
pip.key(T_BOT - 0.2, POSES["point"], hold=2.0)
pip.key(T_NORM, POSES["point"], hold=1.0)
hop.hop(SPLASH - 0.6, 0.6, (GAP[0], GAP[1] + 4), h=110.0, land_pose="gasp")
hop.slide_to(SPLASH, SUNK - SPLASH, (GAP[0], GAP[1] + 78))
hop.hop(CLIMB, 0.6, START, h=150.0, land_pose="stand")
pip.key(CLIMB + 0.9, POSES["shrug"], hold=0.6)
pip.key(T_POS, POSES["point"], hold=2.4)
hop.hop(C.start("d7") + 0.3, 0.55, R.feet(RING.xy(0)), h=110.0, land_pose="think")
HOPS2 = [(T_WR5 - 0.85, 0, 2), (T_WR5 + 0.05, 2, 4), (T_LAND1 - 0.6, 4, 1)]
for th, k0, k1 in HOPS2:
    hop.hop(th, 0.58 if k1 != 1 else 0.6, R.feet(RING.xy(k1)), h=160.0)
pip.key(T_LAND1 + 0.3, POSES["point_up"], hold=1.0)
pip.key(T_BROKEN, POSES["shrug"], hold=0.8)
pip.key(T_G3, POSES["cheer"], hold=0.7)
pip.key(T_H3 + 0.05, POSES["cheer"], hold=0.7)
pip.key(T_MORE - 0.6, POSES["point"], hold=1.8)
hop.slide_to(MORPH0, MORPH1 - MORPH0, R.feet(R.RING6.xy(1)))
pip.look_w(-1.0, SPLASH - 0.7, (960.0, 230.0))
pip.look_w(SPLASH - 0.7, CLIMB, GAP)
pip.look_w(T_WHOLE - 1.0, T_LAND1 + 0.4, lambda t: R.feet(RING.xy(2 if t < T_WR5 else (4 if t < T_LAND1 - 0.6 else 1))))
pip.look_w(T_LAND1 + 0.4, T_MORE - 0.6, (960.0, 210.0))
pip.look_w(T_MORE - 0.6, T_END, (300.0, 480.0))
pip.expr(-1.0, "neutral")
pip.expr(C.start("d1"), "think")
pip.expr(T_NORM, "happy")
pip.expr(SPLASH - 0.6, "determined")
pip.expr(SPLASH, "surprised")
pip.mark(SPLASH + 0.05, "sweat", 1.4)
pip.expr(CLIMB + 0.6, "tired")
pip.expr(T_POS, "neutral")
pip.expr(T_WHOLE, "think")
pip.expr(T_WR5 - 0.9, "determined")
pip.expr(T_LAND1, "surprised")
pip.mark(T_LAND1 + 0.05, "!", 1.0)
pip.expr(T_G3, "grin")
pip.mark(T_H3 + 0.1, "spark", 1.1)
pip.expr(T_MORE - 0.5, "worried")
pip.bake(t_end=T_END + 1.0)


def hop_trail(ctx, p0, p1, h, rgb, a, w=5.0):
    pth = skia.Path(); pth.moveTo(*p0)
    for i in range(1, 25):
        u = i / 24
        pth.lineTo(lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - 4 * h * 0.8 * u * (1 - u))
    p = R.paint(rgb, a, w)
    p.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
    ctx.c.drawPath(pth, p)
    ctx.g.drawPath(pth, R.paint(rgb, 0.5 * a, w * 2.5))


def draw_HALF(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.45)
    R.jetty(ctx, a, top=965.0)
    # ---- the pads
    lit = {}
    for k, tw in enumerate(POS_WORDS):
        lit[k] = 0.9 * vis(t, tw - 0.05, POS_WORDS[-1] + 1.0, 0.12, 0.4)
    for i, (th, k0, k1) in enumerate(HOPS2):
        lit[k1] = max(lit.get(k1, 0.0), vis(t, th + 0.55, T_LAND1 + 1.2 if k1 == 1 else th + 1.3, 0.15, 0.4))
    n_pads = 6 if t > MORPH0 - 0.5 else 5
    pts = [(k, *pad_xy(k, t), 1.0 if k < 5 else smooth(clamp((t - (MORPH0 - 0.5)) / 0.5))) for k in range(n_pads)]
    ring_now = R.Ring(5, RING.cx, RING.cy, RING.rx, RING.ry)
    R.draw_ring(ctx, pts, t, a, lit=lit, scale_fn=RING.scale, ring=ring_now, path_a=1.0)
    # ---- the definition of division, and 0.5 on a number line
    da = a * vis(t, C.start("d1") - 0.2, SPLASH - 0.7, 0.3, 0.4)
    if da > 0.003:
        fr = Frac(T("1", "lmb"), T("2", "lmb"))
        R.mdraw(ctx, fr, 360, 215, 110, WHITE, da)
        if t > T_TOP - 0.3:
            R.word(ctx, "top", 290, 165, 40, ORANGE, t, T_TOP - 0.2, da, "r")
        if t > T_BOT - 0.3:
            R.word(ctx, "bottom", 290, 290, 40, SKY, t, T_BOT - 0.2, da, "r")
        if t > T_BOT - 0.6:
            qa_ = da * appear(t, T_BOT - 0.5, 0.4) * (1 - smooth(clamp((t - (T_NORM - 0.15)) / 0.25)))
            R.eq_draw(ctx, "? × 2 = 1", 830, 205, 100, WHITE, qa_, cols={0: YEL, 2: SKY, 4: ORANGE})
            R.eq_draw(ctx, "0.5 × 2 = 1", 830, 205, 100, WHITE, da * appear(t, T_NORM - 0.1, 0.3),
                      cols={0: YEL, 2: SKY, 4: ORANGE})
        R.pop_chip(ctx, "half of 1: what × 2 gives 1?", 830, 300, 40, t, T_X2 - 0.1, WHITE, TEAL,
                   da * vis(t, T_X2 - 0.1, T_NORM - 0.3, 0.3, 0.3))
        if t > T_NORM - 0.4:
            na = da * appear(t, T_NORM - 0.4, 0.4)
            y, xa, xb = 292, 600, 1060
            c.drawLine(xa, y, xb, y, R.paint(WHITE, na, 4))
            for xv, lab in ((xa, "0"), ((xa + xb) / 2, "0.5"), (xb, "1")):
                c.drawLine(xv, y - 12, xv, y + 12, R.paint(WHITE, na, 4))
                if lab != "0.5":
                    R.word(ctx, lab, xv, y + 44, 34, DIM, t, T_NORM - 0.2, na)
            R.dot(ctx, (xa + xb) / 2, y, 13, YEL, na)
            R.word(ctx, "0.5", (xa + xb) / 2, y + 44, 36, YEL, t, T_NORM - 0.2, na)
    # ---- 0.5 is not on the pond; decimals sink
    if t > SPLASH - 0.1:
        R.ripple(ctx, GAP[0], GAP[1], t, SPLASH, a, 3, 1.1)
        R.ripple(ctx, GAP[0], GAP[1], t, CLIMB, a, 2, 0.9)
        ga = a * vis(t, T_NOEX - 0.3, T_POS - 0.3, 0.3, 0.4)
        if ga > 0.003:
            x0, x1 = R.eq_draw(ctx, "0.5", GAP[0], 205, 90, YEL, ga)
            R.crossout(ctx, x0 - 8, 215, x1 + 8, 140, t, T_NOEX + 0.1, ga)
            R.pop_chip(ctx, "no pad at 0.5", GAP[0] + 330, 190, 40, t, T_NOEX + 0.2, WHITE, RED, ga)
    for s_, k0, k1, td in DECIMALS:
        if td - 0.6 < t < td + 1.6:
            q = ((RING.xy(k0)[0] + RING.xy(k1)[0]) / 2, (RING.xy(k0)[1] + RING.xy(k1)[1]) / 2 + 10)
            u = clamp((t - (td - 0.6)) / 0.6)
            y = lerp(q[1] - 260, q[1], u * u)
            sink = smooth(clamp((t - td) / 0.8))
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, q[1] + 8))
            R.eq_draw(ctx, s_, q[0], y + 60 * sink, 64, CREAM, a * (1 - sink))
            c.restore()
            R.ripple(ctx, q[0], q[1], t, td, a * 0.8, 2, 0.7)
    R.pop_chip(ctx, "no decimals: only whole positions", 560, 230, 44, t, T_NODEC, WHITE, TEAL,
               a * vis(t, T_NODEC, T_WHOLE - 0.4, 0.3, 0.3))
    # ---- what, times 2, makes 1? Hops by twos
    if t > T_WHOLE - 0.4:
        qa = a * vis(t, T_WHOLE - 0.4, T_G3 - 0.15, 0.3, 0.2)
        R.eq_draw(ctx, "? × 2 = 1", 500, 200, 110, WHITE, qa, cols={0: YEL})
        if T_PROVED - 0.2 < t < T_WR5 - 0.8:
            pa = a * vis(t, T_PROVED - 0.2, T_WR5 - 0.8, 0.3, 0.3)
            R.big_eq(ctx, 1450, 190, 80, "1", pa, lhs="2 × 3", underline=1.0, glow=0.2)
            R.word(ctx, "(chapter 1)", 1450, 250, 32, DIM, t, T_PROVED, pa)
    for i, (th, k0, k1) in enumerate(HOPS2):
        if t > th + 0.3:
            ta = a * vis(t, th + 0.3, T_BROKEN, 0.2, 0.5)
            hop_trail(ctx, R.feet(RING.xy(k0)), R.feet(RING.xy(k1)), 160.0, YEL, ta)
            lab = ("2", "4", "6 → 1")[i]
            p1 = RING.xy(k1)
            dx = {2: 150, 4: -150, 1: 190}[k1]
            R.word(ctx, lab, p1[0] + dx, p1[1] - 20, 54, YEL, t, th + 0.6, ta)
    R.pop_chip(ctx, "3 hops of 2 land on 1", 500, 300, 44, t, T_LAND1 + 0.3, WHITE, YEL,
               a * vis(t, T_LAND1 + 0.3, T_DEF - 0.3, 0.3, 0.3))
    R.pop_chip(ctx, "1 ÷ 2 = the number that, × 2, gives 1", 560, 300, 40, t, T_DEF - 0.2, WHITE, TEAL,
               a * vis(t, T_DEF - 0.2, T_G3 - 0.2, 0.3, 0.3))
    if t > T_BROKEN - 0.3:
        ba = a * vis(t, T_BROKEN - 0.3, T_G3 + 0.6, 0.3, 0.4)
        R.cake(ctx, 1660, 260, 70, 0.0, ba, half_only="R", crack=smooth(clamp((t - T_BROKEN) / 0.4)))
        R.crossout(ctx, 1600, 330, 1760, 190, t, T_BROKEN + 0.35, ba)
    # ---- 1 / 2 = 3, and the badge
    if t > T_G3 - 0.2:
        ea = a * vis(t, T_G3 - 0.2, MORPH0 - 0.2, 0.25, 0.4)
        R.big_eq(ctx, 960, 215, 140, "3", ea, underline=clamp((t - T_G3) / 0.5), rhs_rgb=WHITE)
        R.pop_chip(ctx, "check: 3 × 2 = 6 = 1 on 5 pads", 960, 296, 40, t, T_G3 + 0.5, WHITE, EMERALD,
                   ea)
        R.badge(ctx, 1550, 150, 60, t, T_H3, ea)
    # ---- one more pad
    if t > T_MORE - 0.3:
        wa = a * vis(t, T_MORE - 0.3, T_END, 0.3, 0.3)
        blink = 0.5 + 0.5 * math.sin(2 * math.pi * 2.0 * t)
        R.dot(ctx, 960, 205, 16, RED, wa * blink)
        R.word(ctx, "6 pads?", 960, 275, 60, WHITE, t, T_MORE + 0.2, wa)
    # ---- Pip (cut off at the waterline while he is in the pond)
    if SPLASH - 0.02 < t < CLIMB + 0.05:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, GAP[1] + 10))
        R.draw_pip(ctx, pip, t, a, None)
        c.restore()
    else:
        R.draw_pip(ctx, pip, t, a, hop)
    R.chapter_band(ctx, t, T0, C.start("d1") - 0.05, "2", "The inversion trap")
