"""CLIMAX (1:57-2:42, Studio's chapter 3 "The Climax & Opening Answer"): the gears lie down into a gearbox seen from
above: x drives path A (x2 then x3: 6 turns) and path B (x4: 4 turns), and a differential adds them, 6 + 4 = 10;
each layer scales the one before; multiplication is the geometry of scaling (the rubber square, x2 then x3 = x6);
the aerial view; then back to the opening train: the cascade x2, x5, x10, the rulers crossed out, the transmission box,
and the opening question answered."""
import math

import skia

from film_base import *
import kit
import hk
import works as K
import gears as Gm
from works import CYAN, YEL, WHITE, ORANGE, GREEN, AMBER, CRIM, DIM, LILAC
from hk import Row, Frac, v, r, op, mdraw
from mograph.stickrig3 import POSES, P

T0 = C("k1") - 0.6
T_ANS, T_CHAIN, T_LAYER, T_GEOM = C("answer"), C("chain"), C("layer"), C("geometry")
T_SPLIT, T_SUM, T_LINK, T_HID = C("split"), C("sum"), C("link"), C("hidden")
T_LEIB, T_CASC, T_RUL2, T_BOX, T_MULT = C("leibniz"), C("cascade"), C("rulers2"), C("box"), C("mult")
T_END = C("c1")
T_SWAP = T_LEIB - 0.4                     # gearbox -> the opening train

# ---- the gearbox, seen from above (flat gears, squashed 0.5)
NODES = {"x": ((330.0, 620.0), 30, 9.5, 1.0, CYAN), "u": ((740.0, 420.0), 20, 9.5, 2.0, CYAN),
         "a": ((1100.0, 420.0), 12, 9.5, 6.0, CYAN), "b": ((880.0, 820.0), 14, 9.5, 4.0, LILAC),
         "z": ((1770.0, 620.0), 10, 9.5, 10.0, ORANGE)}
DIFF = (1440.0, 620.0)
EDGES = [("x", "u", "×2", T_CHAIN + 0.6), ("u", "a", "×3", T_LAYER), ("x", "b", "×4", T_SPLIT + 0.4),
         ("a", "D", None, T_CHAIN), ("b", "D", None, T_SPLIT), ("D", "z", None, T_SUM)]

# ---- the opening train again
TR = K.Train(560.0, 668.0, 9.0, [math.radians(-15), math.radians(-25)])
(G1X, G1Y), (G2X, G2Y), (G3X, G3Y) = TR.c
M1, M2 = TR.contact(0), TR.contact(1)
GROUND, CRATE = 950.0, 880.0
FX, FY = 1490.0, 300.0


def th_box(t):
    return 0.55 * (t - T0)


def th_train(t):
    return 0.5 * (t - T_SWAP) + 0.8 * smooth(clamp((t - T_MULT) / 1.5)) * math.pi


def pos(name):
    return DIFF if name == "D" else NODES[name][0]


def knob_box(t):
    (x, y), *_ = NODES["x"]
    a = th_box(t) * 1.0
    return (x + 46 * math.cos(a), y - 90 + 23 * math.sin(a))


def knob_train(t):
    a = TR.angle(0, th_train(t)) + 0.4
    return (G1X + 75 * math.cos(a), G1Y + 75 * math.sin(a))


pip = hk.pip_at(200.0, 230.0, 780.0, 1.0)
pip.key(T0 - 0.5, P(sN=60, eN=40, sF=20, eF=30, head=-6, lean=4))
pip.grip(T0, T_SWAP + 0.2, "N", knob_box)
pip.look(T_CHAIN, T_HID, lambda t: (900.0, 500.0))
pip.bake(t_end=T_SWAP + 1.0)

pipT = hk.pip_at(260.0, 495.0, CRATE, 1.0)
pipT.key(T_SWAP - 0.5, P(sN=60, eN=40, sF=20, eF=30, head=-6, lean=4))
pipT.grip(T_SWAP, T_END + 0.5, "N", knob_train)
pipT.look(T_LEIB, T_END, (FX, FY))
pipT.bake(t_end=T_END + 1.0)


def counter(ctx, x, y, n, a, rgb=WHITE):
    if a <= 0.003:
        return
    s = f"{n:g}"
    K.chip(ctx, f"{s} turn{'s' if s != '1' else ''}", x, y, 36, rgb, DIM, a)


