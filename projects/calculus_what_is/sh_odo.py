"""ODOMETER (3:09-4:34): the speed graph, the rectangle, Pip laying strips (300 / 500, 360 / 440, 396 / 404 -> 400),
the agreement with the distance curve, the integral and Leibniz's tall S, the triangle that cracks, and the whole
wobbly run to the next station: 2 km."""
import math
import random

import skia

from film_base import *
import kit
from kit import paint, text, runs, card, underline, CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE, NAVY, NAVY_D, PIP
from mograph.stickrig3 import Actor3, POSES
import sh_zoom

OX, OY, PW, PH = 250.0, 900.0, 1080.0, 600.0


def plot_at(t):
    k = smoother(clamp((t - C("run") + 0.1) / 1.6))
    return kit.Plot(OX, OY, PW, PH, lerp(50.0, 150.0, k), 25.0), k


def v_line(t):
    return t / 2.0


def v_run(t, w=1.0):
    """the whole run: up 40 s, cruise 60 s, brake 40 s, plus zero-mean wobbles (tools/verify_math.py)"""
    if t < 0 or t > 140:
        return 0.0
    b = t / 2 if t <= 40 else (20.0 if t <= 100 else (140 - t) / 2)
    x = 0.5 * math.sin(2 * math.pi * 9 * t / 140)
    if 40 < t < 100:
        x += 0.6 * math.sin(2 * math.pi * 3 * (t - 40) / 60)
    return b + w * x


def left_sum(f, a, b, n):
    dx = (b - a) / n
    return sum(f(a + k * dx) for k in range(n)) * dx


# ---------------------------------------------------------------------------------------------- Pip lays the strips
P0, _ = plot_at(0.0)
pip_o = Actor3(H=150.0, x=120.0, ground=OY, face=1.0, color=PIP, cap=True)
pip_o.key(C("i1") - 1.0, POSES["stand"])
T_W4 = C("four") + 0.6
t_end4 = pip_o.walk(T_W4, P0.X(40) + 30, pace="walk")
pip_o.key(t_end4 + 0.25, POSES["hands_hips"], hold=1.0)
pip_o.key(C("o500") - 0.2, POSES["stand"])
t_back = pip_o.walk(C("ten") - 0.3, 120.0, pace="brisk")
pip_o.key(t_back + 0.2, POSES["stand"])
pip_o.key(C("hundred") + 0.4, POSES["look_up"], hold=2.0)
pip_o.key(C("f400") + 0.3, POSES["point"], hold=1.2)
pip_o.key(C("f400") + 2.0, POSES["stand"])
T_WR = C("strips2") - 1.0
P_run = kit.Plot(OX, OY, PW, PH, 150.0, 25.0)
t_station = pip_o.walk(T_WR, P_run.X(140) + 40, pace="brisk")
pip_o.key(t_station + 0.3, POSES["wave_a"], hold=0.2)
pip_o.key(t_station + 0.7, POSES["wave_b"])
pip_o.key(t_station + 1.1, POSES["wave_a"])
pip_o.key(t_station + 1.6, POSES["stand"])
pip_o.look(C("hundred"), C("f400") + 1.0, (900.0, 700.0))
pip_o.bake(t_end=C("f1") + 1)


def pip_x(t):
    return pip_o.root(t)[0]


def rise_k(t, x_px, t0, t1):
    """a strip rises when Pip's pelvis passes its centre (between t0 and t1)"""
    if t < t0:
        return 0.0
    # find the passing time once (cached)
    key = (round(x_px, 1), t0)
    if key not in _PASS:
        tp = t1
        for i in range(int((t1 - t0) * 60) + 1):
            tt = t0 + i / 60.0
            if (pip_x(tt) - x_px) * (1 if pip_x(t1) > pip_x(t0) else -1) >= 0:
                tp = tt
                break
        _PASS[key] = tp
    return smoother(clamp((t - _PASS[key]) / 0.35))


_PASS = {}


