"""SLOPES (chapter 4, 2:47-3:31, "How fast the arc grows"). One big quarter circle. Pip climbs it from (1, 0), where
the circle is a vertical wall, towards the top, where it is flat. Meters show his height h, the arc s = sin⁻¹h and
the arc it costs per unit of height, 1/√(1 − h²): 1.00 near height 0, 1.15 at 0.5, 2.29 at 0.9 and 22.4 at 0.999,
where a zoom shows a tiny step up against a long walk along the arc (the screen says "the circle flattens out").
The similar triangle gives the derivative 1/√(1 − x²); Pip slides down the arc to the floor, and for inverse tangent
the rate is 1/(1 + x²): he waves the trig symbols away."""
import math

import skia

from film_base import *
import kit
import reverse as R
from reverse import CYAN, MAGENTA, WHITE, DIM, YEL, GREEN, ORANGE, POSES
from pip2 import OnCircle, OnGround, Mounts

T0 = C("s1") - 3.0
T_CLOSER, T_FAST = C("closer"), C("fast")
T_BOTTOM, T_VERT, T_ONE1 = C("bottom"), C.word_time("s3", "vertical"), C.word_time("s3", "one", 1)
T_PEAK, T_FLAT, T_999 = C("peak"), C.word_time("s4", "flattens"), C.word_time("s4", "zero")
T_TINY, T_X22 = C.word_time("s4", "tiny"), C("x22")
T_DERIV, T_FORM = C("deriv"), C.word_time("s5", "one")
T_TAN, T_ATAN, T_LEAVE, T_NOTRIG = C("tan"), C("atan"), C.word_time("s6", "leaving"), C("notrig")
T_END = C("p1") - 3.0 + 0.9

O = (300.0, 905.0)
RR = 620.0
U = R.Circ(O[0], O[1], RR)
RF = RR + 3.0
mC = OnCircle(O[0], O[1], RF, 0.0, 0.0)
STATIONS = [(0.0, "1.00"), (0.5, "1.15"), (0.9, "2.29"), (0.999, "22.4")]
TH_TOP = math.degrees(math.asin(0.999))

pip = R.pip(128.0, 0.0, 0.0, -1.0, seed=7.3)
pip.key(T0, POSES["stand"])
pip.walk(T_BOTTOM + 0.2, mC.x_at(8.0), pace="stroll")
X0 = mC.x_at(8.0)
X1 = mC.x_at(TH_TOP)
ARR = T_999 + 0.9
pip.walk(T_PEAK, X1, pace="walk", cadence=(abs(X1 - X0) / (0.44 * 128.0)) * 60.0 / (ARR - T_PEAK))
pip.key(ARR + 0.3, POSES["hands_hips"], hold=1.0)
pip.key(T_X22 + 0.1, POSES["shrug"], hold=0.8)
pip.key(T_X22 + 1.4, POSES["hands_hips"], hold=C.end("s4") - T_X22 - 1.75)
SL0 = C.end("s4") + 0.15
SL1 = pip.slide(SL0, 1.0, mC.x_at(0.0) - X1)
FL0, FL1 = SL1 + 0.02, SL1 + 0.75
FLOOR = (1180.0, 905.0)
mF = OnGround(FLOOR[1], 0.0, FLOOR[0] - mC.x_at(0.0))
pip.flight(FL0, FL1)
pip.turn(FL1 + 0.3, 1.0)
pip.key(T_FORM + 0.2, POSES["point_up"], hold=1.6)
pip.key(T_ATAN + 0.2, POSES["present"], hold=1.0)
pip.key(T_LEAVE - 0.1, POSES["wave_a"]); pip.key(T_LEAVE + 0.2, POSES["wave_b"])
pip.key(T_LEAVE + 0.5, POSES["wave_a"]); pip.key(T_LEAVE + 0.8, POSES["wave_b"])
pip.key(T_NOTRIG + 0.2, POSES["cheer"], hold=0.6)
pip.key(T_NOTRIG + 1.3, POSES["stand"])
pip.mount = Mounts(mC).then(FL0, FL1, mF, lift=110.0, spin=0.0)
pip.look_w(T0, T_PEAK, (1500.0, 330.0))
pip.look_w(T_PEAK, ARR, lambda t: U.P(min(90.0, pip_deg(t) + 25.0)))
pip.look_w(ARR, SL0, (1500.0, 600.0))
pip.look_w(FL1 + 0.2, T_END, (1500.0, 420.0))
pip.expr(T0, "neutral")
pip.expr(T_BOTTOM, "determined")
pip.expr(T_ONE1, "happy")
pip.expr(T_PEAK + 0.5, "determined")
pip.expr(ARR - 0.8, "tired")
pip.mark(ARR - 0.5, "sweat", 1.5)
pip.expr(T_X22 - 0.1, "surprised")
pip.mark(T_X22, "!", 1.0)
pip.expr(SL0 - 0.1, "grin")
pip.expr(FL1 + 0.3, "happy")
pip.expr(T_LEAVE, "determined")
pip.expr(T_NOTRIG, "grin")
pip.mark(T_NOTRIG + 0.2, "spark", 1.0)
pip.bake(t_end=T_END + 1.0)


