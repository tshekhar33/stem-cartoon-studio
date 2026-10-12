"""STROBE (freeze-frames of A and B: same heights, equal sideways steps, Newton's first law, where vs when) and WALL
(kick off a five-metre wall at eight metres per second). Original staging."""
import math
import skia
from film_base import *
import nl, kit
from nl import paint, text, CHALK, GREY, DIMG, PIP, NOVA, VEL, ACC, FORCE, GOLD
import mograph.stickrig as R
from mograph.stickrig import Actor, P

GY = 900.0
# ---- the strobe photograph ----------------------------------------------------------------------------------------
PX_CM = 7.0
X0, Y0 = 660.0, 236.0                              # start point of both balls in the photo
FLOOR_P = Y0 + 82 * PX_CM                          # photo floor
DX_B = 20 * PX_CM                                  # B's sideways step per flash
RB = 15.0
FR = (520.0, 180.0, 1330.0, 860.0)                # photo frame


def a_y(i, dt=0.1):
    return Y0 + 0.5 * G_ACC * (i * dt) ** 2 * 100 * PX_CM


A_T = [C("starta") + 0.1, C("cm5"), C("cm20"), C("cm45"), C("cm80")]
A_LBL = ["", "5 cm", "20 cm", "45 cm", "80 cm"]
B_T = [C("nowb") + 0.12 + 0.2 * i for i in range(5)]
LAMP = (360.0, 600.0)

pip = Actor("pip", PIP, H=270, gy=GY, x=215)
pip.key(0.0, R.STAND, x=215)
reach = P(hNx=0.30, hNy=0.02, lean=0.10, head=0.05)
pip.key(C("freeze") + 0.3, reach, ease=R.SOFT, hold=C("flash") - C("freeze") - 0.35)
press = P(hNx=0.31, hNy=0.10, lean=0.14, head=0.08)
pip.key(C("flash") + 0.05, press, ease=R.SNAP, hold=0.25)
pip.key(C("flash") + 0.7, R.STAND)
point_a = P(hNx=0.30, hNy=-0.06, lean=0.02, head=-0.05)
pip.key(C("starta") + 0.2, point_a, ease=R.SOFT, hold=C("cm80") - C("starta"))
pip.key(C("nowb") + 0.2, P(hNx=0.31, hNy=-0.10, lean=0.0, head=-0.10), ease=R.SOFT, hold=1.2)
pip.key(C("sameh") + 0.6, R.STAND, hold=1.0)
pip.key(C("law1") + 0.1, R.HANDS_HIPS, ease=R.SOFT, hold=3.0)
pip.key(C("notcare") + 0.1, R.SHRUG, ease=R.SOFT, hold=0.9)
pip.key(C("decides") + 0.2, R.THINK, ease=R.SOFT, hold=3.0)
pip.key(C("notwhen") + 0.9, R.STAND)
pip.look(C("freeze"), C("flash") + 0.4, (LAMP[0] - 10, LAMP[1] + 10))
pip.look(C("flash") + 0.5, 112.0, (900, 500))


def draw_frame(c, a=1.0):
    x0, y0, x1, y1 = FR
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 14, 14)
    c.drawRRect(rr, paint(nl.hx("#0A0E1B"), 0.92 * a))
    c.drawRRect(rr, paint(CHALK, 0.55 * a, 3))
    # ruler (cm) at the left edge
    rx = x0 + 52
    c.drawLine(rx, Y0, rx, FLOOR_P, paint(CHALK, 0.5 * a, 2))
    for cm in range(0, 81, 5):
        y = Y0 + cm * PX_CM
        big = cm % 20 == 0
        c.drawLine(rx, y, rx + (16 if big else 8), y, paint(CHALK, (0.6 if big else 0.35) * a, 2))
        if big:
            text(c, str(cm), rx - 10, y + 8, "mono", 22, GREY, 0.8 * a, "r")
    c.drawLine(x0 + 30, FLOOR_P + RB, x1 - 30, FLOOR_P + RB, paint(CHALK, 0.5 * a, 2.5))


def strobe_lamp_draw(c, t):
    on = 0.0
    for tt in [C("flash")] + [C("tenps") + 0.12 * k for k in range(8)]:
        u = (t - tt) / 0.16
        if 0 <= u <= 1:
            on = max(on, 1 - u)
    kit.strobe_lamp(c, LAMP[0], LAMP[1], 1.1, 1.0, on)
    c.drawLine(LAMP[0] - 9, LAMP[1] + 77, LAMP[0] - 9, GY, paint(CHALK, 0.6, 4))
    return on


