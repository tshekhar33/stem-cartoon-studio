"""NEXT (2:49-3:30, the open-loop outro and the end screen). Three vectors u, v, w grow from one corner and span a
parallelepiped. The shortcut: v × w rises perpendicular to the base, and the volume is u · (v × w) (a cross product and
a dot product; the screen shows both, as the voice's "flat cross-product" is loose). "How does multiplying it back
give you pure volume?" stays open for the next video. The end screen (12 s): the channel slot, the next-video slot,
Pip hosting between them, a small turning box above."""
import math

import skia

from film_base import *
import kit
import sheet as R
from sheet import CYAN, BLUE, ORANGE, YEL, RED, WHITE, DIM, MINT, GREEN, LILAC, POSES

T0 = C.end("c10") + 0.05
T_THREE, T_PPD, T_SHORT, T_CROSSP = C("three"), C("ppd"), C.word_time("x2", "shortcut"), C("crossp")
T_PERP, T_PURE, T_HERE = C("perp"), C("pure"), C("here")
T_ES = C.end("x4") + 0.3

Uv, Vv, Wv = (0.8, 0.6, 2.2), (3.0, 0.0, 0.0), (1.0, 2.4, 0.0)
VXW = (Vv[1] * Wv[2] - Vv[2] * Wv[1], Vv[2] * Wv[0] - Vv[0] * Wv[2], Vv[0] * Wv[1] - Vv[1] * Wv[0])   # (0, 0, 7.2)
VOL = sum(a * b for a, b in zip(Uv, VXW))                                                          # 15.84


def view(t, spin=0.0):
    return R.View(560.0, 760.0, 112.0, tilt=62.0, yaw=-32.0 + spin)


def add(*vs):
    return tuple(sum(c_) for c_ in zip(*vs))


def scale(v_, k):
    return tuple(k * c_ for c_ in v_)


pip = R.host(300.0, 1640.0, 1040.0, -1.0, seed=12.6)
pip.key(T0, POSES["stand"])
pip.key(T0 + 0.9, POSES["present"], hold=1.2)
pip.key(C("x1") - 0.2, POSES["point_up"], hold=1.0)
pip.key(T_THREE, POSES["point"], hold=1.2)
pip.key(T_PPD + 0.1, POSES["present"], hold=1.0)
pip.key(T_CROSSP, POSES["point_up"], hold=1.6)
pip.key(T_PURE, POSES["shrug"], hold=1.0)
pip.walk(T_ES - 0.6, 960.0, pace="brisk")
pip.turn(T_ES + 1.2, 1.0)
pip.key(T_ES + 1.5, POSES["point"], hold=3.0)
pip.key(T_ES + 4.8, POSES["wave_a"]); pip.key(T_ES + 5.1, POSES["wave_b"]); pip.key(T_ES + 5.4, POSES["wave_a"])
pip.key(T_ES + 5.9, POSES["point"], hold=5.0)
pip.look_w(T0, T_ES - 0.5, lambda t: view(t).p3(1.5, 1.0, 1.0))
pip.look_w(T_ES + 1.0, C.duration, (1410.0, 460.0))
pip.expr(T0, "neutral")
pip.expr(T0 + 0.9, "happy")
pip.expr(C("x1") - 0.2, "surprised")
pip.mark(C("x1"), "!", 0.9)
pip.expr(T_PPD, "happy")
pip.expr(T_CROSSP, "surprised")
pip.expr(T_PURE, "think")
pip.expr(T_ES, "happy")
pip.bake(t_end=C.duration + 0.5)


