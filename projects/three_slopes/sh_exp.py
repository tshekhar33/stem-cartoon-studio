"""EXP (1:33-2:30) and LOG (2:30-3:51), one continuous picture.

EXP: the wheel's rim unrolls into the eˣ coaster track; Pip rides the cart. Gain triangles over a fixed step at
height 1 and at height 2 (twice as high, twice the gain); rates 2 : 1; the step shrinks and the triangles become
planks; slope = k × height; the base flexes, Pip throws in the "e"; k = 1; at input 1 height and slope are both
2.718; slope dots land on the curve; the self-copy; the cart's two dials agree as it climbs.

LOG: the cart rolls back ("reverse the question"); the stopwatch forward, the flagpole backward; Pip flips the
board across y = x into the ln hill; ½ s per unit at position 2, ¼ at 4; the magnified piece, the fraction card
flipped (reciprocals); forward rate x, backward 1/x; Pip throws 1/x into d/dx ln x; he walks the flattening hill;
x ≤ 0 is never reached; "seconds per unit" and the know/ask swap."""
import math

import skia

from film_base import *
import kit
import hk
import fair
import sh_sine as SN
from hk import T, Row, Sup, Frac, Sp, v, r, op, ex, mdraw, mwidth, TEAL, SKY, GOLD, LILAC
from kit import paint, text, CREAM, YELLOW, CORAL, NAVY_D
from fair import PINK
from mograph.stickrig3 import POSES, P

DECK = 800.0
SU = 150.0
OX = 900.0
G = hk.Graph(OX, DECK, SU, SU)
XL, XR = -3.2, 1.45
LN2 = math.log(2)


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


# ---- the base flexes, then settles on e ----------------------------------------------------------------------------
def base_now(t):
    if t < C("base") - 0.3 or t > C("e") + 0.1:
        return math.e
    return kf(t, [(C("base") - 0.3, math.e), (C("base") + 0.4, 2.0), (C("base") + 1.1, 3.0), (C("e") - 0.4, 2.4),
                  (C("e") + 0.1, math.e)], smoother)


def f_exp(x, t):
    return base_now(t) ** x


# ---- the cart (data x along the track) -------------------------------------------------------------------------------
T_GROW0 = C("growth")
T_TRACK = T_GROW0 + 1.6
CART_KEYS = [(0.0, -0.7), (C("mult") - 0.9, -0.7), (C("mult") - 0.1, 0.0), (C("twice"), 0.0), (C("twice") + 0.9, LN2),
             (C("one1") - 0.6, LN2), (C("one1") + 0.2, 0.0), (C("in1") - 0.2, 0.0), (C("in1") + 0.8, 1.0),
             (C("readouts"), 1.0), (C("climbs") + 0.6, 1.3), (C("reverse"), 1.3), (C("reverse") + 2.0, -0.7)]


def cart_x(t):
    if t > C("reverse"):
        u = clamp((t - C("reverse")) / 2.0)
        return lerp(1.3, -0.7, u * u * (3 - 2 * u) if u < 1 else 1.0)
    return kf(t, CART_KEYS, smoother)


def cart_pose(t):
    x = cart_x(t)
    y = f_exp(x, t)
    s = math.log(base_now(t)) * y
    q = G.P(x, y)
    ang = fair.slope_angle(s)
    return q, ang


def cart_floor(t):
    q, ang = cart_pose(t)
    nx, ny = math.sin(ang), -math.cos(ang)
    return (q[0] + nx * 14, q[1] + ny * 14)


# ---- Pip ---------------------------------------------------------------------------------------------------------------
pip = hk.pip_at(160.0, 1150.0, DECK, -1.0)
pip.key(C("x1") - 1.0, POSES["stand"])
X_WAIT = G.X(-0.7) - 6
t_run = pip.walk(T_GROW0 + 0.15, X_WAIT, pace="brisk")
CROUCH = P(hN=60, kN=95, hF=50, kF=100, lean=40, curve=0.14, head=-14, sN=50, eN=20, sF=35, eF=24)
T_HOP = max(t_run + 0.1, C("expc") + 0.3)
pip.key(T_HOP, CROUCH)
pip.key(T_HOP + 0.25, POSES["stand"])
T_IN = T_HOP + 0.7
T_OUTC = C("reverse") + 2.15                 # hops out at the bottom after rolling back


def _hop_in(t):
    u = clamp((t - T_HOP - 0.15) / (T_IN - T_HOP - 0.15))
    fl = cart_floor(T_IN)
    return (lerp(0, fl[0] - X_WAIT, u), lerp(0, fl[1] - DECK, u) - 70 * 4 * u * (1 - u))


pip.offset(T_HOP + 0.15, T_IN - 1e-4, _hop_in)
pip.offset(T_IN, T_OUTC - 1e-4, lambda t: (cart_floor(t)[0] - X_WAIT, cart_floor(t)[1] - DECK))
X_OUT = X_WAIT


def _hop_out(t):
    u = clamp((t - T_OUTC) / 0.45)
    fl = cart_floor(T_OUTC)
    return (lerp(fl[0] - X_WAIT, X_OUT - X_WAIT, u), lerp(fl[1] - DECK, 0, u) - 40 * 4 * u * (1 - u))


