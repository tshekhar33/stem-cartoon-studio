"""CLOSE (3:51-4:22) and END: the three graphs again (a callback to the hook); the height-one line is a tightrope
and Pip walks it, laying his plank at each point: 0, 1, 1/e; one icon per answer (rotation, proportional growth,
growth read backward); the three derivative formulas; a bow; the end screen hosted by Pip on the rope."""
import math

import skia

from film_base import *
import kit
import hk
import fair
import sh_hook as HK
from hk import T, Row, Sup, Frac, Sp, v, r, op, ex, mdraw, mwidth, TEAL, SKY, GOLD, LILAC
from kit import paint, text, CREAM, YELLOW, CORAL, NAVY_D, NAVY_T
from fair import PINK
from mograph.stickrig3 import POSES, P

DECK, SU, ONE_Y = HK.DECK, HK.SU, HK.ONE_Y
T0 = C("c1") - 0.5
T_END = C.narration_end + 0.2


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


# ---- Pip on the rope -------------------------------------------------------------------------------------------------
pip = hk.pip_at(160.0, 160.0, DECK, 1.0)
pip.key(T0 - 1.0, POSES["stand"])
pip.offset(T0 - 2.0, C.duration + 2.0, lambda t: (0.0, ONE_Y - DECK))
BAL = lambda t: {"sN": 55 + 6 * math.sin(2.2 * t), "sF": -55 + 6 * math.sin(2.2 * t + 1), "eN": -6, "eF": -6,
                 "lean": 2 * math.sin(1.7 * t)}
CROUCH = P(hN=58, kN=92, hF=48, kF=98, lean=42, curve=0.14, head=-12, sN=60, eN=18, sF=30, eF=24)
POINTS = [(HK.PANELS[0][3], C("sinez"), C("zero"), "0"), (HK.PANELS[1][3], C("natexp"), C("slope1"), "1"),
          (HK.PANELS[2][3], C("inpute"), C("onee2"), "1/e")]
pip.key(C("find") + 0.1, POSES["shrug"], hold=0.7)
pip.key(C("find") + 1.0, POSES["stand"])
LAYS = []
x_now = 160.0
starts = [C("find") + 1.0, C("zero") + 0.3, C("slope1") + 0.25]
paces = ["walk", "brisk", "brisk"]
for (px, tw, tv, lab), t_start, pc in zip(POINTS, starts, paces):
    t_arr = pip.walk(t_start, px - 64, pace=pc)
    t_lay = max(t_arr + 0.1, tv - 0.55)
    pip.key(t_lay, CROUCH, hold=0.3)
    pip.grip(t_lay - 0.1, t_lay + 0.45, "N", (px - 40, ONE_Y - 12))
    pip.key(t_lay + 0.75, POSES["stand"])
    LAYS.append(t_lay + 0.3)
pip.add(T0, C("threerates") - 0.3, lambda t: BAL(t) if not any(lt - 0.75 < t < lt + 0.5 for lt in LAYS) else {})
pip.look(C("threerates"), C("outmove") - 0.2, (960.0, ONE_Y))
BOW = P(lean=50, head=22, curve=0.10, sN=-6, sF=-14, hN=16, kN=12, hF=12, kF=10)
pip.key(C("outmove") + 0.25, BOW, hold=0.6)
pip.key(C("outmove") + 1.3, POSES["stand"])
t_mid = pip.walk(T_END + 0.3, 960.0, pace="walk")
pip.turn(t_mid + 0.1, 1.0)
pip.add(T_END + 0.2, C.duration + 1, BAL)
pip.key(T_END + 3.6, POSES["wave_a"], hold=0.1)
for k in range(5):
    pip.key(T_END + 4.0 + 0.42 * k, POSES["wave_b"] if k % 2 == 0 else POSES["wave_a"])
pip.key(T_END + 6.2, POSES["point"], hold=1.2)
pip.key(T_END + 8.0, POSES["stand"])
pip.bake(t_end=C.duration + 1)

DERIV = [Row(Frac(v("d"), Row(v("d"), v("x"))), Sp(0.1), HK.SINX, op("="), HK.COSX),
         Row(Frac(v("d"), Row(v("d"), v("x"))), Sp(0.1), HK.EX, op("="), HK.EX),
         Row(Frac(v("d"), Row(v("d"), v("x"))), Sp(0.1), HK.LNX, op("="), HK.INVX)]
ICONS = [(C("rotation"), "rotation"), (C("propg"), "proportional growth"), (C("readback"), "growth, read backward")]


