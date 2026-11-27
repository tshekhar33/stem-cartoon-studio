"""AREA (chapter 1, 0:20-1:05, "The area machine"). Pip waves the brackets away; the unit square (area 1) with Flat Pip
in it; the grid shears and stretches under the matrix [3 1; 1 2] (a linear map: grid lines stay straight and
parallel): the square becomes a parallelogram of area 5, and every area grows by 5 (a small square 0.25 → 1.25).
The scrap-paper proof: the outer box 4 × 3 = 12; Pip cuts away two rectangles (1 each) and four triangles (1.5, 1.5,
1, 1); 12 − 2 − 3 − 2 = 5 = ad − bc. Positive so far; then the two vectors start to swing towards each other."""
import math

import skia

from film_base import *
import kit
import sheet as R
from sheet import CYAN, BLUE, ORANGE, YEL, RED, WHITE, DIM, MINT, GREEN, POSES

T0 = C.end("h5") + 0.05
T_BR, T_UNIT, T_TRANS, T_PARA = C("brackets"), C("unit"), C.word_time("a3", "transformation"), C.word_time(
    "a3", "parallelogram")
T_DET, T_FACTOR, T_GREW = C("det1"), C("factor"), C.word_time("a4", "grew")
T_CORN, T_OUTER, T_CUT, T_SCRAP = C("corners"), C("outer"), C.word_time("a6", "cutting"), C("scrap")
T_FOOT, T_POS, T_SWAP = C("footprint"), C("positive"), C("swap")
T_END = C.end("a9") + 0.05 + 0.9

XR, YR = (-3.2, 5.0), (-1.0, 5.2)


def view(t):
    """in close on the unit square, out as it stretches"""
    z = kf(t, [(T_UNIT - 0.6, 158.0), (T_UNIT + 0.4, 250.0), (TR0 + 0.2, 250.0), (TR1 + 0.6, 158.0)], smoother)
    return R.View(520.0, 860.0, z)


V = None
MA = (3.0, 1.0, 1.0, 2.0)
TR0, TR1 = T_TRANS - 0.1, T_PARA + 0.2


def M_of(t):
    M = R.lerp_m(R.I2, MA, smoother(clamp((t - TR0) / (TR1 - TR0))))
    sw = smooth(clamp((t - (T_SWAP - 0.3)) / 1.2))          # the bridge: blue swings towards orange
    return (lerp(M[0], 1.7, sw), M[1], lerp(M[2], 2.2, sw), M[3])


# the scrap pieces of the box [0, 4] x [0, 3] around the parallelogram (0,0), (3,1), (4,3), (1,2)
PIECES = [([(0, 2), (1, 2), (1, 3), (0, 3)], "1"), ([(3, 0), (4, 0), (4, 1), (3, 1)], "1"),
          ([(0, 0), (3, 0), (3, 1)], "1.5"), ([(1, 2), (4, 3), (1, 3)], "1.5"),
          ([(0, 0), (1, 2), (0, 2)], "1"), ([(3, 1), (4, 1), (4, 3)], "1")]
SNIPS = [T_CUT + 0.2 + 0.42 * k for k in range(6)]

# ---- the host
pip = R.host(300.0, 1640.0, 1040.0, -1.0, seed=4.1)
pip.key(T0, POSES["stand"])
pip.key(T_BR - 0.1, POSES["wave_a"]); pip.key(T_BR + 0.2, POSES["wave_b"]); pip.key(T_BR + 0.5, POSES["wave_a"])
pip.key(T_BR + 0.9, POSES["stand"])
pip.key(T_UNIT + 0.1, POSES["point"], hold=1.0)
pip.key(T_PARA, POSES["gasp"], hold=0.6)
pip.key(T_FACTOR, POSES["present"], hold=1.2)
t_w = pip.walk(T_CORN - 1.6, 1215.0, pace="walk")
pip.key(T_OUTER + 0.3, POSES["hold_chest"], hold=0.6)
for k, ts in enumerate(SNIPS):
    pip.key(ts - 0.12, POSES["lever_up"]); pip.key(ts + 0.06, POSES["hold_chest"])
