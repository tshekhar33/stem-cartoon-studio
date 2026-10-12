"""MOON shots: MOONSYS (1 km/s, sixty times farther, inverse square, 60 x 60 = 3,600), DIVIDE (4.9 m / 3,600 =
1.4 mm: the prediction), GEOM (the orbit's own curve gives the same 1.4 mm; it never gets closer; the ball and the
Moon), FOOTNOTE (slightly oval, drifting 3.8 cm a year)."""
import math
import skia
from film_base import *
import nl, kit
from nl import paint, text, CHALK, GREY, DIMG, PIP, NOVA, VEL, ACC, FORCE, GOLD
import mograph.stickrig as R
from mograph.stickrig import Actor, P

# =================================================================================================================
# MOONSYS
E1, ER1 = (230.0, 700.0), 64.0
M1 = (1690.0, 700.0)
STEP = (M1[0] - E1[0]) / 60.0                     # one Earth radius of distance on the ruler (not the drawn radius)


def draw_MOONSYS(ctx, t):
    c = ctx.c
    # Moon's orbit arc (centre at Earth), ISS orbit close in
    rr = skia.Rect.MakeXYWH(E1[0] - (M1[0] - E1[0]), E1[1] - (M1[0] - E1[0]), 2 * (M1[0] - E1[0]), 2 * (M1[0] - E1[0]))
    pa = paint(GREY, 0.4, 2.4); pa.setPathEffect(skia.DashPathEffect.Make([10, 12], 0))
    c.drawArc(rr, -25, 50, False, pa)
    kit.earth(c, E1[0], E1[1], ER1, 1.0)
    ang = t * 1.6
    c.drawCircle(E1[0], E1[1], ER1 + 26, paint(GREY, 0.35, 1.5))
    ix, iy = E1[0] + (ER1 + 26) * math.cos(ang), E1[1] + (ER1 + 26) * math.sin(ang)
    kit.iss(c, ix, iy, 0.16, ang + math.pi / 2)
    kit.moon(c, M1[0], M1[1] - 0.9 * (t - C("brings")), 34)
    # speeds
    sp = vis(t, C("km1") - 0.1, C("farther") + 0.3, 0.3, 0.4)
    if sp > 0:
        nl.arrow(c, M1[0], M1[1] - 50, M1[0], M1[1] - 50 - 60, VEL, sp, 5, 16)
        kit.label(c, "1 km/s", M1[0] + 60, M1[1] - 90, t, C("km1"), 32, VEL, align="l", a=sp)
        kit.label(c, "station: 7.7 km/s", E1[0] + 20, E1[1] - 130, t, C("km1") + 0.3, 28, VEL, align="l", a=sp)
        kit.label(c, "Why doesn't it fall in?", 960, 230, t, C("fallin"), 48, CHALK, "sans_sb", a=sp)
    # distance and the 60-radii ruler
    dd = appear(t, C("farther"), 0.4)
    if dd > 0:
        y = E1[1] + 140
        g = clamp((t - C("farther")) / 0.6)
        c.drawLine(E1[0], y, E1[0] + (M1[0] - E1[0]) * g, y, paint(CHALK, 0.7 * dd, 3))
        if t > C("sixty"):
            for k in range(61):
                gk = clamp((t - (C("sixty") + 0.025 * k)) / 0.15)
                if gk <= 0:
                    continue
                x = E1[0] + k * STEP
                big = k % 10 == 0
                c.drawLine(x, y - (16 if big else 8) * gk, x, y + (16 if big else 8) * gk, paint(CHALK, (0.8 if big else 0.45) * dd, 2))
                if big:
                    text(c, str(k), x, y + 46, "mono", 24, GREY, dd * gk, "c")
            kit.label(c, "60 x farther from Earth's centre than you", 960, y + 110, t, C("sixty") + 0.4, 34, CHALK, a=dd)
            kit.label(c, "you: 1", E1[0] + STEP, y - 34, t, C("sixty") + 0.2, 24, PIP, a=dd)
    # inverse square (top band)
    iq = vis(t, C("guess") - 0.1, 1e9, 0.3, 0.3)
    if iq > 0:
        sx, sy = 420.0, 330.0
        c.drawCircle(sx, sy, 10, paint(FORCE, iq))
        kit.label(c, "Newton's guess:", sx - 20, sy - 120, t, C("guess"), 30, GOLD, align="l", a=iq)
        for k, (d, n) in enumerate(((1, 1), (2, 2), (3, 3))):
            gk = clamp((t - (C("square") + 0.5 * k)) / 0.4)
            if gk <= 0:
                continue
            x = sx + 150 * d
            half = 26 * d
            for a_ in (-1, 1):
                kit.dashed(c, [(sx, sy), (x, sy + a_ * half)], FORCE, 0.4 * iq * gk, 1.5)
            cell = 2 * half / n
            for i in range(n):
                for j in range(n):
                    c.drawRect(skia.Rect.MakeXYWH(x - 6, sy - half + j * cell, 12, cell), paint(FORCE, 0.12 * iq * gk))
            c.drawRect(skia.Rect.MakeXYWH(x - 6, sy - half, 12, 2 * half), paint(FORCE, 0.8 * iq * gk, 2))
            lab = ["1", "1/4", "1/9"][k]
            text(c, lab, x, sy + half + 40, "mono", 28, FORCE, iq * gk, "c")
        kit.label(c, "weaker with the square of the distance", 760, sy + 140, t, C("square") + 1.3, 30, FORCE, a=iq)
    # 60 x 60 = 3,600
    eq = vis(t, C("sixtyx") - 0.1, 1e9, 0.3, 0.3)
    if eq > 0:
        x0 = 1260.0
        kit.label(c, "60 x farther", x0 + 140, 250, t, C("sixtyx"), 40, CHALK, "sans_sb", a=eq)
        kit.label(c, "60 x 60", x0 + 140, 320, t, C("sixsix"), 48, CHALK, "sans_b", a=eq)
        kit.label(c, "= 3,600 x weaker", x0 + 140, 400, t, C("x3600"), 48, GOLD, "sans_b", a=eq)


