"""ZIGZAG (chapter 3, 2:11-2:47, "The zigzag"). Pip pushes a point past the top of the kept right half, then walks
round and round the circle. His twin (inverse sine's answer) can only stand on the right half: it mirrors him
whenever he is on the left half, and the graph of sin⁻¹(sin x) is drawn live from his walk: a zigzag. Feed in 120°:
the twin stands at 60°. Feed in 10 radians: the twin stands at 3π − 10 ≈ −0.575. Then the bonus: the arc for sin⁻¹x
and the arc for cos⁻¹x always fill a quarter turn, 90°."""
import math

import skia

from film_base import *
import kit
import reverse as R
from reverse import CYAN, MAGENTA, WHITE, DIM, YEL, GREEN, ORANGE, TEAL, POSES
from pip2 import OnCircle

LILAC = R.hx("#B39DFF")

T0 = C("z1") - 3.0
T_FORCE, T_BEYOND = C.word_time("z1", "force"), C("beyond")
T_WALK, T_COMP, T_ZIG = C("walk"), C.word_time("z3", "composition"), C("zigzag")
T_F120, T_REFL, T_F60 = C("f120"), C.word_time("z4", "reflects"), C("f60")
T_TEN, T_THREE, T_ROUGH = C("ten"), C("three"), C.word_time("z5", "roughly")
T_BONUS, T_SIX, T_NINETY = C("bonus"), C.word_time("z6", "sine"), C("ninety")
T_END = C("s1") - 3.0 + 0.9

U = R.Circ(430.0, 520.0, 250.0)
RF = U.r + 3.0
mC = OnCircle(U.cx, U.cy, RF, 60.0, 0.0)
GX0, GX1, GY, KY = 790.0, 1840.0, 520.0, 118.0            # the graph: x in [0, 4π]; y in [-π/2, π/2]


def gx(x):
    return GX0 + (GX1 - GX0) * x / (4 * math.pi)


def gy(y):
    return GY - KY * y


def zig(x):
    return math.asin(max(-1.0, min(1.0, math.sin(x))))


# ---- Pip on the circle
pip = R.pip(98.0, 0.0, 0.0, -1.0, mount=mC, seed=6.1)
pip.key(T0, POSES["stand"])
t1 = pip.walk(T_FORCE - 0.35, mC.x_at(120.0), pace="walk")
pip.add(T_FORCE - 0.35, t1, lambda t: {"sN": 62.0, "eN": -8.0, "sF": 70.0, "eF": -6.0, "lean": 8.0})
pip.key(t1 + 0.2, POSES["stand"])
T_LAPS0 = T_WALK + 0.1
T_LAPS1 = T_ZIG - 0.05
D = abs(mC.x_at(720.0) - mC.x_at(120.0))
pip.walk(T_LAPS0, mC.x_at(720.0), pace="run", cadence=(D / (0.58 * 98.0)) * 60.0 / (T_LAPS1 - T_LAPS0))
pip.key(T_ZIG + 0.25, POSES["cheer"], hold=0.6)
pip.key(T_ZIG + 1.2, POSES["stand"])
pip.walk(T_F120 + 0.2, mC.x_at(840.0), pace="brisk")
pip.key(T_REFL, POSES["point"], hold=1.6)
pip.walk(T_TEN + 0.45, mC.x_at(720.0 + 212.958), pace="brisk")
pip.key(T_ROUGH, POSES["point"], hold=1.4)
pip.walk(C.end("z5") + 0.2, mC.x_at(810.0), pace="brisk")
pip.key(T_NINETY - 0.3, POSES["cheer"], hold=0.7)
pip.key(T_NINETY + 1.0, POSES["present"], hold=1.0)
pip.look_w(T0, T_LAPS0, lambda t: mC.xf(pip.root(t)[0] - 20 * RF / 57.3)[0])
pip.look_w(T_ZIG + 0.4, T_REFL + 1.4, (1100.0, 380.0))
pip.look_w(T_REFL + 1.4, T_BONUS, lambda t: twin_point(t))
pip.look_w(T_BONUS + 1.0, T_END, (1300.0, 380.0))
pip.expr(T0, "neutral")
pip.expr(T_FORCE - 0.3, "determined")
pip.expr(T_BEYOND + 0.1, "surprised")
pip.mark(T_BEYOND + 0.1, "!", 0.9)
pip.expr(T_LAPS0, "happy")
pip.expr(T_ZIG + 0.2, "grin")
pip.mark(T_ZIG + 0.3, "spark", 1.0)
pip.expr(T_F120, "neutral")
pip.expr(T_F60, "happy")
pip.expr(T_TEN, "think")
pip.expr(T_THREE + 0.5, "happy")
pip.expr(T_BONUS, "think")
pip.expr(T_NINETY - 0.3, "grin")
pip.mark(T_NINETY - 0.2, "spark", 1.0)
pip.bake(t_end=T_END + 1.0)