def stair(ctx, P, f, n, side, t, t0, t1, rgb, a, fill=True, edge_a=0.7, by_pip=True, ripple=None):
    """n strips on [0, 40]. by_pip: each rises as Pip passes; ripple=(start, dur) rises in sequence instead."""
    if a <= 0.003:
        return
    c = ctx.c
    w = 40.0 / n
    for k in range(n):
        xa = k * w
        h = f(xa if side == "left" else xa + w)
        if by_pip:
            u = rise_k(t, P.X(xa + w / 2), t0, t1)
        else:
            s0, d = ripple
            u = smoother(clamp((t - s0 - d * k / n) / 0.3))
        if u <= 0:
            continue
        r = skia.Rect.MakeLTRB(P.X(xa), P.Y(h * u), P.X(xa + w), P.oy)
        if fill:
            c.drawRect(r, paint(rgb, 0.55 * a))
            if n <= 60:
                c.drawRect(r, paint(CREAM, 0.45 * a, 1.5 if n < 30 else 1.0))
        else:
            c.drawRect(r, paint(rgb, edge_a * a, 3 if n < 30 else 1.2))


def draw_axes(ctx, t, P, a):
    k = smoother(clamp((t - C("turn") - 0.2) / 1.2))
    xt = range(0, 51, 10) if P.xmax < 60 else range(0, 141, 20)
    P.axes(ctx, a, "", "", xticks=xt, yticks=(0, 10, 20), grow=k)
    text(ctx, "time (s)", OX + PW + 30, OY + 80, 30, CREAM, a * k, "r", "disp_sb")
    text(ctx, "speed (m/s)", OX + 20, OY - PH - 26, 30, CREAM, a * k, "l", "disp_sb")


