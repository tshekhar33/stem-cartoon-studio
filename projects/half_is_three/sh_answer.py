"""ANSWER (the climax, 2:58-3:44, "The real rule"). Division is not cutting: Pip slices the cake and throws the knife
away. Division is finding a partner: on the five pads Pip stands on 2 and his twin on 3, joined by a glowing link
(2 x 3 = 1), while 1 and 4 are their own partners. Then four dials, 5, 6, 7 and 9: on 5 and 7 every number has a
partner; on 6 and 9 some do not. The voice says the partner "only exists when the clock size is a prime number"; that
is wrong for half (on 9, half is 5), so the screen says what needs a prime: a partner for EVERY number. Then a door on
the pond opens, -1 lights up as pad 4, and "square root of -1 = ?" is left open for the next video. The end screen
(12 s): the channel slot, the next-video slot, Pip hosting below."""
import math

import skia

from film_base import *
import kit
import pond as R
from pond import WHITE, DIM, YEL, ORANGE, RED, CREAM, TEAL, CORAL, EMERALD, SKY, LILAC, GREEN_OK, POSES

T0 = C.end("s9") + 0.05
T_PARA, T_CUTW, T_PART, T_PRIME = C("paradox"), C("cutting"), C("partner"), C("prime")
T_INT, T_DOOR, T_OPENS, T_SQRT = C("integers"), C.word_time("p4", "door"), C.word_time("p4", "opens"), C("sqrt")
T_ES = C.narration_end + 4.0
RING = R.RING5
CAKE = (900.0, 740.0, 165.0)
SC_B0, SC_B1 = C.start("p2") - 0.6, C.start("p3") - 0.3          # the partners on the pads
SC_C0, SC_C1 = C.start("p3") - 0.3, C.start("p4") - 0.2          # the four dials
DIALS = [(5, 300.0), (6, 740.0), (7, 1180.0), (9, 1620.0)]
DOOR = (1120.0, 330.0, 150.0, 250.0)
JET = 965.0

# ---- Pip, scene A: slices the cake and throws the knife away
pa_ = R.host(280.0, 1320.0, 1030.0, -1.0, seed=8.1)
pa_.key(-1.0, POSES["stand"])
pa_.key(T_PARA - 0.2, POSES["present"], hold=1.0)
pa_.key(T_CUTW - 0.45, POSES["hold_up"], hold=0.3)
pa_.key(T_CUTW - 0.02, POSES["lever_down"], hold=0.4)
pa_.key(T_CUTW + 0.8, POSES["lever_up"], hold=0.2)
pa_.key(T_CUTW + 1.15, POSES["point"], hold=0.6)
pa_.look_w(-1.0, T_CUTW + 0.8, (CAKE[0], CAKE[1] - 50))
pa_.look_w(T_CUTW + 0.8, SC_B0 + 1.0, (1750.0, 420.0))
pa_.expr(-1.0, "think")
pa_.expr(T_PARA, "neutral")
pa_.expr(T_CUTW, "determined")
pa_.expr(T_CUTW + 0.9, "grin")
pa_.bake(t_end=SC_B0 + 2.0)


def knife_pos(t):
    if t < T_CUTW + 1.0:
        hx_, hy_ = pa_.hand_w(t)
        return (hx_, hy_, 160.0 if t < T_CUTW else 120.0)
    u = clamp((t - (T_CUTW + 1.0)) / 0.9)
    hx_, hy_ = pa_.hand_w(T_CUTW + 1.0)
    return (lerp(hx_, 2100.0, u), hy_ - 600 * u + 700 * u * u, 120.0 + 900 * u)