def pip_deg(t):
    return math.degrees(mC.theta(pip.root(t)[0]))


def twin_deg(t):
    return math.degrees(zig(math.radians(pip_deg(t))))


def twin_point(t):
    return U.P(twin_deg(t))


class Twin:
    """the mount of Pip's twin: the same body, standing at sin⁻¹(sin θ) on the right half"""

    def xf(self, xl, t=0.0):
        th = mC.theta(xl)
        tw = zig(th)
        p = (U.cx + RF * math.cos(tw), U.cy - RF * math.sin(tw))
        return p, 90.0 - math.degrees(tw)


TWIN = Twin()
T_POINT0 = T_FORCE - 0.4                     # the pushed point rides just ahead of Pip's hands


def point_deg(t):
    if t < T_LAPS0 - 0.2:
        return pip_deg(t) + 9.0 * appear(t, T_POINT0, 0.3)
    return pip_deg(t)


def zigzag_path(x1):
    pth = skia.Path()
    n = max(2, int(200 * x1 / (4 * math.pi)) + 2)
    for i in range(n):
        x = x1 * i / (n - 1)
        q = (gx(x), gy(zig(x)))
        pth.moveTo(*q) if i == 0 else pth.lineTo(*q)
    return pth


ZK = (T_REFL - 0.4, T_REFL + 0.4, T_TEN - 0.3, T_TEN + 0.4)      # a close-up on Pip and his twin at 120° and 60°


