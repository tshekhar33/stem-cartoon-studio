"""SHADOWS (0:38-1:15): the neon circle draws itself, radius one; Pip rides the point around it on a little cart; the
lamp overhead drops its shadow on the floor (cosine, cyan) and its height stands up (sine, lime); Pythagoras with
three squares; the point at 150° mirrors the point at 30° (same height, shadow to the left, a minus); a fast turn
through the four quadrants with their signs; "why exactly one half?"."""
import math

import skia

from film_base import *
import kit
import hk
import fair
import board as B
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, TH, Sqrt, YEL, CYAN, LIME, RED, WHITE, AMBER, LILAC, O, R
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


T0 = C("s1") - 0.6
T_CIRC, T_RAD, T_WALK = C("circle"), C("radius"), C("walk")
T_COS, T_SIN = C("cos"), C("sin")
T_TRI, T_PYTH = C("tri"), C("pyth")
T_M150, T_SAME, T_LEFT = C("m150"), C("same"), C("left")
T_SIGNS, T_B1, T_HQ = C("signs"), C("bridge1"), C("half_q")
T_ONE = wt("s4", "one")


def theta(t):
    """the point's angle in degrees"""
    keys = [(T_WALK, 0.0), (T_WALK + 2.7, 400.0), (T_M150 - 1.2, 400.0), (T_M150 - 0.4, 390.0),
            (T_M150 + 0.2, 390.0), (T_M150 + 2.2, 510.0), (T_SIGNS + 0.1, 510.0), (T_SIGNS + 3.6, 750.0)]
    return kf(t, keys, in_out_cubic)


def ppt(t):
    return B.pt(theta(t))


PIP_H = 140.0
CART = 14.0                                  # the cart's height under Pip's feet
p0 = ppt(T0)
pip = hk.pip_at(PIP_H, p0[0], p0[1] - CART, 1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.offset(T0 - 0.5, C.duration, lambda t: (ppt(t)[0] - p0[0], ppt(t)[1] - p0[1]))
pip.look(T_RAD - 0.2, T_RAD + 1.0, (O[0], O[1]))
pip.key(T_WALK - 0.1, P(lean=10, sN=40, eN=30, sF=-30, eF=40, hN=20, kN=30, hF=10, kF=24, head=-6))
pip.key(T_WALK + 2.8, POSES["stand"])
pip.look(T_COS - 0.1, T_SIN + 1.0, lambda t: (ppt(t)[0], O[1]))
pip.key(T_PYTH + 0.3, POSES["point"], hold=1.0)
pip.key(T_PYTH + 1.8, POSES["stand"])
pip.look(T_PYTH, T_PYTH + 2.0, (O[0], 160.0))
pip.look(T_M150 + 2.4, T_LEFT + 1.4, lambda t: B.pt(30))
pip.key(T_SAME + 0.2, POSES["wave_a"]); pip.key(T_SAME + 0.5, POSES["wave_b"]); pip.key(T_SAME + 0.8, POSES["wave_a"])
pip.key(T_SAME + 1.2, POSES["stand"])
pip.key(T_SIGNS + 0.05, P(lean=12, sN=50, eN=40, sF=-40, eF=50, hN=24, kN=34, hF=14, kF=28, head=-8))
pip.key(T_SIGNS + 3.7, POSES["stand"])
pip.look(T_HQ - 0.6, T_HQ + 1.5, (B.pt(30)[0] + 120, O[1] - 75))
pip.key(T_HQ + 0.1, POSES["shrug"], hold=0.9)
pip.key(T_HQ + 1.3, POSES["stand"])
pip.bake(t_end=C("n1") + 0.5)


def cart(ctx, p, a=1.0):
    """the little cart Pip rides on the point"""
    c = ctx.c
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(p[0] - 30, p[1] - CART - 4, p[0] + 30, p[1] - 2), 6, 6)
    c.drawRRect(rr, kit.paint(hk.CORAL if hasattr(hk, "CORAL") else RED, a))
    c.drawRRect(rr, kit.paint(WHITE, 0.7 * a, 2))


def square(ctx, pts, rgb, a, fill=0.18):
    B.tri(ctx, pts, rgb, a, fill, 3)


