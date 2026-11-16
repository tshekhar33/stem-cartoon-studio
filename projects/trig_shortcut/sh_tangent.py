"""TANGENT (2:00-2:58): a wall stands against the circle touching it at one point (tangent means touching); the
radius extends to the wall and the hit height is the tangent; similar triangles give sin/cos; dividing the line by
its reverse writes the tangent row; at 90° the line asks for √4/√0; the ray steepens to 89° (hit at 57) and 89.9°
(573) while the camera pulls out; at 90° ray and wall run parallel and never meet; one degree further the line
through the centre hits the wall below the floor; back to the open question.

Drawn with an explicit projection (constant line widths) so the deep zoom-outs stay readable."""
import math

import skia

from film_base import *
import kit
import hk
import fair
import board as B
from board import Row, Frac, Sp, Sup, v, r, op, mdraw, fn, TH, Sqrt, YEL, CYAN, LIME, RED, WHITE, AMBER, LILAC, RING
from kit import CREAM
from mograph.stickrig3 import POSES, P


def wt(sid, w, k=0):
    return C.word_time(sid, w, k)


OT, RT = (700.0, 720.0), 250.0
WX = OT[0] + RT                                # the wall's x
T0 = C("t1") - 0.3
T_WALL, T_TOUCH, T_RAY, T_HIT = C("wall"), C("touch"), C("ray"), C("hit")
T_SIM, T_RATIO, T_ROW = C("sim"), C("ratio"), C("tanrow")
T_NINETY, T_DIV0 = C("ninety"), C("div0")
T_89, T_899, T_90, T_PIC = C("t89"), C("t899"), C("t90"), C("pic")
T_91, T_NEG = C("t91"), C("neg")
T_B3, T_LOOP = C("bridge3"), C("loop")
T_END = C("k1")


def theta(t):
    keys = [(T_ROW + 0.2, 35.0), (T_ROW + 0.7, 30.0), (T_ROW + 1.3, 30.0), (T_ROW + 1.8, 45.0), (T_ROW + 2.4, 45.0),
            (T_ROW + 2.9, 60.0), (T_89 + 0.1, 60.0), (T_89 + 2.0, 89.0), (T_899 + 0.1, 89.0), (T_899 + 1.5, 89.9),
            (T_90, 89.9), (T_90 + 0.5, 90.0), (T_91, 90.0), (T_91 + 0.9, 91.0), (T_B3 + 0.1, 91.0), (T_B3 + 1.2, 30.0)]
    return kf(t, keys, in_out_cubic)


def hit_h(th):
    """height of the wall hit above the floor, in px (negative below)"""
    return math.tan(math.radians(th)) * RT


NORMAL = (900.0, 560.0, 1.0)
PARA = (900.0, 230.0, 0.42)


def _follow_up(th):
    h = hit_h(th)
    z = min(1.0, 690.0 / (h + 300.0))
    return (900.0, min(NORMAL[1], OT[1] - h / 2 - 20), z)


H91 = -hit_h(91.0)
DOWN = (900.0, OT[1] + H91 / 2 - 40, min(1.0, 690.0 / (H91 + 300.0)))


def gblend(a, b, u):
    """blend two camera states, zoom in log space and the focus so the screen stays coherent"""
    z = math.exp(lerp(math.log(a[2]), math.log(b[2]), u))
    w = (1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2]) if abs(1 / b[2] - 1 / a[2]) > 1e-9 else u
    w = clamp(w)
    return (lerp(a[0], b[0], w), lerp(a[1], b[1], w), z)


def camera(t):
    if t < T_90:
        return _follow_up(theta(t)) if theta(t) < 89.95 else _follow_up(89.95)
    if t < T_91:
        return gblend(_follow_up(89.9), PARA, in_out_cubic(clamp((t - T_90) / 1.1)))
    if t < T_B3:
        return gblend(PARA, DOWN, in_out_cubic(clamp((t - T_91) / 1.4)))
    return gblend(DOWN, NORMAL, in_out_cubic(clamp((t - T_B3) / 1.3)))


def Sp_(cam, p):
    fx, fy, z = cam
    return (960.0 + (p[0] - fx) * z, 540.0 + (p[1] - fy) * z)


# ---- Pip on the ladder
PIP_H = 140.0
LAD_X = WX + 70.0
pip = hk.pip_at(PIP_H, LAD_X + 40, OT[1], -1.0)
pip.key(T0 - 0.5, POSES["stand"])
pip.key(T_WALL - 0.1, POSES["hinge"], hold=0.5)
pip.key(T_WALL + 1.2, POSES["stand"])
pip.walk(T_RAY - 0.6, LAD_X, pace="walk")
CLIMB = [P(sN=150, eN=30, sF=110, eF=40, hN=40, kN=60, hF=10, kF=20, head=-20),
         P(sN=110, eN=40, sF=150, eF=30, hN=10, kN=20, hF=40, kF=60, head=-20)]


