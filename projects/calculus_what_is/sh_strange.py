"""STRANGE (0:42-1:19): Zeno's frozen arrow in a line-drawn stoa, two thousand years of nothing, Newton and Leibniz
at two lamp-lit desks across the Channel, and the trick: never stand on the instant, walk up to it."""
import math
import random

import skia

from film_base import *
import kit
from kit import paint, text, card, CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE, NAVY, NAVY_D, SEPIA, PIP, hx
from mograph.stickrig3 import Actor3, POSES, P
import sh_hook

ZENO_C = hx("#9AA9C0")
CLOAK = hx("#6E7F99")
GY = 860.0


# ================================================================================================================
# STOA
zeno = Actor3(H=250.0, x=430.0, ground=GY, face=1.0, color=ZENO_C, cap=False, seed=3.1)
zeno.key(C("z1") - 1.0, POSES["stand"])
AIM = P(sN=86, eN=4, sF=84, eF=118, head=-3, lean=-2)
T_AIM = C("zeno") + 0.35
T_REL = C.word_time("z2", "arrow") - 0.02
T_FRZ = C.word_time("z2", "flight") + 0.05
zeno.key(T_AIM, AIM, hold=T_REL - T_AIM)
zeno.key(T_REL + 0.35, P(sN=80, eN=4, sF=40, eF=30, head=-3, lean=-1), hold=0.6)
zeno.key(T_FRZ + 1.6, POSES["stand"])
zeno.key(C("when") + 0.2, POSES["shrug"], hold=0.8)
zeno.turn(C("when") + 0.9, -1.0)
zeno.key(C("when") + 1.6, POSES["stand"])
zeno.bake(t_end=C("z4"))

BOW_R = 92.0


def bow_hand(t):
    return zeno.hand(t, "N")


def draw_k(t):
    """how far the string is drawn (0..1)"""
    return smooth(clamp((t - T_AIM) / 0.6)) * (1.0 - clamp((t - T_REL) / 0.05))


ARROW_L = 130.0
FRZ_PT = (1180.0, 600.0)


def arrow_pos(t):
    """(tail_x, y, angle) of the arrow."""
    hx_, hy_ = bow_hand(t)
    if t < T_REL:
        d = draw_k(t)
        return hx_ - 80 * d - 30, hy_, 0.0
    u = clamp((t - T_REL) / (T_FRZ - T_REL))
    x0, y0 = bow_hand(T_REL)[0] - 30, bow_hand(T_REL)[1]
    x = lerp(x0, FRZ_PT[0] - ARROW_L / 2, u)
    y = lerp(y0, FRZ_PT[1], u) - 40 * 4 * u * (1 - u)
    ang = math.atan2(-160 * (1 - 2 * u) + (FRZ_PT[1] - y0), FRZ_PT[0] - x0) * 0.6 if u < 1 else 0.0
    return x, y, ang


def draw_arrow(c, x, y, ang, a=1.0, rgb=CREAM, L=ARROW_L):
    ca, sa = math.cos(ang), math.sin(ang)
    hx_, hy_ = x + L * ca, y + L * sa
    c.drawLine(x, y, hx_, hy_, paint(rgb, a, 3.5))
    for s in (1, -1):
        c.drawLine(hx_, hy_, hx_ - 18 * ca + 9 * s * sa, hy_ - 18 * sa - 9 * s * ca, paint(rgb, a, 3.5))
        c.drawLine(x + 4 * ca, y + 4 * sa, x - 12 * ca + 10 * s * sa, y - 12 * sa - 10 * s * ca, paint(SEPIA, a, 3))


def draw_bow(c, t, a=1.0):
    hx_, hy_ = bow_hand(t)
    cx = hx_ - BOW_R * 0.55
    top = (cx + BOW_R * math.cos(-1.0), hy_ + BOW_R * math.sin(-1.0))
    bot = (cx + BOW_R * math.cos(1.0), hy_ + BOW_R * math.sin(1.0))
    arc = skia.Path(); arc.moveTo(*top); arc.quadTo(hx_ + 30, hy_, *bot)
    c.drawPath(arc, paint(SEPIA, a, 5))
    d = draw_k(t)
    nock = (lerp(top[0], hx_ - 110, d) if d > 0.01 else top[0], hy_)
    c.drawLine(*top, *nock, paint(CREAM, 0.7 * a, 1.6))
    c.drawLine(*nock, *bot, paint(CREAM, 0.7 * a, 1.6))
    return nock


