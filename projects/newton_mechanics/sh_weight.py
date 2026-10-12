"""WEIGHT shots: HEAVY (balance, heavier B, book and sheet, sheet on the book, air), VACUUM (bowling ball and
feather), FMA (twice the pull, twice the mass, the twos cancel, ten metres per second every second)."""
import math
import numpy as np
import skia
from film_base import *
import nl, kit
from nl import paint, text, CHALK, GREY, DIMG, PIP, NOVA, VEL, ACC, FORCE, GOLD
import mograph.stickrig as R
from mograph.stickrig import Actor, P

GY = 900.0
PPM_H = 182.0                                    # Pip H=300 px ~ 1.65 m

# =================================================================================================================
# HEAVY
hp = Actor("pip", PIP, H=300, gy=GY, x=-160)
hp.key(0.0, R.STAND, x=-160)
hp.walk(C("weigh") + 0.3, C("surely") - 0.2, 520)
hp.key(C("surely") + 0.25, R.THINK, ease=R.SOFT, hold=1.6)
hp.emote(C("surely") + 0.3, C("book") - 0.3, "?")
HOLDS = P(hNx=0.30, hNy=0.04, hFx=-0.27, hFy=0.04, lean=0.0, head=0.05)
hp.key(C("book") + 0.1, HOLDS, ease=R.SOFT, hold=C("slams") - C("book") - 0.6)
T_D1 = None                                       # set below (needs hand height)
hp.key(C("drifts") + 0.4, R.STAND, hold=0.4)
hp.key(C("ontop") - 0.1, R.PICKUP, x=520, ease=R.SOFT, hold=0.25)
HOLDB = P(hNx=0.24, hNy=0.10, hFx=0.22, hFy=0.12, lean=0.0, head=0.12)
hp.key(C("ontop") + 0.85, HOLDB, ease=R.SOFT, hold=C("landtog") - C("ontop") - 1.5)
hp.key(C("landtog") + 0.35, R.STAND, hold=0.3)
hp.key(C("notheavier") + 0.1, R.SHRUG, ease=R.SOFT, hold=1.0)
hp.key(C("pushedair") + 0.2, R.STAND)

_J1 = hp.joints(C("book") + 1.0, nolook=True)
H_BOOK = GY - (_J1["handN"][1] + 4)              # px above the floor at the first drop
T_FALL_BOOK = math.sqrt(2 * (H_BOOK - 17) / PPM_H / G_ACC)
T_D1 = C("slams") - T_FALL_BOOK + 0.02
_J2 = hp.joints(C("landtog") - 1.0, nolook=True)
H_B2 = GY - (_J2["handN"][1] - 6)
T_FALL_B2 = math.sqrt(2 * (H_B2 - 17) / PPM_H / G_ACC)
T_D2 = C("landtog") - T_FALL_B2
hp.look(C("book"), C("drifts") + 1.2, lambda t: book_pos(t))
hp.look(C("ontop") - 0.2, C("notheavier"), lambda t: book_pos(t))


def book_pos(t):
    """book centre (x, y) and angle."""
    if t < C("book"):
        return None
    if t < T_D1:
        h = hp.joints(t, nolook=True)["handN"]
        return (h[0] + 6, h[1] - 14)
    if t < C("ontop") + 0.1:
        h = hp.joints(T_D1, nolook=True)["handN"]
        x0, y0 = h[0] + 6, h[1] - 14
        tau = t - T_D1
        return (x0, min(GY - 17, y0 + 0.5 * G_ACC * tau * tau * PPM_H))
    if t < T_D2:
        h = hp.joints(t, nolook=True)["handN"]
        return ((h[0] + hp.joints(t, nolook=True)["handF"][0]) / 2 + 6, h[1] - 14)
    h = hp.joints(T_D2, nolook=True)["handN"]
    x0, y0 = (h[0] + hp.joints(T_D2, nolook=True)["handF"][0]) / 2 + 6, h[1] - 14
    tau = t - T_D2
    return (x0, min(GY - 17, y0 + 0.5 * G_ACC * tau * tau * PPM_H))