def draw_STROBE(ctx, t):
    c = ctx.c
    nl.floor_line(c, GY)
    af = appear(t, C("flash") - 0.05, 0.35)
    if af > 0:
        draw_frame(c, af)
    on = strobe_lamp_draw(c, t)
    # balls in the photo
    k_notcare = vis(t, C("notcare") - 0.1, C("decides") - 0.2, 0.3, 0.3)
    dim_side = 1 - 0.75 * smooth(clamp((t - C("notcare")) / 0.4))
    for i in range(5):
        aa = appear(t, A_T[i], 0.18)
        if aa > 0:
            kit.lettered_ball(c, X0, a_y(i), RB, "A" if i == 0 else "", kit.BALL_A, aa * (1.0 if i == 0 else 0.85))
            if A_LBL[i]:
                kit.label(c, A_LBL[i], X0 - 34, a_y(i) + 9, t, A_T[i], 28, GOLD, "sans_b", "r", a=af)
        ab = appear(t, B_T[i], 0.18)
        if ab > 0:
            kit.lettered_ball(c, X0 + DX_B * i, a_y(i), RB, "B" if i == 0 else "", kit.BALL_B, ab * (1.0 if i == 0 else 0.85))
    # same heights
    for i in range(1, 5):
        g = clamp((t - (C("sameh") + 0.15 * i)) / 0.35)
        if g > 0:
            hi = 1.0 + 0.6 * k_notcare
            kit.dashed(c, [(X0 + RB + 4, a_y(i)), (X0 + RB + 4 + (DX_B * i - 2 * RB - 8) * g, a_y(i))], GOLD, 0.8 * min(1, hi), 2.5 * hi)
    # equal sideways steps
    for i in range(4):
        g = clamp((t - (C("cm20s") + 0.18 * i)) / 0.3)
        if g > 0:
            yb = min(a_y(i), a_y(i + 1)) - 40 - 12 * i
            kit.dim_h(c, yb, X0 + DX_B * i, X0 + DX_B * (i + 1), "20 cm", VEL, dim_side * af, -1, 26, g, 10)
    # constant sideways speed
    for i in range(5):
        g = clamp((t - (C("never1") + 0.15 * i)) / 0.25)
        if g > 0:
            nl.arrow(c, X0 + DX_B * i + RB + 2, a_y(i), X0 + DX_B * i + RB + 70, a_y(i), VEL, dim_side * af, 4, 14, g)
    kit.label(c, "same speed every flash", 1600, 330, t, C("never2"), 32, VEL, a=dim_side * af * vis(t, C("never2"), C("law1"), 0.2, 0.3))
    # projections: falling like A (on the wall) and sliding steadily (on the floor)
    pw = vis(t, C("fallinga") - 0.1, C("notcare") + 0.2, 0.3, 0.4)
    pf = vis(t, C("sliding") - 0.1, C("notcare") + 0.2, 0.3, 0.4)
    for i in range(5):
        if pw > 0:
            c.drawCircle(FR[2] - 40, a_y(i), 7, paint(kit.BALL_B, 0.9 * pw))
            kit.dashed(c, [(X0 + DX_B * i + RB, a_y(i)), (FR[2] - 48, a_y(i))], kit.BALL_B, 0.25 * pw, 1.5)
        if pf > 0:
            c.drawCircle(X0 + DX_B * i, FR[3] - 22, 7, paint(kit.BALL_B, 0.9 * pf))
    if pw > 0:
        text(c, "falling, like A", FR[2] - 40, FR[1] - 16, "sans_sb", 30, kit.BALL_B, pw, "r")
    if pf > 0:
        text(c, "sliding, steady", X0 + DX_B * 2, FR[3] + 44, "sans_sb", 30, kit.BALL_B, pf, "c")
    # forces: only gravity, nothing sideways
    pg = vis(t, C("nopush") - 0.1, C("notcare"), 0.3, 0.4)
    if pg > 0:
        for i in range(5):
            nl.arrow(c, X0 + DX_B * i, a_y(i) + RB + 2, X0 + DX_B * i, a_y(i) + RB + 52, FORCE, pg, 4, 13)
        xs, ys = X0 + DX_B * 2 + 30, a_y(2) - 70
        kit.label(c, "sideways force: 0", 1600, 420, t, C("nopush") + 0.2, 34, FORCE, a=pg * vis(t, C("nopush"), C("law1"), 0.2, 0.3))
    # Newton's first law card (right panel)
    pl = vis(t, C("law1") - 0.1, C("notcare") - 0.1, 0.3, 0.4)
    if pl > 0:
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1380, 330, 480, 230), 18, 18)
        c.drawRRect(rr, paint(nl.hx("#1A2140"), 0.95 * pl)); c.drawRRect(rr, paint(GOLD, 0.8 * pl, 3))
        kit.eyebrow(c, "Newton's first law", 1410, 380, pl, size=22, rgb=GOLD)
        kit.label(c, "no force,", 1410, 450, t, C("noforce"), 40, CHALK, "sans_b", "l", a=pl)
        kit.label(c, "no change in motion", 1410, 510, t, C("noforce") + 0.45, 40, CHALK, "sans_b", "l", a=pl)
    # where it lands, not when
    pw2 = vis(t, C("decides") - 0.1, 112.0, 0.3, 0.3)
    if pw2 > 0:
        for k, sp in enumerate((0.35, 0.7, 1.05)):
            g = clamp((t - (C("decides") + 0.25 * k)) / 0.8)
            pts = [(X0 + DX_B * sp * 4 * (j / 30), Y0 + (a_y(4) - Y0) * (j / 30) ** 2) for j in range(31)]
            kit.poly(c, pts, kit.BALL_B, 0.75 * pw2, 3, g)
            if t > C("where"):
                lx = X0 + DX_B * sp * 4
                kit.cross(c, lx, FLOOR_P + RB, 18, GOLD, pw2 * appear(t, C("where") + 0.15 * k, 0.2))
        if t > C("notwhen"):
            kit.stopwatch(c, 1600, 600, 64, 0.4 * smooth(clamp((t - C("notwhen")) / 0.6)), pw2, "0.4 s for all", full=1.0)
    kit.flash(c, t, C("flash"), 0.35)
    pip.draw(c, t)