def draw_cloak(c, J, a=1.0):
    """A plain chiton: shoulder to knee, over the torso."""
    sh, pv = J["shoulder"], J["pelvis"]
    kn = J["legs"]["N"][0]; kf = J["legs"]["F"][0]
    f = 1.0 if J["face"] >= 0 else -1.0
    p = skia.Path()
    p.moveTo(sh[0] - 14 * f, sh[1] - 4)
    p.lineTo(sh[0] + 16 * f, sh[1] + 6)
    p.quadTo(pv[0] + 28 * f, pv[1], max(kn[0], kf[0]) + 18 if f > 0 else min(kn[0], kf[0]) - 18, kn[1] + 14)
    p.lineTo(min(kn[0], kf[0]) - 16 if f > 0 else max(kn[0], kf[0]) + 16, kf[1] + 18)
    p.quadTo(pv[0] - 26 * f, pv[1] - 10, sh[0] - 14 * f, sh[1] - 4)
    p.close()
    c.drawPath(p, paint(CLOAK, a))
    c.drawPath(p, paint(SEPIA, 0.6 * a, 2))


def stoa(c, a=1.0):
    if a <= 0.003:
        return
    col = SEPIA
    for k, y in enumerate((GY, GY - 14, GY - 28)):
        c.drawLine(250 - 14 * k, y, 1670 + 14 * k, y, paint(col, 0.55 * a, 2.5))
    xs = [330 + 180 * i for i in range(8)]
    for x in xs:
        c.drawRect(skia.Rect.MakeLTRB(x - 26, 430, x + 26, GY - 28), paint(col, 0.30 * a, 2))
        for fx in (-10, 0, 10):
            c.drawLine(x + fx, 444, x + fx, GY - 40, paint(col, 0.12 * a, 1.4))
        c.drawRect(skia.Rect.MakeLTRB(x - 38, 414, x + 38, 430), paint(col, 0.40 * a, 2))
    c.drawRect(skia.Rect.MakeLTRB(270, 360, 1650, 414), paint(col, 0.42 * a, 2))
    for k in range(24):
        x = 300 + k * 57
        c.drawLine(x, 368, x, 406, paint(col, 0.15 * a, 3))
    ped = skia.Path(); ped.moveTo(250, 360); ped.lineTo(960, 228); ped.lineTo(1670, 360); ped.close()
    c.drawPath(ped, paint(col, 0.45 * a, 2.5))


def wheel_stars(ctx, t, ang, a=1.0):
    c = ctx.c
    c.save(); c.translate(960, 1500); c.rotate(math.degrees(ang)); c.translate(-960, -1500)
    for i, (x, y, r, b) in enumerate(kit._STARS):
        for dx in (0.0,):
            c.drawCircle(x + dx, y, r, paint(CREAM, a * (0.15 + 0.5 * b * (1 - y / 620))))
    for i, (x, y, r, b) in enumerate(kit._STARS[:90]):
        c.drawCircle(x * 1.4 - 300, y + 560, r, paint(CREAM, a * 0.25 * b))
    c.restore()


def year_label(t):
    u = smoother(clamp((t - C("z3") - 0.2) / 2.6))
    y = lerp(-450, 1665, u)
    yr = int(round(y))
    if yr < 0:
        return f"{-yr} BC"
    return f"AD {max(1, yr)}"


