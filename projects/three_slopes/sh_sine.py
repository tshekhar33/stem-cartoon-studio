"""SINE (0:13-1:33): sine at its peak (height 1, slope 0, Pip's tape and plank); the wheel whose gondola draws the
wave (Pip rides it, then times one radian per second); the velocity as the radius arrow turned a quarter turn (Pip
swings and carries the copy); vertical velocity = horizontal position (Pip's tape); d/dθ sin θ = cos θ (Pip throws
the card in); the three checkpoints; the traced cosine; the horizontal part gives -sin θ (Pip plants the minus)."""
import math

import skia

from film_base import *
import kit
import hk
import fair
from hk import T, Row, Sup, Frac, Sp, v, r, op, ex, mdraw, mwidth, TEAL, SKY, GOLD, LILAC
from kit import paint, text, CREAM, YELLOW, CORAL, NAVY_D
from fair import PINK
from mograph.stickrig3 import POSES, P

DECK = 600.0
HUB = (400.0, 600.0)
R = 170.0
WX0, K = 680.0, 170.0                      # the wave: one radian across = one radius (honest slopes)
TH0 = 0.75                                 # where the wheel stops for the arrow work
CAMW = (960.0, 515.0, 1.16)                # the wide framing once the wheel is revealed


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


def th():
    return T("𝜃", "lmm")


def wheel_pt(a):
    return (HUB[0] + R * math.cos(a), DECK - R * math.sin(a))


def wave_pt(a):
    return (WX0 + K * a, DECK - R * math.sin(a))


# ---- the wheel's angle as a pure function of time ---------------------------------------------------------------------
TA0 = C("circle") + 0.8                    # Pip is in the gondola; the wheel starts
_base = math.pi / 2 + 0.3 + (42.0 - TA0 - 0.6) + 0.6
_n = round((_base - TH0) / (2 * math.pi))
T3 = 42.0 + (TH0 + 2 * math.pi * _n - _base)
TH_STOP = TH0 + 2 * math.pi * _n
MOVES = [  # (t0, t1, delta angle): the later checkpoints, all forward (counter-clockwise)
    (C("top"), C("top") + 1.2, math.pi / 2 - TH0),
    (C("right"), C("right") + 1.6, 1.5 * math.pi),
    (C("left"), C("left") + 1.2, math.pi),
    (C("trace"), C("trace") + 0.5, math.pi),
    (C("trace") + 0.5, C("trace") + 3.9, 2 * math.pi),
    (C("horiz"), C("horiz") + 0.9, TH0),
]
T_TRACE0, T_TRACE1 = MOVES[4][0], MOVES[4][1]


def theta(t):
    if t < TA0:
        return math.pi / 2
    if t < TA0 + 0.6:
        return math.pi / 2 + (t - TA0) ** 2 / 1.2
    if t < T3:
        return math.pi / 2 + 0.3 + (t - TA0 - 0.6)
    if t < T3 + 1.2:
        u = t - T3
        return math.pi / 2 + 0.3 + (T3 - TA0 - 0.6) + u - u * u / 2.4
    a = TH_STOP
    for t0, t1, d in MOVES:
        if t <= t0:
            break
        u = clamp((t - t0) / (t1 - t0))
        a += d * (u if (t0, t1) == (T_TRACE0, T_TRACE1) else smoother(u))
    return a


# ---- Pip, part A: the peak (tape, plank), the walk to the wheel, the ride, the hop down -----------------------------
pipA = hk.pip_at(160.0, 1010.0, DECK, -1.0)
pipA.key(C("why"), POSES["stand"])
CROUCH = P(hN=60, kN=95, hF=50, kF=100, lean=40, curve=0.14, head=-14, sN=50, eN=20, sF=35, eF=24)
pipA.key(C("h1") - 0.3, CROUCH, hold=0.9)
pipA.key(C("s0") - 0.5, POSES["stand"])
PEAK = wave_pt(math.pi / 2)
pipA.grip(C("s0") - 0.5, C("s0") + 0.3, "N", (PEAK[0] + 60, PEAK[1] + 2))
pipA.grip(C("s0") - 0.5, C("s0") + 0.3, "F", (PEAK[0] + 40, PEAK[1] + 4))
t_hub = pipA.walk(C("follow") + 0.1, HUB[0], pace="brisk")
T_JUMP0 = max(t_hub + 0.15, C("circle") - 0.2)
pipA.key(T_JUMP0, CROUCH)
pipA.key(T_JUMP0 + 0.25, POSES["stand"])
T_IN = T_JUMP0 + 0.75                       # lands in the gondola
GONDOLA_DROP = 62.0