def sheet_pos(t):
    """sheet centre, angle, bend; None when not shown."""
    if t < C("sheet"):
        return None
    if t < T_D1:
        h = hp.joints(t, nolook=True)["handF"]
        return (h[0] - 6, h[1] - 4, 0.0, 0.1)
    if t < C("ontop") + 0.15:
        h = hp.joints(T_D1, nolook=True)["handF"]
        tau = t - T_D1
        land = 2.75
        u = clamp(tau / land)
        y = lerp(h[1] - 4, GY - 4, u ** 0.92)
        x = h[0] - 6 - 70 * u + 38 * math.sin(tau * 4.3)
        ang = 0.45 * math.sin(tau * 4.3 + 0.6) * (1 - u ** 3)
        return (x, y, ang, 0.25 + 0.2 * math.sin(tau * 6))
    b = book_pos(t)
    # the sheet is lifted from the floor and laid flat on the book
    h = hp.joints(T_D1, nolook=True)["handF"]
    fx, fy = h[0] - 6 - 70 + 38 * math.sin(2.75 * 4.3), GY - 4
    u = smooth(clamp((t - (C("ontop") + 0.15)) / 0.75))
    tx, ty = b[0], b[1] - 19
    x = lerp(fx, tx, u); y = lerp(fy, ty, u) - 120 * math.sin(math.pi * u)
    return (x, y, 0.35 * math.sin(math.pi * u), 0.15 * math.sin(math.pi * u))


def draw_HEAVY(ctx, t):
    c = ctx.c
    nl.floor_line(c, GY)
    # balance: equal, then B much heavier
    ab = vis(t, C("weigh") - 0.3, C("book") - 0.2, 0.3, 0.4)
    if ab > 0:
        g = smooth(clamp((t - C("heavierb")) / 0.7))
        kit.balance(c, 1230, 330, 0.24 * g, ab, 1.0, lerp(1.0, 4.0, g))
        kit.label(c, "same weight", 1230, 250, t, C("weigh") + 0.2, 34, CHALK, a=ab * (1 - g))
        kit.label(c, "B: much heavier", 1230, 250, t, C("heavierb") + 0.3, 34, kit.BALL_B, a=ab * g)
        kit.label(c, "falls faster?", 1230, 680, t, C("surely") + 0.4, 34, GOLD, a=ab)
    hp.draw(c, t)
    b = book_pos(t)
    if b:
        kit.book(c, b[0], b[1], 120, 30, 0.0, appear(t, C("book"), 0.2))
    s = sheet_pos(t)
    if s:
        kit.sheet(c, s[0], s[1], 100, s[2], s[3], appear(t, C("sheet"), 0.2) if t < T_D1 else 1.0)
    kit.ring(c, book_pos(C("slams") + 0.05)[0] if t > C("slams") else 0, GY, t, T_D1 + T_FALL_BOOK, rgb=CHALK)
    if t > T_D2:
        kit.ring(c, book_pos(T_D2 + 0.01)[0], GY, t, C("landtog"), rgb=GOLD, r1=90)
    kit.label(c, "slam", 760, 980, t, C("slams") + 0.05, 30, CHALK, a=vis(t, C("slams"), C("ontop"), 0.15, 0.3))
    kit.label(c, "drift...", 330, 980, t, C("drifts"), 30, CHALK, a=vis(t, C("drifts"), C("ontop"), 0.15, 0.3))
    kit.pill(c, "together", 960, 220, t, C("landtog") + 0.05, 32, GOLD, a=vis(t, C("landtog"), C("pushedair") + 2.6, 0.2, 0.4))
    kit.label(c, "same sheet, no heavier", 960, 300, t, C("notheavier"), 34, CHALK,
              a=vis(t, C("notheavier"), C("pushedair") + 2.6, 0.2, 0.4))
    # air flowing around the falling book (inset, looping)
    ai = vis(t, C("pushedair") - 0.2, 1e9, 0.35, 0.3)
    if ai > 0:
        cx, cy, r = 1440.0, 600.0, 250.0
        def inner(cc):
            kit.book(cc, 0, 30, 260, 50, 0.0, 1.0)
            kit.sheet(cc, 0, -2, 220, 0.0, 0.0, 1.0)
            rng = np.random.default_rng(9)
            for k in range(46):
                x0 = rng.uniform(-240, 240); ph = rng.uniform(0, 1)
                y = 240 - ((t * 0.55 + ph) % 1.0) * 500          # air streams upward past the falling book
                dx = 0.0
                if -10 < y < 120 and abs(x0) < 150:
                    continue
                if y < 140:
                    side = 1 if x0 >= 0 else -1
                    push = max(0.0, 1 - abs(x0) / 170) * smooth(clamp((140 - y) / 120))
                    dx = side * 60 * push
                cc.drawLine(x0 + dx, y, x0 + dx, y + 18, paint(VEL, 0.6, 2.4))
            nl.arrow(cc, -200, -120, -200, 150, CHALK, 0.0, 3, 10)
        kit.lens(c, cx, cy, r, inner, None, ai)
        kit.label(c, "air pushed aside", cx, cy + r + 50, t, C("pushedair") + 0.3, 30, VEL, a=ai)