def draw_STOA(ctx, t):
    c = ctx.c
    z3 = C("z3")
    fade_world = 1.0 - 0.8 * smooth(clamp((t - z3) / 1.4))
    ang = 0.0 if t < z3 else -0.22 * smoother(clamp((t - z3) / 3.4))
    kit.sky(c, 900, 0.06, 0.0, t)
    wheel_stars(ctx, t, ang, 1.0)
    a_in = smooth(clamp((t - C("z1") - 0.4) / 1.4))
    stoa(c, a_in * fade_world)
    c.drawLine(120, GY, 1800, GY, paint(SEPIA, 0.5 * fade_world, 2))
    za = smooth(clamp((t - C("z2") - 0.2) / 0.8)) * fade_world
    if za > 0:
        with kit.layer(ctx, za):
            zeno.draw(c, t, shadow=True)
            draw_cloak(c, zeno.joints(t), 1.0)
            draw_bow(c, t, 1.0)
            # redraw the near arm over the cloak
            J = zeno.joints(t)
            elb, hand = J["arms"]["N"]
            c.drawLine(*J["shoulder"], *elb, paint(ZENO_C, 1.0, 9))
            c.drawLine(*elb, *hand, paint(ZENO_C, 1.0, 8))
            c.drawCircle(*hand, 7, paint(ZENO_C, 1.0))
    if t > T_AIM - 0.2 and za > 0:
        x, y, an = arrow_pos(t)
        draw_arrow(c, x, y, an, za)
        if t > T_FRZ:
            kit.ring(ctx, x + ARROW_L / 2, y, t, T_FRZ, YELLOW, 20, 360, 1.0, 5)
            kit.ring(ctx, x + ARROW_L / 2, y, t, C.word_time("z2", "instant"), YELLOW, 20, 220, 0.8, 4)
            hold = vis(t, T_FRZ + 0.1, C("z3") + 0.3, 0.3, 0.5)
            ctx.c.drawCircle(x + ARROW_L / 2, y, 92, paint(YELLOW, 0.55 * hold, 3))
            ctx.g.drawCircle(x + ARROW_L / 2, y, 92, paint(YELLOW, 0.35 * hold, 4))
    kit.label(ctx, "Zeno of Elea", 960, 140, t, C("zeno"), 52, CREAM, "disp_sb", "c", fade_world)
    kit.label(ctx, "Greece, about 450 BC", 960, 190, t, C("zeno") + 0.25, 30, SEPIA, "disp_m", "c", fade_world)
    # the film strip: the same arrow at every instant
    sa = vis(t, C("sits") - 0.05, z3 + 0.6, 0.3, 0.5)
    if sa > 0:
        n = 6
        for k in range(n):
            u = smooth(clamp((t - C("sits") - 0.22 * k) / 0.3))
            if u <= 0:
                continue
            x0 = 330 + k * 215
            r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, 920, 190, 104), 10, 10)
            c.drawRRect(r, paint(NAVY_D, 0.9 * sa * u)); c.drawRRect(r, paint(SEPIA, 0.6 * sa * u, 2))
            c.save(); c.translate(x0 + 95, 962); c.scale(0.34, 0.34); c.translate(-FRZ_PT[0], -FRZ_PT[1])
            draw_arrow(c, FRZ_PT[0] - ARROW_L / 2, FRZ_PT[1], 0.0, sa * u, CREAM)
            c.drawCircle(FRZ_PT[0], FRZ_PT[1], 92, paint(YELLOW, 0.6 * sa * u, 6))
            c.restore()
            text(ctx, f"instant {k + 1}", x0 + 95, 1012, 18, SEPIA, 0.8 * sa * u, "c")
        kit.label(ctx, "the same place, every instant", 960, 900, t, C.word_time("z2", "isnt"), 30, CORAL, "disp_m",
                  "c", sa)
        ta = smooth(clamp((t - C.word_time("z2", "time")) / 0.5)) * sa
        if ta > 0:
            c.drawLine(310, 1040, lerp(310, 1620, ta), 1040, paint(CREAM, 0.6 * ta, 2.5))
            text(ctx, "time", 1650, 1048, 24, CREAM, 0.8 * ta, "l")
    qa = vis(t, C.word_time("z2", "move"), z3 + 0.8, 0.25, 0.5)
    if qa > 0:
        sc, al = kit.pop(t, C.word_time("z2", "move"))
        text(ctx, "?", FRZ_PT[0] + 170, FRZ_PT[1] + 30, 140 * sc, YELLOW, qa * al, "c", "disp_sb", glow=0.4)
    # two thousand years
    ya = vis(t, z3 + 0.1, C.end("z3") + 0.5, 0.4, 0.3)
    if ya > 0:
        text(ctx, year_label(t), 960, 470, 110, CREAM, ya, "c", "disp_sb", glow=0.2)
        kit.label(ctx, "no mathematics for it yet", 960, 545, t, C("maths") - 0.4, 34, SEPIA, "disp_m", "c", ya)