def gondola_floor(t):
    q = wheel_pt(theta(t))
    return (q[0], q[1] + GONDOLA_DROP)


def _jump_in(t):
    u = clamp((t - T_JUMP0 - 0.2) / 0.55)
    tgt = gondola_floor(T_IN)
    return (lerp(0, tgt[0] - HUB[0], u), lerp(0, tgt[1] - DECK, u) - 80 * 4 * u * (1 - u))


pipA.offset(T_JUMP0 + 0.2, T_IN - 1e-4, _jump_in)
T_OUT = TA0 + 1.15                          # hops down as the gondola nears the deck on the left
pipA.offset(T_IN, T_OUT - 1e-4, lambda t: (gondola_floor(t)[0] - HUB[0], gondola_floor(t)[1] - DECK))
LAND_X = gondola_floor(T_OUT)[0] - 40


def _jump_out(t):
    u = clamp((t - T_OUT) / 0.45)
    g = gondola_floor(T_OUT)
    return (lerp(g[0] - HUB[0], LAND_X - HUB[0], u), lerp(g[1] - DECK, 0, u) - 50 * 4 * u * (1 - u))


T_LAND = T_OUT + 0.45
pipA.offset(T_OUT, T_LAND + 2.0, lambda t: _jump_out(t) if t < T_LAND else (LAND_X - HUB[0], 0.0))
pipA.key(T_LAND, CROUCH)
pipA.key(T_LAND + 0.35, POSES["stand"])
pipA.turn(T_IN, 1.0)
pipA.look(C("follow"), T_LAND + 0.4, lambda t: wheel_pt(theta(t)))
pipA.bake(t_end=T_LAND + 1.0)
T_SWAP = T_LAND + 0.6                        # part B takes over, standing where A landed

# ---- Pip, part B: the stopwatch, the arrow copy, the tape, the throws, the run with the pen -------------------------
pipB = hk.pip_at(160.0, LAND_X, DECK, 1.0)
pipB.key(T_SWAP - 0.1, POSES["stand"])
T_WATCH0, T_WATCH1 = C("rad") - 0.3, C("rad") + 2.6
t_gap = pipB.walk(T_SWAP + 0.05, 640.0, pace="walk")     # out from under the wheel to the gap before the wave
pipB.turn(t_gap + 0.1, -1.0)
pipB.grip(T_WATCH0, T_WATCH1, "N", lambda t: (pipB.root(t)[0] + 34 * (1 if t < t_gap + 0.1 else -1), DECK - 128))
pipB.look(T_SWAP, C("radarrow") - 1.6, lambda t: wheel_pt(theta(t)))
PTH = wheel_pt(TH0)                          # the stopped point
M0 = ((HUB[0] + PTH[0]) / 2, (HUB[1] + PTH[1]) / 2)


def copy_geom(t):
    """the radius arrow's copy: (tail, tip) on screen"""
    rot = smoother(clamp((t - C("rot90")) / 0.9)) * math.pi / 2
    mv = smoother(clamp((t - C("movecopy")) / 1.0))
    a = TH0 + rot
    tail = (lerp(HUB[0], PTH[0], mv), lerp(HUB[1], PTH[1], mv))
    tip = (tail[0] + R * math.cos(a), tail[1] - R * math.sin(a))
    return tail, tip


def copy_mid(t):
    tail, tip = copy_geom(t)
    return ((tail[0] + tip[0]) / 2, (tail[1] + tip[1]) / 2)


