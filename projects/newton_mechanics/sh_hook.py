"""HOOK shots: MOON_OPEN (the question), BENCH (two balls, slow-motion race, ten times faster), PROMISE (one fact,
1.4 mm, four and a half billion years). Original staging."""
import math
import skia
from film_base import *
import nl, kit
from nl import paint, text, CHALK, GREY, PIP, NOVA, VEL, ACC, FORCE, GOLD
import mograph.stickrig as R
from mograph.stickrig import Actor, P


def cam(c, cx, cy, z):
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)


# =================================================================================================================
# MOON_OPEN
EC, ER = (330.0, 1450.0), 900.0                   # Earth centre and radius (screen)
MOON0 = (1500.0, 300.0)
ORB_R = math.dist(EC, MOON0)
ANG0 = math.atan2(MOON0[1] - EC[1], MOON0[0] - EC[0])
OMEGA = 0.010                                     # rad/s on screen (gentle drift along the orbit)

pip_small = Actor("pip", PIP, H=70, gy=EC[1] - ER * math.cos(0.30) + 4, x=EC[0] + ER * math.sin(0.30))
pip_small.key(0.0, R.STAND, idle=1.0)
pip_small.look(0.0, 6.5, MOON0)


def moon_pos(t, ang0=ANG0, omega=OMEGA, t0=0.0):
    a = ang0 + omega * (t - t0)
    return (EC[0] + ORB_R * math.cos(a), EC[1] + ORB_R * math.sin(a)), a


def draw_orbit_arc(c, a=1.0, cx=EC[0], cy=EC[1], r=ORB_R, rgb=GREY):
    rr = skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r)
    p = paint(rgb, 0.45 * a, 2.4); p.setPathEffect(skia.DashPathEffect.Make([10, 12], 0))
    c.drawArc(rr, 180, 180, False, p)


def draw_MOON_OPEN(ctx, t):
    c = ctx.c
    draw_orbit_arc(c, appear(t, 0.0, 0.8))
    kit.earth(c, EC[0], EC[1], ER, 1.0, rot=0.02 * t)
    (mx, my), ang = moon_pos(t)
    kit.moon(c, mx, my, 70, appear(t, 0.0, 0.6))
    # gravity: the pull toward Earth's centre, pulsing every second from "every second"
    tp = C("gravity") + 0.5
    if t > tp:
        ux, uy = (EC[0] - mx) / ORB_R, (EC[1] - my) / ORB_R
        g = smooth(clamp((t - tp) / 0.45))
        beat = 0.0
        if t > C("every"):
            ph = (t - C("every")) % 1.0
            beat = math.exp(-ph * 7.0)
        L = (190 + 30 * beat) * g
        nl.arrow(c, mx + ux * 82, my + uy * 82, mx + ux * (82 + L), my + uy * (82 + L), FORCE, 1.0, 7 + 2 * beat, 24)
        kit.label(c, "gravity", mx + ux * 150 - 120, my + uy * 150 + 10, t, tp + 0.2, 30, FORCE, align="r")
    kit.label(c, "Why doesn't it hit us?", 120, 190, t, C("why"), 64, CHALK, "sans_sb", "l")
    pip_small.draw(c, t)


# =================================================================================================================
# BENCH
PPM = 190.0
GY = 900.0
BENCH_H = 0.71
TOP = GY - BENCH_H * PPM                          # bench top surface (y)
BX0, BX1 = 640.0, 930.0
BR = 17.0                                         # ball radius (px)
YB = TOP - BR - 1                                 # ball centre resting on the top
A_REST, B_REST = (868.0, YB), (900.0, YB)
A_HOLD, B_HOLD = (940.0, YB - 2), (978.0, YB)            # A held just past the edge, B flicked off to its right
T_FALL = math.sqrt(2 * (GY - BR - YB) / PPM / G_ACC)     # real seconds from the hold height to the floor
SLOW1, SLOW2 = 10.0, 5.0
T_LAND1 = C("together")
T_GO1 = T_LAND1 - T_FALL * SLOW1
VX1 = 2.0                                          # m/s, B's sideways speed (matches the strobe: 20 cm per 0.1 s)
T_RESET2 = C("flick10") + 0.15
T_GO2 = T_RESET2 + 1.0
T_LAND2 = T_GO2 + T_FALL * SLOW2
VX2 = 20.0
REPLAYS = [(C("everytime") - 0.05, 0.55), (C("everytime") + 0.62, 0.55)]   # quick re-runs ("every time")

