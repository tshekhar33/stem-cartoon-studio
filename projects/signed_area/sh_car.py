"""CAR (1:53-2:46, Studio's chapter 3 "The True Purpose: Net Accumulation"): the axes become velocity against time;
the car drives forward while the sweep crosses the hill (30 miles), the reverse lights and the beeper as it crosses the
valley (50 miles back, past the start); the odometer reads 80, the displacement −20; orbits, battery drain, water flow;
the bridge back to the opening question."""
import math

import skia

from film_base import *
import kit
import hk
import fair
import board as B
import ledger as L
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, YEL, CYAN, RED, WHITE, AMBER
from ledger import GREEN, CRIM, Graph
from curve import f, running, W1, W2, H1, H2, X_END
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


G = Graph(x0=560.0, ay=360.0, sx=290.0, sy=42.0)
ROAD_Y, START_X, MI = 860.0, 980.0, 20.0           # 20 px a mile on the road
T0 = C("m1") - 0.4
T_VEL, T_DIST, T_FWD = C("velocity"), C("distance"), C("forward")
T_DROPS, T_REV, T_SUB = C("drops"), C("reverse"), C("subtract")
T_ODO, T_EIGHTY, T_DISP, T_M20 = C("odo"), C("eighty"), C("disp"), C("minus20")
T_ORB, T_BACK = C("orbits"), C("back")
T_BAT, T_WATER = wt("m7", "battery"), wt("m7", "water")
T_END = C("k1")
SW0, SW1 = T_FWD + 0.3, T_DROPS + 0.1                  # sweep across the hill
SW2, SW3 = T_DROPS + 0.2, T_SUB + 0.8                  # and across the valley


def sweep_x(t):
    return kf(t, [(SW0, 0.0), (SW1, W1), (SW2, W1), (SW3, X_END)], lambda u: u)


def miles(t):
    return 10.0 * running(sweep_x(t))


def car_x(t):
    return START_X + MI * miles(t)


pip = hk.pip_at(105.0, START_X, ROAD_Y - 34, 1.0)
pip.key(T0 - 0.5, P(sN=60, eN=40, sF=50, eF=40, head=-4))
pip.offset(T0 - 0.5, C.duration, lambda t: (car_x(t) - START_X, 0.0))
pip.look(SW2 + 0.3, SW3 + 0.2, lambda t: (car_x(t) - 400, ROAD_Y - 120))
pip.key(T_ODO + 0.3, P(sN=70, eN=10, head=-6), hold=1.6)
pip.key(T_DISP + 0.3, P(sN=150, eN=10, head=-14), hold=1.2)
pip.key(T_M20 + 0.5, POSES["shrug"], hold=1.0)
pip.key(T_ORB + 0.2, P(sN=60, eN=40, sF=50, eF=40, head=-4))
pip.bake(t_end=T_END + 1.0)


