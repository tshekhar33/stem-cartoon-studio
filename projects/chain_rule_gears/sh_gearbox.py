"""GEARBOX (1:07-1:57, Studio's chapter 2 "The Variable Gearbox"): a fixed x2 pair becomes two elliptical gears, each
turning about a focus; split screen: the contact radii r1 and r2 on the left, du/dx = r1/r2 tracing live on the right
(it surges to 3 when the contact is far from the driver's axle and crawls to 1/3 when it is close); a dive into the
contact point, where both teeth move at the same speed; a x5 stage on the middle shaft makes the chain x -> u -> y and
du cancels; "pure mechanical transmission"; then one gear driving two."""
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

T0 = C("g1") - 0.6
T_STATIC, T_SHIFT, T_ELL, T_FAR, T_CLOSE = C("static"), C("shift"), C("ellipse"), C("far"), C("close")
T_DUDX, T_CONTACT, T_ZOOM, T_U, T_MATCH = C("dudx"), C("contact"), C("zoom"), C("u"), C("match")
T_CANCEL, T_REM, T_TRANS, T_BR2, T_TWO = C("cancel"), C("remains"), C("transmission"), C("bridge2"), C("two")
T_END = C("k1")

SC = 1.4
A_, E_ = Gm.EA * SC, Gm.EE
F1 = (460.0, 520.0)
F2 = (F1[0] + 2 * A_, F1[1])
EG1 = K.EllipseGear(30, SC, half_offset=False)
EG2 = K.EllipseGear(30, SC, half_offset=True)
CIRC = K.Train(F1[0], F1[1], 12.5, [0.0], teeth=(40, 20))
MORPH = (T_SHIFT + 0.2, T_SHIFT + 1.6)
GX0, GY0, GW, GH = 1330.0, 700.0, 500.0, 400.0            # the graph: time across, du/dx up (0 to 3.2)
TG0, TG1 = T_ELL - 0.5, T_ZOOM - 0.2
CN = (30, 6)                                              # the x5 stage on the middle shaft: 30 teeth drive 6
C_DIR = math.radians(-125.0)
C_M = 6.0
PIN = (F2[0] + (Gm.pitch_r(30, C_M) + Gm.pitch_r(6, C_M)) * math.cos(C_DIR),
       F2[1] + (Gm.pitch_r(30, C_M) + Gm.pitch_r(6, C_M)) * math.sin(C_DIR))
PIN_PH0 = K.mesh_phase(0.0, 30, 6, C_DIR)


def alpha(t):
    """the driver's polar angle at the contact: far vertex (pi) just after 'far', near vertex (2 pi) just after 'close'"""
    w = math.pi / ((T_CLOSE + 0.9) - (T_FAR + 0.9))
    return math.pi + (t - (T_FAR + 0.9)) * w


def angles(t):
    return K.ellipse_pair_angles(alpha(t))


def r1r2(t):
    r1 = Gm.rho(alpha(t)) * SC
    return r1, 2 * A_ - r1


def contact(t):
    return (F1[0] + r1r2(t)[0], F1[1])


def ratio(t):
    return Gm.ratio_at(alpha(t))


ZOOM_IN, ZOOM_OUT = T_ZOOM - 0.1, T_U + 0.2


def cam_at(t):
    u = in_out_cubic(clamp((t - ZOOM_IN) / 0.9)) * (1 - in_out_cubic(clamp((t - ZOOM_OUT) / 0.9)))
    cx, cy = contact(t)
    return lerp(960.0, cx, u), lerp(540.0, cy, u), lerp(1.0, 2.6, u)