# ---- WALL -------------------------------------------------------------------------------------------------------------
PPM_W = 76.0
WALL_TOP = GY - 5 * PPM_W
WX0, WX1 = 150.0, 430.0
BALL_R = 12.0
B0 = (WX1 + 10.0, WALL_TOP - BALL_R)
VXW = 8.0
T_KICK = C("kick") + 0.12
T_REP1 = C("fall5")                                  # replay with a stopwatch (half speed)
T_REP2 = C("kicked") - 0.05                           # kicked vs dropped (half speed)
SLOW_W = 2.0
TF_W = math.sqrt(2 * 5.0 / G_ACC)

wp = Actor("pip", PIP, H=130, gy=WALL_TOP, x=WX1 - 50)
wp.key(0.0, R.STAND, x=WX1 - 50)
kwind = P(fNx=-0.22, fNy=0.36, hNx=-0.12, hNy=0.24, hFx=0.16, hFy=0.18, lean=0.12, head=0.10, idle=0.2)
wp.key(T_KICK - 0.3, kwind, ease=R.SOFT, hold=0.08)
kick = P(fNx=0.36, fNy=0.22, hNx=0.14, hNy=0.20, hFx=-0.16, hFy=0.20, lean=-0.10, head=0.12, idle=0.2)
wp.key(T_KICK + 0.02, kick, ease=R.SNAP, hold=0.25)
wp.key(T_KICK + 0.8, R.STAND)
wp.look(T_KICK - 0.5, 131.0, lambda t: wall_ball(t))


def wall_ball(t, dropped=False):
    """kicked ball position (or the dropped comparison ball)."""
    def at(tau):
        tau = clamp(tau, 0.0, TF_W)
        vx = 0.0 if dropped else VXW
        return (B0[0] + vx * tau * PPM_W, B0[1] + 0.5 * G_ACC * tau * tau * PPM_W)
    if t < T_KICK:
        return B0
    if t < T_REP1:
        return at(t - T_KICK)
    if t < T_REP2:
        return at((t - T_REP1) / SLOW_W)
    return at((t - T_REP2) / SLOW_W)