# ---- Pip and his twin, scene B: partners on 2 and 3
P2, P3 = R.feet(RING.xy(2)), R.feet(RING.xy(3))
pb = R.host(230.0, 1320.0, 1030.0, -1.0, seed=8.8)
hb = R.Hopper(pb, (1320.0, 1030.0))
pb.key(-1.0, POSES["stand"])
hb.hop(SC_B0 + 0.3, 0.8, P2, h=160.0, land_pose="stand")
pb.key(T_PART - 0.3, POSES["point"], hold=1.6)
pb.key(T_PART + 1.4, POSES["wave_a"]); pb.key(T_PART + 1.7, POSES["wave_b"])
pb.look_w(-1.0, SC_C0, P3)
pb.expr(-1.0, "happy"); pb.expr(T_PART, "grin")
pb.bake(t_end=SC_C0 + 1.0)
tw = R.host(230.0, P3[0], P3[1], 1.0, seed=9.4)
tw.key(-1.0, POSES["stand"])
tw.key(T_PART - 0.2, POSES["point"], hold=1.6)
tw.key(T_PART + 1.5, POSES["wave_b"]); tw.key(T_PART + 1.8, POSES["wave_a"])
tw.look_w(-1.0, SC_C0, P2)
tw.expr(-1.0, "happy"); tw.expr(T_PART, "grin")
tw.bake(t_end=SC_C0 + 1.0)

# ---- Pip, scene C: walks under the four dials
pc = R.host(230.0, 120.0, 1062.0, 1.0, seed=9.9)
pc.key(-1.0, POSES["stand"])
t_c = pc.walk(SC_C0 + 0.3, 1840.0, pace="stroll")
pc.look_w(-1.0, SC_C1, lambda t: (pc.root(t)[0] + 60, 520.0))
pc.expr(-1.0, "neutral")
for i, (n, x) in enumerate(DIALS):
    tt = SC_C0 + 0.3 + (x - 120.0) / (1840.0 - 120.0) * (t_c - SC_C0 - 0.3)
    pc.expr(tt - 0.3, "happy" if n in (5, 7) else "worried")
pc.bake(t_end=SC_C1 + 1.0)

# ---- Pip, scene D: onto pad 0, the door opens, the open question; then he hosts the end screen
pd = R.host(240.0, 1320.0, 1030.0, -1.0, seed=10.7)
hd = R.Hopper(pd, (1320.0, 1030.0))
pd.key(-1.0, POSES["stand"])
hd.hop(SC_C1 + 0.4, 0.7, R.feet(RING.xy(1)), h=150.0)
hd.hop(SC_C1 + 1.3, 0.6, R.feet(RING.xy(0)), h=120.0)
pd.turn(T_DOOR - 0.5, 1.0)
pd.key(T_DOOR - 0.2, POSES["push"], hold=0.8)
pd.key(T_OPENS + 0.4, POSES["gasp"], hold=0.8)
pd.key(T_SQRT, POSES["think"], hold=2.5)
pd.key(C.narration_end + 0.4, POSES["shrug"], hold=1.0)
pd.turn(C.narration_end + 1.6, -1.0)
pd.key(C.narration_end + 1.9, POSES["point"], hold=1.0)
hd.hop(T_ES - 0.4, 1.0, (960.0, 1050.0), h=90.0, land_pose="stand")
pd.key(T_ES + 1.2, POSES["point"], hold=2.5)
pd.key(T_ES + 4.0, POSES["wave_a"]); pd.key(T_ES + 4.3, POSES["wave_b"]); pd.key(T_ES + 4.6, POSES["wave_a"])
pd.key(T_ES + 5.1, POSES["point"], hold=6.0)
pd.look_w(SC_C1, T_DOOR, R.feet(RING.xy(0)))
pd.look_w(T_DOOR, T_SQRT, (DOOR[0], DOOR[1] - 120))
pd.look_w(T_SQRT, T_ES - 0.4, (480.0, 200.0))
pd.look_w(T_ES + 1.0, C.duration, (1410.0, 460.0))
pd.expr(-1.0, "neutral")
pd.expr(T_DOOR, "determined")
pd.expr(T_OPENS, "surprised")
pd.mark(T_OPENS + 0.3, "!", 1.0)
pd.expr(T_SQRT, "think")
pd.mark(T_SQRT + 0.6, "?", 2.4)
pd.expr(T_ES, "happy")
pd.bake(t_end=C.duration + 0.5)


