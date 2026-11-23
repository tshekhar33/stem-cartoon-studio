"""CHOICE (chapter 2, 1:06-2:11, "Why half the circle goes"). The beam at height 0.5 crosses the whole circle: two
hits, 30° and 150°, and Pip runs laps round the outside of the circle while his angle counter climbs through 390°,
510°, 750°, 870°: infinitely many angles, one height. He ends dizzy on top, stomps, and the left half breaks off:
sine keeps the right half (−90° to 90°), where a sweeping height hits once. Cosine reads a width: the right half
would give each width twice, so the upper half is kept (0° to 180°). Tangent reads a slope on the line x = 1: Pip
flips onto that line and climbs it; the slope runs off to 1,000,000 and the ray stops at 89.99994° (a ×200,000 zoom
shows the gap). The three usual choices stay as a summary."""
import math

import skia

from film_base import *
import kit
import reverse as R
from reverse import CYAN, MAGENTA, WHITE, DIM, YEL, GREEN, ORANGE, TEAL, RED, POSES
from pip2 import OnCircle, OnLine, OnGround, Mounts

T0 = C("k1") - 3.0
T_HT, T_DIL = C.word_time("k1", "height"), C("dilemma")
T_TWICE, T_30, T_150 = C("twice"), C.word_time("k2", "thirty"), C("p150")
T_AGAIN, T_MORE, T_510 = C.word_time("k2", "again"), C("more"), C.word_time("k2", "five", 1)
T_INF = C("infinite")
T_K4, T_OUT, T_DISC = C.start("k4"), C.word_time("k4", "output"), C.word_time("k4", "discard")
T_RIGHT, T_M90, T_EVERY, T_ONCE = C.word_time("k5", "right"), C.word_time("k5", "minus"), C.word_time("k5", "every"), \
    C.word_time("k5", "once")
T_COS, T_WID, T_DBL, T_UP = C("cosine"), C.word_time("k6", "widths"), C("double"), C("upper")
T_ZERO, T_180 = C.word_time("k6", "zero"), C.word_time("k6", "one")
T_TAN, T_SLOPES, T_OPEN = C("tangent"), C.word_time("k7", "slopes"), C.word_time("k7", "open")
T_EVS, T_NEVER, T_MIL, T_899 = C.word_time("k7", "every"), C.word_time("k7", "never"), C("million"), \
    C.word_time("k7", "eighty-nine")
T_USUAL, T_NOT = C("usual"), C.word_time("k8", "not")
T_END = C("z1") - 3.0 + 0.9

U = R.Circ(700.0, 560.0, 330.0)
RF = U.r + 3.0                                  # Pip's feet sit on the stroke
H_P = 115.0
mC = OnCircle(U.cx, U.cy, RF, 30.0, 0.0)

# ---- Pip: on the circle, laps, dizzy on top, the stomp; then a flip onto the tangent line; then down to the floor
T_RUN = T_30 - 0.35
ARRIVE = T_INF + 2.4
X_TOP = mC.x_at(810.0)
pip = R.pip(H_P, 0.0, 0.0, -1.0, seed=5.2)
pip.key(T0, POSES["stand"])
pip.key(T_TWICE - 0.4, POSES["point"], hold=0.5)
D_RUN = abs(X_TOP)
n_steps = D_RUN / (0.62 * H_P)
pip.walk(T_RUN, X_TOP, pace="dash", cadence=n_steps * 60.0 / (ARRIVE - T_RUN))
pip.add(ARRIVE, ARRIVE + 2.2, lambda t: {"lean": 10.0 * math.sin(2 * math.pi * 1.6 * (t - ARRIVE)) * (1 - (t - ARRIVE) / 2.2),
                                         "head": 8.0 * math.sin(2 * math.pi * 1.1 * (t - ARRIVE))})