# ================================================================================================================
# DESKS
NEWTON_X, LEIB_X = 360.0, 1560.0
LAND_Y = 870.0
WRITE = P(sN=52, eN=58, sF=26, eF=36, lean=12, head=16, curve=0.08)


def _writer(x, face, t_start, t_turn):
    a = Actor3(H=230.0, x=x, ground=LAND_Y, face=face, color=hx("#D9CBA8"), cap=False, seed=x * 0.01)
    a.key(C("z4") - 1.5, WRITE)
    pt = (x + 92 * face, 748.0)
    a.grip(t_start, t_turn, "N", lambda t: (pt[0] + 7 * math.sin(11 * t), pt[1] + 3 * math.sin(17 * t + 1)))
    a.turn(t_turn + 0.1, -face)
    a.key(t_turn + 0.4, POSES["hands_hips"], hold=1.6)
    a.bake(t_end=C("z5") + 1)
    return a, pt


newton, N_PT = _writer(NEWTON_X, 1.0, C("z4") - 1.0, C("argue") - 0.1)
leib, L_PT = _writer(LEIB_X, -1.0, C("leibniz") - 0.6, C("argue") + 0.15)


def desk(ctx, x, face, a, t, lamp_on):
    c = ctx.c
    top0 = (x + 40 * face, 752.0); top1 = (x + 150 * face, 738.0)
    c.drawLine(*top0, *top1, paint(SEPIA, 0.9 * a, 5))
    xm = (top0[0] + top1[0]) / 2
    c.drawLine(xm, 748, xm, LAND_Y, paint(SEPIA, 0.7 * a, 5))
    c.drawLine(xm - 34, LAND_Y, xm + 34, LAND_Y, paint(SEPIA, 0.7 * a, 4))
    lx, ly = x + 170 * face, 700.0
    c.drawLine(lx, ly + 34, lx, LAND_Y, paint(SEPIA, 0.5 * a, 3))
    c.drawCircle(lx, ly + 18, 12, paint(YELLOW, 0.9 * a * lamp_on))
    fl = 1.0 + 0.08 * math.sin(13 * t + x) + 0.05 * math.sin(29 * t)
    ctx.g.drawCircle(lx, ly + 18, 60 * fl, paint(YELLOW, 0.8 * a * lamp_on))
    c.drawCircle(lx, ly + 40, 260 * fl, paint(YELLOW, 0.05 * a * lamp_on, blur=60))