T_DOWN = T_OUTC + 0.45
pip.offset(T_OUTC, T_DOWN + 0.7 - 1e-4, lambda t: _hop_out(t) if t < T_DOWN else (X_OUT - X_WAIT, 0.0))
pip.turn(T_IN, 1.0)
WIND = P(sN=-35, eN=75, lean=-5, head=-12, sF=10, eF=30)
T_ECARD = C("e") - 0.75                      # throws the "e" from the cart
pip.key(T_ECARD - 0.35, WIND)
pip.key(T_ECARD, POSES["point_up"], hold=0.15)
pip.key(T_ECARD + 0.6, POSES["stand"])
DOT_XS = [-2.4, -1.6, -0.9, 0.35, 1.25]
T_DOTS = [C("plot") + 0.15 + 0.55 * k for k in range(len(DOT_XS))]
for td in T_DOTS:
    pip.key(td - 0.2, WIND)
    pip.key(td, POSES["point"], hold=0.05)
pip.key(T_DOTS[-1] + 0.5, POSES["stand"])
pip.add(C("shrink") - 0.1, C("shrink") + 1.7, lambda t: {"sN": 40 * math.sin(clamp((t - C("shrink") + 0.1) / 1.8) * math.pi),
                                                       "eN": 50 * math.sin(clamp((t - C("shrink") + 0.1) / 1.8) * math.pi)})
pip.look(C("mult"), C("sameprop") + 1.0, lambda t: G.P(0.35, 1.6))
pip.look(C("const"), C("e") + 0.4, (1500.0, 260.0))
pip.look(C("plot"), C("selfcopy"), lambda t: G.P(-1.0, 0.5))
pip.key(T_OUTC - 0.05, POSES["stand"])
pip.key(T_DOWN, CROUCH)
pip.key(T_DOWN + 0.35, POSES["stand"])
# LOG: stopwatch, the flagpole, the flip, the ln hill
WATCH = (T_DOWN + 0.3, C("whichclock") - 0.6)
pip.turn(T_DOWN + 0.1, 1.0)
pip.grip(WATCH[0], WATCH[1], "N", lambda t: (pip.root(t)[0] + 30, pip.root(t)[1] - 128))
t_pole = pip.walk(C("whichclock") - 0.9, OX - 46, pace="walk")
PULL0, PULL1 = C("whichclock") - 0.1, C("whichclock") + 1.3
pip.grip(PULL0, PULL1, "N", lambda t: (OX - 8, DECK - 150 + 40 * math.sin(clamp((t - PULL0) / (PULL1 - PULL0)) * 3 * math.pi)))
pip.grip(PULL0, PULL1, "F", lambda t: (OX - 8, DECK - 120 + 40 * math.sin(clamp((t - PULL0) / (PULL1 - PULL0)) * 3 * math.pi + 2)))
FLIP0 = C("natlog") - 0.2
FLIP1 = FLIP0 + 1.3
HANDLE = (0.8, 0.0)


def flip_map(x, y, phi):
    """rotate the board about the line y = x by phi (0 = as drawn, pi = transposed), with a little perspective"""
    a = (x + y) / 2.0
    b = (x - y) / 2.0
    bz = b * math.cos(phi)
    z = b * math.sin(phi)
    k = 1.0 / (1.0 + 0.06 * z)
    xx, yy = a + bz, a - bz
    return xx * k, yy * k


def flip_phi(t):
    return math.pi * in_out_cubic(clamp((t - FLIP0) / (FLIP1 - FLIP0)))


def handle_pt(t):
    return G.P(*flip_map(*HANDLE, flip_phi(t)))


t_h = pip.walk(FLIP0 - 1.6, G.X(0.8) + 44, pace="brisk")
pip.turn(t_h + 0.05, -1.0)
pip.grip(FLIP0 - 0.25, FLIP1 + 0.1, "N", handle_pt)
pip.walk(FLIP0 + 0.1, OX + 52, pace="stroll")
# onto the ln hill: walking right, his feet follow the curve where it rises above the deck


def hill_dy(t):
    bx = fair.base_root(pip, t)[0]
    xd = (bx - OX) / SU
    return -SU * max(0.0, math.log(max(xd, 1e-3)))


X2, X4, X55 = G.X(2.0), G.X(4.0), G.X(4.6)
t_x2 = pip.walk(C("pos2") - 1.3, X2, pace="walk")
t_x4 = pip.walk(C("pos4") - 0.4, X4, pace="walk")
CARD_UP = (C("fwd") - 0.3, C("onex") + 1.0)
pip.grip(CARD_UP[0], CARD_UP[1], "N", lambda t: (pip.root(t)[0] + 26, pip.root(t)[1] - 205))
pip.grip(CARD_UP[0], CARD_UP[1], "F", lambda t: (pip.root(t)[0] - 18, pip.root(t)[1] - 205))
T_THROW_LN = C("dln") + 0.1
pip.key(T_THROW_LN - 0.35, WIND)
pip.key(T_THROW_LN, POSES["point_up"], hold=0.15)
pip.key(T_THROW_LN + 0.6, POSES["stand"])
t_x55 = pip.walk(C("larger") + 0.2, X55, pace="stroll")
pip.turn(t_x55 + 0.1, -1.0)
SWAP = (C("exchange") - 0.2, C("exchange") + 1.6)
pip.key(C("timeper") - 0.4, POSES["point_up"], hold=0.6)
pip.key(C("timeper") + 0.6, POSES["stand"])
pip.key(SWAP[0], POSES["shrug"], hold=1.0)
pip.key(SWAP[1], POSES["stand"])
pip.offset(FLIP1 + 0.2, C("c1") + 1.0, lambda t: (0.0, hill_dy(t)))
pip.look(C("piece"), C("fwd"), (560.0, 330.0))
pip.bake(t_end=C("c1") + 1.0)


