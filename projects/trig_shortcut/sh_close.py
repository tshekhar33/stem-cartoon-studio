"""CLOSE (3:43-4:12): flip one sign, x² + y² = 1 becomes x² − y² = 1 and the circle opens into a hyperbola; the same
two shadows become cosh and sinh; but there is no angle to turn: the region swept is shaded with a "?"; Pip's
close-up; the end screen with the hyperbolic functions film in the left slot, Pip pointing at it."""
import math

import skia

from film_base import *
import kit
import hk
import fair
import board as B
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, TH, Sqrt, YEL, CYAN, LIME, RED, WHITE, AMBER, LILAC
from kit import CREAM
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


OC, RC = (960.0, 600.0), 270.0
T0 = C("c1") - 0.6
T_BEND, T_HYP = C("bend"), C("hyper")
T_NOANG, T_NEXT = C("noangle"), C("next")
T_ES = C.end("c2") + 0.2
S_PT = 0.85


def s_pt(t):
    """the point's parameter: fixed while explained, drifting slowly under the end screen"""
    return S_PT + 0.3 * math.sin(2 * math.pi * max(0.0, t - T_ES) / 7.0)


def hp(s, sign=1):
    return (OC[0] + sign * RC * math.cosh(s), OC[1] - RC * math.sinh(s))