def draw_SHADOWS(ctx, t):
    c = ctx.c
    zp = smooth(clamp((t - T_PYTH + 0.8) / 0.8)) * (1 - smooth(clamp((t - T_M150 + 1.4) / 0.8)))
    with kit.cam(ctx, lerp(960.0, 1040.0, zp), lerp(560.0, 600.0, zp), 960.0, 540.0, lerp(1.1, 0.95, zp)):
        g = smoother(clamp((t - T_CIRC) / 1.0))
        B.axes(ctx, O, R, appear(t, T_CIRC - 0.3, 0.6), 1.22)
        B.ncircle(ctx, O, R, 1.0, g)
        th = theta(t)
        p = B.pt(th)
        foot = (p[0], O[1])
        # the lamp overhead and its light down to the floor
        la = vis(t, T_COS - 0.3, T_TRI + 1.0, 0.4, 0.5)
        if la > 0:
            lx = p[0]
            c.drawRect(skia.Rect.MakeLTRB(lx - 34, 118, lx + 34, 132), kit.paint(WHITE, 0.7 * la))
            path = skia.Path()
            path.moveTo(lx - 30, 132); path.lineTo(lx + 30, 132); path.lineTo(lx + 80, O[1]); path.lineTo(lx - 80, O[1]); path.close()
            sh = skia.GradientShader.MakeLinear([(lx, 132), (lx, O[1])], [skia.Color4f(1, 0.97, 0.85, 0.20 * la),
                                                                          skia.Color4f(1, 0.97, 0.85, 0.02 * la)])
            c.drawPath(path, skia.Paint(AntiAlias=True, Shader=sh))
            c.drawOval(skia.Rect.MakeLTRB(foot[0] - 42, O[1] - 6, foot[0] + 42, O[1] + 6), kit.paint(B.INK, 0.6 * la))
        # mirror image at 30 degrees (ghost) while the point sits at 150
        ga = vis(t, T_M150 + 0.1, T_SIGNS - 0.1, 0.4, 0.4)
        if ga > 0:
            q = B.pt(30)
            B.seg(ctx, O, (q[0], O[1]), CYAN, 0.45 * ga, 7, 0.3)
            B.seg(ctx, (q[0], O[1]), q, LIME, 0.45 * ga, 7, 0.3)
            B.dot(ctx, q, YEL, 0.5 * ga, 9)
            kit.dashed(c, O[0], 150, O[0], 980, LILAC, 0.7 * ga * appear(t, T_M150 + 0.6), 3, 14, 10)
            sa = ga * appear(t, T_SAME, 0.4)
            if sa > 0:
                kit.dashed(c, p[0] - 30, p[1], q[0] + 30, q[1], LIME, 0.8 * sa, 3, 12, 8)
                B.label(ctx, Row(fn("sin", B.deg(150)), op("="), fn("sin", B.deg(30))), 1540, 330, 50, LIME, t, T_SAME + 0.2)
            if t > T_LEFT:
                B.label(ctx, Row(fn("cos", B.deg(150)), op("="), r("−", rgb=RED), fn("cos", B.deg(30))), 1540, 420, 50, CYAN,
                        t, T_LEFT + 0.3)
                sc, al = kit.pop(t, T_LEFT + 0.1)
                kit.text(ctx, "−", (O[0] + foot[0]) / 2, O[1] - 18, 90 * sc, RED, al * ga, "c", "disp_sb", glow=0.5)
        # Pythagoras: squares on the legs and on the radius
        qa = vis(t, T_PYTH - 0.1, T_M150 - 1.5, 0.5, 0.5)
        if qa > 0 and math.cos(math.radians(th)) > 0:
            cw = foot[0] - O[0]; sh_ = O[1] - p[1]
            square(ctx, [O, foot, (foot[0], O[1] + cw), (O[0], O[1] + cw)], CYAN, qa * appear(t, wt("s4", "cosine")))
            square(ctx, [foot, p, (p[0] + sh_, p[1]), (foot[0] + sh_, O[1])], LIME, qa * appear(t, wt("s4", "sine")))
            dx, dy = p[0] - O[0], p[1] - O[1]
            nx, ny = dy, -dx                                  # outward normal (up-left of the radius)
            square(ctx, [O, p, (p[0] + nx, p[1] + ny), (O[0] + nx, O[1] + ny)], YEL, qa * appear(t, T_ONE))
            if t > T_PYTH:
                B.label(ctx, Row(fn("cos", sq=True), op("+"), fn("sin", sq=True), op("="), r("1")), 1540, 300, 60, WHITE, t,
                        T_PYTH, qa)
        # triangle under the radius
        ta = vis(t, T_TRI, T_M150 - 1.5, 0.4, 0.4)
        if ta > 0:
            B.tri(ctx, [O, foot, p], YEL, 0.25 * ta, 0.10, 2)
        # legs, radius, point
        cu = smoother(clamp((t - T_COS) / 0.45)); su = smoother(clamp((t - T_SIN) / 0.45))
        B.legs(ctx, O, p, 1.0, cu, su, labels=t < T_M150 - 1.3, size=44)
        ru = smoother(clamp((t - T_RAD) / 0.5))
        B.radius_arrow(ctx, O, p, 1.0, label=t < T_COS, u=ru, size=46)
        # quadrant signs
        if t > T_SIGNS:
            quads = [((1, 1), 0), ((-1, 1), 1), ((-1, -1), 2), ((1, -1), 3)]
            for (sx, sy), qi in quads:
                t_in = T_SIGNS + 0.1 + {1: 0.0, 2: 0.9, 3: 1.8, 0: 2.6}[qi]
                if t > t_in:
                    sc, al = kit.pop(t, t_in)
                    qx, qy = O[0] + sx * 175, O[1] - sy * 150
                    s1 = "+" if sx > 0 else "−"; s2 = "+" if sy > 0 else "−"
                    kit.text(ctx, s1, qx - 26, qy + 22, 68 * sc, CYAN, al, "c", "disp_sb", glow=0.4)
                    kit.text(ctx, s2, qx + 26, qy + 22, 68 * sc, LIME, al, "c", "disp_sb", glow=0.4)
            if t > T_SIGNS + 0.3:
                B.label(ctx, Row(r("("), fn("cos", rgb=CYAN), r(" , "), fn("sin", rgb=LIME), r(")")), 1540, 330, 50, WHITE, t,
                        T_SIGNS + 0.3,
                        1 - smooth(clamp((t - T_B1) / 0.5)))
        # the question
        if t > T_HQ:
            q = B.pt(30)
            B.label(ctx, Frac(r("1"), r("2")), q[0] + 120, O[1] - 60, 70, LIME, t, T_HQ)
            sc, al = kit.pop(t, T_HQ + 0.3)
            kit.text(ctx, "?", q[0] + 190, O[1] - 70, 90 * sc, YEL, al, "c", "disp_sb", glow=0.5)
        # Pip on his cart at the point
        pa = appear(t, T_CIRC + 0.6, 0.4)
        cart(ctx, p, pa)
        B.dot(ctx, p, YEL, pa, 9)
        pip.draw(c, t, alpha=pa)