pip = hk.pip_at(170.0, 1060.0, 965.0, -1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.look(T_STATIC, T_END, lambda t: contact(t))
pip.key(T_FAR + 0.3, POSES["point_up"], hold=1.4)
pip.key(T_CLOSE - 0.2, POSES["stand"])
pip.key(T_CLOSE + 0.3, POSES["shrug"], hold=0.9)
pip.key(T_DUDX + 0.2, POSES["stand"])
pip.key(T_CONTACT - 0.1, POSES["point"], hold=1.6)
pip.key(T_U + 0.6, POSES["stand"])
pip.key(T_REM + 0.2, POSES["hands_hips"], hold=2.4)
pip.add(T_TRANS, T_TRANS + 2.5, lambda t: {"head": 8 * math.sin(2 * math.pi * 1.4 * (t - T_TRANS))})
pip.key(T_BR2 - 0.4, POSES["stand"])
pip.walk(T_BR2, 330.0, pace="brisk")
pip.key(T_TWO + 0.2, POSES["point"], hold=1.5)
pip.bake(t_end=T_END + 1.0)


def graph(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c

    def X(tt):
        return GX0 + GW * (tt - TG0) / (TG1 - TG0)

    def Y(q):
        return GY0 - GH * q / 4.2

    c.drawLine(GX0, GY0, GX0 + GW + 20, GY0, kit.paint(WHITE, 0.8 * a, 3))
    c.drawLine(GX0, GY0 + 10, GX0, GY0 - GH - 20, kit.paint(WHITE, 0.8 * a, 3))
    for q, lab in ((1, "1"), (4, "4")):
        kit.dashed(c, GX0, Y(q), GX0 + GW, Y(q), DIM, 0.5 * a, 2, 8, 8)
        kit.text(ctx, lab, GX0 - 18, Y(q) + 12, 34, WHITE, a, "r", "disp_m")
    mdraw(ctx, K.dfrac("u", "x"), GX0 - 90, GY0 - GH - 10, 54, YEL, a, "c")
    kit.text(ctx, "time", GX0 + GW, GY0 + 48, 34, WHITE, a, "r", "disp_m")
    te = min(t, TG1)
    if te > TG0:
        p = skia.Path()
        n = 240
        for i in range(n + 1):
            tt = TG0 + (te - TG0) * i / n
            (p.lineTo if i else p.moveTo)(X(tt), Y(ratio(tt)))
        c.drawPath(p, kit.paint(YEL, a, 5))
        ctx.g.drawPath(p, kit.paint(YEL, 0.5 * a, 10))
        c.drawCircle(X(te), Y(ratio(te)), 10, kit.paint(ORANGE, a))


def readout(ctx, t, x, y, a, size=64):
    q = ratio(t)
    s = f"{q:.2f}"
    mdraw(ctx, Row(K.dfrac("u", "x"), op("=")), x - 10, y, size, WHITE, a, "r")
    kit.text(ctx, s, x, y, size, YEL, a, "l", "num")


def draw_GEARBOX(ctx, t):
    c = ctx.c
    p1, p2 = angles(t)
    fx, fy, z = cam_at(t)
    br = smooth(clamp((t - T_BR2 + 0.1) / 0.7))           # the bridge scene takes over
    ga = 1.0 - br
    with kit.cam(ctx, fx, fy, 960.0, 540.0, z):
        mo = smooth(clamp((t - MORPH[0]) / (MORPH[1] - MORPH[0])))
        # the fixed x2 pair, morphing away
        if mo < 1:
            CIRC.draw(ctx, -alpha(t) * 0.6, a=(1 - mo) * ga, holes=(6, 4))
            if t > T_STATIC:
                K.pop_chip(ctx, "×2 always", F1[0] + A_, F1[1] - 330, 54, t, T_STATIC + 0.2, WHITE, CYAN, (1 - mo) * ga)
        # the elliptical pair
        ea = mo * ga * (1 - 0.3 * smooth(clamp((t - T_U) / 0.6)))
        if ea > 0:
            EG1.draw(ctx, F1[0], F1[1], p1, CYAN, ea)
            EG2.draw(ctx, F2[0], F2[1], p2, CYAN, ea)
            r1, r2 = r1r2(t)
            # the contact radii
            ra = ea * vis(t, T_ELL + 0.4, T_ZOOM + 0.6, 0.4, 0.4)
            if ra > 0:
                cx, cy = contact(t)
                c.drawLine(F1[0], F1[1], cx, cy, kit.paint(YEL, ra, 7))
                c.drawLine(cx, cy, F2[0], F2[1], kit.paint(ORANGE, ra, 7))
                c.drawCircle(cx, cy, 11, kit.paint(WHITE, ra))
                for (xm, lab, col) in (((F1[0] + cx) / 2, "1", YEL), ((cx + F2[0]) / 2, "2", ORANGE)):
                    w_ = hk.mwidth(Sub_(v("r"), lab), 64)
                    c.drawRoundRect(skia.Rect.MakeLTRB(xm - w_ / 2 - 10, F1[1] + 22, xm + w_ / 2 + 10, F1[1] + 92), 12, 12,
                                    kit.paint(K.INK0, 0.85 * ra))
                    mdraw(ctx, Sub_(v("r"), lab), xm, F1[1] + 72, 64, col, ra, "c")
            # far from the axle: surges; close: crawls
            if T_FAR < t < T_DUDX + 0.2:
                fa = ea * vis(t, T_FAR + 0.6, T_CLOSE + 0.2, 0.3, 0.3)
                kit.text(ctx, "far from the axle: surges", F1[0] + A_, 130, 52, YEL, fa, "c", "disp_sb")
                ca = ea * vis(t, T_CLOSE + 0.6, T_DUDX, 0.3, 0.3)
                kit.text(ctx, "close to the axle: crawls", F1[0] + A_, 130, 52, ORANGE, ca, "c", "disp_sb")
            # du/dx = r1 / r2
            if t > T_DUDX:
                da = ea * vis(t, T_DUDX, T_U, 0.4, 0.4)
                node = Row(K.dfrac("u", "x"), op("="), Frac(Sub_(v("r"), "1", YEL), Sub_(v("r"), "2", ORANGE)))
                K.mlabel(ctx, node, F1[0] + A_, 170, 84, WHITE, t, T_DUDX, da)
            if t > T_CONTACT:
                kit.ring(ctx, *contact(t), t, T_CONTACT, WHITE, 10, 120, 0.8)
            # at the contact: the same tooth speed on both gears
            za = vis(t, T_ZOOM + 0.5, T_CANCEL, 0.4, 0.4) * ga
            if za > 0:
                cx, cy = contact(t)
                K.speed_arrow(ctx, cx - 7, cy - 8, -math.pi / 2, 60, YEL, za)
                K.speed_arrow(ctx, cx + 7, cy - 8, -math.pi / 2, 60, ORANGE, za)
                kit.text(ctx, "same speed", cx + 18, cy + 46, 15, WHITE, za * (1 - smooth(clamp((t - ZOOM_OUT) / 0.4))),
                         "c", "disp_sb")
                if t > T_MATCH:
                    node = Row(Sub_(OMEGA(), "1"), Sub_(v("r"), "1"), op("="), Sub_(OMEGA(), "2"), Sub_(v("r"), "2"))
                    K.mlabel(ctx, node, F1[0] + A_, 900, 64, WHITE, t, T_MATCH, za)
        # the x5 stage on the middle shaft: x -> u -> y
        sa = ga * appear(t, T_U + 0.2, 0.6)
        if sa > 0:
            K.gear(ctx, F2[0], F2[1], CN[0], C_M, p2, AMBER, sa, 5, 0.4)
            K.gear(ctx, PIN[0], PIN[1], CN[1], C_M, PIN_PH0 - 5 * p2, AMBER, sa, 0, 0.4)
            c.drawCircle(*F2, 8, kit.paint(WHITE, sa))
            for (x, y, s, col) in ((F1[0] - 40, F1[1] + 300, "x", CYAN), (F2[0] + 40, F2[1] + 300, "u", CYAN),
                                   (PIN[0] - 70, PIN[1] - 30, "y", AMBER)):
                ctx.c.drawCircle(x, y - 16, 34, kit.paint(K.INK0, 0.9 * sa)); ctx.c.drawCircle(x, y - 16, 34, kit.paint(col, sa, 3))
                mdraw(ctx, v(s), x, y, 54, col, sa, "c")
            K.pop_chip(ctx, "×5", PIN[0] + 70, PIN[1] - 60, 48, t, T_U + 0.6, WHITE, AMBER, sa)
        # the readouts panel (graph first, then the chain)
        if t < T_U + 0.6:
            graph(ctx, t, ga * appear(t, T_ELL, 0.6) * (1 - smooth(clamp((t - T_U) / 0.6))))
            if t > T_ELL:
                readout(ctx, t, GX0 + 250, GY0 + 140, ga * appear(t, T_ELL + 0.4) * (1 - smooth(clamp((t - T_U) / 0.6))))
        else:
            pa = ga * appear(t, T_U + 0.6, 0.5)
            q = ratio(t)
            rows = [(Row(K.dfrac("u", "x"), op("=")), f"{q:.2f}", YEL, T_U + 0.6),
                    (Row(K.dfrac("y", "u"), op("=")), "5", AMBER, T_U + 1.0),
                    (Row(K.dfrac("y", "x"), op("=")), f"{5 * q:.2f}", ORANGE, T_CANCEL + 0.6)]
            for k, (node, s, col, tt) in enumerate(rows):
                if t > tt:
                    al = pa * appear(t, tt)
                    y = 330 + 150 * k
                    mdraw(ctx, node, 1560, y, 64, WHITE, al, "r")
                    kit.text(ctx, s, 1575, y, 64, col, al, "l", "num")
            if t > T_CANCEL:
                node = K.chain_rule()
                ya = pa * appear(t, T_CANCEL - 0.3)
                mdraw(ctx, node, 1450, 170, 80, WHITE, ya, "c")
                x0 = 1450 - hk.mwidth(node, 80) / 2
                w1 = hk.mwidth(K.dfrac("y", "x"), 80) + hk.mwidth(op("="), 80)
                wf = hk.mwidth(K.dfrac("y", "u"), 80)
                xd1 = x0 + w1 + wf / 2
                xd2 = x0 + K.dot_x(80) + hk.mwidth(op("·"), 80) / 2 + hk.mwidth(K.dfrac("u", "x"), 80) / 2
                lu = clamp((t - T_CANCEL) / 0.6)
                K.loop(ctx, xd1, 170 + 30, 52, 34, GREEN, ya, 5, lu)
                K.loop(ctx, xd2, 170 - 42, 52, 34, GREEN, ya, 5, lu)
                if lu >= 1:
                    c.drawLine(xd1 + 40, 170 + 10, xd2 - 40, 170 - 30, kit.paint(GREEN, ya * appear(t, T_CANCEL + 0.6), 5))
            if t > T_TRANS:
                K.stamp(ctx, "PURE MECHANICAL TRANSMISSION", 640, 130, 50, t, T_TRANS, YEL, ga, rot=-2)
        pip.draw(c, t, alpha=1.0)
        # ---- the bridge: one gear feeding two directions
        if br > 0:
            th = 0.9 * (t - T_BR2)
            X0_, Y0_, MB = 760.0, 540.0, 13.0
            K.gear(ctx, X0_, Y0_, 24, MB, th, CYAN, br, 6, 0.5)
            for k, (ang, n, lab, col) in enumerate(((-38.0, 12, "u", CYAN), (38.0, 16, "v", LILAC))):
                a_ = math.radians(ang)
                d = Gm.pitch_r(24, MB) + Gm.pitch_r(n, MB)
                gx, gy = X0_ + d * math.cos(a_), Y0_ + d * math.sin(a_)
                ph = K.mesh_phase(0.0, 24, n, a_)
                ga2 = br * appear(t, T_BR2 + 0.4 + 0.4 * k)
                K.gear(ctx, gx, gy, n, MB, ph - (24 / n) * th, col, ga2, 4, 0.5)
                kit.arrow(ctx, (gx + 130, gy), (gx + 400, gy + (-110 if k == 0 else 110)), col, ga2 * appear(t, T_TWO), 7, 26,
                          glow=0.4)
                mdraw(ctx, v(lab), gx + 450, gy + (-120 if k == 0 else 150), 80, col, ga2 * appear(t, T_TWO), "c")
            mdraw(ctx, v("x"), X0_ - 230, Y0_ + 28, 80, CYAN, br, "c")
            K.question(ctx, 1700, Y0_ + 40, 150, t, T_TWO + 0.4, br)


def OMEGA():
    """math-italic omega from Latin Modern Math (the roman fonts have no Greek)"""
    return hk.T("\U0001D714", "lmm")


def Sub_(base, sub, rgb=None):
    """a base with a small lowered index, built from the formula engine's pieces"""
    return SubNode(base, sub, rgb)


class SubNode(hk.Node):
    def __init__(self, base, sub, rgb=None):
        self.base, self.sub, self.rgb, self.a = base, sub, rgb, 1.0

    def size(self, S):
        w, asc, desc = self.base.size(S)
        return w + hk.typo.width(self.sub, "lm", 0.62 * S) + 0.04 * S, asc, desc + 0.18 * S

    def draw(self, ctx, x, y, S, rgb, a):
        rgb = self.rgb or rgb
        w = self.base.size(S)[0]
        self.base.draw(ctx, x, y, S, rgb, a)
        kit.text(ctx, self.sub, x + w + 0.02 * S, y + 0.2 * S, 0.62 * S, rgb, a, "l", "lm")