pip = Actor("pip", PIP, H=300, gy=GY, x=896)
pip.key(0.0, R.STAND, x=896)
present = P(hNx=0.26, hNy=0.20, hFx=0.05, hFy=0.30, lean=0.08, head=0.12)
pip.key(C("balls") - 0.1, present, ease=R.SOFT, hold=0.6)
hold2 = P(lean=0.22, curve=0.06, head=0.20, hNx=0.30, hNy=0.18, hFx=0.18, hFy=0.22, idle=0.6)
pip.key(C("dropa") + 0.25, hold2, ease=R.SOFT, hold=(T_GO1 - 0.12) - (C("dropa") + 0.25))
pip.grip(C("dropa") + 0.05, T_GO1, "F", lambda t: ball_a(t))
pip.grip(C("flickb") + 0.05, T_GO1 - 0.02, "N", lambda t: (ball_b(t)[0] - 10, ball_b(t)[1] + 6))
flick = P(lean=0.26, curve=0.05, head=0.30, hNx=0.40, hNy=0.08, hFx=0.24, hFy=0.16, idle=0.4)
pip.key(T_GO1 + 0.10, flick, ease=R.SNAP, hold=0.4)
pip.key(T_LAND1 + 0.30, R.SURPRISE, ease=R.SOFT, hold=0.6)
pip.key(T_RESET2 - 0.05, R.STAND)
pip.key(T_RESET2 + 0.55, hold2, ease=R.SOFT, hold=T_GO2 - T_RESET2 - 0.65)
pip.grip(T_RESET2 + 0.3, T_GO2, "F", lambda t: ball_a(t))
pip.grip(T_RESET2 + 0.3, T_GO2 - 0.02, "N", lambda t: (B_HOLD[0] - 10, B_HOLD[1] + 6))
flick2 = P(lean=0.32, curve=0.04, head=0.10, hNx=0.44, hNy=0.0, hFx=0.24, hFy=0.16, idle=0.4)
pip.key(T_GO2 + 0.08, flick2, ease=R.SNAP, hold=0.5)
pip.key(T_LAND2 + 0.3, R.STAND)
pip.look(C("dropa"), C("which") - 0.2, lambda t: ball_a(t))
pip.look(C("which"), C("further") - 0.1, (1020, GY))
pip.emote(C("which") + 0.1, C("further") - 0.2, "?")
pip.look(C("further"), C("straight") - 0.1, (1060, GY - 40))
pip.look(C("straight"), T_GO1, (940, GY - 10))
pip.look(T_GO1, T_RESET2, lambda t: ball_b(t, 1))
pip.look(T_GO2, T_LAND2 + 1.0, lambda t: ball_b(t, 2))


def phase(t):
    """which run is active: (run, t_go, slow, vx) or None before the first launch."""
    if t < T_RESET2:
        return 1, T_GO1, SLOW1, VX1
    return 2, T_GO2, SLOW2, VX2


def fall_y(tau):
    return min(GY - BR, A_HOLD[1] + 0.5 * G_ACC * tau * tau * PPM)


def ball_a(t, run=None):
    r, tg, slow, vx = phase(t)
    if r == 1 and t < C("dropa") + 0.05:
        return A_REST
    if t < tg:
        if r == 1:
            u = smooth(clamp((t - (C("dropa") + 0.05)) / 0.6))
            return (lerp(A_REST[0], A_HOLD[0], u), lerp(A_REST[1], A_HOLD[1], u) - 30 * math.sin(math.pi * u))
        return A_HOLD
    tau = (t - tg) / slow
    for t0, d in REPLAYS:
        if r == 1 and t0 <= t < t0 + d:
            tau = clamp((t - t0) / d) * T_FALL
    return (A_HOLD[0], fall_y(tau))