pip.key(T_OUT - 0.2, POSES["think"], hold=0.6)
pip.hop(T_DISC - 0.05, h=55.0, dur=0.42)
pip.key(T_RIGHT + 0.3, POSES["point"], hold=1.2)
pip.key(T_EVERY, POSES["look_down"], hold=1.4)
pip.key(T_ONCE + 0.2, POSES["cheer"], hold=0.6)
pip.key(T_ONCE + 1.2, POSES["stand"])
pip.key(T_DBL + 0.1, POSES["shrug"], hold=0.8)
pip.key(T_UP + 0.15, POSES["cheer"], hold=0.6)
pip.key(T_UP + 1.3, POSES["stand"])
# the flip onto the tangent line (feet on the line's right side, head pointing right), landing at slope 0.5
FLY0, FLY1 = T_TAN + 0.3, T_TAN + 1.15
mW = OnLine(U.cx + U.r + 3.0, U.cy, 90.0, X_TOP + 0.5 * U.r)


def x_wall(m):
    return X_TOP + 0.5 * U.r - m * U.r


pip.flight(FLY0, FLY1)
pip.walk(T_EVS, x_wall(1.2), pace="stroll")
T_UPRUN = T_NEVER - 0.9
t_off = pip.walk(T_UPRUN, x_wall(2.25), pace="run")
T_BACK = T_899 + 0.4
t_back = pip.walk(T_BACK, x_wall(1.0), pace="walk")
FLY2, FLY3 = max(t_back + 0.3, T_USUAL - 1.0), max(t_back + 0.3, T_USUAL - 1.0) + 0.7
FLOOR_X = U.cx + U.r + 88.0
mF = OnGround(U.cy, 0.0, FLOOR_X - x_wall(1.0))
pip.flight(FLY2, FLY3)
pip.turn(FLY3 + 0.4, 1.0)
pip.key(T_USUAL + 0.1, POSES["present"], hold=0.9)
pip.key(T_NOT + 0.1, POSES["shrug"], hold=0.8)
pip.key(T_NOT + 1.3, POSES["stand"])
pip.mount = Mounts(mC).then(FLY0, FLY1, mW, lift=150.0, spin=1.0).then(FLY2, FLY3, mF, lift=90.0, spin=0.0)

pip.look_w(T0, T_DIL - 0.2, (U.cx, U.Y(0.5)))
pip.look_w(T_DIL - 0.2, T_DIL + 0.45, U.P(150))
pip.look_w(T_DIL + 0.45, T_TWICE - 0.4, U.P(30))
pip.look_w(T_TWICE - 0.4, T_RUN, lambda t: U.P(150) if t > T_150 - 0.3 else U.P(30))
pip.look_w(ARRIVE + 2.0, T_DISC, (1500.0, 200.0))
pip.look_w(T_RIGHT, T_COS, lambda t: U.P(math.degrees(math.asin(clamp(sweep_y(t), -0.99, 0.99)))) if
           T_EVERY - 0.2 < t < T_ONCE + 0.4 else U.P(0))
pip.look_w(T_COS, T_TAN, lambda t: U.P(60) if t < T_UP else U.P(160))
pip.look_w(T_TAN, FLY0, (U.cx + U.r, U.cy))
pip.look_w(FLY1 + 0.2, T_UPRUN, (U.cx, U.cy))
pip.look_w(T_BACK, FLY2, (1520.0, 260.0))
pip.look_w(FLY3 + 0.2, T_END, (1500.0, 600.0))
pip.expr(T0, "neutral")
pip.expr(T_HT + 0.2, "think")
pip.expr(T_DIL, "worried")
pip.mark(T_DIL + 0.05, "?", 1.2)
pip.expr(T_RUN, "determined")
pip.expr(T_MORE, "grin")
pip.mark(T_INF + 0.3, "sweat", 1.2)
pip.expr(ARRIVE - 0.2, "dizzy")
pip.mark(ARRIVE, "dizzy", 2.4)
pip.expr(ARRIVE + 2.3, "neutral")
pip.expr(T_DISC - 0.2, "determined")
pip.expr(T_DISC + 0.5, "happy")
pip.expr(T_ONCE + 0.2, "grin")
pip.mark(T_ONCE + 0.25, "spark", 1.1)
pip.expr(T_DBL, "worried")
pip.mark(T_DBL + 0.1, "!", 0.9)
pip.expr(T_UP + 0.1, "grin")
pip.expr(FLY0 - 0.1, "determined")
pip.expr(T_UPRUN, "determined")
pip.expr(T_BACK, "tired")
pip.mark(T_BACK + 0.4, "sweat", 1.4)
pip.expr(FLY3 + 0.1, "happy")
pip.expr(T_NOT, "think")
pip.bake(t_end=T_END + 1.0)