def draw_CLOSE(ctx, t):
    c = ctx.c
    cu = vis(t, C("find") - 0.4, C("sinez") + 0.3, 0.6, 0.7)
    px, py = pip.root(t)
    fx, fy, z = lerp(960, px + 20, cu), lerp(540, py - 90, cu), lerp(1.0, 2.1, cu)
    with kit.cam(ctx, fx, fy, 960, 540, z):
        fair.world(ctx, DECK, t)
        end = smooth(clamp((t - T_END) / 0.6))
        pa = 1.0 - 0.75 * end
        HK.draw_panels(ctx, t, pa, T0 - 5.0, line_a=0.0, point_a=pa * (0.6 + 0.4 * smooth(clamp((t - C("three")) / 0.4))))
        # the rope (the height-one line)
        rp = paint(CREAM, 0.85 * pa, 3)
        sag = 6 * math.sin(1.3 * t)
        path = skia.Path(); path.moveTo(70, ONE_Y)
        path.quadTo(960, ONE_Y + sag + 8, 1850, ONE_Y); c.drawPath(path, rp)
        for x in (70, 1850):
            c.drawLine(x, ONE_Y - 14, x, DECK, paint(fair.WOOD_D, 0.9 * pa, 9))
            c.drawLine(x, ONE_Y - 14, x, DECK, paint(fair.WOOD, 0.9 * pa, 5))
            c.drawCircle(x, ONE_Y - 16, 8, paint(fair.BULB, 0.9 * pa)); ctx.g.drawCircle(x, ONE_Y - 16, 26, paint(fair.BULB, 0.6 * pa))
        if t > C("onee"):
            sc, al = kit.pop(t, C("onee"))
            text(ctx, "height 1", 1830, ONE_Y - 18, 40 * sc, YELLOW, al * pa, "r", "disp_sb")
        # planks: laid by Pip at the three points, with their values
        for (px_, tw, tv, lab), tl, p in zip(POINTS, LAYS, HK.PANELS):
            if t > tl - 0.4:
                u = smoother(clamp((t - tl + 0.4) / 0.4))
                ang = fair.slope_angle(p[7])
                val = lab if t > tv else None
                fair.plank(ctx, px_, ONE_Y - 26 * (1 - u), ang, 170, u * pa, val=val, slope=p[7])
                if t > tv:
                    g = there_and_back(clamp((t - tv) / 0.9))
                    if g > 0:
                        kit.glow_ring(ctx, px_, ONE_Y - 46, 50, GOLD, g)
        tr = vis(t, C("threerates"), T_END, 0.3, 0.4)
        if tr > 0:
            for (px_, tw, tv, lab) in POINTS:
                kit.glow_ring(ctx, px_, ONE_Y - 46, 54, GOLD, 0.6 * tr * (0.6 + 0.4 * math.sin(3 * t)))
            text(ctx, "same height, three different rates", 960, 800, 46, GOLD, tr * (1 - smooth(clamp((t - C("rotation") + 0.3) / 0.4))),
                 "c", "disp_sb")
        # one icon per answer, under the deck
        for k, ((ti, lab), p) in enumerate(zip(ICONS, HK.PANELS)):
            ia = smooth(clamp((t - ti) / 0.4)) * pa
            if ia <= 0:
                continue
            x = p[3]
            if k == 0:
                fair.icon_wheel(ctx, x, 800, 40, t, ia, SKY)
            elif k == 1:
                fair.icon_steps(ctx, x, 838, 120, ia, YELLOW)
            else:
                fair.icon_flip(ctx, x, 800, 110, t, ia, TEAL)
            text(ctx, lab, x, 895, 38, p[6], ia, "c", "disp_sb")
        # the three formulas replace the titles
        fa = smooth(clamp((t - C("outmove") + 0.3) / 0.5)) * pa
        if fa > 0:
            for p, node in zip(HK.PANELS, DERIV):
                c.drawRect(skia.Rect.MakeXYWH(p[3] - 240, 140, 480, 100), paint(NAVY_T, 0.8 * fa))
                mdraw(ctx, node, p[3], 215, 56, p[6], fa, "c")
        # ---- end screen
        if end > 0:
            with kit.layer(ctx, end):
                c.drawRect(skia.Rect(-400, -400, 2400, 1500), paint(NAVY_T, 0.55))
                kit.label(ctx, "Keep exploring", 960, 140, t, T_END + 0.1, 60, CREAM, "disp_sb", "c")
                for i, lab in enumerate(("watch next", "for you")):
                    x = 200 + i * 820
                    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, 200, 700, 394), 22, 22)
                    c.drawRRect(rr, paint(NAVY_D, 0.85))
                    pp = paint(CREAM, 0.35, 2.5); pp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                    c.drawRRect(rr, pp)
                    text(ctx, lab, x + 350, 410, 34, CREAM, 0.45, "c", "disp_m")
                tap = there_and_back(clamp((t - T_END - 6.3) / 0.6))
                br = 1.0 + 0.04 * math.sin(2 * math.pi * t / 1.7) + 0.12 * tap
                c.drawCircle(1180, 790, 84 * br, paint(CORAL, 0.15 + 0.3 * tap)); c.drawCircle(1180, 790, 84 * br, paint(CORAL, 0.7, 3))
                text(ctx, "subscribe", 1180, 800, 30, CREAM, 0.85, "c", "disp_sb")
                text(ctx, "Neutron & Numbers", 1520, 805, 44, CREAM, 0.9, "c", "disp_sb")
        pip.draw(c, t)
        hh = pip.joints(t)["head"]
        fair.mark(ctx, "?", hh[0], hh[1] - 50, t, C("find") + 0.2, YELLOW)