def ball_b(t, run=None):
    r, tg, slow, vx = phase(t)
    if r == 1 and t < C("flickb") + 0.05:
        return B_REST
    if t < tg:
        if r == 1:
            u = smooth(clamp((t - (C("flickb") + 0.05)) / 0.5))
            return (lerp(B_REST[0], B_HOLD[0], u), B_REST[1])
        return B_HOLD
    tau = min((t - tg) / slow, T_FALL)
    for t0, d in REPLAYS:
        if r == 1 and t0 <= t < t0 + d:
            tau = clamp((t - t0) / d) * T_FALL
    return (B_HOLD[0] + vx * tau * PPM, fall_y(tau))


def bench_cam(t):
    keys = [(0.0, (900.0, 700.0, 1.30)), (C("which"), (930.0, 720.0, 1.30)), (T_GO1 - 0.6, (960.0, 760.0, 1.45)),
            (T_LAND1 + 0.6, (960.0, 760.0, 1.45)), (T_RESET2 + 0.2, (980.0, 740.0, 1.25)),
            (T_GO2 + 0.2, (1660.0, 730.0, 0.60)), (T_LAND2 + 1.5, (1660.0, 730.0, 0.60))]
    return kfv(t, keys, in_out_cubic)


def trail(c, t, which, rgb):
    """dotted trail of past positions (every 0.04 s real) during a run."""
    r, tg, slow, vx = phase(t)
    if t < tg:
        return
    tau_now = min((t - tg) / slow, T_FALL)
    k = 0.0
    while k < tau_now:
        tt = tg + k * slow
        p = ball_a(tt) if which == "A" else ball_b(tt)
        c.drawCircle(p[0], p[1], 3.2, paint(rgb, 0.45))
        k += 0.04


def draw_BENCH(ctx, t):
    c = ctx.c
    cx, cy, z = bench_cam(t)
    c.save(); cam(c, cx, cy, z)
    nl.floor_line(c, GY, x0=-2600, x1=5200)
    # predictions (dashed) during h3-h4
    pa = vis(t, C("which") - 0.2, T_GO1 - 0.1, 0.4, 0.3)
    if pa > 0:
        land_b = B_HOLD[0] + VX1 * T_FALL * PPM
        ptsb = [(B_HOLD[0] + VX1 * (T_FALL * k / 30) * PPM, fall_y(T_FALL * k / 30)) for k in range(31)]
        hb = 1.0 + 1.2 * vis(t, C("further"), C("straight"), 0.25, 0.3)
        ha = 1.0 + 1.2 * vis(t, C("straight"), T_GO1, 0.25, 0.3)
        kit.dashed(c, ptsb, kit.BALL_B, pa * min(1, 0.55 * hb), 3.0 * hb)
        kit.dashed(c, [A_HOLD, (A_HOLD[0], GY - BR)], kit.BALL_A, pa * min(1, 0.55 * ha), 3.0 * ha)
        kit.label(c, "longer path", land_b + 40, GY - 60, t, C("further") + 0.3, 26, kit.BALL_B, align="l", a=pa)
        kit.pill(c, "A first?", A_HOLD[0] - 70, GY + 50, t, C("awins"), 24, kit.BALL_A, a=pa)
    pip.draw(c, t)
    kit.bench(c, BX0, BX1, TOP, GY)
    trail(c, t, "A", kit.BALL_A); trail(c, t, "B", kit.BALL_B)
    pa_, pb_ = ball_a(t), ball_b(t)
    kit.lettered_ball(c, pa_[0], pa_[1], BR, "A", kit.BALL_A)
    kit.lettered_ball(c, pb_[0], pb_[1], BR, "B", kit.BALL_B)
    if C("ab") - 0.1 < t < C("which") + 1.0:
        al = vis(t, C("ab") - 0.1, C("which") + 1.0, 0.2, 0.4)
        kit.label(c, "A", pa_[0], pa_[1] - 44, t, C("ab"), 34, kit.BALL_A, "sans_b", a=al)
        kit.label(c, "B", pb_[0], pb_[1] - 44, t, C("ab") + 0.35, 34, kit.BALL_B, "sans_b", a=al)
    for tl in (T_LAND1, T_LAND2):
        kit.ring(c, ball_a(tl)[0], GY, t, tl, rgb=kit.BALL_A)
        kit.ring(c, ball_b(tl)[0], GY, t, tl, rgb=kit.BALL_B)
    c.restore()
    # screen-space badges
    sl = vis(t, C("slowmo"), T_LAND1 + 1.2, 0.25, 0.4)
    kit.pill(c, "slow motion  x10", 1640, 120, t, C("slowmo"), 28, CHALK, a=sl)
    sl2 = vis(t, C("flick10") + 0.2, T_LAND2 + 1.0, 0.25, 0.4)
    kit.pill(c, "B: ten times faster", 1600, 120, t, C("flick10") + 0.2, 28, kit.BALL_B, a=sl2)
    if t > T_LAND1 - 0.05:
        k1 = vis(t, T_LAND1, T_RESET2 - 0.1, 0.15, 0.3)
        kit.pill(c, "together", 960, 990, t, T_LAND1 + 0.05, 30, GOLD, a=k1)
        for i, (t0, d) in enumerate(REPLAYS):
            kit.check(c, 1180 + i * 60, 990, 30, ACC, k1, clamp((t - (t0 + d)) / 0.25))
    if t > T_LAND2 - 0.05:
        kit.pill(c, "still together", 960, 990, t, T_LAND2 + 0.05, 30, GOLD, a=vis(t, T_LAND2, T_LAND2 + 3.0, 0.15, 0.4))