# ---- the angle Pip has turned through on his laps, and when he passes each answer
def pip_angle(t):
    x = pip.root(t)[0]
    return 30.0 + (0.0 - x) / RF * 180.0 / math.pi


PASS = {}
for k in range(int((ARRIVE - T_RUN) * 100) + 1):
    tt = T_RUN + k / 100.0
    a = pip_angle(tt)
    for target in (150, 390, 510, 750, 870):
        if target not in PASS and a >= target:
            PASS[target] = tt
T750 = PASS.get(750, T_INF)
LIST = [(30, T_30, 1380.0, 400.0), (150, T_150, 1620.0, 400.0), (390, T_MORE, 1380.0, 490.0),
        (510, T_510, 1620.0, 490.0), (750, T750, 1380.0, 580.0), (870, T750 + 0.5, 1620.0, 580.0)]


def sweep_y(t):
    return kf(t, [(T_EVERY - 0.1, 0.5), (T_EVERY + 0.4, -0.92), (T_ONCE - 0.1, 0.92), (T_ONCE + 0.6, 0.5)], smooth)


def sweep_x(t):
    return kf(t, [(T_ZERO - 0.3, 0.5), (T_ZERO + 0.4, 0.95), (T_180 + 0.6, -0.95), (T_180 + 1.6, 0.5)], smooth)


def left_out(t):
    a = smoother(clamp((t - (T_DISC + 0.36)) / 0.6)) * (1 - smoother(clamp((t - (T_COS + 0.3)) / 0.6)))
    b = smoother(clamp((t - T_OPEN) / 0.6))
    return max(a, b)


def low_out(t):
    return smoother(clamp((t - T_UP) / 0.7)) * (1 - smoother(clamp((t - T_TAN) / 0.6)))


def slope(t):
    """the slope Pip's feet mark on the line x = 1; past the top of the frame it keeps growing to 1,000,000"""
    if t < FLY1:
        return 0.5
    m = (U.cy - pip.feet_w(t)[1]) / U.r
    if T_UPRUN + 0.6 < t < T_BACK + 1.6:
        k = clamp((t - (T_UPRUN + 1.4)) / (T_MIL - (T_UPRUN + 1.4)))
        m_far = 10 ** lerp(math.log10(max(m, 2.2)), 6.0, smooth(k)) if k > 0 else m
        m = max(m, m_far) if t < T_BACK else lerp(1e6, m, smooth(clamp((t - T_BACK) / 1.6)))
    return m


def quadrants(ctx, t, a):
    lo, ll = low_out(t), left_out(t)
    for q in range(4):
        d0 = 90 * q
        left = q in (1, 2)
        low = q in (2, 3)
        k = max(ll if left else 0.0, lo if low else 0.0)
        dx = -120.0 * (ll if left else 0.0)
        dy = 110.0 * (lo if low else 0.0)
        with kit.cam(ctx, 0, 0, dx, dy, 1.0):
            if k > 0.02:
                pth = R.arc_path(U, d0, d0 + 90)
                p = R.paint(WHITE, a * lerp(0.9, 0.28, k), 4)
                p.setPathEffect(skia.DashPathEffect.Make([14, 12], 0))
                ctx.c.drawPath(pth, p)
            else:
                R.arc(ctx, U, d0, d0 + 90, WHITE, 5.5, 0.9 * a, 0.18)
    if ll > 0.05 and t < T_COS + 0.9:                                   # the break, with sparks
        u = clamp((t - (T_DISC + 0.36)) / 0.5)
        if 0 < u < 1:
            for i in range(6):
                ang = math.radians(60 + 25 * i)
                d = 30 + 90 * u
                for y0 in (U.cy - U.r, U.cy + U.r):
                    R.dot(ctx, U.cx + d * math.cos(ang) * (-1), y0 + d * math.sin(ang) * (1 if y0 > U.cy else -1),
                          4, YEL, a * (1 - u))