# ---- formula nodes -----------------------------------------------------------------------------------------------------
def nf(x, d=2):
    return f"{x:.{d}f}"


SL_KH = Row(r("slope"), op("="), v("k"), op("×"), r("height"))
SL_1H = Row(r("slope"), op("="), r("1"), op("×"), r("height"))
D_DX = Frac(v("d"), Row(v("d"), v("x")))
DEXEX = Row(D_DX, Sp(0.1), ex("x"), op("="), ex("x"))
LNX = Row(r("ln"), Sp(0.17), v("x"))
DLN_L = Row(D_DX, Sp(0.1), LNX, op("="))
INVX = Frac(r("1"), v("x"))
DP, DT = Row(T("Δ", "lmm"), r("position")), Row(T("Δ", "lmm"), r("time"))
F_FWD, F_BWD = Frac(DP, DT), Frac(DT, DP)
F_FWD_D = Frac(Row(v("d"), v("p")), Row(v("d"), v("t")))
F_BWD_D = Frac(Row(v("d"), v("t")), Row(v("d"), v("p")))
RATE_X = Row(F_FWD_D, op("="), v("x"))
RATE_1X = Row(F_BWD_D, op("="), Frac(r("1"), v("x")))
PX = 1400.0                                    # the right-hand panel


def card_arc(t, t0, p0, p1, dur=1.0, peak=220.0):
    u = clamp((t - t0) / dur)
    return (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - peak * 4 * u * (1 - u)), u


def tri(ctx, x0, step, t, a, rgb=YELLOW, show_run=True):
    """the gain triangle over [x0, x0 + step] under the curve"""
    if a <= 0.003:
        return
    c = ctx.c
    p0 = G.P(x0, f_exp(x0, t)); p1 = G.P(x0 + step, f_exp(x0 + step, t)); pc = (p1[0], p0[1])
    if show_run:
        c.drawLine(*p0, *pc, paint(CREAM, a, 4))
    c.drawLine(*pc, *p1, paint(rgb, a, 6)); ctx.g.drawLine(*pc, *p1, paint(rgb, 0.6 * a, 8))
    c.drawLine(*p0, *p1, paint(CREAM, 0.5 * a, 2))


CAM0 = (980.0, 540.0, 1.2)                    # eˣ framed close; the camera widens during the flip for the ln hill
CAM1 = (1060.0, 540.0, 1.0)


def cam_now(t):
    u = smoother(clamp((t - FLIP0 + 0.4) / 1.8))
    return tuple(lerp(a, b, u) for a, b in zip(CAM0, CAM1))