# =================================================================================================================
# VACUUM
CH = (300.0, 150.0, 1080.0, 720.0)               # x0, y0, w, h
CH_FLOOR = CH[1] + CH[3] - 24
T_REL = C("instant") - 1.0
DROP_A = 2 * (CH_FLOOR - 40 - 240) / 1.0 ** 2
vp = Actor("pip", PIP, H=260, gy=GY, x=150)
vp.key(0.0, R.STAND, x=150)
vp.key(C("instant") + 0.2, R.SURPRISE, ease=R.SOFT, hold=1.0)
vp.key(C("filmed") + 0.6, R.STAND)
vp.look(C("noair") - 0.5, C("instant") + 1.0, (840, 520))


def vac_y(t, y0):
    if t < T_REL:
        return y0
    tau = t - T_REL
    return min(CH_FLOOR - 40, y0 + 0.5 * DROP_A * tau * tau)


def draw_VACUUM(ctx, t):
    c = ctx.c
    nl.floor_line(c, GY)
    air = 1 - smooth(clamp((t - C("noair")) / 1.8))
    kit.chamber(c, CH[0], CH[1], CH[2], CH[3], air, t)
    c.drawLine(CH[0] + 30, CH_FLOOR, CH[0] + CH[2] - 30, CH_FLOOR, paint(CHALK, 0.6, 3))
    kit.label(c, "air pumped out", CH[0] + CH[2] + 55, CH[1] + CH[3] - 170, t, C("noair") + 0.2, 30, GREY,
              a=vis(t, C("noair"), C("filmed") + 1.0, 0.3, 0.4))
    # release clamp bar
    c.drawLine(560, 196, 1140, 196, paint(CHALK, 0.6, 5))
    ba = appear(t, C("bowling"), 0.25)
    fa = appear(t, C("feather"), 0.25)
    yb, yf = vac_y(t, 250), vac_y(t, 246)
    if ba > 0:
        kit.bowling(c, 700, yb, 40, ba)
        kit.label(c, "bowling ball", 700, 330, t, C("bowling") + 0.1, 28, CHALK, a=ba * vis(t, C("bowling"), T_REL + 0.1, 0.2, 0.3))
    if fa > 0:
        kit.feather(c, 1000, yf, 1.0, 0.25, fa)
        kit.label(c, "feather", 1000, 330, t, C("feather") + 0.1, 28, CHALK, a=fa * vis(t, C("feather"), T_REL + 0.1, 0.2, 0.3))
    kit.ring(c, 700, CH_FLOOR, t, C("instant"), rgb=GOLD, r1=90)
    kit.ring(c, 1000, CH_FLOOR, t, C("instant"), rgb=GOLD, r1=90)
    kit.pill(c, "same instant", 850, 540, t, C("instant") + 0.05, 34, GOLD, a=vis(t, C("instant"), C("heres") + 0.6, 0.2, 0.4))
    if t > C("filmed"):
        a2 = vis(t, C("filmed"), 1e9, 0.3, 0.3)
        c.drawCircle(1500, 120, 12, paint(FORCE, a2 * (0.6 + 0.4 * math.sin(t * 6))))
        text(c, "REC", 1522, 130, "sans_b", 28, FORCE, a2, "l")
        kit.label(c, "NASA's Space Power Facility, Ohio", 850, 960, t, C("chamber"), 32, CHALK, a=a2)
        kit.label(c, "world's largest vacuum chamber", 850, 1010, t, C("chamber") + 0.4, 26, GREY, a=a2)
    vp.draw(c, t)