def draw_box(ctx, t, a):
    c = ctx.c
    th = th_box(t)
    # shafts first
    for (p_, q_, lab, tt) in EDGES:
        p0, p1 = pos(p_), pos(q_)
        hi = 0.0
        if p_ in ("x", "u") and q_ in ("u", "a"):
            hi = vis(t, T_CHAIN + 0.4, T_GEOM, 0.3, 0.6) + vis(t, T_LINK, T_HID, 0.3, 0.6)
        if (p_, q_) in (("x", "b"), ("b", "D"), ("a", "D")):
            hi = vis(t, T_SPLIT, T_LINK, 0.3, 0.6)
        if (p_, q_) == ("D", "z"):
            hi = vis(t, T_SUM, T_HID, 0.3, 0.6)
        K.shaft(ctx, p0, p1, a, DIM if hi < 0.5 else YEL, 10)
        if hi > 0:
            ctx.g.drawLine(*p0, *p1, kit.paint(YEL, 0.6 * hi * a, 14))
        if lab and t > tt:
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            K.pop_chip(ctx, lab, mx, my - 6, 50, t, tt, YEL, YEL, a)
    # the gears, lying flat
    for name, ((x, y), n, m, rate, col) in NODES.items():
        K.flat_gear(ctx, x, y, n, m, rate * th + 0.3 * n, col, a)
        mdraw(ctx, v(name if name != "b" else "v"), x + (60 if name == "x" else 0), y - Gm.pitch_r(n, m) * 0.5 - 44, 64, col, a, "c")
    K.differential(ctx, *DIFF, 6 * th, 4 * th, 5 * th, a, 145)
    # the crank on x
    (x, y), *_ = NODES["x"]
    kx, ky = knob_box(t)
    ctx.c.drawLine(x, y, x, y - 90, kit.paint(WHITE, a, 8))
    ctx.c.drawLine(x, y - 90, kx, ky, kit.paint(WHITE, a, 8))
    ctx.c.drawCircle(kx, ky, 13, kit.paint(AMBER, a))
    # turns per turn of x
    for name, tt in (("x", T_CHAIN), ("u", T_CHAIN + 0.6), ("a", T_LAYER), ("b", T_SPLIT + 0.4), ("z", T_SUM + 0.3)):
        (x, y), n, m, rate, col = NODES[name]
        counter(ctx, x, y + Gm.pitch_r(n, m) * 0.5 + 70, rate, a * appear(t, tt))
    if t > T_SUM:
        K.mlabel(ctx, Row(r("6"), op("+"), r("4"), op("="), r("10")), DIFF[0], DIFF[1] + 220, 84, YEL, t, T_SUM, a)
        kit.text(ctx, "paths add", DIFF[0], DIFF[1] + 292, 48, WHITE, a * appear(t, T_SUM + 0.4), "c", "disp_sb")
    if t > T_LINK:
        la = a * (1 - smooth(clamp((t - T_HID) / 0.4)))
        K.mlabel(ctx, Row(r("2"), op("·", AMBER), r("3"), op("="), r("6")), 920, 250, 84, YEL, t, T_LINK, la)
        kit.text(ctx, "links multiply", 920, 168, 48, WHITE, la * appear(t, T_LINK + 0.3), "c", "disp_sb")


def scaling_inset(ctx, t, a):
    """multiplication is the geometry of scaling: a unit square stretched x2, then x3"""
    if a <= 0.003:
        return
    c = ctx.c
    x0, y0, s = 1240.0, 150.0, 70.0
    k1 = 1 + clamp((t - T_GEOM - 0.2) / 0.8)
    k2 = 1 + 2 * clamp((t - T_GEOM - 1.2) / 1.0)
    w = s * k1 * k2
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 - 30, y0 - 30, 640, s + 130), 16, 16)
    c.drawRRect(rr, kit.paint(K.INK0, 0.9 * a)); c.drawRRect(rr, kit.paint(DIM, 0.8 * a, 2.5))
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, s), kit.paint(kit.hx("#FF8A6B"), a))
    for k in range(1, 6):
        if s * k < w:
            c.drawLine(x0 + s * k, y0, x0 + s * k, y0 + s, kit.paint(kit.hx("#B84A35"), a, 2.5))
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, s), kit.paint(WHITE, a, 3))
    txt = "×1" if k1 < 1.02 else ("×2" if k2 < 1.02 else "×2 · ×3 = ×6" if k2 > 2.98 else f"×2 · ×{k2:.1f}")
    kit.text(ctx, txt, x0 + 290, y0 + s + 70, 46, YEL, a, "c", "disp_sb")