def draw_ANSWER(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, C.duration + 1.0, 0.4, 0.4)
    R.jetty(ctx, a, top=JET)
    # ---- A: division is not cutting
    aa = a * vis(t, T0 - 1.0, SC_B0 + 0.4, 0.4, 0.5)
    if aa > 0.003:
        R.cake(ctx, CAKE[0], CAKE[1] - 60, CAKE[2], smooth(clamp((t - T_CUTW) / 0.5)), aa)
        kx, ky, kr = knife_pos(t)
        R.knife(ctx, kx, ky, 120, kr, aa)
        if t > T_PARA - 0.2:
            la = aa * appear(t, T_PARA - 0.2, 0.4)
            R.eq_draw(ctx, "÷", 620, 260, 120, WHITE, la)
            R.word(ctx, "= cut into smaller pieces?", 690, 245, 60, WHITE, t, T_PARA, la, "l")
            R.crossout(ctx, 560, 280, 1480, 190, t, T_CUTW + 0.55, la)
        R.draw_pip(ctx, pa_, t, aa)
    # ---- B: partners
    ba = a * vis(t, SC_B0, SC_B1, 0.5, 0.5)
    if ba > 0.003:
        pk = smooth(clamp((t - (T_PART - 0.5)) / 0.8))
        pts = [(k, *RING.xy(k), 1.0) for k in range(5)]
        lit = {2: pk, 3: pk, 1: 0.6 * pk, 4: 0.6 * pk}
        R.draw_ring(ctx, pts, t, ba, lit=lit, scale_fn=RING.scale, ring=RING,
                    lit_rgb={2: GREEN_OK, 3: GREEN_OK, 1: GREEN_OK, 4: GREEN_OK})
        if pk > 0.01:
            h2, h3 = pb.hand_w(t), tw.hand_w(t)
            mx, my = (h2[0] + h3[0]) / 2, min(h2[1], h3[1]) - 160
            pth = skia.Path(); pth.moveTo(*h2)
            pth.quadTo(lerp(h2[0], mx, pk), lerp(h2[1], my, pk), lerp(h2[0], h3[0], pk), lerp(h2[1], h3[1], pk))
            ctx.g.drawPath(pth, R.paint(GREEN_OK, 0.7 * ba, 16)); c.drawPath(pth, R.paint(GREEN_OK, ba, 6))
            for k, dx in ((1, 200), (4, -200)):
                q = RING.xy(k)
                R.word(ctx, f"{k} × {k} = 1", q[0] + dx, q[1] + 14, 40, GREEN_OK, t, T_PART + 0.3, ba)
        R.eq_draw(ctx, "2 × 3 = 1", 960, 690, 64, GREEN_OK, ba * appear(t, T_PART, 0.4))
        R.eq_draw(ctx, "1 ÷ 2 = 1 × 3 = 3", 500, 200, 90, WHITE, ba * appear(t, T_PART - 0.1, 0.4), cols={8: YEL})
        R.pop_chip(ctx, "dividing by 2 = multiplying by its partner, 3", 560, 300, 38, t, T_PART + 0.2, WHITE, GREEN_OK, ba)
        R.draw_pip(ctx, pb, t, ba, hb)
        R.draw_pip(ctx, tw, t, ba * appear(t, SC_B0 + 0.9, 0.5))
    # ---- C: four dials
    ca = a * vis(t, SC_C0, SC_C1, 0.5, 0.5)
    if ca > 0.003:
        for i, (n, x) in enumerate(DIALS):
            da = ca * appear(t, SC_C0 + 0.25 * i, 0.4)
            prime = R.mini_dial(ctx, x, 560, 150, n, da, t, pairs_k=clamp((t - (SC_C0 + 0.8 + 0.3 * i)) / 0.8))
            alone = [k for k in range(1, n) if not any((k * m) % n == 1 for m in range(1, n))]
            msg = "every number paired" if not alone else "alone: " + ", ".join(map(str, alone))
            R.word(ctx, msg, x, 790, 36, GREEN_OK if not alone else RED, t, SC_C0 + 1.2 + 0.3 * i, da)
        R.word(ctx, "(on 9 pads, half is 5)", 1620, 840, 30, DIM, t, SC_C0 + 2.6, ca)
        if t > T_PRIME - 0.3:
            pa = ca * appear(t, T_PRIME - 0.3, 0.4)
            R.word(ctx, "every number has a partner only on prime clocks", 960, 215, 54, WHITE, t, T_PRIME - 0.3, pa)
        R.draw_pip(ctx, pc, t, ca)
    # ---- D: the door, -1 = 4, and the open question
    da = a * smooth(clamp((t - SC_C1) / 0.6))
    if da > 0.003:
        esd = 1.0 - 0.88 * smooth(clamp((t - T_ES) / 0.8))
        lit = {4: vis(t, T_SQRT + 0.4, C.duration + 1.0, 0.4, 0.3)}
        pts = [(k, *RING.xy(k), 1.0) for k in range(5)]
        R.draw_ring(ctx, pts, t, da * esd, lit=lit, scale_fn=RING.scale, ring=RING, lit_rgb={4: LILAC},
                    labels={4: "4 = −1"} if t > T_SQRT + 0.3 else None)
        open_k = smooth(clamp((t - (T_OPENS - 0.2)) / 0.9))
        R.door(ctx, *DOOR[:2], DOOR[2], DOOR[3], open_k, da * appear(t, T_DOOR - 0.9, 0.5) * esd, t)
        R.pop_chip(ctx, "prime pads: every fraction is a whole pad", 470, 300, 36, t, T_INT - 0.1, WHITE, TEAL,
                   da * vis(t, T_INT - 0.1, T_SQRT - 0.3, 0.3, 0.3))
        if t > T_SQRT - 0.2:
            qa = da * vis(t, T_SQRT - 0.2, T_ES + 0.2, 0.3, 0.4)
            R.eq_draw(ctx, "√−1 = ?", 480, 210, 110, WHITE, qa, cols={2: ORANGE})
            R.pop_chip(ctx, "on this dial, −1 = 4", 480, 310, 42, t, T_SQRT + 0.4, WHITE, LILAC, qa)
            R.question(ctx, 1500, 290, 150, t, T_SQRT + 0.8, qa)
            R.eq_draw(ctx, "? × ? = 4", 1500, 420, 64, WHITE, qa * appear(t, C.narration_end + 0.3, 0.5), cols={0: YEL, 2: YEL})
    # ---- the end screen
    es = smooth(clamp((t - T_ES) / 0.6))
    if es > 0:
        L_, Rt = R.end_slots()
        for (x0, y0, x1, y1) in (L_, Rt):
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
            c.drawRRect(rr, R.paint(R.INK0, 0.8 * es)); c.drawRRect(rr, R.paint(WHITE, 0.3 * es, 2))
        kit.text(ctx, "Neutron & Numbers", (L_[0] + L_[2]) / 2, L_[1] - 40, 44, WHITE, 0.85 * es, "c", "disp_m")
        kit.text(ctx, "Watch next", (Rt[0] + Rt[2]) / 2, Rt[1] - 40, 48, YEL, es, "c", "disp_sb")
        br_ = 0.5 + 0.5 * math.sin(2 * math.pi * 0.6 * (t - T_ES))
        x0, y0, x1, y1 = Rt
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
        ctx.g.drawRRect(rr, R.paint(YEL, (0.25 + 0.45 * br_) * es, 12))
        c.drawRRect(rr, R.paint(YEL, (0.35 + 0.4 * br_) * es, 3))
        pth = skia.Path(); pth.addRRect(rr)
        meas = skia.PathMeasure(pth, False)
        Lp = meas.getLength()
        seg_ = skia.Path()
        s0 = ((t - T_ES) * 520.0) % Lp
        meas.getSegment(s0, min(Lp, s0 + 260), seg_, True)
        c.drawPath(seg_, R.paint(YEL, es, 6)); ctx.g.drawPath(seg_, R.paint(YEL, 0.8 * es, 16))
        R.dial_face(ctx, 960, 165, 62, (t - T_ES) * 0.8, 5, es, t, nums=True)
    if da > 0.003:
        R.draw_pip(ctx, pd, t, da, hd)
    R.chapter_band(ctx, t, T0, C.start("p1") - 0.05, "4", "The real rule")