def page(ctx, cx, cy, kind, a, grow, glow):
    if a <= 0.003:
        return
    c = ctx.c
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - 170, cy - 120, 340, 240), 10, 10)
    c.drawRRect(r, paint(hx("#EDE3C8"), 0.12 * a)); c.drawRRect(r, paint(SEPIA, 0.6 * a, 2))
    P_ = kit.Plot(cx - 130, cy + 80, 250, 170, 10, 10)
    c.drawLine(P_.ox, P_.oy, P_.ox + 250, P_.oy, paint(CREAM, 0.5 * a, 2))
    c.drawLine(P_.ox, P_.oy, P_.ox, P_.oy - 170, paint(CREAM, 0.5 * a, 2))
    f = lambda x: 0.09 * x * x + 0.6
    g = smoother(clamp(grow))
    if kind == "N":
        P_.curve(ctx, f, 0, 9.6 * g, CREAM, a, 3)
        if g > 0.6:
            k = smooth(clamp((g - 0.6) / 0.4))
            kit.pline(ctx, P_, 6.0, f(6.0), 0.18 * 6.0, 6 - 3.2 * k, 6 + 3.2 * k, TEAL, a, 3)
            P_.dot(ctx, 6.0, f(6.0), TEAL, a * k, 5, 0.3)
        text(ctx, "fluxions", cx + 120, cy - 82, 26, SEPIA, a, "r", "serif_i")
    else:
        if g > 0.3:
            P_.strips(ctx, f, 0, 8, 8, "left", GREEN, 0.35 * a, CREAM, 0.4, upto=8 * smooth(clamp((g - 0.3) / 0.6)))
        P_.curve(ctx, f, 0, 9.6 * g, CREAM, a, 3)
        kit.runs(ctx, [("∫", SEPIA, "math_r"), (" y dx", SEPIA, "math_i")], cx + 120, cy - 82, 30, a, "r")
    if glow > 0:
        c.drawRRect(r, paint(YELLOW, 0.8 * glow, 3))
        ctx.g.drawRRect(r, paint(YELLOW, 0.5 * glow, 6))


def draw_DESKS(ctx, t):
    c = ctx.c
    kit.sky(c, 760, 0.10, 1.0, t)
    for side in (-1, 1):
        p = skia.Path()
        if side < 0:
            p.moveTo(-400, LAND_Y); p.lineTo(760, LAND_Y); p.quadTo(800, LAND_Y + 20, 820, H + 400); p.lineTo(-400, H + 400)
        else:
            p.moveTo(W + 400, LAND_Y); p.lineTo(1160, LAND_Y); p.quadTo(1120, LAND_Y + 20, 1100, H + 400); p.lineTo(W + 400, H + 400)
        p.close()
        c.drawPath(p, paint(hx("#14213A"), 1.0)); c.drawPath(p, paint(SEPIA, 0.5, 2))
    for k in range(5):
        y = 905 + 28 * k
        pth = skia.Path(); pth.moveTo(780, y)
        for i in range(12):
            x0 = 780 + i * 30
            pth.quadTo(x0 + 7.5, y - 6 * math.sin(t * 1.5 + k + i * 0.7), x0 + 15, y)
            pth.quadTo(x0 + 22.5, y + 6 * math.sin(t * 1.5 + k + i * 0.7), x0 + 30, y)
        c.drawPath(pth, paint(TEAL, 0.25 - 0.03 * k, 1.8))
    a = smooth(clamp((t - C("z4") + 0.3) / 0.6))
    na = smooth(clamp((t - C("newton") + 0.4) / 0.6))
    la = smooth(clamp((t - C("leibniz") + 0.4) / 0.6))
    desk(ctx, NEWTON_X, 1.0, na, t, na)
    desk(ctx, LEIB_X, -1.0, la, t, la)
    newton.draw(c, t, na)
    leib.draw(c, t, la)
    same = C.word_time("z4", "same")
    gl = vis(t, same, C("argue") - 0.2, 0.3, 0.5)
    page(ctx, 520, 470, "N", na, (t - C("newton")) / 2.8, gl)
    page(ctx, 1400, 470, "L", la, (t - C("leibniz")) / 2.2, gl)
    kit.label(ctx, "Isaac Newton", 520, 250, t, C("newton"), 40, CREAM, "disp_sb", "c")
    kit.label(ctx, "England, 1660s", 520, 292, t, C("newton") + 0.3, 26, SEPIA, "disp_m", "c")
    kit.label(ctx, "Gottfried Leibniz", 1400, 250, t, C("leibniz"), 40, CREAM, "disp_sb", "c")
    kit.label(ctx, "Paris, 1670s", 1400, 292, t, C("leibniz") + 0.3, 26, SEPIA, "disp_m", "c")
    if gl > 0:
        text(ctx, "=", 960, 500, 110, YELLOW, gl, "c", "disp_sb", glow=0.4)
        kit.label(ctx, "the same answer", 960, 580, t, same, 32, YELLOW, "disp_m", "c", gl)
    # letters flying across the sea
    ta = C("argue") - 0.15
    if t > ta:
        for k in range(7):
            t0 = ta + 0.32 * k
            u = clamp((t - t0) / 0.75)
            if u <= 0 or u >= 1:
                if u >= 1:
                    arrive = 1.0 - clamp((t - t0 - 0.75) / 0.35)
                    if arrive > 0:
                        xa = 1300 if k % 2 == 0 else 620
                        text(ctx, "!", xa, 650 - 10 * (k % 3), 70, CORAL, arrive, "c", "disp_sb", glow=0.3)
                continue
            x0, x1 = (640, 1300) if k % 2 == 0 else (1300, 640)
            x = lerp(x0, x1, smooth(u)); y = 690 - 220 * 4 * u * (1 - u)
            r = skia.Rect.MakeXYWH(x - 26, y - 17, 52, 34)
            c.drawRect(r, paint(hx("#EDE3C8"), 0.9)); c.drawRect(r, paint(SEPIA, 1.0, 1.6))
            c.drawLine(x - 26, y - 17, x, y + 2, paint(SEPIA, 1.0, 1.6)); c.drawLine(x, y + 2, x + 26, y - 17, paint(SEPIA, 1.0, 1.6))
        kit.label(ctx, "who was first?", 960, 820, t, ta + 0.3, 34, CORAL, "disp_m", "c")