def box(ctx, V, a, fill_a):
    verts = {k: v_ for k, v_ in {
        "o": (0, 0, 0), "v": Vv, "w": Wv, "vw": add(Vv, Wv), "u": Uv, "uv": add(Uv, Vv), "uw": add(Uv, Wv),
        "uvw": add(Uv, Vv, Wv)}.items()}
    faces = [("o", "v", "vw", "w"), ("u", "uv", "uvw", "uw"), ("o", "v", "uv", "u"), ("w", "vw", "uvw", "uw"),
             ("o", "w", "uw", "u"), ("v", "vw", "uvw", "uv")]
    c = ctx.c
    for f in faces:
        pth = skia.Path()
        for i, k in enumerate(f):
            x_, y_ = V.p3(*verts[k])
            pth.moveTo(x_, y_) if i == 0 else pth.lineTo(x_, y_)
        pth.close()
        c.drawPath(pth, R.paint(YEL, fill_a * a))
    for p_, q_ in (("o", "v"), ("o", "w"), ("o", "u"), ("v", "vw"), ("w", "vw"), ("u", "uv"), ("u", "uw"),
                   ("uv", "uvw"), ("uw", "uvw"), ("v", "uv"), ("w", "uw"), ("vw", "uvw")):
        c.drawLine(*V.p3(*verts[p_]), *V.p3(*verts[q_]), R.paint(WHITE, 0.75 * a, 3))


def arrow3(ctx, V, tip, rgb, a, w=9.0, label=None):
    if a <= 0.003 or math.sqrt(sum(c_ * c_ for c_ in tip)) < 0.3:
        return
    p0, p1 = V.p3(0, 0, 0), V.p3(*tip)
    ctx.g.drawLine(*p0, *p1, R.paint(rgb, 0.6 * a, w * 2.4))
    ctx.c.drawLine(*p0, *p1, R.paint(rgb, a, w))
    R.arrow_head(ctx, V.p3(*scale(tip, 0.88)), p1, rgb, 30, a)
    if label:
        kit.text(ctx, label, p1[0] + 16, p1[1] - 10, 44, rgb, a, "l", "disp_sb")