t_a = pipB.walk(C("radarrow") - 1.5, M0[0] + 62, pace="brisk")
pipB.turn(t_a, -1.0)
pipB.grip(C("radarrow") - 0.1, C("movecopy") + 1.2, "N", copy_mid)
pipB.walk(C("rot90") + 0.05, copy_mid(C("rot90") + 0.9)[0] + 58, pace="stroll")
pipB.walk(C("movecopy") + 0.05, copy_mid(C("movecopy") + 1.0)[0] + 58, pace="stroll")
pipB.walk(C("movecopy") + 1.4, PTH[0] + 120, pace="walk")
pipB.key(C("haveval") + 0.1, POSES["point"], hold=1.0)
pipB.key(C("haveval") + 1.5, POSES["stand"])
FOOT = (PTH[0], DECK)
t_b = pipB.walk(C("equals") - 1.2, HUB[0] - 10, pace="brisk")
pipB.turn(t_b, 1.0)
pipB.key(C("equals") - 0.1, CROUCH, hold=0.2)
pipB.key(C("equals") + 0.4, POSES["stand"])
T_PULL0 = C("equals") + 0.3
t_pull = pipB.walk(T_PULL0, FOOT[0] - 30, pace="stroll")
pipB.grip(C("equals") - 0.1, t_pull + 0.2, "N", lambda t: (max(HUB[0] + 10, pipB.root(t)[0] + 34), DECK - 30))
LABEL_COS = ((HUB[0] + FOOT[0]) / 2, DECK - 24)
pipB.turn(C("iscos") - 0.9, -1.0)
pipB.key(C("iscos") - 0.6, CROUCH, hold=0.25)
pipB.grip(C("iscos") - 0.55, C("iscos") - 0.05, "N", (LABEL_COS[0], LABEL_COS[1] - 20))
pipB.key(C("iscos") + 0.05, POSES["stand"])
pipB.turn(C("iscos") + 0.15, 1.0)
T_THROW1 = C("appeared") - 1.0
WIND = P(sN=-35, eN=75, lean=-5, head=-12, sF=10, eF=30)
pipB.key(T_THROW1 - 0.35, WIND)
pipB.key(T_THROW1, POSES["point_up"], hold=0.2)
pipB.key(T_THROW1 + 0.6, POSES["stand"])
pipB.look(C("wassin"), C("appeared") + 0.8, (1150.0, 170.0))
t_c = pipB.walk(C("appeared") + 0.8, 700.0, pace="walk")
pipB.look(C("top") - 0.2, C("trace"), lambda t: wheel_pt(theta(t)))
t_run = pipB.walk(C("trace") + 0.3, 1660.0, pace="scurry")
pipB.look(C("trace") + 0.3, C("drawcos") + 1.0, lambda t: wave_pt(clamp((t - T_TRACE0) / (T_TRACE1 - T_TRACE0)) * 2 * math.pi))
pipB.look(C("horiz"), C("negsin") - 1.5, PTH)
t_back = pipB.walk(C("negh") + 0.6, 1180.0, pace="brisk")
T_THROW2 = C("minus") - 0.5
pipB.key(T_THROW2 - 0.35, WIND)
pipB.key(T_THROW2, POSES["point_up"], hold=0.2)
pipB.key(T_THROW2 + 0.6, POSES["stand"])
pipB.look(C("negsin") - 0.4, C("minus") + 1.5, (1150.0, 290.0))
pipB.bake(t_end=C("x1") + 1.5)

# ---- formulas ---------------------------------------------------------------------------------------------------------
FS = 74
F1Y, F2Y = 150.0, 300.0
FX = 820.0
D_TH = Frac(v("d"), Row(v("d"), th()))
F1_LHS = Row(D_TH, Sp(0.12), r("sin"), Sp(0.15), th(), op("="))
F2_LHS = Row(D_TH, Sp(0.12), r("cos"), Sp(0.15), th(), op("="))
COS_TH = Row(r("cos"), Sp(0.15), th())
SIN_TH = Row(r("sin"), Sp(0.15), th())
SLOT1 = (FX + mwidth(F1_LHS, FS) + mwidth(COS_TH, FS) / 2 + 8, F1Y - 24)
SLOT2 = (FX + mwidth(F2_LHS, FS) + 26, F2Y - 24)