def draw_EXP(ctx, t):
    c = ctx.c
    fx_, fy_, z_ = cam_now(t)
    with kit.cam(ctx, fx_, fy_, 960, 540, z_):
        fair.world(ctx, DECK, t)
        log_on = t > FLIP0 - 0.05
        phi = flip_phi(t)
        # ---- the wheel (matching the end of SINE) unrolls into the track
        grow = in_out_cubic(clamp((t - T_GROW0) / 1.6))
        # the wheel exactly where SINE left it (its screen place, mapped into this camera), fading as the track draws
        cw = SN.CAMW
        s_hub = (960 + (SN.HUB[0] - cw[0]) * cw[2], 540 + (SN.HUB[1] - cw[1]) * cw[2])
        hub_w = (CAM0[0] + (s_hub[0] - 960) / CAM0[2], CAM0[1] + (s_hub[1] - 540) / CAM0[2])
        Rw = SN.R * cw[2] / CAM0[2]
        if grow < 1:
            fair.wheel(ctx, hub_w[0], hub_w[1], Rw * (1 - 0.3 * grow), SN.theta(t) - math.pi / 2, 1 - grow, t)
        n = 160
        trk = [G.P(XL + (XR - XL) * i / n, f_exp(XL + (XR - XL) * i / n, t)) for i in range(n + 1)]
        if grow > 0 and not log_on and grow < 1:
            fair.track(ctx, hk.grown(trk, grow), 1.0, YELLOW, ties=True)
        # axes labels (EXP: input / height; LOG before the flip: time / position)
        ax_a = smooth(clamp((t - T_TRACK) / 0.5)) * (1 - smooth(clamp((t - FLIP0) / 0.3)))
        if ax_a > 0:
            c.drawLine(OX, DECK, OX, DECK - 4.7 * SU, paint(CREAM, 0.45 * ax_a, 2.5))
            for k in range(1, 5):
                c.drawLine(OX - 8, G.Y(k), OX + 8, G.Y(k), paint(CREAM, 0.5 * ax_a, 2))
                text(ctx, str(k), OX - 18, G.Y(k) + 12, 34, CREAM, 0.7 * ax_a, "r", "disp_sb")
            for k in (-3, -2, -1, 1):
                c.drawLine(G.X(k), DECK - 8, G.X(k), DECK + 8, paint(CREAM, 0.5 * ax_a, 2))
                text(ctx, str(k).replace("-", "−"), G.X(k), DECK + 46, 34, CREAM, 0.7 * ax_a, "c", "disp_sb")
            lt = smooth(clamp((t - C("reverse") - 0.4) / 0.5))
            text(ctx, "input", G.X(1.45) + 20, DECK + 46, 36, CREAM, 0.8 * ax_a * (1 - lt), "l", "disp_sb")
            text(ctx, "time (clock)", G.X(1.45) + 20, DECK + 46, 36, YELLOW, ax_a * lt, "l", "disp_sb")
            text(ctx, "position", OX - 16, G.Y(4.7) - 10, 36, YELLOW, ax_a * lt, "r", "disp_sb")
        # ---- gain triangles at height 1 and at height 2, the bars, the shrink into planks
        step = kf(t, [(C("shrink") - 0.05, 0.5), (C("shrink") + 1.6, 0.03)], smoother)
        tri_a = vis(t, C("mult") + 0.3, C("const") - 0.3, 0.4, 0.5) * (1 - smooth(clamp((t - C("shrink") - 1.3) / 0.4)))
        ma = vis(t, C("mult") + 0.4, C("twice"), 0.3, 0.3)
        if ma > 0:
            fac = math.exp(0.5)
            text(ctx, f"×{fac:.2f}", G.X(0.25), G.Y(1.35) - 10, 38, YELLOW, ma, "c", "disp_sb")
            text(ctx, "fixed step", G.X(0.25), G.Y(1.0) + 40, 34, CREAM, ma, "c", "disp_sb")
        hb = vis(t, C("twice") + 0.6, C("const") - 0.3, 0.3, 0.4)
        if hb > 0:
            for x0, lab in ((0.0, "1"), (LN2, "2")):
                c.drawLine(G.X(x0), DECK, G.X(x0), G.Y(math.exp(x0)), paint(SKY, 0.8 * hb, 4))
                text(ctx, f"height {lab}", G.X(x0) - 10, G.Y(math.exp(x0)) + 44 if x0 == 0 else G.Y(math.exp(x0)) - 16, 34, SKY, hb,
                     "r", "disp_sb")
        # the rises side by side on the right, ×2
        rb = vis(t, C("twicegain") - 0.1, C("shrink") + 0.4, 0.3, 0.4)
        if rb > 0:
            g1 = (math.exp(0.5) - 1) * SU; g2 = 2 * g1
            for k, (gg, lab) in enumerate(((g1, "gain"), (g2, "2 × gain"))):
                bx = 1330 + 110 * k
                u = smoother(clamp((t - C("twicegain") + 0.1 - 0.2 * k) / 0.6))
                c.drawLine(bx, DECK, bx, DECK - gg * u, paint(YELLOW, rb, 10)); ctx.g.drawLine(bx, DECK, bx, DECK - gg * u, paint(YELLOW, 0.6 * rb, 12))
                text(ctx, lab, bx, DECK - gg * u - 18, 34, YELLOW, rb * u, "c", "disp_sb")
            da = vis(t, C("divide"), C("shrink") + 0.4, 0.3, 0.4)
            if da > 0:
                text(ctx, f"rate {g1 / SU / 0.5:.2f}", 1330, DECK - g1 - 62, 32, CREAM, da, "c", "disp_sb")
                text(ctx, f"rate {g2 / SU / 0.5:.2f}", 1440, DECK - g2 - 62, 32, CREAM, da, "c", "disp_sb")
            ta = vis(t, C("twoone"), C("shrink") + 0.4, 0.3, 0.4)
            if ta > 0:
                sc, al = kit.pop(t, C("twoone"))
                text(ctx, "2 : 1", 1580, DECK - 140, 60 * sc, YELLOW, al * ta, "c", "disp_sb", glow=0.3)
        pl_a = vis(t, C("shrink") + 1.2, C("const") + 0.2, 0.4, 0.5)
        if pl_a > 0:
            if t > C("sameprop"):
                sc, al = kit.pop(t, C("sameprop"))
                text(ctx, "still 2 : 1", G.X(1.3) + 120, G.Y(2.2), 46 * sc, YELLOW, al * pl_a, "c", "disp_sb", glow=0.3)
        # ---- the right panel: slope = k × height; the base; e
        ka = vis(t, C("const") - 0.1, C("plot") - 0.5, 0.4, 0.5)
        if ka > 0:
            one = smooth(clamp((t - C("oneall") + 0.1) / 0.4))
            mdraw(ctx, SL_KH, PX, 210, 60, CREAM, ka * (1 - one), "c")
            mdraw(ctx, SL_1H, PX, 210, 60, CREAM, ka * one, "c")
            if one > 0:
                g = there_and_back(clamp((t - C("oneall")) / 1.0))
                if g > 0:
                    kit.glow_ring(ctx, PX - 30, 190, 60, YELLOW, g)
        ba = vis(t, C("base") - 0.3, C("plot") - 0.5, 0.3, 0.5)
        if ba > 0:
            b = base_now(t)
            landed = t >= C("e") - 0.05
            lhs = Row(v("y"), op("="))
            x0 = PX - 110
            mdraw(ctx, lhs, x0, 330, 64, YELLOW, ba)
            bx = x0 + mwidth(lhs, 64)
            if landed:
                mdraw(ctx, Sup(v("e"), v("x")), bx, 330, 64, YELLOW, ba)
            else:
                mdraw(ctx, Sup(r(nf(b, 1)), v("x")), bx, 330, 64, YELLOW, ba * (1 - smooth(clamp((t - C("e") + 0.6) / 0.3))))
            text(ctx, f"k = {math.log(b):.2f}", PX, 420, 44, GOLD, ba, "c", "disp_sb")
            # one plank at height 1 shows k
            if t < C("one1"):
                fair.plank(ctx, *G.P(0.0, 1.0), fair.slope_angle(math.log(b)), 160,
                           ba * vis(t, C("base") - 0.2, C("one1") - 0.6, 0.3, 0.4), val=f"slope {math.log(b):.2f}", slope=math.log(b))
            o1 = vis(t, C("one1") + 0.1, C("in1") - 0.2, 0.3, 0.3)
            if o1 > 0:
                q1 = G.P(0.0, 1.0)
                kit.card(ctx, q1[0] + 50, q1[1] + 6, 250, 50, o1, border=GOLD, r=20)
                text(ctx, "height 1, slope 1", q1[0] + 175, q1[1] + 42, 34, GOLD, o1, "c", "disp_sb")
        # the "e" card, thrown from the cart into the base slot
        E_SLOT = (PX - 110 + mwidth(Row(v("y"), op("=")), 64) + 18, 305)
        if T_ECARD - 0.7 < t < C("e"):
            if t < T_ECARD:
                hp = pip.hand(t, "N")
                fair.fcard(ctx, v("e"), hp[0], hp[1] - 24, 48, smooth(clamp((t - T_ECARD + 0.7) / 0.2)), YELLOW, YELLOW)
            else:
                p0 = pip.hand(T_ECARD, "N")
                qq, u = card_arc(t, T_ECARD, (p0[0], p0[1] - 24), E_SLOT, C("e") - T_ECARD, 160)
                fair.fcard(ctx, v("e"), qq[0], qq[1], 48, 1.0, YELLOW, YELLOW, rot=360 * smoother(u))
        if C("e") - 0.05 < t < C("e") + 1.0:
            kit.glow_ring(ctx, *E_SLOT, 50, YELLOW, there_and_back(clamp((t - C("e") + 0.05) / 1.0)))
        # ---- input 1: height 2.718 and slope 2.718
        i1 = vis(t, C("in1") + 0.6, C("plot") - 0.2, 0.3, 0.4)
        if i1 > 0:
            p1 = G.P(1.0, math.e)
            hu = smoother(clamp((t - C("e27") + 0.3) / 0.6))
            c.drawLine(G.X(1.0), DECK, G.X(1.0), lerp(DECK, p1[1], hu), paint(SKY, i1, 8))
            text(ctx, "height 2.718", G.X(1.0) + 16, (DECK + p1[1]) / 2, 38, SKY, i1 * hu, "l", "disp_sb")
            su = smooth(clamp((t - C("soslope") + 0.2) / 0.4))
            if su > 0:
                # the slope triangle: run 1 to the left, rise 2.718
                p0 = G.P(0.0, math.e - math.e)
                q0 = (G.X(0.0), p1[1] + math.e * SU)
                c.drawLine(*q0, G.X(1.0), q0[1], paint(CREAM, i1 * su, 3))
                c.drawLine(*q0, *p1, paint(GOLD, i1 * su, 4))
                text(ctx, "run 1", G.X(0.5), q0[1] + 40, 34, CREAM, i1 * su, "c", "disp_sb")
                kit.card(ctx, p1[0] + 70, p1[1] + 40, 220, 50, i1 * su, border=GOLD, r=20)
                text(ctx, "slope 2.718", p1[0] + 180, p1[1] + 76, 34, GOLD, i1 * su, "c", "disp_sb")
        # ---- d/dx eˣ = eˣ
        dx_a = vis(t, C("dexex") - 0.1, C("reverse"), 0.4, 0.5)
        if dx_a > 0:
            mdraw(ctx, DEXEX, PX, 545, 72, YELLOW, dx_a, "c")
        # ---- slope dots thrown from the cart land on the curve
        for k, (xd, td) in enumerate(zip(DOT_XS, T_DOTS)):
            if t < td:
                continue
            land = td + 0.55
            tgt = G.P(xd, math.exp(xd))
            dot_a = vis(t, td, C("selfcopy") + 3.0, 0.1, 0.5)
            if t < land:
                qq, u = card_arc(t, td, pip.hand(td, "N"), tgt, 0.55, 120)
                c.drawCircle(*qq, 9, paint(GOLD, dot_a))
            else:
                c.drawCircle(*tgt, 10, paint(GOLD, dot_a)); ctx.g.drawCircle(*tgt, 28, paint(GOLD, 0.8 * dot_a))
                kit.ring(ctx, *tgt, t, land, GOLD, 8, 60, 0.6, 3)
                text(ctx, f"slope {math.exp(xd):.2f}", tgt[0] - 16, tgt[1] - 24, 32, GOLD,
                     dot_a * vis(t, land, land + 2.5, 0.2, 0.4), "r", "disp_sb")
        sca = vis(t, C("selfcopy") - 0.1, C("readouts"), 0.4, 0.5)
        if sca > 0:
            dy = 260 * (1 - smoother(clamp((t - C("selfcopy")) / 1.6)))
            ghost = [(G.X(x), G.Y(math.exp(x)) - dy) for x in [XL + (XR - XL) * i / 120 for i in range(121)]]
            hk.draw_pts(ctx, ghost, LILAC, 0.8 * sca, 4, 0.3, dash=[14, 10])
            text(ctx, "slope curve", G.X(-1.2), G.Y(math.exp(-1.2)) - dy - 26, 36, LILAC, sca, "c", "disp_sb")
        # ---- LOG, before the flip: the stopwatch forward, the flagpole backward
        fw = vis(t, C("whichpos") - 0.1, FLIP0, 0.3, 0.3)
        if fw > 0:
            pt = G.P(LN2, 2.0)
            u = smoother(clamp((t - C("whichpos")) / 0.8))
            kit.arrow(ctx, (G.X(LN2), DECK), (G.X(LN2), lerp(DECK, pt[1], u)), YELLOW, fw * (1 - 0.6 * smooth(clamp((t - C("whichclock")) / 0.4))), 5, 18)
            if u >= 1:
                kit.arrow(ctx, pt, (OX + 12, pt[1]), YELLOW, fw * (1 - 0.6 * smooth(clamp((t - C("whichclock")) / 0.4))), 5, 18)
            text(ctx, "0.69 s  →  position 2", G.X(1.1), G.Y(2.6), 40, YELLOW, fw * u, "l", "disp_sb")
        if WATCH[0] < t < WATCH[1] + 0.3:
            hp = pip.hand(t, "N")
            kit.stopwatch(ctx, hp[0] + 4, hp[1] - 28, 28, "0.69s", vis(t, WATCH[0], WATCH[1], 0.2, 0.3))
        bw = vis(t, C("whichclock") - 0.3, FLIP0 + 0.1, 0.3, 0.3)
        if bw > 0:
            fu = smoother(clamp((t - PULL0) / (PULL1 - PULL0)))
            fy = lerp(DECK - 40, G.Y(2.0) - 16, fu)
            fair.flag(ctx, OX + 4, fy, bw, t)
            if fu >= 1:
                u2 = smoother(clamp((t - PULL1) / 0.7))
                pt = G.P(LN2, 2.0)
                kit.arrow(ctx, (OX + 60, pt[1] + 16), (lerp(OX + 60, pt[0], u2), pt[1] + 16), CORAL, bw, 5, 18)
                if u2 >= 1:
                    u3 = smoother(clamp((t - PULL1 - 0.7) / 0.6))
                    kit.arrow(ctx, (pt[0] + 14, pt[1]), (pt[0] + 14, lerp(pt[1], DECK, u3)), CORAL, bw, 5, 18)
                    if u3 >= 1:
                        text(ctx, "clock: 0.693 s", pt[0] + 30, DECK - 30, 40, CORAL, bw, "l", "disp_sb", glow=0.2)
        # ---- the flip across y = x: the eˣ track becomes the ln hill
        if log_on:
            xs = [-3.5 + (math.log(6.0) + 3.5) * i / 160 for i in range(161)]
            if phi < math.pi - 1e-3:
                pts = [G.P(*flip_map(x, math.exp(x), phi)) for x in xs]
                hk.draw_pts(ctx, pts, tuple(lerp(p, q, phi / math.pi) for p, q in zip(YELLOW, TEAL)), 1.0, 5.5, 0.4)
                ax = [G.P(*flip_map(0, yy, phi)) for yy in (0, 4.7)]
                hk.draw_pts(ctx, ax, CREAM, 0.45, 2.5, 0.0)
                diag = [G.P(-1.2, -1.2), G.P(4.3, 4.3)]
                kit.dashed(c, *diag[0], *diag[1], CREAM, 0.4 * there_and_back(clamp((t - FLIP0 + 0.3) / 1.9)), 2, 12, 10)
            else:
                ln_pts = [G.P(x, math.log(x)) for x in [0.03 + (6.0 - 0.03) * i / 220 for i in range(221)]]
                hk.draw_pts(ctx, ln_pts, TEAL, 1.0, 5.5, 0.4)
                mdraw(ctx, LNX, G.X(6.0) - 10, G.Y(math.log(6.0)) - 30, 52, TEAL, 1.0, "r")
                la = smooth(clamp((t - C("inpos") + 0.1) / 0.4))
                text(ctx, "position", G.X(6.0), DECK + 50, 38, YELLOW, la, "r", "disp_sb")
                for k in range(1, 7):
                    c.drawLine(G.X(k), DECK - 8, G.X(k), DECK + 8, paint(CREAM, 0.5, 2))
                    if k in (2, 4):
                        text(ctx, str(k), G.X(k), DECK + 46, 34, CREAM, 0.7, "c", "disp_sb")
                c.drawLine(OX, DECK + 150, OX, G.Y(1.9), paint(CREAM, 0.45, 2.5))
                text(ctx, "time", OX - 16, G.Y(1.9) + 10, 38, YELLOW, smooth(clamp((t - C("outtime") + 0.1) / 0.4)), "r", "disp_sb")
        # ---- LOG: ½ s per unit at 2, ¼ at 4
        def ln_plank(xd, a, label):
            fair.plank(ctx, *G.P(xd, math.log(xd)), fair.slope_angle(1 / xd), 150, a, val=label, slope=1 / xd)
        p2a = vis(t, C("pos2") - 0.1, C("piece") - 0.3, 0.3, 0.4)
        if p2a > 0:
            q2 = G.P(2.0, LN2)
            c.drawCircle(*q2, 10, paint(CREAM, p2a)); ctx.g.drawCircle(*q2, 26, paint(TEAL, p2a))
            text(ctx, "2 units per second", q2[0] - 40, q2[1] - 110, 38, YELLOW, p2a * smooth(clamp((t - C("two")) / 0.4)), "r",
                 "disp_sb")
            hf = smooth(clamp((t - C("half") + 0.1) / 0.4))
            text(ctx, "½ second per unit", q2[0] - 40, q2[1] - 62, 40, TEAL, p2a * hf, "r", "disp_sb", glow=0.2)
        p4a = vis(t, C("pos4") - 0.1, C("piece") - 0.3, 0.3, 0.4)
        if p4a > 0:
            q4 = G.P(4.0, math.log(4.0))
            text(ctx, "4 units per second", q4[0] - 60, q4[1] - 150, 38, YELLOW, p4a, "r", "disp_sb")
            qs = smooth(clamp((t - C("quartersec") + 0.1) / 0.4))
            text(ctx, "¼ second per unit", q4[0] - 60, q4[1] - 104, 40, TEAL, p4a * qs, "r", "disp_sb", glow=0.2)
        fa = vis(t, C("faster") - 0.2, C("piece") - 0.3, 0.3, 0.4)
        if fa > 0:
            text(ctx, "faster  →  less clock per unit", 1300, 250, 44, CREAM, fa, "c", "disp_sb")
        # planks left behind along the hill (larger inputs, flatter)
        for xd, t0, lab in ((2.0, C("half"), "½"), (4.0, C("quartersec"), "¼"), (1.0, C("larger") + 0.3, "1"),
                            (3.0, C("larger") + 0.8, "⅓"), (4.6, C("flattens") - 0.4, "0.22")):
            pa_ = vis(t, t0, C("c1") + 1.0, 0.3, 0.5) * (1 - vis(t, C("piece") - 0.3, C("larger"), 0.3, 0.4) if xd in (2.0, 4.0) else 1)
            if t > t0 and pa_ > 0 and (xd in (2.0, 4.0) or t > C("larger")):
                ln_plank(xd, pa_, lab)
        lg = vis(t, C("flattens") - 0.1, C("c1") + 1.0, 0.3, 0.5)
        if lg > 0:
            text(ctx, "keeps rising, but flattens", 1250, 340, 44, TEAL, lg * (1 - smooth(clamp((t - C("timeper") + 0.5) / 0.4))), "c", "disp_sb")
        # ---- the magnified piece and the fraction cards
        mg = vis(t, C("piece") - 0.1, C("posx") - 0.3, 0.4, 0.5)
        if mg > 0:
            zoom = kf(t, [(C("shrink2"), 1.0), (C("shrink2") + 1.6, 3.0)], smoother)
            cx_, cy_, rr = 520.0, 330.0, 170.0
            cxs = cx_ - 40
            x3 = 3.0
            q3 = G.P(x3, math.log(x3))
            c.drawRect(skia.Rect.MakeXYWH(q3[0] - 22, q3[1] - 22, 44, 44), paint(CREAM, 0.8 * mg, 2))
            kit.dashed(c, q3[0] - 22, q3[1] - 22, cx_ + rr * 0.7, cy_ + rr * 0.7, CREAM, 0.4 * mg, 2, 8, 8)

            def content(cx):
                M = 5.5 * zoom
                pts_ = []
                for i in range(81):
                    xx = x3 - 0.4 / zoom + 0.8 / zoom * i / 80
                    yy = math.log(xx)
                    pts_.append((cxs + (xx - x3) * SU * M, cy_ - (yy - math.log(x3)) * SU * M))
                hk.draw_pts(cx, pts_, TEAL, 1.0, 6, 0.4)
                dx = 0.25 / zoom
                pa, pb = (cxs - dx * SU * M * 0.5, cy_ + dx / x3 * SU * M * 0.5), (cxs + dx * SU * M * 0.5, cy_ - dx / x3 * SU * M * 0.5)
                cx.c.drawLine(pa[0], pa[1], pb[0], pa[1], paint(CREAM, 1.0, 5))
                cx.c.drawLine(pb[0], pa[1], pb[0], pb[1], paint(TEAL, 1.0, 5))
                text(cx, "Δposition", (pa[0] + pb[0]) / 2, pa[1] + 40, 32, CREAM, 1.0, "c", "disp_sb")
                text(cx, "Δtime", pb[0] + 12, (pa[1] + pb[1]) / 2 + 10, 32, TEAL, 1.0, "l", "disp_sb")
            kit.magnifier(ctx, cx_, cy_, rr, mg, content, TEAL)
        # the card over Pip's head: Δp/Δt, flipped to Δt/Δp; then dp/dt = x, flipped to dt/dp = 1/x
        cu = vis(t, CARD_UP[0] + 0.15, CARD_UP[1] - 0.1, 0.3, 0.3)
        if cu > 0:
            hp = pip.root(t)
            cxy = (hp[0] + 4, hp[1] - 265)
            if t < C("posx") - 0.2:
                sy = 1.0 - 2.0 * in_out_cubic(clamp((t - C("bwd")) / 0.7))
                d_form = t > C("shrink2") + 1.0
                fair.fcard(ctx, F_FWD_D if d_form else F_FWD, cxy[0], cxy[1], 56, cu, CREAM, YELLOW if sy > 0 else TEAL, sy=sy,
                           back=F_BWD_D if d_form else F_BWD)
            else:
                sy = 1.0 - 2.0 * in_out_cubic(clamp((t - C("onex") + 0.2) / 0.7))
                fair.fcard(ctx, RATE_X, cxy[0], cxy[1], 56, cu * smooth(clamp((t - C("posx") + 0.2) / 0.3)), CREAM,
                           YELLOW if sy > 0 else CORAL, sy=sy, back=RATE_1X)
            if C("recips") < t < C("posx") - 0.3:
                sc, al = kit.pop(t, C("recips"))
                lab = "reciprocals" if t < C("shrink2") else "still reciprocals"
                text(ctx, lab, cxy[0], cxy[1] - 80, 42 * sc, YELLOW, al * cu, "c", "disp_sb", glow=0.3)
        # ---- d/dx ln x = 1/x (Pip throws the 1/x)
        dl = vis(t, C("dln") - 0.2, C("c1") + 1.0, 0.3, 0.5)
        SLOT = (PX + 120, 200)
        if dl > 0:
            mdraw(ctx, DLN_L, PX + 120, 225, 70, CREAM, dl, "r")
            landed = t >= C("dln") + 0.75
            if landed:
                mdraw(ctx, INVX, SLOT[0] + 14, 225, 70, CORAL, dl)
                kit.glow_ring(ctx, SLOT[0] + 40, 205, 60, CORAL, there_and_back(clamp((t - C("dln") - 0.75) / 1.0)))
        if CARD_UP[1] - 0.1 < t < C("dln") + 0.75:
            if t < T_THROW_LN:
                hp = pip.hand(t, "N")
                fair.fcard(ctx, INVX, hp[0], hp[1] - 30, 46, 1.0, CORAL, CORAL)
            else:
                p0 = pip.hand(T_THROW_LN, "N")
                qq, u = card_arc(t, T_THROW_LN, (p0[0], p0[1] - 30), (SLOT[0] + 40, SLOT[1]), C("dln") + 0.75 - T_THROW_LN, 160)
                fair.fcard(ctx, INVX, qq[0], qq[1], 46, 1.0, CORAL, CORAL, rot=360 * smoother(u))
        # ---- x ≤ 0 is never reached
        ng = vis(t, C("positive") - 0.1, C("c1") + 1.0, 0.4, 0.5)
        if ng > 0:
            c.drawRect(skia.Rect.MakeLTRB(OX - 520, 120, OX - 4, DECK + 160), paint(NAVY_D, 0.55 * ng))
            for k in range(14):
                x = OX - 520 + 40 * k
                c.drawLine(x, DECK + 160, x + 160, 120 + 0 * k, paint(CREAM, 0.06 * ng, 2))
            text(ctx, "x ≤ 0: the exponential", OX - 260, 420, 40, CREAM, ng, "c", "disp_sb")
            text(ctx, "never gets here", OX - 260, 470, 40, CREAM, ng, "c", "disp_sb")
        # ---- time per distance; know and ask swap
        tp = vis(t, C("timeper") - 0.2, C("c1") + 1.0, 0.3, 0.5)
        if tp > 0:
            hp = pip.root(t)
            sy = 1.0 - 2.0 * in_out_cubic(clamp((t - C("timeper") - 0.2) / 0.7))
            fair.fcard(ctx, Row(r("units"), T(" / ", "lm"), r("second")), 1330, 330, 44, tp, CREAM,
                       YELLOW if sy > 0 else TEAL, sy=sy, back=Row(r("seconds"), T(" / ", "lm"), r("unit")))
        sw = vis(t, SWAP[0], C("c1") + 1.0, 0.3, 0.5)
        if sw > 0:
            hp = pip.root(t)
            u = in_out_cubic(clamp((t - SWAP[0] - 0.3) / 1.0))
            ang = math.pi * u
            cx0, cy0 = 1330, 440
            for k, (lab, rgb) in enumerate((("what we know", CREAM), ("what we ask", YELLOW))):
                a0 = math.pi * k + ang
                text(ctx, lab, cx0 + 150 * math.cos(a0), cy0 + 30 * math.sin(a0), 38, rgb, sw, "c", "disp_sb")
        # ---- the track, the cart and Pip
        if T_TRACK - 0.3 < t and not log_on:
            if grow >= 1:
                fair.track(ctx, trk, 1.0, YELLOW)
            ca = smooth(clamp((t - T_TRACK + 0.3) / 0.4)) * (1 - smooth(clamp((t - T_DOWN - 0.6) / 0.6)))
            q, ang = cart_pose(t)
            fair.cart_back(ctx, q[0], q[1], ang, ca)
            pip.draw(c, t)
            fair.cart_front(ctx, q[0], q[1], ang, ca)
            tri(ctx, 0.0, step, t, tri_a)
            tri(ctx, LN2, step, t, tri_a * smooth(clamp((t - C("twice") - 0.6) / 0.4)))
            pl_a = vis(t, C("shrink") + 1.2, C("const") + 0.2, 0.4, 0.5)
            if pl_a > 0:                       # the shrunken triangles are now planks, drawn over the cart
                for x0 in (0.0, LN2):
                    s_ = math.exp(x0)
                    pq = G.P(x0, s_)
                    fair.plank(ctx, *pq, fair.slope_angle(s_), 160, pl_a, slope=s_)
                    kit.card(ctx, pq[0] + 64, pq[1] - 8, 150, 46, pl_a, border=GOLD, r=20)
                    text(ctx, f"slope {s_:.0f}", pq[0] + 139, pq[1] + 26, 32, GOLD, pl_a, "c", "disp_sb")
            # two dials on the cart while it climbs
            da = vis(t, C("readouts") - 0.2, C("reverse") + 0.3, 0.3, 0.4)
            if da > 0:
                xx = cart_x(t)
                for k, (lab, rgb) in enumerate((("height", SKY), ("slope", GOLD))):
                    dx_ = q[0] - 190 + 128 * k
                    dy_ = q[1] + 50
                    kit.card(ctx, dx_ - 58, dy_ - 40, 116, 92, da, border=rgb, r=12)
                    text(ctx, f"{math.exp(xx):.2f}", dx_, dy_ + 6, 40, rgb, da, "c", "disp_sb")
                    text(ctx, lab, dx_, dy_ + 40, 30, rgb, da, "c", "disp_sb")
        else:
            pip.draw(c, t)
        hh = pip.joints(t)["head"]
        fair.mark(ctx, "!", hh[0], hh[1] - 50, t, T_DOTS[-1] + 0.7, GOLD)
        fair.mark(ctx, "!", hh[0], hh[1] - 50, t, C("recips") + 0.2, TEAL)