def machine(ctx, t, a, out, out_rgb, y=190.0):
    if a <= 0.003:
        return
    R.pop_chip(ctx, "0.5", 1290, y, 50, t, T0 + 0.5, WHITE, CYAN, a)
    R.mbox(ctx, R.inv("sin", None, mark=YEL), 1500, y, 54, WHITE, YEL, t, T0 + 0.6, a)
    for x0 in (1355, 1590):
        ctx.c.drawLine(x0, y - 16, x0 + 40, y - 16, R.paint(WHITE, 0.8 * a, 4))
    R.chip(ctx, out, 1720, y, 50, WHITE, out_rgb, a)


def section(ctx, t, t0, y, kind, title, rng, a, extra=None, extra_t=None):
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0, 0.38)
    al *= a
    mini = R.Circ(1245.0, y, 52.0)
    R.circle(ctx, mini, al * 0.5, 3)
    if kind == "sin":
        R.arc(ctx, mini, -90, 90, GREEN, 8, al)
        R.dot(ctx, *mini.P(90), 6, GREEN, al); R.dot(ctx, *mini.P(-90), 6, GREEN, al)
        R.glow_line(ctx, mini.P(150), mini.P(30), CYAN, al, 3, 0)
    elif kind == "cos":
        R.arc(ctx, mini, 0, 180, GREEN, 8, al)
        R.dot(ctx, *mini.P(0), 6, GREEN, al); R.dot(ctx, *mini.P(180), 6, GREEN, al)
        R.glow_line(ctx, mini.P(60), mini.P(-60), CYAN, al, 3, 0)
    else:
        R.arc(ctx, mini, -86, 86, GREEN, 8, al)
        R.dot(ctx, *mini.P(90), 6, GREEN, al, hollow=True); R.dot(ctx, *mini.P(-90), 6, GREEN, al, hollow=True)
        R.glow_line(ctx, (mini.cx + mini.r, mini.cy + 55), (mini.cx + mini.r, mini.cy - 55), CYAN, al, 3, 0)
    kit.text(ctx, title, 1320, y - 8, 44, WHITE, al, "l", "disp_sb")
    kit.text(ctx, rng, 1320, y + 44, 38, GREEN, al, "l", "disp_sb")
    if extra and t > extra_t:
        kit.text(ctx, extra, 1320, y + 92, 34, YEL, al * appear(t, extra_t), "l", "disp_sb")


ZIN0, ZIN1, ZOUT0, ZOUT1 = ARRIVE - 0.35, ARRIVE + 0.35, T_K4 - 0.2, T_K4 + 0.55     # the dizzy close-up