# =================================================================================================================
# FMA
fp = Actor("pip", PIP, H=280, gy=GY, x=360)
fp.key(0.0, R.STAND, x=360)
fp.walk(C("butball") - 0.2, C("butball") + 0.9, 545)
shove = P(hNx=0.33, hNy=0.12, hFx=0.30, hFy=0.14, lean=0.30, head=0.12, fNx=0.10, fFx=-0.22, hp=0.45)
fp.key(C("butball") + 1.15, shove, ease=R.SNAP, hold=0.15)
fp.key(C("butball") + 1.6, R.STAND)
fp.walk(C("butball") + 1.7, C("twicemove") - 0.25, 1045)
fp.key(C("twicemove") - 0.05, R.PUSH_SET, ease=R.SOFT, hold=0.05)
fp.key(C("twicemove") + 0.45, R.PUSH, ease=R.SOFT, tremble=0.5, hold=0.6)
fp.key(C("law2") + 0.1, R.STAND)
fp.walk(C("law2") + 0.4, C("fma") - 0.1, 300)
fp.key(C("fma") + 0.2, R.STAND, face=1.0)
fp.look(C("pull2"), C("butball"), (900, 600))

SM = (640.0, GY - 26.0, 26.0)                    # small ball (x, y, r)
BG = (1180.0, GY - 37.0, 37.0)                   # twice the mass


def small_x(t):
    tp = C("butball") + 1.15
    if t < tp:
        return SM[0]
    return SM[0] + 250 * (1 - math.exp(-(t - tp) * 1.6))


def big_x(t):
    tp = C("twicemove") + 0.05
    if t < tp:
        return BG[0]
    return BG[0] + 125 * (1 - math.exp(-(t - tp) * 1.6))


def frac(c, x, y, num, den, a=1.0, size=96, rgb=CHALK, strike=0.0):
    wn = max(kit.width(num, "stx_i", size), kit.width(den, "stx_i", size))
    text(c, num, x, y - size * 0.25, "stx_i", size, rgb, a, "c")
    c.drawLine(x - wn / 2 - 10, y, x + wn / 2 + 10, y, paint(rgb, a, 5))
    text(c, den, x, y + size * 0.85, "stx_i", size, rgb, a, "c")