def feet_y(t):
    """Pip's feet on the ladder: just below the hit mark, clamped to the frame he can reach"""
    if t < T_HIT:
        return OT[1]
    th = theta(t)
    if t < T_89:
        tgt = OT[1] - hit_h(th) + 70
    elif t < T_91:
        tgt = OT[1] - hit_h(60.0) - 60
    elif t < T_NEG:
        tgt = OT[1] - hit_h(60.0) - 60
    elif t < T_B3 + 0.2:
        u = in_out_cubic(clamp((t - T_NEG) / 1.4))
        tgt = lerp(OT[1] - hit_h(60.0) - 60, OT[1] + 520, u)
    else:
        u = in_out_cubic(clamp((t - T_B3 - 0.2) / 1.0))
        tgt = lerp(OT[1] + 520, OT[1], u)
    return min(OT[1], tgt)


def _lag(t):
    ys = [feet_y(t - k * 0.06) for k in range(6)]
    return sum(ys) / len(ys)


pip.offset(T_HIT - 0.01, C.duration, lambda t: (0.0, _lag(t) - OT[1]))
k = 0
tt = T_HIT
while tt < T_89 + 1.0:
    pip.key(tt, CLIMB[k % 2])
    k += 1
    tt += 0.5
pip.key(T_DIV0 - 0.05, CLIMB[0], hold=1.2)
pip.look(T_RAY, T_END, lambda t: (WX, OT[1] - min(hit_h(min(theta(t), 89.0)), 900)))
pip.key(T_PIC + 0.1, POSES["shrug"], hold=1.0)
pip.key(T_PIC + 1.4, CLIMB[1])
pip.key(T_NEG + 0.1, P(sN=170, eN=10, sF=170, eF=10, head=-10), hold=1.2)
pip.key(T_B3 + 0.2, CLIMB[0])
pip.key(T_B3 + 1.4, POSES["stand"])
pip.key(T_LOOP + 0.2, POSES["shrug"], hold=1.0)
pip.key(T_LOOP + 1.6, POSES["stand"])
pip.bake(t_end=T_END + 1.0)

ROW_X = [1160.0 + 150.0 * i for i in range(5)]


