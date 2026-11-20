"""HOOK (0:00-0:24, Studio's hook version 2): the cover frame; Pip cranks the first gear once and the middle gear turns
twice; the middle gear turns once and the final gear spins five times; THEY MULTIPLY?! and the chain rule slam down
over the train, with each fraction's number at its mesh; two rulers laid end to end add to 7, not 10, and shatter;
the camera dives into the first mesh, where an orange question mark waits."""
import math

import skia

from film_base import *
import kit
import hk
import works as K
from works import CYAN, YEL, WHITE, ORANGE, GREEN, AMBER, CRIM, DIM
from hk import Row, Frac, v, r, op, mdraw
from mograph.stickrig3 import POSES, P

T0 = 0.0
T_G1, T_G2, T_G2T, T_G3 = C("gear1"), C("gear2"), C("g2turn"), C("gear3")
T_FORM, T_WHY, T_RUL, T_ADD, T_Q = C("formula"), C("why"), C("rulers"), C("add"), C("q")
T_END = C("s1")
TAU = 2 * math.pi

TR = K.Train(560.0, 668.0, 9.0, [math.radians(-15), math.radians(-25)])
(G1X, G1Y), (G2X, G2Y), (G3X, G3Y) = TR.c
M1, M2 = TR.contact(0), TR.contact(1)
GROUND, CRATE = 950.0, 880.0
FX, FY = 1490.0, 340.0                          # the formula block, right of the train


def theta(t):
    """the first gear's angle: one turn on 'once', half a turn on 'turn that middle gear', a steady turn after"""
    th = TAU * in_out_cubic(clamp((t - T_G1) / (T_G2 - T_G1)))
    th += 0.12 * clamp(t - T_G2, 0, T_G2T - T_G2)
    th += math.pi * in_out_cubic(clamp((t - T_G2T) / 2.0))
    th += 0.5 * max(0.0, t - (T_G2T + 2.0))
    return th


def omega(t):
    return (theta(t + 1 / 60) - theta(t - 1 / 60)) * 30.0


def knob(t):
    return (G1X + 75 * math.cos(TR.angle(0, theta(t)) + 0.4), G1Y + 75 * math.sin(TR.angle(0, theta(t)) + 0.4))


pip = hk.pip_at(260.0, 495.0, CRATE, 1.0)
pip.key(-0.5, P(sN=60, eN=40, sF=20, eF=30, head=-6, lean=4))
pip.grip(0.0, T_Q - 0.2, "N", knob)
pip.look(T_FORM, T_RUL, (FX, FY))
pip.look(T_RUL, T_Q, (1400.0, 560.0))
pip.key(T_ADD + 0.6, P(sF=40, eF=100, head=-10, lean=-2), hold=0.8)
pip.key(T_Q, P(sN=60, eN=40, sF=20, eF=30, head=-6, lean=4))
pip.bake(t_end=T_END + 1.0)

CAM = [(0.0, (960.0, 540.0, 1.0)), (0.45, (960.0, 540.0, 1.0)), (1.3, (760.0, 640.0, 1.45)),
       (T_G2T, (760.0, 640.0, 1.45)), (T_G2T + 0.9, (1040.0, 530.0, 2.0)), (T_FORM, (1040.0, 530.0, 2.0)),
       (T_FORM + 0.9, (960.0, 540.0, 1.0)), (T_Q, (960.0, 540.0, 1.0)), (T_Q + 1.2, (M1[0] + 10, M1[1] - 10, 2.6))]


def cam_at(t):
    for (t0, a), (t1, b) in zip(CAM[:-1], CAM[1:]):
        if t <= t1:
            u = in_out_cubic(clamp((t - t0) / max(1e-6, t1 - t0)))
            return tuple(lerp(p, q, u) for p, q in zip(a, b))
    return CAM[-1][1]


def counter(ctx, x, y, n, a, rgb=WHITE, unit="turn"):
    s = f"{n:.1f}".rstrip("0").rstrip(".") if abs(n - round(n)) > 0.05 else f"{round(n):d}"
    K.chip(ctx, f"{s} {unit}{'' if s == '1' else 's'}", x, y, 40, rgb, CYAN, a)