def draw_FMA(ctx, t):
    c = ctx.c
    nl.floor_line(c, GY)
    sb = vis(t, C("pull2") - 0.3, C("fma") + 0.2, 0.3, 0.5)
    if sb > 0:
        sx, bx = small_x(t), big_x(t)
        kit.lettered_ball(c, sx, SM[1], SM[2], "m", kit.BALL_A, sb)
        kit.lettered_ball(c, bx, BG[1], BG[2], "2m", kit.BALL_B, sb)
        g1 = clamp((t - C("pull2") - 0.3) / 0.4); g2 = clamp((t - C("twicehard")) / 0.5)
        pa = vis(t, C("pull2"), C("butball") + 0.6, 0.2, 0.4)
        nl.arrow(c, SM[0], SM[1] - 160, SM[0], SM[1] - 160 + 110 * g1, FORCE, pa * sb, 6, 18)
        nl.arrow(c, BG[0], BG[1] - 280, BG[0], BG[1] - 280 + 220 * max(g1 * 0.5, g2), FORCE, pa * sb, 8, 22)
        kit.label(c, "pull", SM[0] + 50, SM[1] - 120, t, C("pull2") + 0.4, 30, FORCE, align="l", a=pa * sb)
        kit.label(c, "twice the pull", BG[0] + 60, BG[1] - 190, t, C("twicehard"), 30, FORCE, align="l", a=pa * sb)
        kit.label(c, "twice as hard to get moving", 960, 620, t, C("twicemove"), 34, kit.BALL_B,
                  a=vis(t, C("twicemove"), C("fma"), 0.2, 0.4) * sb)
    kit.eyebrow(c, "Newton's second law", 960, 300, vis(t, C("law2") - 0.1, C("everything") + 2.0, 0.3, 0.4),
                "c", 26, GOLD)
    # F = m a
    ae = vis(t, C("fma") - 0.1, C("twicepull") - 0.15, 0.25, 0.3)
    if ae > 0:
        y = 520
        toks = [("F", wt("m13", "force")), ("=", wt("m13", "equals")), ("m", wt("m13", "mass")),
                ("a", wt("m13", "acceleration"))]
        xs = [745, 865, 985, 1110]
        for (s, t0), x in zip(toks, xs):
            sc, al = kit.pop(t, t0)
            if al > 0:
                key = "stx_r" if s == "=" else "stx_i"
                c.save(); c.translate(x, y - 40); c.scale(sc, sc); c.translate(-x, -(y - 40))
                text(c, s, x, y, key, 140, CHALK, ae * al, "c"); c.restore()
        kit.label(c, "force = mass x acceleration", 960, 640, t, C("fma") + 0.4, 34, GREY, a=ae)
    # a = 2F / 2m -> the twos cancel -> the same for everything
    af = vis(t, C("twicepull") - 0.2, C("ten") - 0.1, 0.25, 0.35)
    if af > 0:
        text(c, "a =", 760, 560, "stx_i", 110, CHALK, af, "c")
        n_al = appear(t, C("twicepull"), 0.25); d_al = appear(t, C("twicemass"), 0.25)
        wn = kit.width("2F", "stx_i", 110)
        text(c, "2F", 960, 520, "stx_i", 110, FORCE, af * n_al, "c")
        c.drawLine(960 - wn / 2 - 14, 548, 960 + wn / 2 + 14, 548, paint(CHALK, af * max(n_al, d_al), 5))
        text(c, "2m", 960, 650, "stx_i", 110, kit.BALL_B, af * d_al, "c")
        g = clamp((t - C("cancel")) / 0.35)
        if g > 0:
            for yy in (482, 612):
                c.drawLine(915, yy + 26, 915 + 50 * g, yy - 26 + 52 * (1 - g) * 0, paint(GOLD, af, 6))
            res_a = appear(t, C("cancel") + 0.5, 0.3)
            text(c, "=", 1100, 560, "stx_r", 110, CHALK, af * res_a, "c")
            text(c, "F", 1230, 520, "stx_i", 110, FORCE, af * res_a, "c")
            c.drawLine(1195, 548, 1265, 548, paint(CHALK, af * res_a, 5))
            text(c, "m", 1230, 650, "stx_i", 110, CHALK, af * res_a, "c")
        kit.pill(c, "the same for everything", 960, 800, t, C("everything"), 34, GOLD, a=af)
    # ten metres per second faster, every second
    al = vis(t, C("ten") - 0.2, 1e9, 0.3, 0.3)
    if al > 0:
        x0, y0 = 760.0, 210.0
        for i in range(4):
            ti = C("ten") + 0.55 * i
            a_i = appear(t, ti, 0.2)
            if a_i <= 0:
                continue
            y = [250.0, 360.0, 560.0, 830.0][i]
            kit.lettered_ball(c, x0, y, 18, "", kit.BALL_B, al * a_i)
            if i > 0:
                nl.arrow(c, x0 + 30, y, x0 + 30 + 42 * i, y, VEL, al * a_i, 5, 16)
            text(c, f"{10 * i} m/s", x0 - 40, y + 10, "mono", 32, VEL, al * a_i, "r")
            text(c, f"{i} s", x0 + 210, y + 10, "mono", 28, GREY, al * a_i, "l")
        kit.label(c, "+10 m/s every second", x0, 170, t, C("ten") + 0.6, 34, VEL, a=al)
        hl = vis(t, C("heavylight") - 0.1, 1e9, 0.3, 0.3)
        if hl > 0:
            kit.bowling(c, 1250, 330, 40, hl); kit.feather(c, 1380, 330, 0.9, 0.3, hl)
            kit.label(c, "heavy or light", 1315, 420, t, C("heavylight"), 32, CHALK, a=hl)
        tr = vis(t, C("thrown") - 0.1, 1e9, 0.3, 0.3)
        if tr > 0:
            kit.dashed(c, [(1250, 560), (1250, 800)], kit.BALL_A, tr, 3)
            pts = [(1300 + 260 * k / 20, 560 + 240 * (k / 20) ** 2) for k in range(21)]
            kit.dashed(c, pts, kit.BALL_B, tr, 3)
            kit.label(c, "thrown or dropped", 1380, 870, t, C("thrown"), 32, CHALK, a=tr)
    fp.draw(c, t)