# =================================================================================================================
# PROMISE
pip2 = Actor("pip", PIP, H=300, gy=GY, x=470)
pip2.key(0.0, R.STAND, x=470)
gap_big = P(hNx=0.26, hNy=-0.06, hFx=0.24, hFy=0.30, lean=0.05, head=0.10)
pip2.key(C("thismuch") - 0.15, gap_big, ease=R.SOFT, hold=C("no") - C("thismuch") + 0.05)
gap_tiny = P(hNx=0.27, hNy=0.115, hFx=0.27, hFy=0.135, lean=0.06, head=0.22)
pip2.key(C("mm") + 0.25, gap_tiny, ease=R.SNAP, hold=C("doneit") - C("mm") + 0.3)
pip2.key(C("doneit") + 1.0, R.STAND)
pip2.look(C("thismuch") - 0.2, C("doneit") + 0.6, lambda t: pip2.joints(t, nolook=True)["handN"])
pip2.add(C("no") - 0.02, C("no") + 0.75, lambda t: {"head": shake(t)})


def shake(t):
    """head shake on "No"."""
    u = t - C("no")
    if 0 <= u <= 0.7:
        return 0.16 * math.sin(u * 22) * (1 - u / 0.7)
    return 0.0


MOON_P = (1450.0, 360.0)