# =================================================================================================================
# DIVIDE
GY = 900.0
dp = Actor("pip", PIP, H=280, gy=GY, x=260)
dp.key(0.0, R.STAND, x=260)
dp.key(C("ground5") + 0.2, R.POINT_UP, ease=R.SOFT, hold=2.2)
dp.key(C("divide"), R.STAND)
POLE = (420.0, GY - 5 * 76.0)                     # 5 m pole at 76 px/m
T_DROP = C("ground5") + 0.9


def draw_DIVIDE(ctx, t):
    c = ctx.c
    nl.floor_line(c, GY)
    # 5 m pole and a ball falling for one second
    pl = vis(t, C("ground5") - 0.3, 1e9, 0.3, 0.3)
    c.drawLine(POLE[0], POLE[1], POLE[0], GY, paint(CHALK, 0.6 * pl, 4))
    for k in range(6):
        y = GY - k * 76
        c.drawLine(POLE[0] - 10, y, POLE[0] + 10, y, paint(CHALK, 0.6 * pl, 2))
        text(c, f"{k} m", POLE[0] - 18, y + 8, "mono", 22, GREY, pl, "r")
    tau = clamp((t - T_DROP) / 2.0, 0.0, 1.0)            # half speed
    yb = POLE[1] + 0.5 * G_ACC * tau * tau * 76 - 6
    kit.lettered_ball(c, POLE[0] + 40, min(GY - 14, yb), 14, "", kit.BALL_A, pl)
    kit.stopwatch(c, 640, 360, 56, tau, pl, f"{tau:.1f} s", full=1.0)
    if t > T_DROP + 2.0:
        kit.label(c, "about 5 m in the first second", 640, 520, t, T_DROP + 2.0, 30, kit.BALL_A, a=pl)
    dp.draw(c, t)
    # 4.9 m / 3,600 = 1.4 mm
    dv = vis(t, C("divide") - 0.1, 1e9, 0.3, 0.3)
    if dv > 0:
        x0 = 980.0
        kit.label(c, "4.9 m", x0, 330, t, C("divide"), 64, kit.BALL_A, "sans_b", "l", a=dv)
        kit.label(c, "/ 3,600", x0 + 210, 330, t, C("divide") + 0.6, 64, GOLD, "sans_b", "l", a=dv)
        kit.label(c, "= 1.4 mm", x0 + 500, 330, t, C("mm14"), 64, GOLD, "sans_b", "l", a=dv)
    # the Moon's predicted fall below its straight line
    mn = vis(t, C("sopull") - 0.2, 1e9, 0.3, 0.3)
    if mn > 0:
        mx, my = 1180.0, 620.0
        kit.moon(c, mx, my, 54, mn)
        g = clamp((t - C("below")) / 0.8)
        kit.dashed(c, [(mx + 60, my), (mx + 60 + 520 * g, my)], CHALK, mn * 0.8, 3)
        kit.label(c, "straight line", mx + 360, my - 22, t, C("below"), 26, GREY, a=mn)
        pa = paint(GREY, 0.5 * mn, 2.4); pa.setPathEffect(skia.DashPathEffect.Make([8, 10], 0))
        rr = skia.Rect.MakeXYWH(mx - 1600, my, 3200, 3200)
        c.drawArc(rr, 262, 22, False, pa)
        if t > C("mm14"):
            def inner(cc):
                cc.drawLine(-120, -40, 120, -40, paint(CHALK, 0.8, 3))
                cc.drawLine(-120, 40, 120, 40, paint(GREY, 0.8, 3))
                kit.dim_v(cc, 60, -40, 40, "", GOLD, 1.0, 1, 24, 1.0, 12)
                text(cc, "1.4 mm", 0, 110, "sans_b", 34, GOLD, 1.0, "c")
            kit.lens(c, mx + 520, my + 200, 130, inner, None, mn * appear(t, C("mm14"), 0.3), src=(mx + 560, my + 6))
        kit.pill(c, "PREDICTION", mx + 120, my + 240, t, C("prediction"), 34, GOLD, a=mn)


