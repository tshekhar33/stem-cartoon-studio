"""COUNT (2:59-3:42): the squared sines climb in even quarters (Pip's staircase); double each angle and drop each
doubled point to the floor: four equal steps, because 60° is the hexagon's corner; from the far end the doubled point
is seen at the original angle, so the chord from the near end is 2 sin θ and its shadow 2 sin θ · sin θ (the
double-angle formula as a length); halve the steps: the squares; the cheat line reads them off; no table, one circle."""
import math

from film_base import *
import kit
import hk
import fair
import board as B
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, TH, Sqrt, YEL, CYAN, LIME, RED, WHITE, AMBER, LILAC
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


OK, RK = (1140.0, 560.0), 290.0
T0 = C("k1") - 0.9
T_SQ, T_Q4 = C("sq"), C("quarters")
T_DBL, T_DROP, T_RULER = C("double"), C("drop"), C("ruler")
T_HEX = wt("k3", "hexagons")
T_FAR, T_ORIG, T_CHORD, T_GAP = C("far"), wt("k4", "original"), C("chord"), C("gap")
T_FORM, T_HALVE, T_Q42 = C("formula"), C("halve"), C("quarters2")
T_ANS, T_CHEAT, T_NOMEMO = C("answer"), C("cheat"), C("nomemo")
T_END = C("c1")

A_PT = (OK[0] + RK, OK[1])
B_PT = (OK[0] - RK, OK[1])
BAR_X = [150.0 + 88.0 * i for i in range(5)]
BAR_Y, BAR_H = 830.0, 300.0
EX = 30                                            # the worked example: θ = 30°, doubled point at 60°


def dbl_angle(i, t):
    u = in_out_cubic(clamp((t - T_DBL - 0.15 - 0.12 * i) / 0.9))
    return B.ANGLES[i] * (1 + u)


def foot_x(i):
    return OK[0] + RK * math.cos(math.radians(2 * B.ANGLES[i]))