def draw_CAR(ctx, t):
    c = ctx.c
    out = smooth(clamp((t - T_BACK - 0.3) / 1.0))
    with kit.cam(ctx, 960.0, 540.0, 960.0, 540.0, 1.0):
        ga = 1.0
        L.axis(ctx, G, ga, -0.4, X_END + 0.5)
        c.drawLine(G.X(0), G.Y(H1 + 0.5), G.X(0), G.Y(-H2 - 0.4), kit.paint(WHITE, 0.6, 2.5))
        la = appear(t, T_VEL, 0.5)
        kit.text(ctx, "velocity", G.X(0) - 20, G.Y(H1 + 0.6), 36, CYAN, la, "r", "disp_sb")
        kit.text(ctx, "time", G.X(X_END + 0.5), G.ay + 44, 36, CYAN, la, "r", "disp_sb")
        x = sweep_x(t)
        da = appear(t, T_DIST - 0.2, 0.5)
        L.region(ctx, G, 0, W1, GREEN, 0.35 + 0.65 * da, fill=0.18)
        L.region(ctx, G, W1, X_END, CRIM, 0.35 + 0.65 * da, fill=0.18)
        if t > SW0:
            L.region(ctx, G, 0, W1, GREEN, 1.0, fill=0.55, upto=x)
            L.region(ctx, G, W1, X_END, CRIM, 1.0, fill=0.55, upto=x)
            if t < T_ODO + 0.5:
                L.sweep(ctx, G, x, 1.0)
        L.draw_curve(ctx, G, 1.0)
        if t > SW1 - 0.2:
            B.label(ctx, r("+30"), G.X(W1 / 2), G.Y(1.1), 54, WHITE, t, SW1 - 0.2)
        if t > T_SUB:
            B.label(ctx, r("−50"), G.X(W1 + W2 / 2), G.Y(-2.3), 54, WHITE, t, T_SUB)
        # the road, the start flag, the car
        c.drawLine(300, ROAD_Y, 1700, ROAD_Y, kit.paint(kit.CREAM, 0.8, 4))
        for k in range(14):
            c.drawLine(320 + k * 100, ROAD_Y + 26, 370 + k * 100, ROAD_Y + 26, kit.paint(kit.CREAM, 0.4, 3))
        c.drawLine(START_X, ROAD_Y, START_X, ROAD_Y - 90, kit.paint(kit.CREAM, 1.0, 3))
        c.drawRect(skia.Rect.MakeLTRB(START_X, ROAD_Y - 90, START_X + 50, ROAD_Y - 62), kit.paint(GREEN))
        kit.text(ctx, "home", START_X + 25, ROAD_Y + 62, 30, GREEN, 1.0, "c", "disp_m")
        rev = 1.0 if (SW2 < t < SW3 + 0.2) else 0.0
        cx = car_x(t)
        pip.draw(c, t)
        moving = SW0 < t < SW3
        L.car(ctx, cx, ROAD_Y, 1.0, rev, wheel=-miles(t) * 0.9, idle=None if moving else t)
        if rev > 0.5:
            kit.text(ctx, "beep", cx - 120, ROAD_Y - 120 - 10 * math.sin(12 * t), 34, WHITE,
                     0.6 + 0.4 * (math.sin(2 * math.pi * 2.0 * t) > 0), "c", "disp_sb")
        # position readout above the car
        if SW0 < t < T_DISP:
            m = miles(t)
            kit.text(ctx, f"{m:+.0f} mi".replace("-", "−"), cx, ROAD_Y - 170, 46,
                     GREEN if m >= 0 else CRIM, appear(t, SW0), "c", "num")
        # odometer (the calculus film's) and displacement
        if t > T_ODO:
            oa = appear(t, T_ODO, 0.4) * (1 - out)
            odo = 80.0 * smoother(clamp((t - T_ODO - 0.2) / max(0.4, T_EIGHTY - T_ODO - 0.2)))
            kit.odometer(ctx, 1500, 760, odo, oa, 56, 3, "mi")
            kit.text(ctx, "odometer", 1500, 682, 34, kit.CREAM, oa, "c", "disp_m")
        if t > T_DISP:
            dpa = appear(t, T_DISP, 0.5) * (1 - out)
            y = ROAD_Y + 110
            kit.arrow(ctx, (START_X, y), (cx, y), CRIM, dpa, 5, 22, glow=0.4)
            kit.text(ctx, "displacement", (START_X + cx) / 2, y - 22, 34, CRIM, dpa, "c", "disp_m")
            if t > T_M20:
                sc, al = kit.pop(t, T_M20)
                kit.text(ctx, "−20 mi", (START_X + cx) / 2, y + 62, 54 * sc, CRIM, al * dpa, "c", "num", glow=0.4)
        # orbits, battery drain, water flow
        for k, (tt, fn_) in enumerate(((T_ORB + 0.3, L.icon_orbit), (T_BAT, L.icon_battery), (T_WATER, L.icon_drop))):
            if t > tt:
                sc, al = kit.pop(t, tt)
                ia = al * (1 - out)
                c.save(); c.translate(1500 + 150 * k, 560); c.scale(sc, sc)
                fn_(ctx, 0, 0, t, ia)
                c.restore()
        # bridge: back to the opening question
        if t > T_BACK:
            pulse = 1.0 + 0.05 * math.sin(2 * math.pi * 0.9 * (t - T_BACK))
            kit.text(ctx, "what is the integral tracking?", 1060, 92, 56 * pulse, YEL, appear(t, T_BACK + 0.3), "c",
                     "disp_sb", glow=0.3)
            L.sweep(ctx, G, W1 + W2 / 2 + 0.6 * W2 * math.sin(2 * math.pi * 0.35 * (t - T_BACK)), appear(t, T_BACK + 0.5))