def pip_deg(t):
    """Pip's angle on the arc; held at height 0.999 from his arrival until the slide (pose changes shift the feet)"""
    if t > FL0:
        return 0.0
    if ARR - 0.05 <= t < SL0:
        return TH_TOP
    return clamp(math.degrees(mC.theta(pip.root(t)[0])), 0.0, TH_TOP if t < SL0 else 90.0)


def h_of(t):
    return math.sin(math.radians(pip_deg(t)))


PASS = {}
for k in range(int((ARR + 0.5 - T0) * 100)):
    tt = T0 + k / 100.0
    hh = h_of(tt)
    for hv, _ in STATIONS:
        if hv not in PASS and hh >= hv - 1e-4 and tt > T_BOTTOM:
            PASS[hv] = tt
PASS[0.0] = T_ONE1 - 0.2


def meter(ctx, y, label, val, frac, rgb, a, txt):
    if a <= 0.003:
        return
    c = ctx.c
    kit.text(ctx, label, 1130, y + 12, 38, rgb, a, "l", "disp_sb")
    x0, w = 1330.0, 420.0
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y - 14, x0 + w, y + 14), 14, 14)
    c.drawRRect(rr, R.paint(R.INK0, 0.8 * a)); c.drawRRect(rr, R.paint(rgb, 0.6 * a, 2))
    if frac > 0.002:
        c.drawLine(x0 + 6, y, x0 + 6 + (w - 12) * clamp(frac), y, R.paint(rgb, a, 18))
        ctx.g.drawLine(x0 + 6, y, x0 + 6 + (w - 12) * clamp(frac), y, R.paint(rgb, 0.5 * a, 26))
    kit.text(ctx, txt, x0 + w + 20, y + 12, 38, WHITE, a, "l", "disp_sb")


def step_triangle(ctx, th, a, L=86.0):
    """at the point at angle th: a short step along the arc (magenta) and the height it gains (cyan)"""
    if a <= 0.003:
        return
    r = math.radians(th)
    p = U.P(th, 0.955)
    d = (-math.sin(r), -math.cos(r))                    # along the arc, upwards (counter-clockwise)
    q = (p[0] + L * d[0], p[1] + L * d[1])
    R.glow_line(ctx, p, q, MAGENTA, a, 5, 0.4)
    foot = (q[0], p[1])
    R.glow_line(ctx, foot, q, CYAN, a, 5, 0.4)
    ctx.c.drawLine(p[0], p[1], foot[0], foot[1], R.paint(WHITE, 0.4 * a, 2))