PIP_H = 140.0
pip = hk.pip_at(PIP_H, 640.0, OK[1], 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.turn(T_SQ - 0.3, -1.0)
pip.key(T_SQ + 0.2, POSES["point"], hold=1.6)
pip.key(T_Q4 + 1.6, POSES["stand"])
pip.turn(T_DBL - 0.3, 1.0)
pip.key(T_DROP + 0.1, POSES["point"], hold=1.2)
pip.key(T_DROP + 1.6, POSES["stand"])
pip.look(T_DBL, T_RULER + 3.0, (OK[0], OK[1] - 120))
pip.walk(T_FAR + 0.1, B_PT[0] - 52, pace="walk")
pip.key(T_ORIG - 0.1, P(sN=70, eN=10, head=-10, lean=4), hold=2.2)
pip.key(T_CHORD + 1.5, POSES["stand"])
pip.look(T_FAR + 0.5, T_GAP + 2.5, B.pt(2 * EX, OK, RK))
SAW = P(sN=60, eN=70, lean=30, hN=30, kN=40, hF=20, kF=30, head=10, curve=0.08)
pip.key(T_HALVE - 0.1, SAW)
pip.add(T_HALVE, T_HALVE + 1.6, lambda t: {"eN": 26 * math.sin(2 * math.pi * 3.2 * (t - T_HALVE))})
pip.key(T_HALVE + 1.7, POSES["stand"])
pip.key(T_CHEAT + 0.1, POSES["point"], hold=1.2)
pip.key(T_CHEAT + 1.6, POSES["stand"])
CAP = P(sN=40, eN=110, sF=30, eF=100, head=6)
pip.key(T_NOMEMO + 0.2, CAP, hold=1.0)
pip.key(T_NOMEMO + 1.6, POSES["hands_hips"], hold=1.0)
pip.bake(t_end=T_END + 1.0)


def draw_COUNT(ctx, t):
    c = ctx.c
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
        focus = vis(t, T_FAR - 0.2, T_HALVE - 0.2, 0.4, 0.5)          # dim the other points during the worked example
        B.axes(ctx, OK, RK, 1.0, 1.1, labels=False)
        B.ncircle(ctx, OK, RK, 1.0)
        # ---- the staircase of squared sines
        for i, x in enumerate(BAR_X):
            u = smoother(clamp((t - T_SQ - 0.15 * i) / 0.5))
            h = (i / 4) * BAR_H * u
            glow = 0.35 * vis(t, T_Q42, T_ANS + 1.0, 0.3, 0.6)
            c.drawRect(kit.skia.Rect.MakeLTRB(x, BAR_Y - h, x + 64, BAR_Y), kit.paint(LIME, 0.25 + glow))
            c.drawRect(kit.skia.Rect.MakeLTRB(x, BAR_Y - h, x + 64, BAR_Y), kit.paint(LIME, 0.9 * appear(t, T_SQ), 2.5))
            mdraw(ctx, B.deg(B.ANGLES[i]), x + 32, BAR_Y + 46, 34, WHITE, 0.8 * appear(t, T_SQ), "c")
            if t > T_Q4 + 0.12 * i:
                nd = [r("0"), Frac(r("1"), r("4")), Frac(r("1"), r("2")), Frac(r("3"), r("4")), r("1")][i]
                B.label(ctx, nd, x + 32, BAR_Y - h - 28, 40, LIME, t, T_Q4 + 0.12 * i)
        if t > T_SQ:
            B.label(ctx, Sup(r("sin"), r("2"), rgb=LIME), BAR_X[2] + 32, BAR_Y - BAR_H - 120, 52, LIME, t, T_SQ)
        # ---- the hexagon behind the doubled points
        ha = 0.55 * vis(t, T_HEX - 0.1, T_RULER + 4.0, 0.3, 0.6) + 0.65 * vis(t, T_ANS, T_CHEAT + 0.5, 0.3, 0.6)
        if ha > 0:
            Vs = [B.pt(60 * k, OK, RK) for k in range(7)]
            for k in range(6):
                c.drawLine(*Vs[k], *Vs[k + 1], kit.paint(LILAC, ha, 3))
            B.dot(ctx, Vs[1], LILAC, ha * (0.6 + 0.4 * math.sin(6 * t) ** 2), 14)
        # ---- the five points, doubled, dropped to the floor
        pa = appear(t, T_DBL - 0.6, 0.4)
        for i in range(5):
            ang = dbl_angle(i, t)
            q = B.pt(ang, OK, RK)
            ai = pa * (1 - 0.75 * focus if i != 1 else 1.0)
            if t > T_DROP:
                du = smoother(clamp((t - T_DROP - 0.1 * i) / 0.4))
                f = (q[0], OK[1])
                kit.dashed(c, q[0], q[1], q[0], lerp(q[1], OK[1], du), LIME, 0.8 * ai, 3, 10, 7)
                if du > 0.95:
                    B.dot(ctx, f, WHITE, ai, 8)
            B.dot(ctx, q, YEL, ai, 10)
            if t > T_DBL + 0.9:
                lab = B.pt(ang, OK, RK + 48)
                B.label(ctx, B.deg(int(round(2 * B.ANGLES[i]))), lab[0], lab[1] + 14, 36, YEL, t, T_DBL + 0.9 + 0.1 * i,
                        ai * (1 - smooth(clamp((t - T_FAR) / 0.4))))
        # ---- the ruler: four equal steps
        ru = smoother(clamp((t - T_RULER) / 0.6))
        B.ruler(ctx, B_PT[0], A_PT[0], OK[1] + 8, 4, 1.0, ru)
        # ---- the worked example: from the far end, the doubled point at the original angle
        if focus > 0:
            P2 = B.pt(2 * EX, OK, RK)
            F2 = (P2[0], OK[1])
            B.dot(ctx, B_PT, WHITE, focus, 12)
            ctx.g.drawCircle(*B_PT, 30, kit.paint(WHITE, 0.6 * focus))
            B.seg(ctx, B_PT, P2, AMBER, focus, 4, 0.4, smoother(clamp((t - T_FAR - 0.3) / 0.6)))
            if t > T_ORIG:
                B.arc_mark(ctx, B_PT, 90, 0, EX, AMBER, focus * appear(t, T_ORIG))
                B.label(ctx, B.deg(EX), B_PT[0] + 140, B_PT[1] - 20, 40, AMBER, t, T_ORIG, focus)
            if t > T_CHORD:
                B.seg(ctx, A_PT, P2, YEL, focus, 8, 0.6, smoother(clamp((t - T_CHORD) / 0.5)))
                dA = ((A_PT[0] - P2[0]), (A_PT[1] - P2[1])); L = math.hypot(*dA); dA = (dA[0] / L, dA[1] / L)
                dB = ((B_PT[0] - P2[0]), (B_PT[1] - P2[1])); L = math.hypot(*dB); dB = (dB[0] / L, dB[1] / L)
                B.right_angle(ctx, P2, dA, dB, 24, WHITE, focus * appear(t, T_CHORD + 0.3))
                B.label(ctx, Row(r("2"), Sp(0.1), fn("sin")), (A_PT[0] + P2[0]) / 2 + 92, (A_PT[1] + P2[1]) / 2 - 10, 48, YEL,
                        t, T_CHORD + 0.4, focus)
            if t > T_GAP:
                B.seg(ctx, F2, A_PT, AMBER, focus, 12, 0.7, smoother(clamp((t - T_GAP) / 0.5)))
                B.label(ctx, Row(r("2"), Sp(0.1), fn("sin"), op("·"), fn("sin")), (F2[0] + A_PT[0]) / 2, OK[1] + 92, 46,
                        AMBER, t, T_GAP + 0.3, focus)
        if t > T_FORM:
            fa = 1 - smooth(clamp((t - T_NOMEMO) / 0.5))
            B.label(ctx, Row(r("1"), op("−"), fn("cos", B.th2()), op("="), r("2"), Sp(0.1), fn("sin", sq=True)), 1560, 120,
                    56, WHITE, t, T_FORM, fa)
            B.word(ctx, "the double-angle formula", 1560, 180, 34, AMBER, t, T_FORM + 0.4, fa)
        # ---- halve the steps: the squares; the cheat line reads them off
        if t > T_HALVE:
            ga = 1 - smooth(clamp((t - T_NOMEMO) / 0.5))
            for i in range(5):
                x = foot_x(i)
                g1 = [r("0"), Frac(r("1"), r("2")), r("1"), Frac(r("3"), r("2")), r("2")][i]
                g2 = [r("0"), Frac(r("1"), r("4")), Frac(r("1"), r("2")), Frac(r("3"), r("4")), r("1")][i]
                sw = smooth(clamp((t - T_Q42 - 0.08 * i) / 0.35))
                y = OK[1] - 46
                mdraw(ctx, g1, x, y, 40, WHITE, ga * appear(t, T_HALVE + 0.08 * i) * (1 - sw), "c")
                mdraw(ctx, g2, x, y, 40, LIME, ga * sw, "c")
            if t > T_Q42 + 0.5:
                B.label(ctx, Row(op("="), Sup(r("sin"), r("2"))), A_PT[0] + 40, OK[1] - 36, 44, LIME, t, T_Q42 + 0.5, ga, "l")
        if t > T_CHEAT:
            ga = 1 - smooth(clamp((t - T_NOMEMO) / 0.5))
            for i in range(5):
                B.label(ctx, B.root_over_2(i), foot_x(i), OK[1] + 110, 44, LIME, t, T_CHEAT + 0.12 * i, ga)
        # ---- no table
        if t > T_NOMEMO - 0.2:
            na = vis(t, T_NOMEMO - 0.2, T_NOMEMO + 1.6, 0.25, 0.6)
            B.table(ctx, 120, 260, 520, 440, na, size=34)
            B.red_x(ctx, 150, 290, 610, 670, smoother(clamp((t - T_NOMEMO) / 0.3)), na, 40)
        pip.draw(c, t)
        B.marker(ctx, pip.hand(t, "N"), 1.0, ang=-0.9, cap=t > T_NOMEMO + 0.4)