def draw_train(ctx, t, a):
    c = ctx.c
    th = th_train(t)
    c.drawLine(80, GROUND, 1840, GROUND, kit.paint(DIM, 0.35 * a, 2))
    om = (th_train(t + 1 / 60) - th_train(t - 1 / 60)) * 30
    TR.draw(ctx, th, a=a, omega=om)
    K.crank(ctx, G1X, G1Y, TR.angle(0, th) + 0.4, 75.0, a)
    K.crate(ctx, 495.0, CRATE, GROUND, a)
    # the formula, as in the hook
    node = K.chain_rule()
    mdraw(ctx, node, FX, FY, 96, WHITE, a, "c")
    kit.text(ctx, "Leibniz", FX, FY - 150, 46, DIM, a * vis(t, T_LEIB, T_CASC, 0.3, 0.4), "c", "disp_m")
    # the cascade of ratios
    for (s, x, y, col, tt) in (("×2", M1[0] - 10, M1[1] - 150, WHITE, T_CASC), ("×5", M2[0] + 70, M2[1] + 150, WHITE, T_CASC + 0.6)):
        K.pop_chip(ctx, s, x, y, 60, t, tt, col, CYAN, a)
    if t > T_CASC + 1.2:
        K.loop(ctx, G3X, G3Y, 70, 64, ORANGE, a, 7, clamp((t - T_CASC - 1.2) / 0.5))
        K.word(ctx, "×10", G3X + 20, G3Y - 105, 90, ORANGE, t, T_CASC + 1.4, a, "c", glow=0.3)
    # the rulers, crossed out
    if T_RUL2 < t < T_BOX + 0.3:
        ra = vis(t, T_RUL2, T_BOX, 0.3, 0.3) * a
        K.ruler(ctx, 1300, 1428, 700, 2, ra, YEL, label="2")
        K.ruler(ctx, 1428, 1748, 700, 5, ra, YEL, label="5")
        K.red_cross(ctx, 1524, 700, 90, clamp((t - T_RUL2 - 1.2) / 0.5), ra, 10)
    # the transmission box
    if t > T_BOX:
        u = clamp((t - T_BOX) / 1.2)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(240, 360, 1215, 960), 30, 30)
        p = skia.Path(); p.addRRect(rr)
        meas = skia.PathMeasure(p, False)
        seg = skia.Path()
        meas.getSegment(0, meas.getLength() * u, seg, True)
        c.drawPath(seg, kit.paint(AMBER, a, 6)); ctx.g.drawPath(seg, kit.paint(AMBER, 0.5 * a, 12))
        kit.text(ctx, "transmission box", 600, 345, 48, AMBER, a * appear(t, T_BOX + 0.6), "c", "disp_sb")
    if t > T_MULT:
        K.mlabel(ctx, Row(r("×2"), op("·", AMBER), r("×5"), op("="), r("×10")), FX + 20, FY + 210, 96, YEL, t, T_MULT, a)
    # the opening question, answered
    qa = a * vis(t, T_LEIB + 0.4, T_MULT + 0.3, 0.4, 0.3)
    K.question(ctx, M1[0] + 60, M1[1] - 70, 90, t, T_LEIB + 0.4, qa)
    if t > T_MULT + 0.3:
        sc, al = kit.pop(t, T_MULT + 0.3, 0.4)
        kit.text(ctx, "×", M1[0] + 60, M1[1] - 40, 120 * sc, ORANGE, a * al, "c", "disp_sb", glow=0.6)


def draw_CLIMAX(ctx, t):
    c = ctx.c
    sw = smooth(clamp((t - T_SWAP) / 0.8))
    # the camera: the gearbox fades up from the bridge, pulls back for the aerial view, then the train
    zb = 1.0 - 0.18 * in_out_cubic(clamp((t - T_HID) / 1.6))
    with kit.cam(ctx, 960.0, 560.0, 960.0, 540.0, zb if sw < 1 else 1.0):
        if sw < 1:
            draw_box(ctx, t, (1 - sw) * appear(t, T0, 0.5))
            scaling_inset(ctx, t, (1 - sw) * vis(t, T_GEOM - 0.2, T_SPLIT + 0.2, 0.4, 0.4))
            if t > T_HID:
                kit.text(ctx, "the hidden geometry of the chain rule", 960, 120, 70, YEL, (1 - sw) * appear(t, T_HID + 0.2),
                         "c", "disp_sb", glow=0.3)
            pip.draw(c, t, alpha=1 - sw)
    if sw > 0:
        with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
            draw_train(ctx, t, sw)
            pipT.draw(c, t, alpha=sw)