# =================================================================================================================
# GEOM
OC = (300.0, 2600.0)                               # orbit centre (off screen, below left)
ORR = math.dist(OC, (1000.0, 520.0))
A_M = math.atan2(520.0 - OC[1], 1000.0 - OC[0])


def on_orbit(a):
    return (OC[0] + ORR * math.cos(a), OC[1] + ORR * math.sin(a))


def draw_GEOM(ctx, t):
    c = ctx.c
    rr = skia.Rect.MakeXYWH(OC[0] - ORR, OC[1] - ORR, 2 * ORR, 2 * ORR)
    glow = vis(t, C("holds") - 0.1, 1e9, 0.4, 0.3)
    c.drawArc(rr, -110, 70, False, paint(GOLD if glow > 0.5 else GREY, 0.5 + 0.4 * glow, 3 + 2 * glow))
    # stepping: straight line, fall, back on the circle (exaggerated steps), from "each second"
    st = vis(t, C("each") - 0.1, C("thepull") + 0.2, 0.3, 0.4)
    a_m = A_M - 0.002 * max(0.0, C("each") - t)              # the Moon drifts along its orbit until the stepping starts
    if st > 0:
        da = 0.075
        nsteps = int(clamp((t - C("each")) / 1.2, 0, 6))
        frac_ = clamp((t - C("each")) / 1.2 - nsteps)
        for k in range(nsteps + 1):
            a0 = A_M + da * k
            p0 = on_orbit(a0)
            tx, ty = -math.sin(a0), math.cos(a0)
            L = ORR * math.tan(da)
            pt = (p0[0] + tx * L, p0[1] + ty * L)
            u = 1.0 if k < nsteps else frac_
            kit.dashed(c, [p0, (lerp(p0[0], pt[0], min(1, u * 2)), lerp(p0[1], pt[1], min(1, u * 2)))], CHALK, 0.85 * st, 4)
            if u > 0.5:
                p1 = on_orbit(a0 + da)
                g = clamp((u - 0.5) * 2)
                nl.arrow(c, pt[0], pt[1], lerp(pt[0], p1[0], g), lerp(pt[1], p1[1], g), FORCE, st, 5, 16, 1.0)
        a_m = A_M + da * (nsteps + (clamp(frac_ * 2 - 1) if frac_ > 0.5 else 0))
    mx, my = on_orbit(a_m)
    kit.moon(c, mx, my, 48)
    # one kilometre and the tangent, magnified
    ln = vis(t, C("moves1") - 0.1, C("gravfall") + 0.3, 0.3, 0.4)
    if ln > 0:
        def inner(cc):
            R0 = 900.0
            cc.save(); cc.translate(-160, -60)
            pa = paint(VEL, 0.9, 3)
            arc = skia.Path(); arc.moveTo(0, 0)
            for k in range(1, 31):
                ang = 0.36 * k / 30
                arc.lineTo(R0 * math.sin(ang), R0 * (1 - math.cos(ang)))
            cc.drawPath(arc, pa)
            g = clamp((t - C("line1")) / 0.6)
            Lt = R0 * math.sin(0.36)
            cc.drawLine(0, 0, Lt * g, 0, paint(CHALK, 0.9, 3))
            if t > C("abovecurve"):
                gy_ = R0 * (1 - math.cos(0.36))
                kit.dim_v(cc, Lt + 18, 0, gy_, "", GOLD, 1.0, 1, 22, clamp((t - C("abovecurve")) / 0.4), 10)
            cc.restore()
        kit.lens(c, 1450, 420, 220, inner, None, ln, src=(mx + 10, my))
        kit.label(c, "1 km along the orbit", 1450, 180, t, C("moves1") + 0.2, 32, VEL, a=ln)
        kit.label(c, "straight line, 1 km", 1450, 690, t, C("line1"), 30, CHALK, a=ln)
        kit.label(c, "1.4 mm above the curve", 1450, 740, t, C("abovecurve"), 34, GOLD, "sans_b", a=ln)
    # the two numbers agree
    tw = vis(t, C("gravfall") - 0.1, C("notcloser") + 0.4, 0.3, 0.4)
    if tw > 0:
        for k, (lab, rgb, t0) in enumerate((("gravity predicts", FORCE, C("gravfall")), ("the orbit's curve", VEL, C("realcurve")))):
            x = 640 + k * 640
            sc, al = kit.pop(t, t0)
            if al <= 0:
                continue
            rr2 = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 230, 150, 460, 200), 18, 18)
            c.drawRRect(rr2, paint(nl.hx("#1A2140"), 0.95 * tw * al)); c.drawRRect(rr2, paint(rgb, 0.8 * tw * al, 3))
            text(c, lab, x, 210, "sans_sb", 32, rgb, tw * al, "c")
            text(c, "1.4 mm", x, 300, "sans_b", 64, CHALK, tw * al, "c")
        if t > C("same14"):
            text(c, "=", 960, 285, "sans_b", 80, GOLD, tw * appear(t, C("same14"), 0.2), "c")
            kit.check(c, 960, 400, 54, GOLD, tw, clamp((t - C("same14") - 0.2) / 0.4))
    # it doesn't get closer
    nc = vis(t, C("notcloser") - 0.1, C("each") + 0.4, 0.3, 0.4)
    if nc > 0:
        kit.label(c, "same distance, every second", 1300, 260, t, C("notcloser") + 0.2, 36, CHALK, a=nc)
    kit.label(c, "falls 1.4 mm, curves away 1.4 mm", 1300, 260, t, C("curvesaway"), 34, CHALK,
              a=vis(t, C("curvesaway"), C("thepull"), 0.2, 0.4))
    # the ball off the table and the Moon: the same pull, 3,600 times weaker
    bp = vis(t, C("thepull") - 0.1, 1e9, 0.3, 0.3)
    if bp > 0:
        bx, by = 260.0, 860.0
        kit.bench(c, bx - 90, bx + 40, by - 120, by, bp)
        tau = ((t - C("thepull")) % 1.6) / 1.6 * 0.42
        kit.lettered_ball(c, bx + 60, by - 120 - 14 + 0.5 * G_ACC * tau * tau * 150, 12, "", kit.BALL_A, bp)
        c.drawLine(bx - 140, by, bx + 220, by, paint(CHALK, 0.5 * bp, 2))
        g = clamp((t - C("weaker")) / 0.8)
        if g > 0:
            pth = skia.Path(); pth.moveTo(bx + 120, by - 200); pth.quadTo(560, 300, mx - 70, my + 40)
            pm = skia.PathMeasure(pth, False); L = pm.getLength()
            seg = skia.Path(); pm.getSegment(0, L * g, seg, True)
            pp = paint(GOLD, 0.8 * bp, 3); pp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
            c.drawPath(seg, pp)
            kit.label(c, "same pull, 3,600 x weaker", 610, 470, t, C("weaker"), 34, GOLD, a=bp)
        kit.label(c, "holds the Moon on its path", 1300, 900, t, C("holds"), 38, GOLD, "sans_b", a=bp)