def draw_HOOK(ctx, t):
    c = ctx.c
    th, om = theta(t), omega(t)
    fx, fy, z = cam_at(t)
    with kit.cam(ctx, fx, fy, 960.0, 540.0, z):
        # the floor line under the train
        c.drawLine(80, GROUND, 1840, GROUND, kit.paint(DIM, 0.35, 2))
        TR.draw(ctx, th, omega=om)
        kx, ky = K.crank(ctx, G1X, G1Y, TR.angle(0, th) + 0.4, 75.0)
        K.crate(ctx, 495.0, CRATE, GROUND)
        pip.draw(c, t)
        # the cover frame: the badges on the meshes, the ring and x10 on the final gear
        ca = 1.0 - smooth(clamp((t - 0.35) / 0.5))
        if ca > 0:
            kit.runs(ctx, [("THEY ", WHITE, "disp_sb"), ("MULTIPLY?!", YEL, "disp_sb")], 960, 170, 130, ca, "c", glow=0.3)
            K.chip(ctx, "×2", M1[0] - 10, M1[1] - 150, 64, WHITE, CYAN, ca)
            K.chip(ctx, "×5", M2[0] + 70, M2[1] + 150, 64, WHITE, CYAN, ca)
            K.loop(ctx, G3X, G3Y, 92, 84, ORANGE, ca, 9)
            kit.text(ctx, "×10", G3X + 120, G3Y + 60, 190, ORANGE, ca, "l", "disp_sb", glow=0.4)
        # h1: turn counters on gear 1 and gear 2
        h1a = vis(t, T_G1, T_G2T - 0.3, 0.3, 0.3)
        if h1a > 0:
            u = in_out_cubic(clamp((t - T_G1) / (T_G2 - T_G1)))
            counter(ctx, G1X - 140, G1Y - 330, u, h1a)
            counter(ctx, G2X, G2Y - 190, 2 * u, h1a, YEL if u > 0.98 else WHITE)
        # h2: the middle gear's turn, and the final gear's five
        h2a = vis(t, T_G2T, T_FORM - 0.1, 0.3, 0.4)
        if h2a > 0:
            u = in_out_cubic(clamp((t - T_G2T) / 2.0))
            counter(ctx, G2X - 40, G2Y - 190, u, h2a)
            counter(ctx, G3X + 140, G3Y - 70, 5 * u, h2a, YEL if u > 0.98 else WHITE)
        # the speed tags (true for the 60-30-6 train)
        if t > T_FORM:
            for (x, y, s, col, size), dt in zip(((G1X - 230, G1Y - 260, "×1", WHITE, 64), (G2X + 20, G2Y - 175, "×2", WHITE, 64),
                                                 (G3X + 115, G3Y - 25, "×10", ORANGE, 80)), (0.2, 0.45, 0.7)):
                if t > T_FORM + dt:
                    sc, al = kit.pop(t, T_FORM + dt)
                    kit.text(ctx, s, x, y, size * sc, col, al, "c", "disp_sb", glow=0.3)
            K.loop(ctx, G3X, G3Y, 60, 56, ORANGE, appear(t, T_FORM + 0.7), 6, clamp((t - T_FORM - 0.7) / 0.5))
            # each fraction at its mesh
            for (x, y, node, tt) in ((M1[0] - 20, 395.0, Row(K.dfrac("u", "x"), op("="), r("2")), T_FORM + 1.6),
                                     (M2[0] + 110, 690.0, Row(K.dfrac("y", "u"), op("="), r("5")), T_FORM + 2.0)):
                K.mlabel(ctx, node, x, y, 60, WHITE, t, tt)
            kit.dashed(c, M1[0], M1[1] - 6, M1[0] - 20, 445, CYAN, 0.6 * appear(t, T_FORM + 1.6), 2.5, 8, 8)
            kit.dashed(c, M2[0], M2[1] + 8, M2[0] + 70, 620, CYAN, 0.6 * appear(t, T_FORM + 2.0), 2.5, 8, 8)
        # THEY MULTIPLY?! and the chain rule slam down
        if t > T_FORM:
            sc, al = kit.pop(t, T_FORM, 0.3)
            pulse = 1.0 + 0.04 * math.sin(2 * math.pi * 1.2 * (t - T_FORM))
            kit.runs(ctx, [("THEY ", WHITE, "disp_sb"), ("MULTIPLY?!", YEL, "disp_sb")], 960, 130, 96 * sc * pulse, al,
                     "c", glow=0.3)
        if t > T_FORM + 0.8:
            u = clamp((t - T_FORM - 0.8) / 0.25)
            y = lerp(FY - 150.0, FY, out_cubic(u))
            node = K.chain_rule()
            mdraw(ctx, node, FX, y, 96, WHITE, smooth(u), "c")
            if u >= 1:
                dx_ = K.dot_x(96) - hk.mwidth(node, 96) / 2
                kit.ring(ctx, FX + dx_, FY - 25, t, T_FORM + 1.05, AMBER, 20, 200, 0.6)
                g = 0.5 + 0.5 * math.sin(2 * math.pi * 1.4 * (t - T_FORM))
                ctx.g.drawCircle(FX + dx_, FY - 25, 18 + 6 * g, kit.paint(AMBER, 0.8))
        if t > T_WHY:
            K.mlabel(ctx, Row(r("10"), op("="), r("5"), op("·", AMBER), r("2")), FX, FY + 200, 90, YEL, t, T_WHY)
        # rulers: 2 + 5 = 7, not 10; they shatter
        if T_RUL < t < T_Q + 0.5:
            u = clamp((t - T_ADD - 0.5) / 1.0)
            ra = appear(t, T_RUL, 0.4)
            x0, step, y = 1300.0, 64.0, 690.0
            if u <= 0:
                ra2 = appear(t, T_RUL + 0.5, 0.4)
                K.ruler(ctx, x0, x0 + 2 * step, y, 2, ra, YEL, label="2")
                xo = lerp(x0 + 2 * step + 120, x0 + 2 * step, out_cubic(clamp((t - T_RUL - 0.5) / 0.6)))
                K.ruler(ctx, xo, xo + 5 * step, y, 5, ra2, YEL, label="5")
                if t > T_ADD:
                    K.mlabel(ctx, Row(r("2"), op("+"), r("5"), op("="), r("7")), FX - 60, y + 115, 70, WHITE, t, T_ADD)
                    K.mlabel(ctx, Row(op("≠"), r("10")), FX + 175, y + 115, 70, ORANGE, t, T_ADD + 0.25)
            else:
                K.shatter(ctx, x0, x0 + 2 * step, y, 2, u, YEL, seed=2)
                K.shatter(ctx, x0 + 2 * step, x0 + 7 * step, y, 5, u, YEL, seed=5)
                fa = 1 - u
                mdraw(ctx, Row(r("2"), op("+"), r("5"), op("="), r("7")), FX - 60, y + 115, 70, WHITE, fa, "c")
                K.red_cross(ctx, FX - 60, y + 92, 115, clamp(u * 3), fa, 9)
        # into the mesh: the open question
        if t > T_Q + 0.6:
            K.question(ctx, M1[0] + 60, M1[1] - 70, 110, t, T_Q + 0.6)