# ================================================================================================================
# NOENTRY: back in the frozen railway world
pip_ne = kit.make_pip(232.0, 520.0, sh_hook.GROUND, 1.0)
pip_ne.key(C("z5") - 1.0, POSES["stand"])
INST = (sh_hook.XF_F - 6.0, 640.0)
pip_ne.look(0.0, 200.0, INST)
T_W = C("walkup") - 0.25
t1 = pip_ne.walk(T_W, 1000.0, pace="walk")
t2 = pip_ne.walk(t1 + 0.05, 1170.0, pace="walk")
t3 = pip_ne.walk(t2 + 0.15, 1255.0, pace="stroll")
t4 = pip_ne.walk(t3 + 0.25, 1298.0, pace="stroll")
pip_ne.key(t4 + 0.3, POSES["look_up"], hold=1.5)
pip_ne.bake(t_end=C("d2"))
NE_STEPS = [(T_W, 520.0), (t1, 1000.0), (t2, 1170.0), (t3, 1255.0), (t4, 1298.0)]


def draw_NOENTRY(ctx, t):
    c = ctx.c
    sh_hook.draw_world(ctx, sh_hook.T_FREEZE + 2.0, 0.85)
    x, y = INST
    a = smooth(clamp((t - C("z5") + 0.2) / 0.6))
    kit.dashed(c, x, 120, x, 900, YELLOW, 0.75 * a, 3, 14, 10)
    nv = smooth(clamp((t - C("never")) / 0.35))
    rgb = tuple(lerp(p, q, nv) for p, q in zip(YELLOW, CORAL))
    c.drawCircle(x, y, 48, paint(rgb, a, 6))
    ctx.g.drawCircle(x, y, 48, paint(rgb, 0.6 * a, 8))
    if nv > 0:
        d = 34 * nv
        c.drawLine(x - d, y + d, x + d, y - d, paint(CORAL, a, 8))
    kit.label(ctx, "the instant", x, 96, t, C("z5"), 34, YELLOW, "disp_sb", "c", a)
    card(ctx, 80, 58, 760, 230, smooth(clamp((t - C("never") + 0.2) / 0.4)))
    kit.label(ctx, "Never stand on the instant.", 460, 150, t, C("never"), 50, CORAL, "disp_sb", "c")
    kit.label(ctx, "Walk up to it.", 460, 236, t, C("walkup") - 0.1, 50, CREAM, "disp_sb", "c")
    # footprints of the shrinking steps
    for k, (ts, xs) in enumerate(NE_STEPS[1:], 1):
        if t > ts:
            fa = smooth(clamp((t - ts) / 0.3))
            c.drawCircle(xs + 40, sh_hook.GROUND + 18, 6, paint(YELLOW, 0.8 * fa))
    pip_ne.draw(c, t)
