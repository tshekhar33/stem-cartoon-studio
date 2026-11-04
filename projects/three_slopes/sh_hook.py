"""HOOK (0:00-0:13): a close-up of Pip carrying his slope plank, laying it on a hump ("Differentiation measures
change"); the d/dx booth he feeds with eˣ, sin x and ln x; the three graphs side by side with a height-one line,
three planks at three tilts, Pip's "?"."""
import math

import skia

from film_base import *
import kit
import hk
import fair
from hk import T, Row, Sup, Frac, Sp, v, r, op, ex, mdraw, mwidth, TEAL, SKY, GOLD, LILAC
from kit import paint, text, CREAM, YELLOW, CORAL
from fair import PINK
from mograph.stickrig3 import POSES, P

DECK = 700.0
SU = 150.0                                   # px per unit, both axes (slopes drawn honestly)
ONE_Y = DECK - SU


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


# ---- formula nodes
EX = ex("x")
SINX = Row(r("sin"), Sp(0.17), v("x"))
COSX = Row(r("cos"), Sp(0.17), v("x"))
LNX = Row(r("ln"), Sp(0.17), v("x"))
INVX = Frac(r("1"), v("x"))

# ---- the three panels (shared with the close)
PANELS = [  # (name, f, data centre, screen centre x, x0, x1, colour, slope at the point, label)
    ("sin", math.sin, math.pi / 2, 360.0, math.pi / 2 - 1.6, math.pi / 2 + 1.6, SKY, 0.0, SINX),
    ("exp", math.exp, 0.0, 960.0, -1.6, 1.0, YELLOW, 1.0, EX),
    ("ln", math.log, math.e, 1560.0, math.e - 1.6, math.e + 1.6, TEAL, 1 / math.e, LNX),
]


def panel_graph(p, deck=DECK):
    return hk.Graph(p[3] - p[2] * SU, deck, SU, SU)


def draw_panels(ctx, t, a, t_curves, deck=DECK, show_line=True, line_a=None, point_a=None):
    """the three graphs side by side, the height-one line and the three points"""
    if a <= 0.003:
        return
    c = ctx.c
    one_y = deck - SU
    for i, p in enumerate(PANELS):
        G = panel_graph(p, deck)
        u = smoother(clamp((t - t_curves - 0.12 * i) / 0.8))
        pts = G.pts(p[1], p[4], p[5], 160, ymax=6)
        hk.draw_pts(ctx, hk.grown(pts, u), p[6], a, 5.5, 0.4, tip=0 < u < 1)
        mdraw(ctx, p[8], p[3], 215, 64, p[6], a * smooth(clamp((t - t_curves - 0.3 - 0.12 * i) / 0.4)), "c")
        c.drawLine(p[3], deck, p[3], deck + 14, paint(CREAM, 0.5 * a, 2))
    la = a if line_a is None else line_a
    if show_line and la > 0:
        kit.dashed(c, 90, one_y, 1830, one_y, CREAM, 0.55 * la, 2.5, 14, 10)
        text(ctx, "height 1", 100, one_y - 14, 34, CREAM, 0.8 * la, "l", "disp_sb")
    pa = a if point_a is None else point_a
    if pa > 0:
        for p in PANELS:
            q = (p[3], one_y)
            c.drawCircle(*q, 10, paint(CREAM, pa)); ctx.g.drawCircle(*q, 28, paint(p[6], 0.9 * pa))


# ---- Pip
pip = hk.pip_at(160.0, 380.0, DECK, 1.0)
pip.key(-1.0, POSES["stand"])
pip.walk(0.05, 590.0, pace="walk")
LAY = P(sN=72, eN=18, sF=58, eF=24, lean=20, hN=24, kN=34, hF=12, kF=26, head=14, curve=0.08)
pip.key(1.22, LAY, hold=0.3)
pip.key(1.95, POSES["stand"])
T_TO_BOOTH = 2.0
t_at_booth = pip.walk(T_TO_BOOTH, 830.0, pace="walk")
WIND = P(sN=-35, eN=75, lean=-5, head=-12, sF=10, eF=30)
TOSSES = [(3.55, EX, EX, C("unchanged")), (C("sine") - 0.35, SINX, COSX, C("cosine")),
          (C("log") - 0.33, LNX, INVX, C("log") + 0.75)]
for tt, *_ in TOSSES:
    pip.key(tt - 0.35, WIND)
    pip.key(tt, POSES["point_up"], hold=0.15)
    pip.key(tt + 0.6, POSES["stand"])
pip.look(3.0, 9.4, (970.0, 330.0))
t_to_mid = pip.walk(C("log") + 0.9, 660.0, pace="walk")
pip.look(C("slopes") - 0.2, C("why") - 0.3, (960.0, ONE_Y))
pip.key(C("why") + 0.05, POSES["shrug"], hold=0.8)
pip.key(C("why") + 1.2, POSES["stand"])
pip.bake(t_end=C("sinpeak") + 1)

HOPPER = (970.0, 330.0)
CHUTE = (1290.0, 660.0)
TRAY = [(1370.0, 590.0), (1500.0, 590.0), (1630.0, 590.0)]
HUMP_X = 700.0


def hump_y(x):
    return DECK - 34 * math.exp(-((x - HUMP_X) / 60.0) ** 2)


def hump_slope(x):
    u = (x - HUMP_X) / 60.0
    return 34 * (2 * u / 60.0) * math.exp(-u * u)      # dy/dx in screen units, upward positive for x < HUMP_X