# =================================================================================================================
# FOOTNOTE
def draw_FOOTNOTE(ctx, t):
    c = ctx.c
    a = vis(t, C("footnote") - 0.3, 1e9, 0.3, 0.3)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(260, 170, 1400, 740), 26, 26)
    c.drawRRect(rr, paint(nl.hx("#141A30"), 0.95 * a)); c.drawRRect(rr, paint(GREY, 0.6 * a, 2.5))
    kit.eyebrow(c, "an honest footnote", 320, 240, a, size=26, rgb=GOLD)
    cx, cy = 720.0, 560.0
    # circle vs (exaggerated) ellipse
    ov = appear(t, C("oval"), 0.4)
    c.drawCircle(cx, cy, 230, paint(GREY, 0.5 * a, 2))
    if ov > 0:
        e = 0.25 * ov
        rx, ry = 250, 250 * math.sqrt(1 - e * e)
        c.drawOval(skia.Rect.MakeXYWH(cx - rx + 250 * e * 0.5, cy - ry, 2 * rx, 2 * ry), paint(VEL, 0.9 * a, 3))
        text(c, "slightly oval (shown exaggerated)", cx, cy + 320, "sans_sb", 30, VEL, a * ov, "c")
    kit.earth(c, cx, cy, 40, a)
    kit.moon(c, cx + 250 + 250 * 0.125 * ov, cy, 20, a)
    dr = appear(t, C("drift"), 0.4)
    if dr > 0:
        x0 = cx + 300
        nl.arrow(c, x0, cy, x0 + 120 * dr, cy, GOLD, a, 5, 16)
        text(c, "about 4 cm farther each year", 1240, cy - 40, "sans_sb", 34, GOLD, a * dr, "c")
        text(c, "(about 3.8 cm)", 1240, cy + 6, "sans_m", 28, GREY, a * dr, "c")
    ne = appear(t, C("neither"), 0.3)
    if ne > 0:
        text(c, "1.4 mm per second: unchanged", 1240, cy + 160, "sans_b", 38, CHALK, a * ne, "c")
        kit.check(c, 1240, cy + 230, 44, ACC, a, clamp((t - C("neither") - 0.3) / 0.4))