pip.key(T_FOOT + 0.1, POSES["cheer"], hold=0.6)
pip.key(T_FOOT + 1.3, POSES["stand"])
pip.key(T_POS + 0.1, POSES["present"], hold=1.0)
pip.key(T_SWAP - 0.2, POSES["think"], hold=1.0)
pip.look_w(T0, T_UNIT, (1450.0, 330.0))
pip.look_w(T_UNIT, T_CUT - 0.3, R.View(520.0, 860.0, 158.0).P(1.5, 1.2))
pip.look_w(T_CUT - 0.3, T_FOOT, R.View(520.0, 860.0, 158.0).P(2.0, 1.5))
pip.look_w(T_FOOT, T_END, (1480.0, 260.0))
pip.expr(T0, "neutral")
pip.expr(T_BR, "determined")
pip.expr(T_UNIT, "happy")
pip.expr(T_PARA, "surprised")
pip.expr(T_FACTOR, "happy")
pip.expr(T_CORN - 1.0, "determined")
pip.expr(T_FOOT, "grin")
pip.mark(T_FOOT + 0.1, "spark", 1.1)
pip.expr(T_SWAP - 0.3, "worried")
pip.mark(T_SWAP, "?", 1.2)
pip.bake(t_end=T_END + 1.0)

flat = R.flat_pip_actor(seed=5.5)
flat.key(T0, POSES["stand"])
flat.key(T_UNIT + 0.2, POSES["cheer"], hold=0.8)
flat.key(T_UNIT + 1.5, POSES["stand"])
flat.key(T_PARA + 0.2, POSES["hands_hips"], hold=2.0)
flat.key(T_SWAP, POSES["gasp"], hold=1.0)
flat.expr(T0, "happy")
flat.expr(T_TRANS, "surprised")
flat.expr(T_PARA + 0.6, "grin")
flat.expr(T_SWAP, "worried")
flat.bake(t_end=T_END + 1.0)


def scissor_open(t):
    k = 0.8
    for ts in SNIPS:
        d = t - ts
        if -0.25 < d < 0.12:
            k = min(k, abs(d) / 0.25 if d < 0 else 0.0)
    return k


def piece_xf(i, t):
    """(dx, dy, rotation, alpha) of a scrap piece flying off after its snip"""
    u = clamp((t - SNIPS[i]) / 1.1)
    if u <= 0:
        return 0.0, 0.0, 0.0, 1.0
    pts = PIECES[i][0]
    cx = sum(p[0] for p in pts) / len(pts) - 2.0
    cy = sum(p[1] for p in pts) / len(pts) - 1.5
    Ln = math.hypot(cx, cy) or 1.0
    d = 380.0 * out_cubic(u)
    return d * cx / Ln, -d * cy / Ln - 120 * u, 140 * u * (1 if i % 2 else -1), 1.0 - smooth(clamp((u - 0.55) / 0.45))


