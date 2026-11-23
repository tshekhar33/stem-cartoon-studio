"""NEXT (4:15-4:51, the closing puzzle and the end screen). tan⁻¹(1/2) = 26.565…° and tan⁻¹(1/3) = 18.434…° are
streamed as endless decimals (mpmath, 30 digits); laid digit under digit they sum to 45.000…. The 3 : 1 triangle
O(0, 0), B(6, 0), A(6, 2) and the 2 : 1 triangle O, A, C(5, 5) (right angle at A) lock together, and their angles at O
fill exactly 45°, the diagonal y = x. "Why?" is left open; the end screen (15 s) has the channel slot, the next-video
slot (the π/4 film) and Pip hosting between them."""
import math

import skia

from film_base import *
import kit
import reverse as R
from reverse import CYAN, MAGENTA, WHITE, DIM, YEL, GREEN, ORANGE, POSES

T0 = C("x1") - 3.0
T_PUZ, T_HALF, T_26 = C("puzzle"), C.word_time("x1", "tan"), C.word_time("x1", "twenty-six")
T_THIRD, T_18 = C.word_time("x1", "tan", 1), C.word_time("x1", "eighteen")
T_INFD, T_NEVER, T_TOG, T_COMB, T_45 = C.word_time("x1", "infinite"), C.word_time("x1", "never"), \
    C.word_time("x1", "together"), C.word_time("x1", "combine"), C("f45")
T_WHY = C("why")
T_ES = C.end("x2") + 0.35

A_DIG = "26.5650511770779893515721937205"
B_DIG = "18.4349488229220106484278062795"
UNIT = 105.0
O = (250.0, 880.0)


def P(x, y):
    return (O[0] + UNIT * x, O[1] - UNIT * y)


A, B, Cc = (6.0, 2.0), (6.0, 0.0), (5.0, 5.0)
TH1 = math.degrees(math.atan2(2, 6))                     # 18.43°: the 3 : 1 triangle
L_OA = math.hypot(6, 2)
SNAP0, SNAP1 = T_COMB - 0.5, T_45 - 0.1                  # the 2 : 1 triangle swings into place


def tri2_pts(u):
    """the 2 : 1 triangle, standalone (u = 0: base horizontal, up and to the left) to placed on OA (u = 1)"""
    base = [(0.0, 0.0), (L_OA, 0.0), (L_OA, L_OA / 2)]   # in its own frame: O, A, C
    rot = math.radians(lerp(0.0, TH1, u))
    off = (lerp(-0.6, 0.0, u), lerp(2.6, 0.0, u))
    out = []
    for x, y in base:
        xr, yr = x * math.cos(rot) - y * math.sin(rot), x * math.sin(rot) + y * math.cos(rot)
        out.append(P(xr + off[0], yr + off[1]))
    return out


def snap(t):
    return smoother(clamp((t - SNAP0) / (SNAP1 - SNAP0)))


# ---- Pip on the floor at the right of the triangles; then the host of the end screen
pip = R.pip(175.0, 1000.0, O[1], -1.0, seed=11.3)
pip.key(T0, POSES["stand"])
pip.key(T_HALF + 0.2, POSES["point"], hold=1.0)
pip.key(T_THIRD + 0.2, POSES["point"], hold=1.0)
pip.key(T_INFD, POSES["think"], hold=1.6)
pip.key(SNAP0 - 0.2, POSES["lever_up"])
pip.key(SNAP1 - 0.2, POSES["push"], hold=0.3)
pip.key(T_45 + 0.2, POSES["cheer"], hold=0.6)
pip.key(T_WHY - 0.1, POSES["shrug"], hold=0.8)
pip.walk(T_ES - 0.4, 960.0, pace="walk")
pip.turn(T_ES + 0.9, 1.0)
pip.key(T_ES + 1.4, POSES["point"], hold=3.6)
pip.key(T_ES + 5.4, POSES["wave_a"]); pip.key(T_ES + 5.7, POSES["wave_b"]); pip.key(T_ES + 6.0, POSES["wave_a"])
pip.key(T_ES + 6.5, POSES["point"], hold=5.5)
pip.key(T_ES + 12.4, POSES["present"], hold=2.0)
pip.look_w(T0, T_COMB, lambda t: (1450.0, 420.0) if T_26 - 0.3 < t < T_TOG else P(4.0, 2.5))
pip.look_w(T_COMB, T_WHY, P(3.0, 3.0))
pip.look_w(T_ES + 1.0, C.duration, (1410.0, 450.0))
pip.expr(T0, "neutral")
pip.expr(T_PUZ, "think")
pip.expr(T_INFD, "surprised")
pip.expr(T_COMB, "determined")
pip.expr(T_45 + 0.1, "grin")
pip.mark(T_45 + 0.2, "spark", 1.1)
pip.expr(T_WHY - 0.1, "think")
pip.mark(T_WHY, "?", 1.4)
pip.expr(T_ES + 0.6, "happy")
pip.bake(t_end=C.duration + 0.5)