def draw_CHOICE(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_END, 0.3, 0.4)
    zk = smoother(clamp((t - ZIN0) / (ZIN1 - ZIN0))) * (1 - smoother(clamp((t - ZOUT0) / (ZOUT1 - ZOUT0))))
    stage = kit.cam(ctx, lerp(U.cx, U.cx, zk), lerp(U.cy, U.cy - U.r - 55, zk), lerp(U.cx, 640, zk),
                    lerp(U.cy, 480, zk), lerp(1.0, 2.3, zk))
    stage.__enter__()
    R.axes(ctx, U, a * (1 - 0.5 * low_out(t)), 62.0)
    c.drawLine(U.cx + U.r, U.cy, U.cx + U.r + 330, U.cy, R.paint(WHITE, 0.45 * a * appear(t, FLY2 - 0.5), 2.4))
    quadrants(ctx, t, a)
    # ---- k1-k5: the height 0.5 across the whole circle, two hits, the laps
    ha = vis(t, T0, T_COS + 0.2, 0.3, 0.4)
    if ha > 0.003:
        bead = (U.cx, U.Y(0.5))
        u = smooth(clamp((t - T_HT) / 0.5))
        right, left = U.P(30), U.P(150)
        ll = left_out(t)
        if t < T_EVERY - 0.1:
            R.beam(ctx, bead, R.grow(bead, (right[0] - 4, right[1]), u), t, CYAN, ha, 8)
            R.beam(ctx, bead, R.grow(bead, (left[0] + 4 - 120 * ll, left[1]), u), t, CYAN, ha * (1 - 0.7 * ll), 8)
            if u > 0.95:
                fl = 1.0 + 0.5 * math.exp(-max(0.0, t - T_DIL) * 3.0) * (t > T_DIL)
                R.dot(ctx, *right, 13 * fl, MAGENTA, ha)
                R.dot(ctx, left[0] - 120 * ll, left[1], 13 * fl, MAGENTA, ha * (1 - 0.7 * ll))
                if T_DIL < t < T_DIL + 1.0:
                    kit.ring(ctx, *right, t, T_DIL, ORANGE, 14, 90, 0.7)
                    kit.ring(ctx, *left, t, T_DIL, ORANGE, 14, 90, 0.7)
            if t > T_30 - 0.1:
                R.arc(ctx, U, 0, 30 * appear(t, T_30 - 0.1, 0.5), MAGENTA, 12, ha * (1 - 0.6 * ll), 0.6, 0.86)
                R.word(ctx, "30°", *U.P(15, 0.68), 40, MAGENTA, t, T_30, ha * (1 - 0.6 * ll))
            if t > T_150 - 0.1:
                k = (1 - ll)
                R.arc(ctx, U, 0, 150 * appear(t, T_150 - 0.1, 0.7), ORANGE, 6, ha * k, 0.4, 0.74)
                R.word(ctx, "150°", *U.P(125, 0.42), 40, ORANGE, t, T_150, ha * k)
        else:                                                         # k5: a height sweeps the kept half
            y = sweep_y(t)
            ya = U.Y(y)
            xr = U.cx + U.r * math.sqrt(max(0.0, 1 - y * y))
            R.beam(ctx, (U.cx - U.r - 40, ya), (xr - 4, ya), t, CYAN, ha * 0.9, 7, True)
            hit = (xr, ya)
            R.dot(ctx, *hit, 13, MAGENTA, ha)
            ang = math.degrees(math.asin(clamp(y, -1, 1)))
            R.arc(ctx, U, 0, ang, MAGENTA, 12, ha, 0.6, 0.86)
            kit.text(ctx, f"{ang:.0f}°", hit[0] + 22, hit[1] + 14, 40, MAGENTA, ha, "l", "disp_sb")
        R.prop_bead(ctx, *bead, CYAN, ha * (t < T_EVERY - 0.1), 14.0, t)
    # the kept ranges
    ka = vis(t, T_RIGHT - 0.2, T_TAN + 0.6, 0.3, 0.5)
    if ka > 0.003:
        rot = 90.0 * smoother(clamp((t - T_UP) / 0.8))
        R.arc(ctx, U, -90 + rot, 90 + rot, GREEN, 13, ka * (0.75 + 0.25 * math.sin(2 * math.pi * 0.8 * t)), 0.6, 1.0)
        for d in (-90 + rot, 90 + rot):
            R.dot(ctx, *U.P(d), 9, GREEN, ka)
        if rot < 1:
            R.word(ctx, "90°", U.cx + 20, U.Y(1) - 26, 38, GREEN, t, T_M90 + 0.5, ka, "l")
            R.word(ctx, "−90°", U.cx + 20, U.Y(-1) + 54, 38, GREEN, t, T_M90, ka, "l")
        if rot > 89:
            R.word(ctx, "0°", U.cx + U.r + 22, U.cy - 16, 38, GREEN, t, T_ZERO, ka, "l")
            R.word(ctx, "180°", U.cx - U.r - 22, U.cy - 16, 38, GREEN, t, T_180, ka, "r")
    # ---- k6: cosine reads a width
    ca = vis(t, T_COS - 0.1, T_TAN + 0.3, 0.3, 0.4)
    if ca > 0.003:
        xw = 0.5 if t < T_ZERO - 0.3 else sweep_x(t)
        bx = U.X(xw)
        bead = (bx, U.cy)
        yh = U.r * math.sqrt(max(0.0, 1 - xw * xw))
        u = smooth(clamp((t - T_WID) / 0.5))
        lo = low_out(t)
        up_hit = (bx, U.cy - yh)
        dn_hit = (bx, U.cy + yh + 110 * lo)
        R.beam(ctx, bead, R.grow(bead, (up_hit[0], up_hit[1] + 4), u), t, CYAN, ca, 8)
        R.beam(ctx, bead, R.grow(bead, (dn_hit[0], dn_hit[1] - 4), u), t, CYAN, ca * (1 - 0.75 * lo), 8)
        if u > 0.95:
            R.dot(ctx, *up_hit, 13, MAGENTA, ca)
            R.dot(ctx, *dn_hit, 13, ORANGE if t > T_DBL else MAGENTA, ca * (1 - 0.75 * lo))
            if T_DBL < t < T_DBL + 1.0:
                kit.ring(ctx, *up_hit, t, T_DBL, ORANGE, 14, 90, 0.7)
                kit.ring(ctx, *dn_hit, t, T_DBL, ORANGE, 14, 90, 0.7)
            ang = math.degrees(math.acos(clamp(xw, -1, 1)))
            R.arc(ctx, U, 0, ang, MAGENTA, 12, ca, 0.6, 0.86)
            if t < T_UP:
                R.arc(ctx, U, -ang, 0, ORANGE, 8, ca * (1 - lo), 0.4, 0.86)
                R.word(ctx, "60°", *U.P(30, 0.66), 38, MAGENTA, t, T_DBL - 0.3, ca)
                R.word(ctx, "−60°", *U.P(-30, 0.62), 38, ORANGE, t, T_DBL, ca)
            else:
                kit.text(ctx, f"{ang:.0f}°", up_hit[0] + 22, up_hit[1] - 14, 40, MAGENTA, ca, "l", "disp_sb")
        R.prop_bead(ctx, *bead, CYAN, ca, 14.0, t)
        R.word(ctx, "width", bx, U.cy + 52, 34, CYAN, t, T_WID, ca * (1 - lo))
    # ---- k7: tangent reads a slope on the line x = 1
    ta = vis(t, T_TAN - 0.2, T_END, 0.3, 0.4)
    if ta > 0.003:
        lx = U.cx + U.r
        R.glow_line(ctx, (lx, 1100), (lx, -60), CYAN, 0.55 * ta * appear(t, T_TAN - 0.2, 0.6), 3, 0.3)
        R.word(ctx, "x = 1", lx + 24, U.cy + 52, 34, CYAN, t, T_TAN, ta * (1 - appear(t, FLY2)), "l")
        m = slope(t)
        ang = math.degrees(math.atan(m))
        tip = (lx, U.cy - m * U.r) if m < 3 else (U.cx + 1200 / math.sqrt(1 + m * m), U.cy - 1200 * m / math.sqrt(1 + m * m))
        R.glow_line(ctx, (U.cx, U.cy), tip, WHITE, 0.7 * ta, 3, 0.3)
        hit = U.P(ang)
        R.arc(ctx, U, 0, ang, MAGENTA, 12, ta, 0.6, 0.86)
        R.dot(ctx, *hit, 12, MAGENTA, ta)
        if m < 3:
            R.dot(ctx, *tip, 11, CYAN, ta)
        ka2 = appear(t, T_OPEN, 0.5) * ta
        if ka2 > 0:
            R.arc(ctx, U, -88, 88, GREEN, 13, ka2 * (0.75 + 0.25 * math.sin(2 * math.pi * 0.8 * t)), 0.6)
            R.dot(ctx, *U.P(90), 10, GREEN, ka2, hollow=True)
            R.dot(ctx, *U.P(-90), 10, GREEN, ka2, hollow=True)
        if t > T_NEVER - 0.3:                                         # 90° is the line it never reaches
            na = appear(t, T_NEVER - 0.3) * ta
            p = R.paint(YEL, 0.8 * na, 3); p.setPathEffect(skia.DashPathEffect.Make([12, 10], -(t * 30) % 22))
            c.drawLine(U.cx, U.cy, U.cx, 40, p)
            kit.text(ctx, "90°", U.cx - 18, 80, 38, YEL, na, "r", "disp_sb")
        mtxt = f"{m:,.0f}" if m >= 100 else f"{m:.2f}"
        kit.text(ctx, f"slope {mtxt}", 1080, 120, 40, CYAN, ta * (1 - appear(t, FLY2)), "l", "disp_sb")
        kit.text(ctx, f"angle {ang:.5f}°" if m > 1000 else f"angle {ang:.1f}°", 1080, 172, 40, MAGENTA,
                 ta * (1 - appear(t, FLY2)), "l", "disp_sb")
        if t > T_899 - 0.2:                                           # the zoom: the ray is still short of 90°
            za = vis(t, T_899 - 0.2, T_USUAL - 0.6, 0.4, 0.4) * ta
            Z = (1650.0, 205.0, 118.0)
            c.drawCircle(Z[0], Z[1], Z[2], R.paint(R.INK0, 0.92 * za))
            c.save(); c.clipPath(skia.Path().addCircle(Z[0], Z[1], Z[2]), doAntiAlias=True)
            p = R.paint(YEL, 0.85 * za, 3); p.setPathEffect(skia.DashPathEffect.Make([12, 10], -(t * 30) % 22))
            c.drawLine(Z[0] - 33, Z[1] - 200, Z[0] - 33, Z[1] + 200, p)
            c.drawLine(Z[0] + 33, Z[1] - 200, Z[0] + 33, Z[1] + 200, R.paint(WHITE, za, 4))
            c.restore()
            c.drawCircle(Z[0], Z[1], Z[2], R.paint(WHITE, 0.6 * za, 3))
            kit.text(ctx, "90°", Z[0] - 45, Z[1] + 60, 30, YEL, za, "r", "disp_sb")
            kit.text(ctx, "89.99994°", Z[0] + 45, Z[1] - 40, 30, WHITE, za, "l", "disp_sb")
            kit.text(ctx, "zoomed ×200,000 near the top", Z[0] - 20, Z[1] - Z[2] - 16, 30, DIM, za, "c", "disp_m")
    pip.draw(c, t, alpha=a)
    stage.__exit__()
    # ---- the right panel
    ma = vis(t, T0 + 0.3, T_COS, 0.3, 0.4)
    out = "?" if t < T_OUT else "one angle"
    machine(ctx, t, ma, out, ORANGE if t < T_OUT else MAGENTA)
    if T_DIL - 0.1 < t < T_TWICE + 0.3:
        R.pop_chip(ctx, "two answers?", 1500, 300, 46, t, T_DIL, WHITE, ORANGE, vis(t, T_DIL, T_TWICE + 0.3, 0.2, 0.3))
    la = vis(t, T_30 - 0.1, T_K4, 0.3, 0.4)
    if la > 0.003:
        if T_RUN < t:
            kit.text(ctx, f"Pip's angle: {min(810.0, max(30.0, pip_angle(t))):.0f}°", 1500, 312, 40, WHITE,
                     la * appear(t, T_RUN), "c", "disp_sb")
        for val, t0, x, y in LIST:
            col = MAGENTA if val % 360 == 30 else ORANGE
            R.pop_chip(ctx, f"{val}°", x, y, 48, t, t0, WHITE, col, la)
        if t > T_INF - 0.1:
            R.word(ctx, "… forever", 1500, 670, 46, WHITE, t, T750 + 0.9, la)
            R.pop_chip(ctx, "∞ angles, one height", 1500, 770, 50, t, T_INF, YEL, YEL, la)
    if t > T_OUT:
        R.word(ctx, "a function gives one output", 1500, 300, 40, WHITE, t, T_OUT + 0.2,
               vis(t, T_OUT, T_COS, 0.3, 0.4))
    sa = vis(t, T_RIGHT - 0.2, T_END, 0.3, 0.4)
    section(ctx, t, T_RIGHT, 420.0, "sin", "sin⁻¹ reads a height", "right half: −90° to 90°", sa, "each height once",
            T_ONCE)
    section(ctx, t, T_UP, 600.0, "cos", "cos⁻¹ reads a width", "upper half: 0° to 180°", sa)
    section(ctx, t, T_OPEN, 780.0, "tan", "tan⁻¹ reads a slope", "open right half: never ±90°", sa,
            "tan⁻¹(1,000,000) = 89.99994°", T_899)
    if t > T_USUAL - 0.1:
        R.stamp(ctx, "THE USUAL CHOICE", 1560, 245, 50, t, T_USUAL, YEL, a, -4.0)
        R.word(ctx, "not the only possible one", 1560, 318, 36, DIM, t, T_NOT + 0.2, a)
    R.chapter_card(ctx, t, T0, C("k1") - 0.05, "2", "Why half the circle goes")