pip = hk.pip_at(150.0, 800.0, OC[1], 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.look(T_BEND, T_NOANG, (OC[0] + 200, OC[1] - 100))
pip.key(T_HYP + 0.6, P(sN=60, eN=90, sF=-50, eF=60, lean=-14, head=-6), hold=1.0)
pip.key(T_HYP + 2.0, POSES["stand"])
pip.key(T_NOANG + 0.3, POSES["shrug"], hold=1.4)
pip.key(T_NOANG + 2.0, POSES["stand"])
pip.turn(T_NEXT - 0.2, -1.0)
pip.bake(t_end=T_ES + 1.0)

# the end-screen host
pipE = hk.pip_at(190.0, 960.0, 930.0, -1.0)
pipE.key(T_ES - 0.5, POSES["stand"])
pipE.key(T_ES + 0.8, POSES["point"], hold=4.0)
pipE.key(T_ES + 5.5, POSES["wave_a"]); pipE.key(T_ES + 5.8, POSES["wave_b"]); pipE.key(T_ES + 6.1, POSES["wave_a"])
pipE.key(T_ES + 6.6, POSES["point"], hold=6.0)
pipE.look(T_ES, C.duration, (510.0, 500.0))
pipE.bake(t_end=C.duration + 0.5)

LEFT_SLOT = (150.0, 300.0, 870.0, 705.0)
RIGHT_SLOT = (1050.0, 300.0, 1770.0, 705.0)


def draw_CLOSE(ctx, t):
    c = ctx.c
    es = smooth(clamp((t - T_ES) / 0.8))
    cu = smoother(clamp((t - T_NOANG - 0.1) / 1.1)) * (1 - smoother(clamp((t - T_NEXT - 0.4) / 1.1)))
    hx_, hy_ = pip.joints(t)["head"]
    with kit.cam(ctx, lerp(960.0, hx_ + 60, cu), lerp(540.0, hy_ + 40, cu), 960.0, 540.0, lerp(1.0, 1.9, cu)):
        da = 1.0 - 0.8 * es
        B.axes(ctx, OC, RC, da, 1.3)
        mu = smoother(clamp((t - T_HYP - 0.3) / 1.2))
        B.ncircle(ctx, OC, RC, da * (1 - mu))
        # asymptotes and the two branches
        if mu > 0:
            for sgn in (1, -1):
                a0, a1 = (OC[0] - 420, OC[1] + sgn * 420), (OC[0] + 420, OC[1] - sgn * 420)
                kit.dashed(c, *a0, *a1, CREAM, 0.35 * da * mu, 2.5, 12, 10)
            for sign in (1, -1):
                pts = [hp(-1.3 + 2.6 * k / 160, sign) for k in range(161)]
                mid = 80
                n = int(80 * mu)
                seg = pts[mid - n: mid + n + 1]
                if len(seg) > 1:
                    hk.draw_pts(ctx, seg, B.RING, da, 5.0, 0.6)
        # the equation flips its sign
        if t > T_BEND:
            ea = appear(t, T_BEND) * (1 - 0.8 * es)
            flip = smooth(clamp((t - T_HYP) / 0.4))
            x0 = 960
            mdraw(ctx, Row(Sup(v("x"), r("2")), op("+"), Sup(v("y"), r("2")), op("="), r("1")), x0, 150, 70, WHITE,
                  ea * (1 - flip), "c")
            mdraw(ctx, Row(Sup(v("x"), r("2")), op("−", rgb=RED), Sup(v("y"), r("2")), op("="), r("1")), x0, 150, 70,
                  WHITE, ea * flip, "c")
            if T_HYP < t < T_HYP + 0.6:
                ctx.g.drawCircle(x0 - 10, 128, 60 * (t - T_HYP) / 0.6 + 20, kit.paint(RED, 0.8 * (1 - (t - T_HYP) / 0.6)))
        # the point on the hyperbola, its two shadows, the swept region
        if mu > 0.6:
            pa = smooth(clamp((mu - 0.6) / 0.4)) * da
            sp = s_pt(t)
            q = hp(sp)
            foot = (q[0], OC[1])
            if t > T_NOANG:
                sa = pa * appear(t, T_NOANG + 0.2, 0.6)
                path = skia.Path()
                path.moveTo(*OC)
                path.lineTo(OC[0] + RC, OC[1])
                for k in range(41):
                    path.lineTo(*hp(sp * k / 40))
                path.close()
                c.drawPath(path, kit.paint(LILAC, 0.35 * sa))
                c.drawPath(path, kit.paint(LILAC, 0.8 * sa, 2.5))
                if t > T_NEXT:
                    sc, al = kit.pop(t, T_NEXT)
                    kit.text(ctx, "?", OC[0] + 205, OC[1] - 40, 110 * sc, YEL, al * da, "c", "disp_sb", glow=0.5)
            B.seg(ctx, OC, foot, CYAN, pa, 9, 0.6)
            B.seg(ctx, foot, q, LIME, pa, 9, 0.6)
            c.drawLine(*OC, *q, kit.paint(YEL, pa, 5))
            B.dot(ctx, q, YEL, pa, 11)
            mdraw(ctx, r("cosh"), (OC[0] + foot[0]) / 2, OC[1] + 56, 46, CYAN, pa * appear(t, T_HYP + 1.6), "c")
            mdraw(ctx, r("sinh"), q[0] + 24, (OC[1] + q[1]) / 2 + 14, 46, LIME, pa * appear(t, T_HYP + 1.9), "l")
        pip.draw(c, t, alpha=1 - es)
        fair.mark(ctx, "?", hx_, hy_ - 56, t, T_NOANG + 0.4, YEL, hold=2.6, size=70)
    # ---- end screen: slots clear, Pip points at the left one
    if es > 0:
        for (x0, y0, x1, y1) in (LEFT_SLOT, RIGHT_SLOT):
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 16, 16)
            c.drawRRect(rr, kit.paint(B.INK, 0.35 * es))
            c.drawRRect(rr, kit.paint(CREAM, 0.25 * es, 2))
        kit.text(ctx, "Next: the hyperbola", (LEFT_SLOT[0] + LEFT_SLOT[2]) / 2, 262, 46, YEL, es, "c", "disp_sb")
        kit.text(ctx, "Neutron & Numbers", (RIGHT_SLOT[0] + RIGHT_SLOT[2]) / 2, 262, 40, CREAM, 0.8 * es, "c", "disp_m")
        pipE.draw(c, t, alpha=es)