def draw_WALL(ctx, t):
    c = ctx.c
    nl.floor_line(c, GY, labels=False)
    kit.brick_wall(c, WX0, WX1, WALL_TOP, GY)
    # trail of the first kick (stays as a dotted path)
    tau_end = clamp(t - T_KICK, 0.0, TF_W)
    k = 0.0
    while k <= tau_end + 1e-6:
        x, y = B0[0] + VXW * k * PPM_W, B0[1] + 0.5 * G_ACC * k * k * PPM_W
        c.drawCircle(x, y, 3.5, paint(kit.BALL_B, 0.5))
        k += 0.1
    # annotations
    kit.dim_v(c, WX0 - 40, WALL_TOP, GY, "5 m", CHALK, appear(t, C("wall"), 0.3), -1, 34, clamp((t - C("wall")) / 0.5))
    if t > C("eight"):
        g = clamp((t - C("eight")) / 0.35)
        nl.arrow(c, B0[0] + 16, B0[1], B0[0] + 16 + 140 * g, B0[1], VEL, 1.0, 6, 20)
        kit.label(c, "8 m/s", B0[0] + 110, B0[1] - 30, t, C("eight") + 0.1, 34, VEL, "sans_b")
    land_x = B0[0] + VXW * TF_W * PPM_W
    kit.dim_h(c, GY + 46, WX1, land_x, "8 m", VEL, appear(t, C("out8"), 0.3), 1, 34, clamp((t - C("out8")) / 0.6))
    # stopwatch during the replays (physics time)
    sw = vis(t, T_REP1 - 0.1, C("onecurve") - 0.2, 0.25, 0.4)
    if sw > 0:
        if t < T_REP2:
            tau = clamp((t - T_REP1) / SLOW_W, 0, TF_W)
        else:
            tau = clamp((t - T_REP2) / SLOW_W, 0, TF_W)
        kit.stopwatch(c, 1620, 300, 70, tau, sw, f"{tau:.1f} s", full=1.0)
        if T_REP1 <= t < T_REP2 + 0.3:
            kit.pill(c, "half speed", 1620, 140, t, T_REP1, 24, CHALK, a=sw)
    # decomposition: two simple motions
    dc = vis(t, C("twomotions") - 0.1, 131.5, 0.3, 0.3)
    if dc > 0:
        for j in range(11):
            tau = j * 0.1
            x, y = B0[0] + VXW * tau * PPM_W, B0[1] + 0.5 * G_ACC * tau * tau * PPM_W
            g = clamp((t - (C("twomotions") + 0.08 * j)) / 0.2)
            c.drawCircle(x, GY - 6, 6, paint(VEL, 0.9 * dc * g))                    # sideways: equal steps
            c.drawCircle(WX1 + 2, y, 6, paint(ACC, 0.9 * dc * g))                   # down: growing steps
            kit.dashed(c, [(x, GY - 6), (x, y)], VEL, 0.25 * dc * g, 1.5)
            kit.dashed(c, [(WX1 + 2, y), (x, y)], ACC, 0.25 * dc * g, 1.5)
        kit.label(c, "steady sideways", (B0[0] + land_x) / 2, GY - 24, t, C("twomotions") + 0.3, 26, VEL, a=dc)
        kit.label(c, "falling", WX1 + 70, WALL_TOP + 120, t, C("twomotions") + 0.6, 26, ACC, align="l", a=dc)
    kit.label(c, "one curved path", 760, 420, t, C("onecurve"), 34, kit.BALL_B, a=vis(t, C("onecurve"), 131.5, 0.2, 0.3))
    wp.draw(c, t)
    p = wall_ball(t)
    kit.lettered_ball(c, p[0], p[1], BALL_R, "", kit.BALL_B)
    if t >= T_REP2 - 0.05:
        q = wall_ball(t, dropped=True)
        kit.lettered_ball(c, q[0], q[1], BALL_R, "", kit.BALL_A)
        kit.label(c, "dropped", q[0] - 26, q[1] + 6, t, T_REP2, 24, kit.BALL_A, align="r", a=vis(t, T_REP2, C("out8"), 0.2, 0.3))
    for tl in (T_KICK + TF_W, T_REP1 + TF_W * SLOW_W, T_REP2 + TF_W * SLOW_W):
        kit.ring(c, land_x, GY, t, tl, rgb=kit.BALL_B)
    kit.ring(c, B0[0], GY, t, T_REP2 + TF_W * SLOW_W, rgb=kit.BALL_A)