def draw_AREA(ctx, t):
    global V
    V = view(t)
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.4)
    M = M_of(t)
    R.grid(ctx, V, XR, YR, a, M=M, two_tone=False, fill=0.25, ghost=appear(t, TR0, 0.4))
    R.axes(ctx, V, XR, YR, 0.8 * a)
    # the unit square, then the parallelogram
    ua = appear(t, T_UNIT - 0.15, 0.4) * a
    if ua > 0.003:
        R.para(ctx, V, M, YEL, ua, 0.22)
        R.draw_flat(ctx, V, flat, t, M, ua)
        R.vector(ctx, V, R.apply(M, 1, 0), BLUE, ua, 8.0)
        R.vector(ctx, V, R.apply(M, 0, 1), ORANGE, ua, 8.0)
        cen = V.P(*R.apply(M, 0.5, 0.5))
        area = R.det(M)
        kit.text(ctx, f"area {area:.1f}" if abs(area - round(area)) > 0.05 else f"area {round(area)}", cen[0] + 60,
                 cen[1] - 30 - 40 * smooth(clamp((t - TR0) / 1.5)), 44, WHITE, ua * (1 - appear(t, T_CORN - 0.5)), "l",
                 "disp_sb")
    # every area grows by the same factor: a small square 0.25 -> 1.25
    sa = vis(t, T_FACTOR + 0.4, T_CORN - 0.6, 0.4, 0.4) * a
    if sa > 0.003:
        sq = [(-1.0, 0.8), (-0.5, 0.8), (-0.5, 1.3), (-1.0, 1.3)]
        g = smooth(clamp((t - (T_FACTOR + 0.5)) / 1.0))
        Mg = R.lerp_m(R.I2, MA, g)
        pth = skia.Path()
        for i_, q in enumerate(sq):
            x_, y_ = V.P(*R.apply(Mg, *q))
            pth.moveTo(x_, y_) if i_ == 0 else pth.lineTo(x_, y_)
        pth.close()
        c.drawPath(pth, R.paint(GREEN, 0.3 * sa)); c.drawPath(pth, R.paint(GREEN, sa, 4))
        pl = V.P(*R.apply(Mg, -1.0, 1.35))
        kit.text(ctx, "0.25 → 1.25" if g > 0.95 else "0.25", pl[0] - 10, pl[1] - 18, 38, GREEN, sa, "r", "disp_sb")
    # the outer box and the scrap paper
    ba = vis(t, T_OUTER - 0.1, T_POS + 0.5, 0.3, 0.5) * a
    if ba > 0.003:
        p = R.paint(WHITE, 0.85 * ba, 3.5); p.setPathEffect(skia.DashPathEffect.Make([14, 10], -(t * 30) % 24))
        box = skia.Path()
        for i_, q in enumerate(((0, 0), (4, 0), (4, 3), (0, 3))):
            x_, y_ = V.P(*q)
            box.moveTo(x_, y_) if i_ == 0 else box.lineTo(x_, y_)
        box.close()
        c.drawPath(box, p)
        R.word(ctx, "4 × 3 = 12", *V.P(2.0, 3.25), 52, WHITE, t, T_OUTER + 0.2, ba)
        for i, (pts, lab) in enumerate(PIECES):
            dx, dy, rot, pa = piece_xf(i, t)
            pa *= ba * appear(t, T_CORN + 0.1 * i, 0.3)
            if pa <= 0.003:
                continue
            q = [V.P(*pp) for pp in pts]
            cx_ = sum(x_ for x_, _ in q) / len(q); cy_ = sum(y_ for _, y_ in q) / len(q)
            c.save(); c.translate(cx_ + dx, cy_ + dy); c.rotate(rot)
            pth = skia.Path()
            for i_, (x_, y_) in enumerate(q):
                pth.moveTo(x_ - cx_, y_ - cy_) if i_ == 0 else pth.lineTo(x_ - cx_, y_ - cy_)
            pth.close()
            col = ORANGE if len(pts) == 4 else CYAN
            c.drawPath(pth, R.paint(col, 0.35 * pa)); c.drawPath(pth, R.paint(col, pa, 3))
            kit.text(ctx, lab, 0, 14, 40, WHITE, pa, "c", "disp_sb")
            c.restore()
    # scissors in Pip's hand
    if T_OUTER + 0.2 < t < T_FOOT + 0.3:
        sc_a = vis(t, T_OUTER + 0.2, T_FOOT + 0.3, 0.3, 0.3) * a
        hx, hy = pip.hand_w(t)
        R.scissors(ctx, hx - 10, hy - 6, 150.0, scissor_open(t), 180.0 - 12.0, sc_a)
    # ---- the right panel
    br = vis(t, T0 + 0.3, T_BR + 1.0, 0.3, 0.2) * a
    if br > 0.003:
        fly = smooth(clamp((t - (T_BR + 0.2)) / 0.8))
        c.save(); c.translate(1440 + 600 * fly, 300 - 200 * fly); c.rotate(160 * fly)
        R.matrix_tex((2, 1, 0, -2), 0, 0, 70, WHITE, br * (1 - fly), ctx, cols=(BLUE, ORANGE))
        c.restore()
    R.pop_chip(ctx, "a matrix: a linear map", 1480, 230, 44, t, TR0, WHITE, CYAN, a * vis(t, TR0, T_CORN - 0.8, 0.3, 0.4))
    if t > T_DET - 0.1:
        da = vis(t, T_DET - 0.1, T_CORN - 0.8, 0.3, 0.4) * a
        R.word(ctx, "determinant", 1480, 360, 56, WHITE, t, T_DET, da)
        R.word(ctx, "= how much area grows", 1480, 440, 46, YEL, t, T_FACTOR, da)
        R.word(ctx, "× 5", 1480, 600, 150, YEL, t, T_FACTOR + 0.3, da, glow=0.4)
    if t > T_FOOT - 0.2:
        fa = vis(t, T_FOOT - 0.2, T_END, 0.3, 0.4) * a
        node = R.Row(R.r("12"), R.op("−"), R.r("2"), R.op("−"), R.r("3"), R.op("−"), R.r("2"), R.op("="),
                     R.r("5", YEL))
        R.mbox(ctx, node, 1480, 250, 64, WHITE, YEL, t, T_FOOT - 0.2, fa)
        n2 = R.Row(R.v("ad"), R.op("−"), R.v("bc"), R.op("="), R.r("3·2 − 1·1"), R.op("="), R.r("5", YEL))
        R.mlabel(ctx, n2, 1480, 380, 54, WHITE, t, T_FOOT + 0.9, fa)
    if t > T_POS - 0.1:
        R.pop_chip(ctx, "+5: positive", 1480, 520, 52, t, T_POS, GREEN, GREEN, a)
    pip.draw(c, t, alpha=a)
    R.chapter_band(ctx, t, T0, C("a1") - 0.05, "1", "The area machine")