def draw_ODO(ctx, t):
    c = ctx.c
    P, kr = plot_at(t)
    draw_axes(ctx, t, P, 1.0)
    # ---- i2: fixed speed, a rectangle
    v0 = 12.0
    fa = vis(t, C("i2") + 0.3, C("climbs") + 1.2, 0.4, 0.5)
    tilt = smoother(clamp((t - C("climbs")) / 1.2))
    if t > C("i2") + 0.3 and t < C("four") + 1:
        f = lambda x: lerp(v0, x / 2.0, tilt)
        dr = smoother(clamp((t - C("i2") - 0.3) / 0.9))
        P.curve(ctx, f, 0, 40 * dr, CREAM, 1.0, 5, 0.3)
        ra = vis(t, C("rect") - 0.1, C("climbs") - 0.1, 0.4, 0.5)
        if ra > 0:
            u = smoother(clamp((t - C("rect") + 0.1) / 0.8))
            c.drawRect(skia.Rect.MakeLTRB(P.X(0), P.Y(v0), P.X(40 * u), P.oy), paint(GREEN, 0.5 * ra))
            text(ctx, "height = speed", P.X(1.2), P.Y(v0) + 40, 28, CREAM, ra, "l", "disp_sb")
            kit.dashed(c, P.X(0), P.oy + 54, P.X(40), P.oy + 54, CREAM, 0.6 * ra, 2)
            text(ctx, "width = time", P.X(20), P.oy + 84, 26, CREAM, ra, "c", "disp_m")
            kit.label(ctx, "area = distance", P.X(20), P.Y(v0 / 2) + 14, t, C.word_time("i2", "area"), 44, CREAM,
                      "disp_sb", "c", ra)
        kit.label(ctx, "speed × time", 1640, 420, t, C.word_time("i2", "one") - 0.1, 44, CREAM, "disp_sb", "c",
                  vis(t, C("i2") + 1.5, C("climbs") - 0.2, 0.3, 0.4))
        if tilt > 0:
            P.dot(ctx, 40, 20 * tilt + v0 * (1 - tilt), YELLOW, tilt, 8, 0.5)
            kit.label(ctx, "20 m/s at 40 s", P.X(40) - 20, P.Y(20) - 30, t, C.word_time("i3", "twenty"), 30, YELLOW,
                      "disp_sb", "r", vis(t, C("climbs"), C("four") + 0.6, 0.3, 0.4))
    # ---- i4-i9: the strips
    sa = vis(t, C("four") - 0.2, C("integral") + 0.6, 0.3, 0.6)
    if sa > 0 and kr < 0.999:
        a = sa * (1 - kr)
        # dividers
        if t < C("ten"):
            da = smooth(clamp((t - C("four")) / 0.4))
            for k in range(1, 4):
                kit.dashed(c, P.X(10 * k), P.oy, P.X(10 * k), P.Y(22), CREAM, 0.35 * da * a, 1.6, 6, 8)
        g4 = 1 - smooth(clamp((t - C("ten") + 0.1) / 0.4))
        stair(ctx, P, v_line, 4, "left", t, T_W4, t_end4, GREEN, a * g4)
        if t > C("o500") - 0.1:
            ua = smooth(clamp((t - C("o500") + 0.1) / 0.5))
            stair(ctx, P, v_line, 4, "right", t, 0, 0, CORAL, a * g4 * ua, fill=False, by_pip=False,
                  ripple=(C("o500") - 0.1, 0.5))
        g10 = smooth(clamp((t - C("ten")) / 0.3)) * (1 - smooth(clamp((t - C("hundred") + 0.05) / 0.4)))
        if g10 > 0:
            stair(ctx, P, v_line, 10, "left", t, 0, 0, GREEN, a * g10, by_pip=False, ripple=(C("ten"), 0.9))
            stair(ctx, P, v_line, 10, "right", t, 0, 0, CORAL, a * g10, fill=False, by_pip=False,
                  ripple=(C("ten") + 0.4, 0.9))
        g100 = smooth(clamp((t - C("hundred")) / 0.3))
        melt = smooth(clamp((t - C("integral") + 0.2) / 1.0))
        if g100 > 0:
            stair(ctx, P, v_line, 100, "left", t, 0, 0, GREEN, a * g100 * (1 - melt), by_pip=False,
                  ripple=(C("hundred"), 0.9))
            stair(ctx, P, v_line, 100, "right", t, 0, 0, CORAL, a * g100 * (1 - melt) * 0.8, fill=False, by_pip=False,
                  ripple=(C("hundred") + 0.3, 0.9))
        # the true line, glowing once it is trapped
        tg = smooth(clamp((t - C("trapped")) / 0.4))
        P.curve(ctx, v_line, 0, 40, YELLOW if tg > 0.5 else CREAM, a, 5, 0.25 + 0.5 * tg)
    # smooth area (integral), the triangle, the whole run
    ia = smooth(clamp((t - C("integral") + 0.2) / 1.0))
    if ia > 0:
        if kr < 0.999:
            P.area(ctx, v_line, 0, 40, GREEN, 0.5 * ia * (1 - kr))
            P.curve(ctx, v_line, 0, 40, CREAM, ia * (1 - kr), 5, 0.3)
    tri = vis(t, C("triangle") - 0.1, C("notri") + 1.4, 0.3, 0.2)
    if tri > 0:
        pts = [P.P(0, 0), P.P(40, 0), P.P(40, 20)]
        crack = clamp((t - C("notri")) / 1.2)
        for i in range(3):
            p0, p1 = pts[i], pts[(i + 1) % 3]
            dy = 900 * crack ** 2 * (0.7 + 0.3 * i)
            rot = (i - 1) * 25 * crack
            c.save()
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            c.translate(mx, my + dy); c.rotate(rot); c.translate(-mx, -my)
            kit.dashed(c, *p0, *p1, CREAM, 0.95 * tri * (1 - crack), 4, 14, 8)
            c.restore()
        kit.label(ctx, "½ × 40 s × 20 m/s = 400 m", P.X(10), P.Y(17), t, C("triangle") + 0.3, 34, CREAM, "disp_sb", "l",
                  tri * (1 - crack))
    # i12-i13: the whole run
    if kr > 0:
        wob = smoother(clamp((t - C("wob") + 0.1) / 0.9))
        f = lambda x: v_run(x, wob)
        dr = smoother(clamp((t - C("run") - 0.3) / 2.6))
        sweep = [(C("strips2"), 5), (C("strips2") + 0.75, 9), (C("strips2") + 1.5, 12),
                 (C("strips2") + 2.25, 50), (C("strips2") + 3.0, 200)]
        n_now, tot = None, None
        for ts, n in sweep:
            if t >= ts:
                n_now = n
        area_k = smooth(clamp((t - C("km2") + 0.6) / 0.6))
        if n_now:
            dx = 140.0 / n_now
            for k in range(n_now):
                xa = k * dx
                r = skia.Rect.MakeLTRB(P.X(xa), P.Y(f(xa)), P.X(xa + dx), P.oy)
                c.drawRect(r, paint(GREEN, 0.5 * kr * (1 - area_k)))
                if n_now <= 60:
                    c.drawRect(r, paint(CREAM, 0.4 * kr * (1 - area_k), 1.2))
            tot = left_sum(f, 0, 140, n_now)
        if area_k > 0:
            P.area(ctx, f, 0, 140, GREEN, 0.5 * area_k, 600)
        P.curve(ctx, f, 0, 140 * dr, CREAM, kr, 4.5, 0.3, 700)
        for word, x in (("up", 20), ("cruise", 70), ("brake", 120)):
            wt_ = C.word_time("i12", word)
            kit.label(ctx, {"up": "speed up", "cruise": "cruise", "brake": "brake"}[word], P.X(x), P.Y(22.6), t, wt_,
                      30, CREAM, "disp_sb", "c", kr * (1 - smooth(clamp((t - C("strips2") + 0.3) / 0.4))))
        if tot is not None:
            text(ctx, "total", 1640, 400, 30, CREAM, 0.7, "c", "disp_m")
            text(ctx, f"{tot:,.0f} m", 1640, 470, 60, GREEN, 1.0 - area_k, "c", "disp_sb")
            text(ctx, f"{n_now} strips", 1640, 520, 26, CREAM, 0.6 * (1 - area_k), "c", "disp_m")
        ka = smooth(clamp((t - C("km2")) / 0.4))
        if ka > 0:
            runs(ctx, [("2 km", YELLOW, "disp_sb")], 1640, 490, 96, ka, "c", glow=0.4)
            underline(ctx, 1550, 1730, 512, ka)
            text(ctx, "between the stations", 1640, 560, 28, CREAM, ka, "c", "disp_m")
            sx = P.X(140)
            c.drawLine(sx + 20, P.oy, sx + 20, P.oy - 190, paint(CREAM, 0.85 * ka, 4))
            r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(sx - 70, P.oy - 260, 180, 70), 10, 10)
            c.drawRRect(r, paint(CREAM, 0.95 * ka))
            text(ctx, "STATION", sx + 20, P.oy - 214, 30, NAVY, ka, "c", "disp_b")
    # ---- the strip table
    ta = vis(t, C("u300") - 0.3, C("integral") - 0.2, 0.3, 0.5)
    if ta > 0:
        card(ctx, 1400, 300, 480, 470, ta)
        text(ctx, "strips", 1450, 362, 26, CREAM, 0.7 * ta, "l", "disp_m")
        text(ctx, "low", 1690, 362, 26, GREEN, 0.9 * ta, "c", "disp_m")
        text(ctx, "high", 1820, 362, 26, CORAL, 0.9 * ta, "c", "disp_m")
        c.drawLine(1424, 384, 1856, 384, paint(CREAM, 0.25 * ta, 1.5))
        conv = smooth(clamp((t - C("f400") + 0.1) / 0.8))
        rows = [("4", "300", "500", C("four"), C("u300"), C("o500")),
                ("10", "360", "440", C("ten"), C.word_time("i6", "sixty"), C.word_time("i6", "forty")),
                ("100", "396", "404", C("hundred"), C.word_time("i7", "ninety-six"), C.word_time("i7", "four", 1))]
        for i, (n, lo, hi, tn_, tl, th) in enumerate(rows):
            y = 450 + 80 * i
            if t > tn_ - 0.1:
                text(ctx, n, 1450, y, 44, CREAM, ta * appear(t, max(tn_, C("u300") - 0.3)), "l", "disp_sb")
            if t > tl:
                text(ctx, lo, 1690, y, 44, GREEN, ta * appear(t, tl), "c", "disp_sb")
            if t > th:
                text(ctx, hi, 1820, y, 44, CORAL, ta * appear(t, th), "c", "disp_sb")
        tl_a = vis(t, C("u300"), C("ten") - 0.2, 0.3, 0.4)
        text(ctx, "too little", 1690, 650, 28, GREEN, ta * tl_a, "c", "disp_sb")
        th_a = vis(t, C("o500"), C("ten") - 0.2, 0.3, 0.4)
        text(ctx, "too much", 1820, 650, 28, CORAL, ta * th_a, "c", "disp_sb")
        if conv > 0:
            runs(ctx, [("→ ", YELLOW, "disp_sb"), ("400 m", YELLOW, "disp_sb")], 1755, 722, 54, ta * conv, "c", glow=0.3)
            underline(ctx, 1700, 1840, 740, ta * conv)
    # ---- i9: the distance curve agrees
    ga = vis(t, C("agree") - 0.4, C("integral") - 0.1, 0.4, 0.5)
    if ga > 0:
        PS = kit.Plot(620, 400, 380, 230, 50, 625)
        card(ctx, 560, 100, 480, 360, ga)
        PS.axes(ctx, ga, "", "", xticks=(0, 40), yticks=(0, 400))
        PS.curve(ctx, sh_zoom.s, 0, 50, CREAM, ga, 3.5, 0.2)
        x40, y40 = PS.P(40, 400)
        kit.dashed(c, PS.ox, y40, x40, y40, YELLOW, 0.8 * ga, 2)
        kit.dashed(c, x40, PS.oy, x40, y40, YELLOW, 0.8 * ga, 2)
        PS.dot(ctx, 40, 400, YELLOW, ga, 7, 0.5)
        text(ctx, "distance curve", 800, 148, 26, CREAM, 0.8 * ga, "c", "disp_m")
        lk = smooth(clamp((t - C("agree") - 0.4) / 0.8))
        if lk > 0:
            kit.dashed(c, x40 + 12, y40, lerp(x40 + 12, 1700, lk), lerp(y40, 700, lk), YELLOW, 0.7 * ga, 2.5)
    # ---- i10: the integral and the tall S
    ig = vis(t, C("integral") - 0.05, C("triangle") - 0.2, 0.3, 0.5)
    if ig > 0:
        kit.label(ctx, "integral", 700, 290, t, C("integral") - 0.05, 84, GREEN, "disp_sb", "c", ig, glow=0.35)
        ts = C("talls")
        if t > ts - 0.4:
            st = smoother(clamp((t - ts) / 0.9))
            sa_ = ig * smooth(clamp((t - ts + 0.4) / 0.3))
            text(ctx, "sum", 1060, 300, 44, CREAM, sa_ * (1 - 0.6 * st), "l", "disp_m")
            c.save(); c.translate(1000, 290); c.scale(1.0 - 0.35 * st, 1.0 + 1.7 * st); c.translate(-1000, -290)
            text(ctx, "S", 1000, 306, 64, YELLOW, sa_ * (1 - st), "c", "serif_i")
            c.restore()
            if st > 0:
                text(ctx, "∫", 1000, 352, 190, YELLOW, sa_ * st, "c", "math_r", glow=0.3)
                kit.label(ctx, "S for sum", 1070, 360, t, ts + 0.9, 30, YELLOW, "disp_m", "l", ig)
    # ---- the HUD
    ha = vis(t, C("i1") + 1.0, C("f1") - 0.2, 0.4, 0.4)
    if ha > 0:
        run_kmh = 3.6 * v_run(clamp(pip_x(t) - OX, 0, PW) / PW * 150)
        kit.speed_dial(ctx, 1520, 150, 82, lerp(72.0, run_kmh, kr), ha)
        oa = smooth(clamp((t - C("howfar") + 0.1) / 0.4)) * ha
        known = smooth(clamp((t - C.word_time("i9", "odometer") + 0.1) / 0.4))
        m = 400.0
        if kr > 0 and t > C("strips2"):
            m = 2000.0 * smooth(clamp((t - C("strips2")) / 3.6)) + 400.0 * (1 - smooth(clamp((t - C("strips2")) / 3.6)))
        kit.odo_dial(ctx, 1760, 150, 82, m, oa, label_txt="odometer", blank=known < 0.5)
        if known > 0 and t < C("integral"):
            kit.glow_ring(ctx, 1760, 150, 82, GREEN, vis(t, C.word_time("i9", "odometer"), C("integral") - 0.2, 0.2, 0.6))
    pip_o.draw(c, t)