def draw_PROMISE(ctx, t):
    c = ctx.c
    t0 = C("fact")
    # left: the two paths with equal stopwatches -> "same fall time"
    a1 = vis(t, t0 - 0.3, C("thismuch") - 0.4, 0.3, 0.5)
    if a1 > 0:
        x0, y0, y1 = 260.0, 300.0, 640.0
        kit.dashed(c, [(x0, y0), (x0, y1)], kit.BALL_A, a1, 4)
        pts = [(x0 + 30 + 300 * k / 30, y0 + (y1 - y0) * (k / 30) ** 2) for k in range(31)]
        kit.dashed(c, pts, kit.BALL_B, a1, 4)
        kit.lettered_ball(c, x0, y1, 17, "A", kit.BALL_A, a1)
        kit.lettered_ball(c, x0 + 330, y1, 17, "B", kit.BALL_B, a1)
        c.drawLine(180, y1 + 18, 700, y1 + 18, paint(CHALK, 0.6 * a1, 3))
        kit.stopwatch(c, x0, y1 + 110, 44, 0.38, a1, None, full=1.0)
        kit.stopwatch(c, x0 + 330, y1 + 110, 44, 0.38, a1, None, full=1.0)
        kit.pill(c, "same fall time", 430, 230, t, t0, 32, GOLD, a=a1)
    # right: the Moon, its straight line and its fall in one second
    am = vis(t, C("answer") - 0.2, 1e9, 0.6, 0.3)
    if am > 0:
        mx, my = MOON_P[0], MOON_P[1]
        if t > C("misses") - 0.1:
            u = in_out_cubic(clamp((t - C("misses") + 0.1) / 1.6))
            mx, my = lerp(MOON_P[0], 1750.0, u), lerp(MOON_P[1], 520.0, u)
        rr = skia.Rect.MakeXYWH(MOON_P[0] - 900, MOON_P[1], 1800, 1800)
        pa = paint(GREY, 0.4 * am, 2.4); pa.setPathEffect(skia.DashPathEffect.Make([10, 12], 0))
        c.drawArc(rr, 200, 140, False, pa)
        kit.moon(c, mx, my, 60, am)
        ah = vis(t, C("howfar") - 0.2, C("thismuch") + 0.2, 0.3, 0.4)
        if ah > 0:
            kit.dashed(c, [(MOON_P[0] - 40, MOON_P[1] - 62), (MOON_P[0] + 420, MOON_P[1] - 62)], CHALK, ah, 3)
            kit.label(c, "straight line", MOON_P[0] + 300, MOON_P[1] - 84, t, C("howfar"), 24, GREY, a=ah)
            kit.stopwatch(c, 1180, 660, 48, 1.0 * smooth(clamp((t - C("howfar")) / 1.0)), ah, "1 s")
            kit.label(c, "how far?", MOON_P[0] + 210, MOON_P[1] + 10, t, C("howfar") + 0.6, 40, GOLD, "sans_b", a=ah)
            nl.arrow(c, MOON_P[0] + 210, MOON_P[1] - 58, MOON_P[0] + 210, MOON_P[1] - 30, GOLD, ah, 4, 12)
    # Pip's hands: about this much ... no: 1.4 mm
    ap = vis(t, C("thismuch") - 0.6, 1e9, 0.4, 0.3)
    if ap > 0:
        c.saveLayerAlpha(None, int(255 * ap))
        nl.floor_line(c, GY, x0=-40, x1=1960)
        J = pip2.joints(t)
        pip2.draw(c, t)
        c.restore()
        hn, hf = J["handN"], J["handF"]
        gb = vis(t, C("thismuch"), C("no") + 0.1, 0.15, 0.2)
        if gb > 0:
            kit.dim_v(c, hn[0] + 50, hn[1], hf[1], "this much?", CHALK, gb, 1, 28)
        lt = vis(t, C("mm") + 0.2, C("billion") + 0.6, 0.3, 0.4)
        if lt > 0:
            def inner(cc):
                gap = 70.0
                cc.drawCircle(-10, -gap / 2 - 70, 70, paint(PIP, 1.0)); cc.drawCircle(-10, gap / 2 + 70, 70, paint(PIP, 1.0))
                for k in range(0, 3):
                    yy = -gap / 2 + k * gap / 1.4
                    cc.drawLine(80, yy, 100 if k % 1 == 0 else 92, yy, paint(CHALK, 0.8, 2))
                kit.dim_v(cc, 120, -gap / 2, gap / 2, "", GOLD, 1.0, 1, 26, 1.0, 12)
            kit.lens(c, hn[0] + 260, hn[1] - 40, 130, inner, None, lt, src=((hn[0] + hf[0]) / 2 + 8, (hn[1] + hf[1]) / 2))
            kit.label(c, "1.4 mm", hn[0] + 260, hn[1] + 140, t, C("mm") + 0.3, 48, GOLD, "sans_b", a=lt)
    # every second for 4.5 billion years
    ab = vis(t, C("doneit") - 0.1, 1e9, 0.3, 0.3)
    if ab > 0:
        k = clamp((t - C("billion")) / 1.4)
        yrs = int(4.5e9 * smooth(k))
        kit.label(c, "every second", 1180, 900, t, C("doneit"), 34, CHALK, a=ab)
        if t > C("billion"):
            text(c, f"{yrs:,} years", 1180, 960, "mono", 40, GOLD, ab * appear(t, C("billion"), 0.2), "c")
        kit.label(c, "and it still misses", 1180, 1020, t, C("misses"), 32, CHALK, a=ab)