def card_arc(t, t0, p0, p1, dur=1.0, peak=220.0):
    u = clamp((t - t0) / dur)
    return (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - peak * 4 * u * (1 - u)), u


def slot_box(ctx, x, y, w, h, a):
    if a <= 0.003:
        return
    p = paint(CREAM, 0.6 * a, 2.5)
    p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
    ctx.c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 10, 10), p)


def arrow_pts(ctx, p0, p1, rgb, a, w=6, head=22, glow=0.4, dash=False):
    if a <= 0.003 or math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 4:
        return
    if dash:
        kit.dashed(ctx.c, *p0, *p1, rgb, a, w * 0.6, 12, 9)
        return
    kit.arrow(ctx, p0, p1, rgb, a, w, head, glow=glow)


def draw_SINE(ctx, t):
    c = ctx.c
    follow = smoother(clamp((t - C("follow")) / 1.5))
    ride_cu = vis(t, C("circle") - 0.3, T_LAND + 0.3, 0.7, 0.8)
    fx = lerp(1030.0, CAMW[0], follow); fy = lerp(470.0, CAMW[1], follow); z = lerp(1.3, CAMW[2], follow)
    fx = lerp(fx, 430.0, 0.85 * ride_cu); fy = lerp(fy, 470.0, 0.85 * ride_cu); z = lerp(z, 1.75, ride_cu)
    a_now = theta(t)
    q = wheel_pt(a_now)
    with kit.cam(ctx, fx, fy, 960, 540, z):
        fair.world(ctx, DECK, t, lights=1.0 - 0.6 * smooth(clamp((t - C("wassin") + 0.1) / 0.6)))
        # ---- the wheel (revealed at "follow") and the wave
        wa = smooth(clamp((t - C("follow") + 0.2) / 0.8))
        fair.wheel(ctx, HUB[0], HUB[1], R, a_now - math.pi / 2, wa, t)
        wave = [wave_pt(2 * math.pi * i / 240) for i in range(241)]
        hk.draw_pts(ctx, wave, SKY, 1.0 - 0.45 * smooth(clamp((t - C("trace")) / 0.5)), 5.5, 0.4)
        mdraw(ctx, SIN_TH, WX0 + K * 2.45 + 20, DECK - R * math.sin(2.45) - 30, 50, SKY, 1.0)
        for k in range(1, 5):
            xk = WX0 + K * k * math.pi / 2
            c.drawLine(xk, DECK - 8, xk, DECK + 8, paint(CREAM, 0.6, 2))
        for k, lab in ((1, Frac(T("π", "lmm"), r("2"))), (2, T("π", "lmm")), (4, Row(r("2"), T("π", "lmm")))):
            mdraw(ctx, lab, WX0 + K * k * math.pi / 2, DECK + 58 if k != 1 else DECK + 50, 36, CREAM, 0.75, "c")
        # the pen at the wave and its projection from the gondola
        if wa > 0:
            ph = a_now % (2 * math.pi)
            pen = wave_pt(ph)
            kit.dashed(c, q[0], q[1], pen[0], pen[1], CREAM, 0.45 * wa, 2, 10, 8)
            c.drawCircle(*pen, 9, paint(YELLOW, wa)); ctx.g.drawCircle(*pen, 26, paint(YELLOW, 0.8 * wa))
            mdraw(ctx, th(), HUB[0] + 46 * math.cos(ph / 2) + 4, HUB[1] - 46 * math.sin(ph / 2) + 12, 40, CREAM,
                  wa * vis(t, C("sinang") - 0.2, C("trace"), 0.3, 0.3), "c")
        # ---- the peak: tape and plank
        pk = 1.0 - smooth(clamp((t - C("follow") - 0.4) / 0.6))
        if pk > 0:
            c.drawCircle(*PEAK, 11, paint(CREAM, pk)); ctx.g.drawCircle(*PEAK, 30, paint(SKY, pk))
            tu = smoother(clamp((t - C("h1") + 0.3) / 0.7))
            if tu > 0:
                fair.tape(ctx, PEAK[0], DECK, PEAK[0], DECK - R * tu, pk)
                if t > C("h1"):
                    sc, al = kit.pop(t, C("h1"))
                    text(ctx, "height 1", PEAK[0] - 30, DECK - R / 2, 46 * sc, YELLOW, al * pk, "r", "disp_sb")
            pl = smooth(clamp((t - C("s0") + 0.5) / 0.3))
            if pl > 0:
                drop = 30 * (1 - smoother(clamp((t - C("s0") + 0.4) / 0.4)))
                fair.plank(ctx, PEAK[0], PEAK[1] - drop, 0.0, 170, pl * pk, val="slope 0" if t > C("s0") else None, slope=0.0)
        # ---- legs, arc, velocity (following the point)
        foot = (q[0], DECK)
        leg_a = vis(t, C("sinang") - 0.1, C("trace") - 0.2, 0.3, 0.4) * wa
        cos_a = vis(t, C("cosang") - 0.1, C("trace") - 0.2, 0.3, 0.4) * wa
        quiet = 1.0 - vis(t, C("radarrow") - 0.3, C("equals") - 0.4, 0.3, 0.3)     # labels step aside for the arrow work
        if leg_a > 0:
            c.drawLine(*q, *foot, paint(SKY, leg_a, 6)); ctx.g.drawLine(*q, *foot, paint(SKY, 0.5 * leg_a, 8))
            mdraw(ctx, SIN_TH, foot[0] + 16, (q[1] + DECK) / 2 + 14, 42, SKY, leg_a * quiet)
        lab_cos_a = cos_a * quiet * (1 - smooth(clamp((t - C("iscos") + 0.55) / 0.15)))
        if cos_a > 0:
            c.drawLine(*HUB, *foot, paint(PINK, cos_a, 7)); ctx.g.drawLine(*HUB, *foot, paint(PINK, 0.5 * cos_a, 9))
            mdraw(ctx, COS_TH, (HUB[0] + foot[0]) / 2, DECK - 16, 42, PINK, lab_cos_a, "c")
        ra = vis(t, C("rad") - 0.1, C("vel") - 0.3, 0.3, 0.4) * wa
        if ra > 0:
            arc = skia.Path()
            arc.addArc(skia.Rect.MakeLTRB(HUB[0] - R, HUB[1] - R, HUB[0] + R, HUB[1] + R), -math.degrees(a_now), math.degrees(1.0))
            c.drawPath(arc, paint(YELLOW, ra, 10)); ctx.g.drawPath(arc, paint(YELLOW, 0.8 * ra, 14))
            lab = "1 radian each second" if t < C("unitdist") - 0.2 else "1 unit of arc each second"
            text(ctx, lab, HUB[0], HUB[1] - R - 60, 40, YELLOW, ra, "c", "disp_sb")
        # radius arrow
        rad_a = wa * (0.55 + 0.45 * vis(t, C("radarrow") - 0.1, C("haveval"), 0.2, 0.4))
        arrow_pts(ctx, HUB, q, CREAM, rad_a, 4, 16, glow=0.15)
        vel_a = vis(t, C("vel") - 0.1, T3 + 1.2, 0.3, 0.3) * wa
        if vel_a > 0:
            tipv = (q[0] - R * math.sin(a_now), q[1] - R * math.cos(a_now))
            arrow_pts(ctx, q, tipv, YELLOW, vel_a, 7, 26)
            qa = vis(t, C("quarter") - 0.1, T3 + 1.2, 0.3, 0.3)
            if qa > 0:
                ux, uy = math.cos(a_now), -math.sin(a_now)
                vx, vy = -math.sin(a_now), -math.cos(a_now)
                s_ = 22
                p1 = (q[0] - ux * s_, q[1] - uy * s_); p2 = (p1[0] + vx * s_, p1[1] + vy * s_); p3 = (q[0] + vx * s_, q[1] + vy * s_)
                pp = skia.Path(); pp.moveTo(*p1); pp.lineTo(*p2); pp.lineTo(*p3)
                c.drawPath(pp, paint(CREAM, qa * vel_a, 3))
            sa = vis(t, C("speed1") - 0.1, T3 + 1.2, 0.3, 0.3) * vel_a
            text(ctx, "speed 1", tipv[0] + 20, tipv[1] - 10, 40, YELLOW, sa, "l", "disp_sb")
        # ---- the copy: a quarter turn, carried to the point
        cpa = vis(t, C("radarrow") + 0.2, C("x1"), 0.3, 0.5)
        if cpa > 0 and t < C("horiz") - 0.2:
            tail, tip = copy_geom(t)
            done = smooth(clamp((t - C("haveval") + 0.2) / 0.4))
            arrow_pts(ctx, tail, tip, YELLOW if done > 0.5 else LILAC, cpa, 7, 26, dash=done < 0.5 and t < C("movecopy") + 1.0)
            if done > 0:
                text(ctx, "velocity", tip[0] + 18, tip[1] - 8, 44, YELLOW, done * cpa * vis(t, C("haveval"), C("vcomp") - 0.2, 0.3, 0.3),
                     "l", "disp_sb")
            if t < C("movecopy") + 1.0 and t > C("rot90"):
                rot = smoother(clamp((t - C("rot90")) / 0.9))
                arc = skia.Path()
                arc.addArc(skia.Rect.MakeLTRB(HUB[0] - 60, HUB[1] - 60, HUB[0] + 60, HUB[1] + 60), -math.degrees(TH0),
                           -90 * rot)
                c.drawPath(arc, paint(LILAC, 0.8 * cpa * (1 - smooth(clamp((t - C("movecopy")) / 0.5))), 3))
                text(ctx, "90°", HUB[0] - 30, HUB[1] - 80, 38, LILAC, cpa * (1 - smooth(clamp((t - C("movecopy")) / 0.5))) * rot, "c",
                     "disp_sb")
        # vertical and horizontal components of the velocity at the stopped point
        vca = vis(t, C("vcomp") - 0.1, C("wassin") + 3.5, 0.3, 0.5)
        if vca > 0:
            vtop = (PTH[0], PTH[1] - R * math.cos(TH0))
            arrow_pts(ctx, PTH, vtop, PINK, vca, 7, 24)
            arrow_pts(ctx, PTH, (PTH[0] - R * math.sin(TH0), PTH[1]), CORAL, 0.5 * vca, 4, 16, dash=True)
            text(ctx, "vertical part", vtop[0] + 18, vtop[1] + 10, 38, PINK, vca * vis(t, C("vcomp"), C("equals"), 0.3, 0.4),
                 "l", "disp_sb")
        # Pip's tape along the deck leg, then raised beside the vertical part: equal
        if T_PULL0 - 0.1 < t < C("iscos") + 1.0:
            tp = clamp((pipB.root(t)[0] + 34 - HUB[0]) / (FOOT[0] - HUB[0]))
            up = smoother(clamp((t - C("hcomp") - 0.4) / 0.9))
            L = (FOOT[0] - HUB[0]) * tp
            ta = 1.0 - smooth(clamp((t - C("iscos") - 0.2) / 0.5))
            if up <= 0:
                fair.tape(ctx, HUB[0], DECK - 30, HUB[0] + L, DECK - 30, ta)
            else:
                # the measured length lifts and turns upright beside the vertical part
                bx = lerp(HUB[0], PTH[0] + 30, up); by = lerp(DECK - 30, PTH[1], up)
                ang = lerp(0.0, -math.pi / 2, up)
                fair.tape(ctx, bx, by, bx + L * math.cos(ang), by + L * math.sin(ang), ta, case=False)
                if up >= 1:
                    sc, al = kit.pop(t, C("hcomp") + 1.35)
                    text(ctx, "=", PTH[0] + 15, PTH[1] - L / 2 + 12, 60 * sc, YELLOW, al * ta, "c", "disp_sb", glow=0.4)
        # ---- formula 1: d/dθ sin θ = cos θ (the card thrown in by Pip)
        f1a = smooth(clamp((t - C("wassin") + 0.1) / 0.4))
        if f1a > 0:
            mdraw(ctx, F1_LHS, FX, F1Y, FS, CREAM, f1a)
            landed = t >= C("appeared") - 0.05
            if not landed:
                slot_box(ctx, SLOT1[0], SLOT1[1], mwidth(COS_TH, FS) + 30, FS * 1.1, f1a)
            else:
                mdraw(ctx, COS_TH, SLOT1[0], F1Y, FS, PINK, 1.0, "c")
                g = there_and_back(clamp((t - C("appeared") + 0.05) / 1.0))
                if g > 0:
                    kit.glow_ring(ctx, SLOT1[0], SLOT1[1], 90, PINK, g)
        if C("iscos") - 0.55 < t < C("appeared"):
            if t < T_THROW1:
                hp = pipB.hand(t, "N")
                fair.fcard(ctx, COS_TH, hp[0], hp[1] - 24, 40, 1.0, PINK, PINK)
            else:
                p0 = pipB.hand(T_THROW1, "N")
                qq, u = card_arc(t, T_THROW1, (p0[0], p0[1] - 24), SLOT1, C("appeared") - T_THROW1 - 0.05, 260)
                fair.fcard(ctx, COS_TH, qq[0], qq[1], lerp(40, FS * 0.8, u), 1.0, PINK, PINK, rot=360 * smoother(u))
        # ---- checkpoints: top, right edge, left edge
        rows = [(C("top") + 0.8, C("v0"), "top:", "height 1, vertical velocity 0"),
                (C("right") + 1.0, C("v1"), "right edge:", "height 0, vertical velocity 1"),
                (C("left") + 0.9, C("left") + 1.0, "left edge:", "vertical velocity −1")]
        ra_ = 1.0 - smooth(clamp((t - C("trace") - 0.2) / 0.5))
        for k, (t0, t1, a_lab, b_lab) in enumerate(rows):
            al = smooth(clamp((t - t0) / 0.4)) * ra_
            if al > 0:
                y = 300 + 48 * k
                text(ctx, a_lab, 1000, y, 40, CREAM, al, "l", "disp_sb")
                text(ctx, b_lab, 1000 + kit.width(a_lab, 40, "disp_sb") + 16, y, 40, YELLOW if k < 2 else CORAL,
                     al * smooth(clamp((t - t1 + 0.3) / 0.4)), "l", "disp_sb")
        chk = vis(t, C("top"), C("trace") + 0.3, 0.3, 0.4)
        if chk > 0:
            tipv = (q[0] - R * math.sin(a_now), q[1] - R * math.cos(a_now))
            arrow_pts(ctx, q, tipv, YELLOW, chk, 7, 26)
        # ---- the traced cosine
        if t > T_TRACE0:
            u = clamp((t - T_TRACE0) / (T_TRACE1 - T_TRACE0))
            cp = [(WX0 + K * 2 * math.pi * i / 240, DECK - R * math.cos(2 * math.pi * i / 240)) for i in range(241)]
            hk.draw_pts(ctx, hk.grown(cp, u), PINK, 1.0, 5.5, 0.45, tip=u < 1)
            if u < 1:
                tipv = (q[0] - R * math.sin(a_now), q[1] - R * math.cos(a_now))
                arrow_pts(ctx, q, tipv, YELLOW, 1.0, 7, 26)
                vv = (q[0], q[1] - R * math.cos(a_now))
                arrow_pts(ctx, q, vv, PINK, 0.9, 6, 20)
            mdraw(ctx, COS_TH, WX0 + K * 2 * math.pi - 10, DECK - R - 26, 50, PINK, smooth(clamp((t - C("drawcos")) / 0.4)), "r")
        # ---- the horizontal part: minus the height
        hza = vis(t, C("horiz") + 0.6, C("x1"), 0.3, 0.4)
        if hza > 0:
            arrow_pts(ctx, PTH, (PTH[0] - R * math.sin(TH0), PTH[1]), CORAL, hza, 7, 24)
            text(ctx, "horizontal part", PTH[0] - R * math.sin(TH0) / 2, PTH[1] - 30, 38, CORAL, hza, "c", "disp_sb")
            hu = smoother(clamp((t - C("negh")) / 1.0))
            hgt = R * math.sin(TH0)
            ang = lerp(-math.pi / 2, 0.0, hu)
            base = (lerp(PTH[0], PTH[0], hu), lerp(DECK, PTH[1] + 34, hu))
            tipx = (base[0] + hgt * math.cos(ang), base[1] + hgt * math.sin(ang))
            c.drawLine(*base, *tipx, paint(SKY, hza, 6))
            if hu >= 1:
                sc, al = kit.pop(t, C("negh") + 1.0)
                text(ctx, "−height", PTH[0] + hgt + 14, PTH[1] + 44, 40 * sc, SKY, al * hza, "l", "disp_sb")
        # ---- formula 2: d/dθ cos θ = − sin θ (Pip plants the minus)
        f2a = smooth(clamp((t - C("negsin") + 0.1) / 0.4))
        if f2a > 0:
            mdraw(ctx, F2_LHS, FX, F2Y, FS, CREAM, f2a)
            mdraw(ctx, SIN_TH, SLOT2[0] + 46, F2Y, FS, SKY, f2a)
            if t < C("minus") - 0.05:
                slot_box(ctx, SLOT2[0], SLOT2[1], 56, 64, f2a)
            else:
                text(ctx, "−", SLOT2[0], F2Y - 4, FS * 1.1, CORAL, 1.0, "c", "disp_sb", glow=0.3 * there_and_back(
                    clamp((t - C("minus")) / 1.0)))
                mv = vis(t, C("minus") + 0.3, C("x1"), 0.3, 0.4)
                if mv > 0:
                    top = wheel_pt(math.pi / 2)
                    kit.arrow(ctx, (top[0] + 70, top[1] - 26), (top[0] - 70, top[1] - 26), CORAL, mv, 6, 22, glow=0.3, bend=-0.15)
                    text(ctx, "moving left at the top", top[0], top[1] - 64, 38, CORAL, mv, "c", "disp_sb")
        if C("minus") - 1.2 < t < C("minus"):
            minus = T("−", "lmm")
            if t < T_THROW2:
                hp = pipB.hand(t, "N")
                fair.fcard(ctx, minus, hp[0], hp[1] - 24, 46, smooth(clamp((t - C("minus") + 1.2) / 0.2)), CORAL, CORAL)
            else:
                p0 = pipB.hand(T_THROW2, "N")
                qq, u = card_arc(t, T_THROW2, (p0[0], p0[1] - 24), SLOT2, C("minus") - T_THROW2, 200)
                fair.fcard(ctx, minus, qq[0], qq[1], 46, 1.0, CORAL, CORAL, rot=360 * smoother(u))
        # ---- the gondola and Pip (A rides it; B works on the deck)
        if wa > 0:
            floor = fair.gondola_back(ctx, q[0], q[1], wa)
        if t < T_SWAP:
            pipA.draw(c, t)
        else:
            pipB.draw(c, t)
        if wa > 0:
            fair.gondola_front(ctx, q[0], q[1], wa)
        # stopwatch while timing one radian
        swa = vis(t, C("rad") - 0.1, C("rad") + 2.6, 0.2, 0.3)
        if swa > 0 and t >= T_SWAP:
            hp = pipB.hand(t, "N")
            hp = (hp[0], hp[1] - 6)
            secs = max(0.0, t - TA0)
            kit.stopwatch(ctx, hp[0] + 6, hp[1] - 22, 26, f"{secs % 60:4.1f}s", swa)
        # reaction marks
        if t < T_SWAP:
            hh = pipA.joints(t)["head"]
        else:
            hh = pipB.joints(t)["head"]
        fair.mark(ctx, "!", hh[0], hh[1] - 50, t, C("appeared") + 0.3, YELLOW)
        fair.mark(ctx, "!", hh[0], hh[1] - 50, t, C("drawcos") + 0.6, PINK)