def draw_ZIGZAG(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.3, 0.4)
    zk = smoother(clamp((t - ZK[0]) / (ZK[1] - ZK[0]))) * (1 - smoother(clamp((t - ZK[2]) / (ZK[3] - ZK[2]))))
    stage = kit.cam(ctx, U.cx, lerp(U.cy, U.cy - U.r, zk), lerp(U.cx, 400.0, zk), lerp(U.cy, 430.0, zk),
                    lerp(1.0, 1.6, zk))
    stage.__enter__()
    R.axes(ctx, U, a, 50.0)
    R.circle(ctx, U, a)
    ka = vis(t, T0, T_BONUS + 0.3, 0.3, 0.5)
    R.arc(ctx, U, -90, 90, GREEN, 11, ka * (0.6 + 0.2 * math.sin(2 * math.pi * 0.7 * t)), 0.5)
    if T_BEYOND - 0.1 < t < T_BEYOND + 1.2:
        kit.ring(ctx, *U.P(90), t, T_BEYOND, ORANGE, 14, 120, 0.8)
    R.word(ctx, "boundary 90°", U.cx, U.Y(1) + 48, 34, GREEN, t, T0 + 0.6, ka * (1 - appear(t, T_LAPS0)), "c")
    # the twin
    pd, td = pip_deg(t), twin_deg(t)
    sep = abs(((pd - td + 180) % 360) - 180)
    if T_LAPS0 - 0.3 < t < T_BONUS + 0.3:
        tw_a = a * clamp(sep / 12.0) * vis(t, T_LAPS0 - 0.3, T_BONUS + 0.3, 0.3, 0.3)
        mirror = math.cos(math.radians(pd)) < 0
        if tw_a > 0.01:
            R.glow_line(ctx, U.P(pd), U.P(td), MAGENTA, 0.5 * tw_a, 2, 0)
            pip.draw(c, t, alpha=0.62 * tw_a, desat=0.35, mount=TWIN, mirror=mirror)
        R.dot(ctx, *U.P(td), 11, MAGENTA, a * vis(t, T_LAPS0 - 0.3, T_BONUS + 0.3, 0.3, 0.3))
    # the point Pip pushes, then carries
    pa = vis(t, T_POINT0, T_BONUS + 0.3, 0.3, 0.3)
    if pa > 0.003:
        R.dot(ctx, *U.P(point_deg(t), 1.0), 11, WHITE, pa * a)
    pip.draw(c, t, alpha=a)
    stage.__exit__()
    # ---- the graph of sin⁻¹(sin x), drawn from Pip's walk
    ga = vis(t, T_WALK - 0.2, T_BONUS + 0.1, 0.4, 0.5) * a
    if ga > 0.003:
        c.drawLine(GX0 - 20, GY, GX1 + 30, GY, R.paint(WHITE, 0.5 * ga, 2.4))
        c.drawLine(GX0, gy(1.95), GX0, gy(-1.95), R.paint(WHITE, 0.5 * ga, 2.4))
        for yv, lab in ((math.pi / 2, "π/2"), (-math.pi / 2, "−π/2")):
            p = R.paint(GREEN, 0.5 * ga, 2); p.setPathEffect(skia.DashPathEffect.Make([10, 10], 0))
            c.drawLine(GX0, gy(yv), GX1, gy(yv), p)
            kit.text(ctx, lab, GX0 - 14, gy(yv) + 12, 32, GREEN, ga, "r", "disp_sb")
        for k, lab in ((1, "π"), (2, "2π"), (3, "3π"), (4, "4π")):
            x = gx(k * math.pi)
            c.drawLine(x, GY - 8, x, GY + 8, R.paint(WHITE, 0.6 * ga, 2.4))
            kit.text(ctx, lab, x, GY + 46, 32, DIM, ga, "c", "disp_sb")
        kit.text(ctx, "x", GX1 + 40, GY + 12, 34, DIM, ga, "l", "disp_sb")
        pre = smooth(clamp((t - T_WALK) / 0.5)) * 2 * math.pi / 3
        live = max(0.0, math.radians(pip_deg(t))) if t > T_LAPS0 else 0.0
        x1 = min(4 * math.pi, max(pre, live)) if t < T_LAPS1 + 0.5 else 4 * math.pi
        if x1 > 0.01:
            pth = zigzag_path(x1)
            g = 1.0 + 1.2 * math.exp(-max(0.0, t - T_ZIG) * 2.5) * (t > T_ZIG)
            c.drawPath(pth, R.paint(MAGENTA, ga, 6 * min(g, 1.6)))
            ctx.g.drawPath(pth, R.paint(MAGENTA, 0.5 * ga * g, 14))
            if T_LAPS0 < t < T_LAPS1 + 0.3:
                R.dot(ctx, gx(x1), gy(zig(x1)), 11, WHITE, ga)
        mt = R.Row(R.inv("sin", "(sin "), R.v("x"), R.r(")"))
        R.mlabel(ctx, mt, 1315, 300, 58, MAGENTA, t, T_COMP, ga)
        if t > T_ZIG - 0.05:
            kit.ring(ctx, 1315, 280, t, T_ZIG, MAGENTA, 30, 380, 1.0)
        # z4 and z5 markers
        for t0, t1, xv, txt in ((T_F120, T_TEN - 0.2, 2 * math.pi / 3, "sin⁻¹(sin 120°) = 60°"),
                                (T_TEN, T_BONUS, 10.0, "sin⁻¹(sin 10) = 3π − 10 ≈ −0.575")):
            if t > t0:
                ma = vis(t, t0, t1, 0.3, 0.4) * ga
                q = (gx(xv), gy(zig(xv)))
                p = R.paint(YEL, 0.7 * ma, 2.5); p.setPathEffect(skia.DashPathEffect.Make([9, 8], 0))
                c.drawLine(q[0], GY, q[0], q[1], p)
                c.drawLine(GX0, q[1], q[0], q[1], p)
                R.dot(ctx, *q, 13, YEL, ma)
                R.pop_chip(ctx, txt, 1315, 830, 46, t, t0 + (T_F60 - T_F120 - 0.3 if xv < 3 else T_THREE - T_TEN), WHITE,
                           YEL, ma)
    # ---- the circle markers for 120° and 10 rad
    for t0, t1, d_in, d_out, lab_in, lab_out, t_out in ((T_F120 + 0.6, T_TEN, 120.0, 60.0, "120°", "60°", T_F60),
                                                        (T_TEN + 1.5, T_BONUS, 212.958, -32.958, "10 rad",
                                                         "−0.575", T_THREE)):
        if t > t0:
            ma = vis(t, t0, t1, 0.3, 0.3) * a
            pi_, po = U.P(d_in), U.P(d_out)
            p = R.paint(YEL, 0.75 * ma, 3); p.setPathEffect(skia.DashPathEffect.Make([10, 8], -(t * 30) % 18))
            c.drawLine(pi_[0], pi_[1], po[0], po[1], p)
            R.dot(ctx, *pi_, 12, WHITE, ma)
            kit.text(ctx, lab_in, *R.Circ(U.cx, U.cy, U.r).P(d_in, 0.66), 36, WHITE, ma, "c", "disp_sb")
            if t > t_out:
                lab = R.Circ(U.cx, U.cy, U.r).P(d_out, 0.62)
                kit.text(ctx, lab_out, lab[0], lab[1] + 12, 38, MAGENTA, ma * appear(t, t_out), "c", "disp_sb")
    # ---- z6: the quarter turn
    ba = vis(t, T_BONUS - 0.1, T_END, 0.4, 0.4) * a
    if ba > 0.003:
        x = kf(t, [(T_BONUS, 0.35), (T_SIX + 1.2, 0.35), (T_NINETY - 0.4, 0.78), (T_NINETY + 1.2, 0.78),
                   (T_END - 0.4, 0.22)], smooth)
        th = math.degrees(math.asin(x))
        bead = (U.cx, U.Y(x))
        R.beam(ctx, bead, (U.P(th)[0] - 4, U.P(th)[1]), t, CYAN, ba, 7)
        R.arc(ctx, U, 0, th, MAGENTA, 14, ba, 0.6)
        R.arc(ctx, U, th, 90, LILAC, 14, ba, 0.6)
        R.dot(ctx, *U.P(th), 11, WHITE, ba)
        R.prop_bead(ctx, *bead, CYAN, ba, 13.0, t)
        R.text(ctx, "sin⁻¹x", *U.P(th / 2, 1.2), 34, MAGENTA, ba, "l", "disp_sb")
        R.text(ctx, "cos⁻¹x", *U.P((th + 90) / 2, 1.18), 34, LILAC, ba, "l", "disp_sb")
        if t > T_NINETY - 0.2:
            na = appear(t, T_NINETY - 0.2) * ba
            R.angle_mark(ctx, U, 0, 90, 70, YEL, na, 4)
            R.text(ctx, "90°", U.cx + 52, U.cy - 52, 34, YEL, na, "l", "disp_sb")
            kit.ring(ctx, U.cx, U.cy, t, T_NINETY, YEL, 30, 330, 1.0)
        node = R.Row(R.inv("sin", None, rgb=MAGENTA), R.v("x", MAGENTA), R.op("+"), R.inv("cos", None, rgb=LILAC),
                     R.v("x", LILAC), R.op("="), R.r("90°", YEL))
        R.mbox(ctx, node, 1315, 420, 80, WHITE, YEL, t, T_SIX - 0.1, ba)
        kit.text(ctx, f"x = {x:.2f}:   {th:.1f}°  +  {90 - th:.1f}°  =  90°", 1315, 600, 46, WHITE,
                 ba * appear(t, T_SIX + 0.8), "c", "disp_sb")
        R.word(ctx, "always", 1315, 690, 44, YEL, t, C.word_time("z6", "always"), ba)
    R.chapter_card(ctx, t, T0, C("z1") - 0.05, "3", "The zigzag")