def card_flight(t, t_rel, p0, p1, dur=0.45, peak=130.0):
    u = clamp((t - t_rel) / dur)
    x = lerp(p0[0], p1[0], u)
    y = lerp(p0[1], p1[1], u) - peak * 4 * u * (1 - u)
    return (x, y), u


def draw_HOOK(ctx, t):
    c = ctx.c
    # camera: a close-up that follows Pip, pulling wide as the booth arrives; at the end a push toward the sine panel
    px = pip.root(t)[0]
    wide = smoother(clamp((t - 2.1) / 1.1))
    full = smoother(clamp((t - C("sameh") + 0.3) / 1.0))
    push = smoother(clamp((t - C("why") + 0.1) / 1.2))
    fx = lerp(lerp(lerp(px + 30, 1090, wide), 960, full), 380, push)
    fy = lerp(lerp(lerp(610, 520, wide), 540, full), 520, push)
    z = lerp(lerp(2.2, 1.45, wide), 1.0, full) * (1 + 0.6 * push)
    with kit.cam(ctx, fx, fy, 960, 540, z):
        fair.world(ctx, DECK, t)
        # ---- cold open: the hump and the plank
        ha = 1.0 - smooth(clamp((t - 2.6) / 0.5))
        if ha > 0:
            hp = [(x, hump_y(x)) for x in range(560, 841, 6)]
            hk.draw_pts(ctx, hp, CREAM, ha, 4, 0.2)
            lay = smoother(clamp((t - 1.22) / 0.28))
            hx_, hy_ = pip.hand(t, "N")
            tx, tyy = 648.0, hump_y(648.0)
            ang_t = -math.atan(hump_slope(648.0))
            ang_c = -0.12
            pxp, pyp = lerp(hx_ - 10, tx, lay), lerp(hy_ - 10, tyy, lay)
            fair.plank(ctx, pxp, pyp, lerp(ang_c, ang_t, lay), 130, ha, lift=lerp(0, 8, lay), slope=lerp(0, hump_slope(648.0), lay))
            if t > C("change"):
                sc, al = kit.pop(t, C("change"))
                text(ctx, "slope", tx + 110, tyy - 50, 44 * sc, GOLD, al * ha, "c", "disp_sb", glow=0.3)
        # ---- the booth and the cards
        ba = smooth(clamp((t - 2.3) / 0.6)) * (1 - smooth(clamp((t - C("sameh") + 0.2) / 0.6)))
        busy = 0.0
        for tt, cin, cout, tout in TOSSES:
            busy = max(busy, vis(t, tt + 0.45, tout, 0.1, 0.15))
        fair.booth(ctx, 1060.0, DECK, ba, t, busy)
        if ba > 0:
            for k, (tt, cin, cout, tout) in enumerate(TOSSES):
                # in Pip's hand, then thrown into the hopper
                if tt - 0.75 < t < tt:
                    hx_, hy_ = pip.hand(t, "N")
                    fair.fcard(ctx, cin, hx_, hy_ - 20, 40, ba * smooth(clamp((t - tt + 0.75) / 0.2)), YELLOW if k == 0 else
                               (SKY if k == 1 else TEAL))
                elif tt <= t < tt + 0.5:
                    q, u = card_flight(t, tt, pip.hand(tt, "N"), HOPPER, 0.45)
                    fair.fcard(ctx, cin, q[0], q[1] - 20 * (1 - u), 40 * (1 - 0.4 * u), ba * (1 - smooth(clamp((u - 0.85) / 0.15))),
                               YELLOW if k == 0 else (SKY if k == 1 else TEAL), rot=360 * u)
                # out of the chute, onto the tray
                if t >= tout - 0.25:
                    u = smoother(clamp((t - tout + 0.25) / 0.35))
                    u2 = in_out_cubic(clamp((t - tout - 0.1) / 0.5))
                    x0, y0 = lerp(1210, CHUTE[0], u), lerp(600, CHUTE[1] - 40, u)
                    q, _ = card_flight(t, tout + 0.1, (x0, y0), TRAY[k], 0.5, 90)
                    pos = q if t > tout + 0.1 else (x0, y0)
                    rgb = YELLOW if k == 0 else (PINK if k == 1 else CORAL)
                    fair.fcard(ctx, cout, pos[0], pos[1] - 40, 46, ba * smooth(clamp((t - tout + 0.25) / 0.2)), rgb, border=rgb)
                    if t > tout + 0.6:
                        mdraw(ctx, Row(cin, T(" →", "lmm")), TRAY[k][0], TRAY[k][1] - 120, 38, CREAM, ba * 0.85, "c")
        # ---- three graphs at the same height
        pa_ = smooth(clamp((t - C("sameh") + 0.1) / 0.6))
        draw_panels(ctx, t, pa_, C("sameh") - 0.1, line_a=smooth(clamp((t - C("sameh") - 0.4) / 0.5)),
                    point_a=smooth(clamp((t - C("sameh") - 0.7) / 0.4)))
        for i, p in enumerate(PANELS):
            tl = C("slopes") + 0.15 * i
            if t > tl - 0.5:
                u = clamp((t - tl + 0.5) / 0.5)
                drop = (1 - out_back(u, 1.2)) * 160 if u < 1 else 0.0
                ang = fair.slope_angle(p[7])
                fair.plank(ctx, p[3], ONE_Y - drop, ang, 170, smooth(clamp(u * 3)) * pa_, val="?" if t < C("why") + 2 else None,
                           slope=p[7])
        pip.draw(c, t)
        hx_, hy_ = pip.joints(t)["head"]
        fair.mark(ctx, "?", hx_, hy_ - 52, t, C("why") + 0.15, YELLOW)