def draw_NEXT(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_ES + 0.5, 0.4, 0.5)
    if a > 0.003:
        V = view(t, 4.0 * math.sin(2 * math.pi * (t - T0) / 14.0))
        # the floor grid of the base plane
        for k in range(-1, 6):
            c.drawLine(*V.p3(k, -1, 0), *V.p3(k, 4, 0), R.paint(CYAN, 0.25 * a, 1.5))
            c.drawLine(*V.p3(-1, k - 1, 0), *V.p3(5, k - 1, 0), R.paint(CYAN, 0.25 * a, 1.5))
        # the interlude: last chapter's flat world, a parallelogram on the floor; then u lifts it into 3D
        gb = smooth(clamp((t - (T0 + 0.3)) / 1.0))
        g = smooth(clamp((t - (C("x1") - 0.1)) / 1.6))
        if gb > 0.003:
            pth = skia.Path()
            for i, q in enumerate(((0, 0, 0), Vv, add(Vv, Wv), Wv)):
                x_, y_ = V.p3(*q)
                pth.moveTo(x_, y_) if i == 0 else pth.lineTo(x_, y_)
            pth.close()
            c.drawPath(pth, R.paint(YEL, 0.20 * gb * a * (1 - appear(t, T_PPD - 0.2, 0.6))))
            c.drawPath(pth, R.paint(YEL, 0.8 * gb * a, 3))
            R.word(ctx, "a flat area", *V.p3(2.0, 1.2, 0.0), 42, WHITE, t, T0 + 0.9, a * vis(t, T0 + 0.9, C("x1") + 0.4))
        box(ctx, V, a * appear(t, T_PPD - 0.2, 0.6), 0.10)
        arrow3(ctx, V, scale(Vv, gb), BLUE, a, label="v" if gb > 0.9 else None)
        arrow3(ctx, V, scale(Wv, gb), ORANGE, a, label="w" if gb > 0.9 else None)
        arrow3(ctx, V, scale(Uv, g), GREEN, a, label="u" if g > 0.9 else None)
        R.word(ctx, "parallelepiped", *V.p3(2.4, -1.4, 0.0), 50, YEL, t, T_PPD, a)
        # v × w, perpendicular to the base
        if t > T_CROSSP - 0.4:
            k = smooth(clamp((t - (T_CROSSP - 0.4)) / 0.8))
            arrow3(ctx, V, (0, 0, 3.4 * k), LILAC, a, 10.0, "v × w" if k > 0.9 else None)
            if t > T_PERP:
                pa = appear(t, T_PERP) * a
                for d_ in (Vv, Wv):
                    q1 = V.p3(*scale(d_, 0.18)); q2 = V.p3(*add(scale(d_, 0.18), (0, 0, 0.45))); q3 = V.p3(0, 0, 0.45)
                    pth = skia.Path(); pth.moveTo(*q1); pth.lineTo(*q2); pth.lineTo(*q3)
                    c.drawPath(pth, R.paint(WHITE, pa, 3))
                R.word(ctx, "perpendicular", *V.p3(-0.6, -0.4, 3.2), 40, LILAC, t, T_PERP + 0.2, a, "r")
        # the formula, and the open question
        if t > T_SHORT - 0.2:
            fa = vis(t, T_SHORT - 0.2, T_ES + 0.5, 0.3, 0.4) * a
            R.pop_chip(ctx, "a shortcut", 1480, 170, 48, t, T_SHORT, WHITE, YEL, fa)
            node = R.Row(R.r("volume"), R.op("="), R.v("u", GREEN), R.op("·"), R.r("("), R.v("v", BLUE), R.op("×"),
                         R.v("w", ORANGE), R.r(")"))
            R.mbox(ctx, node, 1480, 310, 66, WHITE, LILAC, t, T_CROSSP, fa)
            R.word(ctx, "a cross product, then a dot product", 1480, 415, 38, DIM, t, T_CROSSP + 0.6, fa)
            if t > T_PURE - 0.1:
                R.question(ctx, 1480, 640, 190, t, T_PURE, fa)
        pip.draw(c, t, alpha=a if t < T_ES - 0.6 else 1.0)
    # ---- the end screen
    es = smooth(clamp((t - T_ES) / 0.6))
    if es > 0:
        L_, Rt = R.end_slots()
        for (x0, y0, x1, y1) in (L_, Rt):
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
            c.drawRRect(rr, R.paint(R.INK0, 0.75 * es)); c.drawRRect(rr, R.paint(WHITE, 0.3 * es, 2))
        kit.text(ctx, "Neutron & Numbers", (L_[0] + L_[2]) / 2, L_[1] - 40, 44, WHITE, 0.85 * es, "c", "disp_m")
        kit.text(ctx, "Watch next", (Rt[0] + Rt[2]) / 2, Rt[1] - 40, 48, YEL, es, "c", "disp_sb")
        br_ = 0.5 + 0.5 * math.sin(2 * math.pi * 0.6 * (t - T_ES))
        x0, y0, x1, y1 = Rt
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
        ctx.g.drawRRect(rr, R.paint(YEL, (0.25 + 0.45 * br_) * es, 12))
        c.drawRRect(rr, R.paint(YEL, (0.35 + 0.4 * br_) * es, 3))
        pth = skia.Path(); pth.addRRect(rr)
        meas = skia.PathMeasure(pth, False)
        Lp = meas.getLength()
        seg_ = skia.Path()
        s0 = ((t - T_ES) * 520.0) % Lp
        meas.getSegment(s0, min(Lp, s0 + 260), seg_, True)
        c.drawPath(seg_, R.paint(YEL, es, 6)); ctx.g.drawPath(seg_, R.paint(YEL, 0.8 * es, 16))
        # a small turning box between the slot titles
        Vs = R.View(960.0, 175.0, 26.0, tilt=62.0, yaw=(t - T_ES) * 40.0)
        box(ctx, Vs, es, 0.18)
        if a <= 0.003:
            pip.draw(c, t, alpha=es)
    R.chapter_band(ctx, t, T0, C("x1") - 0.05, "?", "One more paradox")