def digits(s, t, t0, rate=9.0, after=None):
    """reveal a decimal digit by digit; 'after' keeps adding digits past the first 8 (the decimal never settles)"""
    if t < t0:
        return ""
    n = int((t - t0) * rate) + 1
    first = 9
    if after is None or t < after:
        n = min(n, first)
    else:
        n = min(len(s), first + int((t - after) * 7.0))
    return s[:max(1, n)]


def tri(ctx, pts, rgb, a, fill=0.18):
    if a <= 0.003:
        return
    pth = skia.Path(); pth.moveTo(*pts[0]); pth.lineTo(*pts[1]); pth.lineTo(*pts[2]); pth.close()
    ctx.c.drawPath(pth, R.paint(rgb, fill * a))
    ctx.c.drawPath(pth, R.paint(rgb, a, 5))
    ctx.g.drawPath(pth, R.paint(rgb, 0.35 * a, 10))


def draw_NEXT(ctx, t):
    c = ctx.c
    a = vis(t, T0 - 1.0, T_ES + 0.6, 0.3, 0.5)
    if a > 0.003:
        # grid and axes
        for i in range(0, 8):
            c.drawLine(*P(i, 0), *P(i, 6.2), R.paint(DIM, 0.12 * a, 1.2))
            c.drawLine(*P(0, i), *P(7.6, i), R.paint(DIM, 0.12 * a, 1.2)) if i <= 6 else None
        c.drawLine(*P(-0.3, 0), *P(7.6, 0), R.paint(WHITE, 0.5 * a, 2.4))
        c.drawLine(*P(0, -0.2), *P(0, 6.2), R.paint(WHITE, 0.5 * a, 2.4))
        # the 3 : 1 triangle in place
        t1a = appear(t, T_THIRD - 0.1, 0.5) * a
        tri(ctx, [P(0, 0), P(*B), P(*A)], CYAN, t1a)
        if t1a > 0:
            kit.text(ctx, "3", P(3, 0)[0], P(3, 0)[1] + 44, 36, CYAN, t1a, "c", "disp_sb")
            kit.text(ctx, "1", P(6, 1)[0] + 18, P(6, 1)[1] + 12, 36, CYAN, t1a, "l", "disp_sb")
            R.angle_mark(ctx, R.Circ(*O, UNIT), 0, TH1, 150, CYAN, t1a, 4)
            kit.text(ctx, "18.43…°", O[0] + 170, O[1] - 20, 32, CYAN, t1a, "l", "disp_sb")
        # the 2 : 1 triangle, swinging into place
        t2a = appear(t, T_HALF - 0.1, 0.5) * a
        if t2a > 0:
            u = snap(t)
            pts = tri2_pts(u)
            tri(ctx, pts, MAGENTA, t2a)
            ox, oy = pts[0]
            mid_b = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
            mid_s = ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2)
            kit.text(ctx, "2", mid_b[0] - 10 * u, mid_b[1] + 44 - 30 * u, 36, MAGENTA, t2a * (1 - u), "c", "disp_sb")
            kit.text(ctx, "1", mid_s[0] + 20, mid_s[1] + 12, 36, MAGENTA, t2a * (1 - u), "l", "disp_sb")
            rot = lerp(0.0, TH1, u)
            R.angle_mark(ctx, R.Circ(ox, oy, UNIT), rot, rot + 26.565, 115, MAGENTA, t2a, 4)
            if u < 0.05:
                kit.text(ctx, "26.57…°", ox + 140, oy - 26, 32, MAGENTA, t2a, "l", "disp_sb")
        if t > T_45 - 0.2:
            fa = appear(t, T_45 - 0.2) * a
            p = R.paint(YEL, 0.85 * fa, 4); p.setPathEffect(skia.DashPathEffect.Make([14, 10], -(t * 40) % 24))
            c.drawLine(*O, *P(5.9, 5.9), p)
            R.angle_mark(ctx, R.Circ(*O, UNIT), 0, 45, 210, YEL, fa, 5)
            kit.text(ctx, "45°", O[0] + 200, O[1] - 130, 54, YEL, fa, "l", "black", glow=0.4)
            kit.ring(ctx, *O, t, T_45, YEL, 40, 520, 1.0)
            kit.text(ctx, "C(5, 5)", P(5, 5)[0] + 20, P(5, 5)[1] - 10, 30, DIM, fa, "l", "disp_sb")
            kit.text(ctx, "A(6, 2)", P(6, 2)[0] + 20, P(6, 2)[1] + 6, 30, DIM, fa, "l", "disp_sb")
        # the decimals, digit under digit
        x0 = 1840.0
        rows = [("tan⁻¹(1/2) =", A_DIG, T_26 - 0.2, MAGENTA, 330.0), ("tan⁻¹(1/3) =", B_DIG, T_18 - 0.2, CYAN, 450.0)]
        for lab, s, t0, col, y in rows:
            if t > t0 - 0.4:
                la = appear(t, t0 - 0.4) * a
                kit.text(ctx, lab, 1080, y - 62, 36, col, la, "l", "disp_sb")
                d = digits(s, t, t0, 9.0, T_INFD - 0.3)[:24]
                kit.text(ctx, d + ("…°" if len(d) >= 9 else ""), x0, y, 48, WHITE, la, "r", "mono")
        if t > T_TOG - 0.2:
            sa = appear(t, T_TOG - 0.2) * a
            c.drawLine(1080, 490, 1850, 490, R.paint(WHITE, 0.7 * sa, 3))
            kit.text(ctx, "+", 1040, 455, 48, WHITE, sa, "l", "mono")
            n = len(digits(A_DIG, t, T_26 - 0.2, 9.0, T_INFD - 0.3)[:24])
            total = "45." + "0" * max(0, n - 3)
            k = clamp((t - T_COMB) / 1.0)
            shown = total[:max(2, int(len(total) * k))] if t > T_COMB else ""
            kit.text(ctx, shown + ("…°" if shown else ""), x0, 570, 48, YEL, sa, "r", "mono")
            R.word(ctx, "exactly", 1180, 650, 44, YEL, t, T_45 - 0.2, sa, "l")
        if T_INFD - 0.2 < t < T_TOG:
            R.word(ctx, "never settle", 1460, 230, 40, ORANGE, t, T_NEVER - 0.1, a * vis(t, T_INFD, T_TOG, 0.3, 0.3))
        if t > T_WHY - 0.15:
            wa = vis(t, T_WHY - 0.15, T_ES + 0.6, 0.25, 0.5)
            R.big(ctx, "Why?", 1460, 860, 150, WHITE, wa * a, "c", glow=0.35)
        pip.draw(c, t, alpha=a if t < T_ES - 0.5 else 1.0, marks=True)
    # ---- the end screen
    es = smooth(clamp((t - T_ES) / 0.6))
    if es > 0:
        L, Rt = R.end_slots()
        U = R.Circ(960.0, 120.0, 56.0)
        R.circle(ctx, U, 0.6 * es, 4)
        R.arc(ctx, U, 0, 40 + 320 * (0.5 + 0.5 * math.sin(2 * math.pi * 0.25 * (t - T_ES))), MAGENTA, 8, es)
        for k, (x0_, y0_, x1_, y1_) in enumerate((L, Rt)):
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0_, y0_, x1_, y1_), 16, 16)
            c.drawRRect(rr, R.paint(R.INK0, 0.75 * es))
            c.drawRRect(rr, R.paint(WHITE, 0.3 * es, 2))
        kit.text(ctx, "Neutron & Numbers", (L[0] + L[2]) / 2, L[1] - 40, 44, WHITE, 0.85 * es, "c", "disp_m")
        kit.text(ctx, "Watch next", (Rt[0] + Rt[2]) / 2, Rt[1] - 40, 48, YEL, es, "c", "disp_sb")
        br_ = 0.5 + 0.5 * math.sin(2 * math.pi * 0.6 * (t - T_ES))
        x0_, y0_, x1_, y1_ = Rt
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0_, y0_, x1_, y1_), 16, 16)
        ctx.g.drawRRect(rr, R.paint(YEL, (0.25 + 0.45 * br_) * es, 12))
        c.drawRRect(rr, R.paint(YEL, (0.35 + 0.4 * br_) * es, 3))
        pth = skia.Path(); pth.addRRect(rr)
        meas = skia.PathMeasure(pth, False)
        Lp = meas.getLength()
        seg = skia.Path()
        s0 = ((t - T_ES) * 520.0) % Lp
        meas.getSegment(s0, min(Lp, s0 + 260), seg, True)
        c.drawPath(seg, R.paint(YEL, es, 6)); ctx.g.drawPath(seg, R.paint(YEL, 0.8 * es, 16))
        if a <= 0.003:
            pip.draw(c, t, alpha=es)
    R.chapter_card(ctx, t, T0, C("x1") - 0.05, "?", "One more puzzle")