def draw_SLOPES(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.3, 0.4)
    # the quarter circle world
    c.drawLine(O[0] - 60, O[1], O[0] + RR + 40, O[1], R.paint(WHITE, 0.45 * a, 2.4))
    c.drawLine(O[0], O[1] + 40, O[0], O[1] - RR - 60, R.paint(WHITE, 0.45 * a, 2.4))
    c.drawLine(O[0] + RR, O[1], 1900, O[1], R.paint(WHITE, 0.45 * a * appear(t, SL0), 2.4))
    R.arc(ctx, U, -3, 93, WHITE, 6, 0.9 * a, 0.2)
    th = pip_deg(t)
    h = math.sin(math.radians(th))
    ma = vis(t, T_CLOSER - 0.2, SL0 + 0.2, 0.4, 0.4) * a
    if ma > 0.003:
        R.arc(ctx, U, 0, th, MAGENTA, 14, ma, 0.6)
        R.glow_line(ctx, (O[0], O[1]), (O[0], U.Y(h)), CYAN, ma, 9, 0.5)
        p = R.paint(CYAN, 0.6 * ma, 2.5); p.setPathEffect(skia.DashPathEffect.Make([10, 8], -(t * 30) % 18))
        c.drawLine(O[0], U.Y(h), U.P(th)[0], U.Y(h), p)
        kit.text(ctx, f"h = {h:.3f}" if h > 0.99 else f"h = {h:.2f}", O[0] - 18, U.Y(h) + 12, 36, CYAN, ma, "r",
                 "disp_sb")
        step_triangle(ctx, max(th, 0.5), ma * appear(t, T_FAST))
        R.dot(ctx, *U.P(th), 10, MAGENTA, ma)
    # the circle's direction where Pip stands: vertical at the bottom, flat at the top
    R.word(ctx, "nearly vertical", O[0] + RR - 30, O[1] - 230, 36, WHITE, t, T_VERT, a * vis(t, T_VERT, T_PEAK + 1.0), "r")
    R.word(ctx, "the circle flattens out", O[0] + 110, U.Y(1) - 70, 36, WHITE, t, T_FLAT, a * vis(t, T_FLAT, SL0), "l")
    # the zoom at height 0.999: a tiny step up, a long walk along the arc
    za = vis(t, T_TINY - 0.2, SL0, 0.35, 0.35) * a
    if za > 0.003:
        Z = (935.0, 245.0, 140.0)
        c.drawCircle(Z[0], Z[1], Z[2], R.paint(R.INK0, 0.92 * za))
        tilt = math.radians(90.0 - TH_TOP)
        Ls = 220.0
        p0 = (Z[0] - Ls / 2, Z[1] + 20)
        p1 = (p0[0] + Ls * math.cos(tilt), p0[1] - Ls * math.sin(tilt))
        c.save(); c.clipPath(skia.Path().addCircle(Z[0], Z[1], Z[2]), doAntiAlias=True)
        c.drawLine(p0[0] - 80, p0[1] + 80 * math.tan(tilt), p1[0] + 80, p1[1] - 80 * math.tan(tilt), R.paint(WHITE, 0.6 * za, 3))
        R.glow_line(ctx, p0, p1, MAGENTA, za, 8, 0.5)
        R.glow_line(ctx, (p1[0], p0[1]), p1, CYAN, za, 8, 0.5)
        c.restore()
        c.drawCircle(Z[0], Z[1], Z[2], R.paint(WHITE, 0.6 * za, 3))
        c.drawLine(U.P(TH_TOP)[0] + 20, U.P(TH_TOP)[1] + 10, Z[0] - Z[2] * 0.8, Z[1] + Z[2] * 0.6, R.paint(WHITE, 0.35 * za, 2))
        kit.text(ctx, "step up", p1[0] + 14, p0[1] - 2, 30, CYAN, za, "l", "disp_sb")
        kit.text(ctx, "along the arc", Z[0], Z[1] + 78, 30, MAGENTA, za, "c", "disp_sb")
    # ---- the right panel: meters and stations
    pa = vis(t, T_CLOSER, T_DERIV - 0.1, 0.4, 0.4) * a
    if pa > 0.003:
        s = math.radians(th)
        rate = 1.0 / max(1e-6, math.sqrt(max(0.0, 1 - h * h)))
        meter(ctx, 230, "height", h, h / 1.6, CYAN, pa, f"{h:.3f}")
        meter(ctx, 310, "arc", s, s / 1.6, MAGENTA, pa, f"{s:.3f}")
        ra = pa * appear(t, T_FAST)
        kit.text(ctx, "arc ÷ height, for a small step:", 1130, 405, 36, DIM, ra, "l", "disp_sb")
        kit.text(ctx, f"{rate:.2f}", 1130, 500, 84, YEL, ra, "l", "black", glow=0.3)
        for i, (hv, txt) in enumerate(STATIONS):
            t0 = PASS.get(hv, 1e9)
            y = 590 + 68 * i
            if t > t0:
                k = appear(t, t0)
                kit.text(ctx, f"height {hv:g}", 1140, y, 40, CYAN, pa * k, "l", "disp_sb")
                kit.text(ctx, f"→  {txt}", 1440, y, 40, YEL, pa * k, "l", "disp_sb")
        if t > T_X22 - 0.1:
            R.stamp(ctx, "≈ 22× as far", 1650, 470, 52, t, T_X22, YEL, pa, -4.0)
    # ---- s5: the derivative from the similar triangle
    da = vis(t, T_DERIV - 0.2, T_END, 0.4, 0.4) * a
    if da > 0.003:
        th2 = 40.0
        P2 = U.P(th2)
        foot = (P2[0], O[1])
        ta_ = da * vis(t, T_DERIV, T_TAN + 0.3, 0.4, 0.4)
        if ta_ > 0.003:
            R.glow_line(ctx, O, P2, WHITE, 0.8 * ta_, 4, 0.2)
            R.glow_line(ctx, O, foot, WHITE, 0.8 * ta_, 4, 0.2)
            R.glow_line(ctx, foot, P2, CYAN, ta_, 6, 0.4)
            R.dot(ctx, *P2, 10, MAGENTA, ta_)
            kit.text(ctx, "1", (O[0] + P2[0]) / 2 - 18, (O[1] + P2[1]) / 2 - 10, 40, WHITE, ta_, "r", "disp_sb")
            kit.text(ctx, "x", foot[0] + 16, (foot[1] + P2[1]) / 2 + 12, 40, CYAN, ta_, "l", "disp_sb")
            R.mdraw(ctx, R.Sqrt(R.Row(R.r("1"), R.op("−"), R.x2())), (O[0] + foot[0]) / 2, O[1] - 18, 40, WHITE, ta_, "c")
            step_triangle(ctx, th2, ta_, 110.0)
            R.word(ctx, "similar triangles: arc step ÷ height step = 1 ÷ √(1 − x²)", 760, 160, 36, WHITE, t,
                   T_DERIV + 0.6, ta_, "c")
        f1 = R.Row(R.Frac(R.r("d"), R.Row(R.r("d"), R.v("x"))), R.Sp(0.15), R.inv("sin", None), R.v("x"), R.op("="),
                   R.Frac(R.r("1"), R.Sqrt(R.Row(R.r("1"), R.op("−"), R.x2()))))
        R.mbox(ctx, f1, 1500, 330, 64, WHITE, MAGENTA, t, T_FORM - 0.1, da)
        if t > T_TAN - 0.1:
            f2 = R.Row(R.Frac(R.r("d"), R.Row(R.r("d"), R.v("x"))), R.Sp(0.15), R.inv("tan", None), R.v("x"), R.op("="),
                       R.Frac(R.r("1"), R.Row(R.r("1"), R.op("+"), R.x2())))
            R.mbox(ctx, f2, 1500, 600, 64, WHITE, YEL, t, T_ATAN - 0.2, da)
            # the trig symbols around it, waved away
            words = ["sin", "cos", "tan", "sec²", "cot", "cos²", "csc", "sin²"]
            for i, w in enumerate(words):
                ang = 2 * math.pi * i / len(words) + 0.25 * t
                rx, ry = 330 + 20 * math.sin(t + i), 150 + 12 * math.cos(1.3 * t + i)
                x = 1500 + rx * math.cos(ang)
                y = 580 + ry * math.sin(ang)
                fly = smooth(clamp((t - (T_LEAVE + 0.08 * i)) / 0.9))
                x += 900 * fly; y -= 260 * fly * (1 if i % 2 else -0.4)
                wa = da * appear(t, T_TAN + 0.2 + 0.1 * i) * (1 - fly)
                if wa > 0.003:
                    c.save(); c.translate(x, y); c.rotate(220 * fly * (1 if i % 2 else -1))
                    kit.text(ctx, w, 0, 0, 44, DIM, 0.9 * wa, "c", "serif_i")
                    c.restore()
            if t > T_NOTRIG - 0.1:
                R.stamp(ctx, "NO TRIG LEFT", 1500, 800, 54, t, T_NOTRIG, YEL, da, -4.0)
    pip.draw(c, t, alpha=a)
    R.chapter_card(ctx, t, T0, C("s1") - 0.05, "4", "How fast the arc grows")