def draw_TANGENT(ctx, t):
    c = ctx.c
    cam = camera(t)
    fx, fy, z = cam
    S = lambda p: Sp_(cam, p)
    th = theta(t)
    # floor, axes, circle (constant widths)
    o = S(OT)
    fl0, fl1 = S((OT[0] - 2600 / max(z, 0.02), OT[1])), S((OT[0] + 2600 / max(z, 0.02), OT[1]))
    c.drawLine(fl0[0], fl0[1], fl1[0], fl1[1], kit.paint(WHITE, 0.7, 2.6))
    yv0, yv1 = S((OT[0], OT[1] - 1.25 * RT)), S((OT[0], OT[1] + 1.15 * RT))
    c.drawLine(yv0[0], yv0[1], yv1[0], yv1[1], kit.paint(WHITE, 0.7, 2.6))
    B.ncircle(ctx, o, RT * z, 1.0, w=5.0 if z > 0.2 else 3.0)
    if z < 0.12:
        a_ = smooth(clamp((0.12 - z) / 0.05))
        c.drawCircle(*o, 34, kit.paint(RING, 0.7 * a_, 2.5))
        kit.text(ctx, "the circle", o[0] - 50, o[1] + 70, 34, WHITE, 0.8 * a_, "c", "disp_m")
    # the wall, rising from the touch point
    wu = smoother(clamp((t - T_WALL) / 0.8))
    if wu > 0:
        span = 9e5
        wt0, wb0 = S((WX, OT[1] - 560 * wu if t < T_WALL + 1 else OT[1] - span)), S((WX, OT[1] + 300 * wu if t < T_WALL + 1 else OT[1] + span))
        top = max(wt0[1], -50.0); bot = min(wb0[1], 1130.0)
        c.drawLine(wt0[0], top, wt0[0], bot, kit.paint(B.AMBER, 0.9, 6))
        ctx.g.drawLine(wt0[0], top, wt0[0], bot, kit.paint(B.AMBER, 0.3, 14))
        if z > 0.3:
            lx = wt0[0] + 46 * z
            c.drawLine(lx, top, lx, bot, kit.paint(CREAM, 0.45, 3))
            y0w = fy - 540 / z
            k0 = int(math.floor((y0w - OT[1]) / 34))
            for kk in range(k0, k0 + int(1080 / z / 34) + 2):
                yy = S((WX, OT[1] + kk * 34))[1]
                if top < yy < bot:
                    c.drawLine(wt0[0] + 3, yy, lx, yy, kit.paint(CREAM, 0.35, 3))
    if t > T_TOUCH:
        tp = S((WX, OT[1]))
        sc, al = kit.pop(t, T_TOUCH)
        ctx.g.drawCircle(*tp, 40 * sc, kit.paint(YEL, 0.9 * al * (1 - smooth(clamp((t - T_TOUCH - 0.6) / 0.6)))))
        kit.text(ctx, "tangent = touching", tp[0] + 30, tp[1] + 62, 40, B.AMBER,
                 al * (1 - smooth(clamp((t - T_SIM) / 0.5))), "l", "disp_sb")
    # the radius, the ray to the wall, the hit
    p = B.pt(th, OT, RT)
    ps = S(p)
    ra = appear(t, T0 + 0.2, 0.5)
    if th < 89.999:
        hitw = (WX, OT[1] - hit_h(th))
    else:
        hitw = None
    ray_u = smoother(clamp((t - T_RAY) / 0.6))
    if th <= 90.0:
        # ray from the centre through the point, on to the wall (or straight up at 90°)
        if hitw is not None and th < 89.999:
            end = S(hitw)
        else:
            end = (ps[0], -60.0)
        q = (lerp(ps[0], end[0], ray_u), lerp(ps[1], end[1], ray_u))
        if ray_u > 0:
            c.drawLine(*ps, *q, kit.paint(YEL, 0.85, 3.5))
        if th > 89.95 and t > T_90:
            # parallel: ray and wall run off the top together; light pulses climb both, forever apart
            pa = appear(t, T_90 + 0.6, 0.5) * (1 - smooth(clamp((t - T_91) / 0.4)))
            ctx.g.drawLine(ps[0], ps[1], ps[0], -60, kit.paint(YEL, 0.4 * pa, 10))
            wxs = S((WX, OT[1]))[0]
            for k in range(6):
                yk = ps[1] - ((t - T_90) * 260 + k * 150) % 900
                if yk > -40:
                    ctx.c.drawCircle(ps[0], yk, 7, kit.paint(YEL, 0.9 * pa))
                    ctx.g.drawCircle(ps[0], yk, 18, kit.paint(YEL, 0.6 * pa))
                    ctx.c.drawCircle(wxs, yk - 40, 7, kit.paint(B.AMBER, 0.9 * pa))
                    ctx.g.drawCircle(wxs, yk - 40, 18, kit.paint(B.AMBER, 0.6 * pa))
    else:
        # past 90°: the line through the centre, extended backward, meets the wall below the floor
        back = (WX, OT[1] - hit_h(th))
        bs = S(back)
        bu = smoother(clamp((t - T_91 - 0.3) / 0.9))
        kit.dashed(c, o[0], o[1], lerp(o[0], bs[0], bu), lerp(o[1], bs[1], bu), YEL, 0.85, 3.5, 16, 10)
        up = S(B.pt(th, OT, RT * 6))
        c.drawLine(*o, *up, kit.paint(YEL, 0.85, 3.5))
        if bu > 0.98:
            c.drawLine(S((WX, OT[1]))[0], S((WX, OT[1]))[1], bs[0], bs[1], kit.paint(B.AMBER, 1.0, 10))
            B.dot(ctx, bs, RED, 1.0, 12)
            if t > T_NEG:
                B.label(ctx, Row(fn("tan", B.deg(91)), op("≈"), r("−57")), bs[0] - 40, bs[1] + 14, 54, RED, t, T_NEG, 1.0, "r")
    B.radius_arrow(ctx, o, ps, ra * (1.0 if z > 0.2 else 0.0), label=False)
    B.dot(ctx, ps, YEL, ra, 9 if z > 0.2 else 6)
    if hitw is not None and t > T_HIT - 0.1 and th <= 89.95:
        hs, ts = S(hitw), S((WX, OT[1]))
        hu = smoother(clamp((t - T_HIT) / 0.4))
        c.drawLine(ts[0], ts[1], ts[0], lerp(ts[1], hs[1], hu), kit.paint(B.AMBER, 1.0, 11))
        ctx.g.drawLine(ts[0], ts[1], ts[0], lerp(ts[1], hs[1], hu), kit.paint(B.AMBER, 0.6, 22))
        B.dot(ctx, hs, B.AMBER, hu, 11)
        if t < T_89:
            B.label(ctx, fn("tan"), hs[0] - 30, (hs[1] + ts[1]) / 2 + 14, 48, B.AMBER, t, T_HIT + 0.2, 1.0, "r")
        if T_89 + 1.5 < t < T_90 + 0.3:
            n = "57" if t < T_899 + 1.2 else "573"
            dg = B.deg(89) if t < T_899 + 1.2 else r("89.9°")
            al = appear(t, T_89 + 1.5 if n == "57" else T_899 + 1.2)
            mdraw(ctx, Row(fn("tan", dg), op("≈"), r(n)), hs[0] - 40, hs[1] + 20, 60, B.AMBER, al, "r")
    # similar triangles
    sa = vis(t, T_SIM, T_ROW + 0.2, 0.3, 0.4)
    if sa > 0 and th < 80:
        F = (p[0], OT[1])
        su = smoother(clamp((t - T_SIM - 0.5) / 1.2))
        k_ = lerp(1.0, 1.0 / math.cos(math.radians(th)), su)
        sm = [OT, F, p]
        big = [OT, (OT[0] + (F[0] - OT[0]) * k_, OT[1]), (OT[0] + (p[0] - OT[0]) * k_, OT[1] + (p[1] - OT[1]) * k_)]
        B.tri(ctx, [S(q) for q in sm], LIME, sa, 0.15, 3)
        B.tri(ctx, [S(q) for q in big], B.AMBER, sa * su, 0.10, 3)
        B.seg(ctx, S(OT), S(F), CYAN, sa, 8, 0.4)
        B.seg(ctx, S(F), S(p), LIME, sa, 8, 0.4)
        if su > 0.98:
            mdraw(ctx, r("1"), (S(OT)[0] + S((WX, OT[1]))[0]) / 2, S(OT)[1] + 56, 46, WHITE, sa, "c")
    if t > T_RATIO:
        B.label(ctx, Row(fn("tan"), op("="), Frac(fn("sin"), fn("cos"))), 420, 200, 62, B.AMBER, t, T_RATIO,
                1 - smooth(clamp((t - T_89) / 0.5)))
    # the tangent row: the line divided by its reverse
    ra_ = vis(t, T_ROW - 0.1, T_B3 - 0.3, 0.3, 0.5)
    if ra_ > 0:
        for i, x in enumerate(ROW_X):
            mdraw(ctx, B.deg(B.ANGLES[i]), x, 112, 40, WHITE, 0.85 * ra_, "c")
            t_i = T_ROW + 0.3 + 0.55 * i if i < 4 else T_NINETY + 0.3
            rgb = B.AMBER if i < 4 else RED
            if t > t_i:
                B.label(ctx, Frac(Sqrt(str(i)), Sqrt(str(4 - i))), x, 218, 50, rgb, t, t_i, ra_)
            t_s = t_i + 0.45
            if i < 4 and t > t_s:
                B.label(ctx, B.VAL[["0", "1/√3", "1", "√3"][i]](), x, 368, 48, B.AMBER, t, t_s, ra_)
        if t > T_DIV0:
            sc, al = kit.pop(t, T_DIV0)
            kit.text(ctx, "÷ 0", ROW_X[4], 372, 64 * sc, RED, al * ra_, "c", "disp_sb", glow=0.6)
    if T_PIC < t < T_91 + 0.5:
        a_ = appear(t, T_PIC) * (1 - smooth(clamp((t - T_91) / 0.5)))
        mdraw(ctx, Frac(Sqrt("4"), Sqrt("0")), S((WX, 0))[0] - 430, 470, 80, RED, a_, "c")
        kit.text(ctx, "never meet", S((WX, 0))[0] - 430, 590, 46, RED, a_, "c", "disp_sb")
    # the open question again
    if t > T_B3 + 1.0:
        a_ = appear(t, T_B3 + 1.0, 0.5)
        xs = [1100.0 + 140.0 * i for i in range(5)]
        for i, x in enumerate(xs):
            pulse = 1.0 + 0.25 * max(0.0, math.sin(math.pi * clamp((t - T_LOOP - 0.25 * i) / 0.5)))
            mdraw(ctx, Sqrt(str(i)), x, 230, 64 * pulse, LIME if pulse < 1.05 else YEL, a_, "c")
        seg_y = 258
        c.drawLine(xs[0] - 50, seg_y, xs[-1] + 50, seg_y, kit.paint(LIME, a_, 4))
        mdraw(ctx, r("2"), xs[2], 330, 60, LIME, a_, "c")
        if t > T_LOOP + 1.4:
            sc, al = kit.pop(t, T_LOOP + 1.4)
            kit.text(ctx, "?", xs[-1] + 110, 260, 110 * sc, YEL, al, "c", "disp_sb", glow=0.5)
    # Pip (scaled by the same camera)
    with kit.cam(ctx, fx, fy, 960.0, 540.0, z):
        pip.draw(c, t, alpha=appear(t, T0 - 0.2, 0.4))
