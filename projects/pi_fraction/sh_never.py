"""NEVER (1:46-2:52, "a game no fraction can win"). The question, with a guess for the comments. The game on a real
fraction, in whole steps of 1/113: 355 = 3 × 113 + 16, 113 = 7 × 16 + 1, 16 = 16 × 1 + 0, and it stops dead. The
square: its diagonal; the side swung onto the diagonal (once); the leftover laid along the side (twice); the leftover
square, a smaller copy of the first, tilted; then copies inside copies: two, two, two. Lambert's card; π's numbers
(3; 7, 15, 1, 292, 1, 1, 1, 2 …) under the square's (1; 2, 2, 2 …), each lit as the voice reads it."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd

W_ = C.word_time
T0 = C.end("z3") + 0.1
T_P1, T_END_Q, T_COMMENTS = C.start("p1"), C("end"), C("comments")
T_P2, T_STEPS, T_SHRINK = C.start("p2"), C("steps"), W_("p2", "shrink")
T_P2B, T_THREE, T_SEVEN, T_SIXTEEN, T_DEAD = C.start("p2b"), W_("p2b", "three", 1), W_("p2b", "seven"), C("sixteen"), \
    W_("p2b", "dead")
T_P3, T_SQUARE, T_DIAG, T_ONCE = C.start("p3"), C("square"), W_("p3", "diagonal"), C("once2")
T_P4, T_LEFT, T_TWICE, T_COPY = C.start("p4"), W_("p4", "left"), C("twice"), C("copy")
T_P5, T_FOREVER, T_NEVERFRAC = C.start("p5"), C("forever"), W_("p5", "never")
TWOS = [w for (w, _, ww) in C.words("p5") if ww == "two"]
T_L1, T_LAMBERT = C.start("l1"), C("lambert")
T_L2, T_UNLIKE, T_PATTERN = C.start("l2"), W_("l2", "unlike"), C("pattern")
SAID = [(t0, w) for (t0, _, w) in C.words("l2") if t0 > C("pattern")]
SAID_T = [SAID[i][0] for i in (0, 1, 2, 3, 6, 7, 8, 9)]      # 7, 15, 1, "two hundred ninety-two", 1, 1, 1, 2
T_END = C.end("l2") + 0.9

pip = A.host(230.0, 1720.0, 930.0, -1.0, seed=3.9)
pip.key(-1.0, POSES["stand"])
pip.key(T_END_Q - 0.3, POSES["shrug"], hold=1.0)
pip.key(T_COMMENTS - 0.2, POSES["point"], hold=1.2)
pip.key(T_STEPS - 0.3, POSES["point"], hold=2.0)
pip.key(T_DEAD - 0.2, POSES["hands_hips"], hold=1.0)
pip.key(T_SQUARE - 0.2, POSES["present"], hold=1.0)
pip.key(T_ONCE - 0.2, POSES["point"], hold=1.0)
pip.key(T_TWICE - 0.2, POSES["point"], hold=1.0)
pip.key(T_COPY - 0.2, POSES["gasp"], hold=0.9)
pip.key(T_FOREVER - 0.2, POSES["cheer"], hold=0.8)
pip.key(T_LAMBERT - 0.2, POSES["present"], hold=1.2)
pip.key(T_PATTERN - 0.3, POSES["think"], hold=2.0)
pip.look_w(-1.0, T_END, (900.0, 480.0))
pip.expr(-1.0, "think")
pip.expr(T_STEPS, "determined")
pip.expr(T_DEAD, "grin")
pip.expr(T_COPY, "surprised")
pip.mark(T_COPY + 0.05, "!", 1.0)
pip.expr(T_FOREVER, "happy")
pip.expr(T_PATTERN, "think")
pip.mark(T_PATTERN + 0.1, "?", 1.4)
pip.bake(t_end=T_END + 1.0)


# ================================================================================================ the question
def question(ctx, t, a):
    qa = a * vis(t, T0 + 0.3, T_P2 - 0.1, 0.4, 0.4)
    if qa <= 0.003:
        return
    A.card(ctx, 460, 260, 1000, 460, qa, YEL, INK0, 26, 4)
    A.text(ctx, "Does the game ever end,", 960, 380, 60, WHITE, qa, "c", "disp_sb")
    A.text(ctx, "with nothing left over?", 960, 460, 60, WHITE, qa, "c", "disp_sb")
    for k, (s, rgb) in enumerate((("YES", GOOD), ("NO", BAD))):
        x = 760 + 400 * k
        ctx.c.drawRoundRect(skia.Rect.MakeXYWH(x - 120, 530, 240, 100), 22, 22, kit.paint(rgb, 0.18 * qa))
        ctx.c.drawRoundRect(skia.Rect.MakeXYWH(x - 120, 530, 240, 100), 22, 22, kit.paint(rgb, qa, 4))
        A.text(ctx, s, x, 600, 56, rgb, qa, "c", "black")
    if t > T_COMMENTS - 0.3:
        sc, al = kit.pop(t, T_COMMENTS - 0.3)
        x, y = 960, 820
        b = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 330, y - 60, 660, 110), 30, 30)
        ctx.c.drawRRect(b, kit.paint(INK0, 0.95 * qa * al))
        ctx.c.drawRRect(b, kit.paint(YEL, qa * al, 4))
        ctx.c.drawPath(Wd.poly([(x - 200, y + 48), (x - 240, y + 100), (x - 150, y + 48)]), kit.paint(YEL, qa * al))
        A.text(ctx, "your guess in the comments", x, y + 14, 46 * sc, YEL, qa * al, "c", "disp_sb")


# ================================================================================================ a real fraction's game
EU = [(355, 113, 3, 16), (113, 16, 7, 1), (16, 1, 16, 0)]
EU_Y = [300.0, 500.0, 700.0]
EU_T = [(T_P2 - 0.2, T_THREE - 0.3, T_THREE + 0.3), (T_P2B + 0.6, T_SEVEN - 0.4, T_SEVEN + 0.3),
        (T_P2B + 1.2, T_SIXTEEN - 0.5, T_SIXTEEN + 0.4)]


def euclid(ctx, t, a):
    ea = a * vis(t, T_P2 - 0.4, T_P3 - 0.2, 0.4, 0.5)
    if ea <= 0.003:
        return
    c = ctx.c
    x0, W_bar, hb = 300.0, 1194.0, 40.0
    A.text(ctx, "a real fraction: 355/113, measured in whole steps of 1/113", 960, 190, 38, CREAM, ea, "c", "disp_sb")
    for k, ((X, Y, n, r), (tb, f0, f1)) in enumerate(zip(EU, EU_T)):
        if t < tb:
            continue
        ba = ea * appear(t, tb, 0.4)
        y = EU_Y[k]
        unit = W_bar / X
        c.drawRoundRect(skia.Rect.MakeXYWH(x0, y - hb / 2, W_bar, hb), 6, 6, kit.paint(kit.hx("#26395F"), ba))
        # the whole steps, as ticks (lit on "steps" in the first row)
        sa = ba * (0.35 + 0.65 * (vis(t, T_STEPS - 0.3, T_P2B + 0.5, 0.3, 0.6) if k == 0 else 0.3))
        for j in range(1, X):
            xx = x0 + j * unit
            c.drawLine(xx, y - hb / 2 + 4, xx, y + hb / 2 - 4, kit.paint(CREAM, sa * (0.7 if unit < 6 else 0.85), 1.2))
        A.text(ctx, str(X), x0 - 24, y + 14, 40, WHITE, ba, "r", "black")
        if t > f0:
            u = clamp((t - f0) / max(0.05, f1 - f0))
            m = n if u >= 1 else int(u * n + 0.999)
            for j in range(m):
                r_ = skia.Rect.MakeXYWH(x0 + j * Y * unit + 1.5, y - hb / 2 + 3, Y * unit - 3, hb - 6)
                c.drawRoundRect(r_, 4, 4, kit.paint(Wd.PIECE_COL[k + 1], 0.85 * ba))
            A.text(ctx, f"×{m}", x0 + W_bar + 30, y + 16, 46, Wd.PIECE_COL[k + 1], ba, "l", "black")
            if u >= 1:
                if r:
                    c.drawRect(skia.Rect.MakeXYWH(x0 + n * Y * unit, y - hb / 2 - 4, max(3.0, r * unit), hb + 8), kit.paint(BAD, ba))
                A.fm(ctx, f"{X} = {n} × {Y} + {r}", x0 + W_bar / 2, y + 74, 44, WHITE, ba * appear(t, f1, 0.3))
    if t > T_DEAD - 0.3:
        sc, al = kit.pop(t, T_DEAD - 0.3)
        A.stamp(ctx, "STOP", 1360, EU_Y[2] + 175, 64, t, T_DEAD - 0.3, BAD, ea, -8)
        A.pop_chip(ctx, "nothing left over", x0 + W_bar / 2, EU_Y[2] + 150, 44, t, T_DEAD - 0.1, WHITE, BAD, ea)
    # the whole steps, magnified: each one 1/113
    ma = ea * vis(t, T_STEPS - 0.4, T_P2B + 0.5, 0.35, 0.35)
    if ma > 0.003:
        mx, my, mr = 560.0, 520.0, 125.0
        unit = W_bar / EU[0][0]
        c.drawLine(x0 + 4 * unit, EU_Y[0] + 22, mx - mr * 0.6, my - mr * 0.8, kit.paint(CREAM, 0.5 * ma, 2))
        c.drawCircle(x0 + 4 * unit, EU_Y[0], 26, kit.paint(CREAM, ma, 3))
        c.drawCircle(mx, my, mr, kit.paint(INK0, 0.95 * ma))
        c.save(); c.clipPath(skia.Path().addCircle(mx, my, mr - 2), skia.ClipOp.kIntersect, True)
        step = 46.0
        for j in range(-4, 5):
            r_ = skia.Rect.MakeXYWH(mx + j * step - step / 2 + 3, my - 34, step - 6, 68)
            c.drawRoundRect(r_, 5, 5, kit.paint(CREAM, (0.9 if j % 2 == 0 else 0.65) * ma))
        c.restore()
        c.drawCircle(mx, my, mr, kit.paint(CREAM, ma, 4))
        A.text(ctx, "whole steps, each 1/113", mx, my + mr + 52, 40, CREAM, ma, "c", "disp_sb")
    # whole steps can't shrink forever: 355, 113, 16, 1, 0
    if t > T_SHRINK - 0.4 and t < T_P2B + 0.4:
        sa = ea * vis(t, T_SHRINK - 0.4, T_P2B + 0.4, 0.3, 0.3)
        A.fm(ctx, "355 → 113 → 16 → 1 → 0", 960, 900, 60, YEL, sa)


# ================================================================================================ the square's game
def _squares(n=5):
    """the square and its leftover copies: each (A, B, C, D) with diagonal AC; the next is (C, E, F, H)"""
    Asq, Bsq, Csq, Dsq = Wd.square_points()
    out = [(Asq, Bsq, Csq, Dsq)]
    for _ in range(n):
        Aq, Bq, Cq, Dq = out[-1]
        s = math.dist(Aq, Bq)
        d = math.dist(Aq, Cq)
        E = (Aq[0] + (Cq[0] - Aq[0]) * s / d, Aq[1] + (Cq[1] - Aq[1]) * s / d)
        F = (Bq[0] + (Cq[0] - Bq[0]) * (d - s) / s, Bq[1] + (Cq[1] - Bq[1]) * (d - s) / s)
        Hq = (Cq[0] + F[0] - E[0], Cq[1] + F[1] - E[1])
        out.append((Cq, E, F, Hq))
    return out


SQS = _squares(9)
CENT = [(sum(q[0] for q in sq) / 4, sum(q[1] for q in sq) / 4) for sq in SQS]
RHO = math.sqrt(2.0) - 1.0                                     # each copy is 0.414 of the last


def _fixed_point():
    """the point every copy closes in on: the fixed point of the similarity that maps a square onto its copy"""
    a0, b0 = complex(*SQS[0][0]), complex(*SQS[0][1])
    a1, b1 = complex(*SQS[1][0]), complex(*SQS[1][1])
    m = (b1 - a1) / (b0 - a0)
    z = (a1 - m * a0) / (1 - m)
    return (z.real, z.imag), m


LIM, _M = _fixed_point()
SPIN = math.atan2(_M.imag, _M.real)                            # each copy is turned 135 degrees from the last
SC0 = CENT[0]                                                  # where the camera's target sits on screen
TURN = -45.0                    # the camera turns 45 degrees a level, so every copy sits square, just like the first


def zoom_u(t):
    """the camera's level: 0 the first square, k the k-th copy (it fills the frame as the first did)"""
    return kf(t, [(TWOS[0] - 0.55, 0.0), (TWOS[0] + 0.05, 1.0), (TWOS[1] + 0.05, 2.0), (TWOS[2] + 0.05, 3.0),
                  (T_NEVERFRAC - 0.9, 3.0), (T_NEVERFRAC + 0.3, 0.0)], smoother)


def zoom_cam(u):
    """the target spirals in with the copies' centres: at whole levels it is exactly the k-th copy's centre"""
    r = RHO ** u
    ang = SPIN * u
    vx, vy = CENT[0][0] - LIM[0], CENT[0][1] - LIM[1]
    F = (LIM[0] + r * (vx * math.cos(ang) - vy * math.sin(ang)), LIM[1] + r * (vx * math.sin(ang) + vy * math.cos(ang)))
    return F, 1.0 / r


def to_screen(p, F, z):
    return (SC0[0] + z * (p[0] - F[0]), SC0[1] + z * (p[1] - F[1]))


def square_game(ctx, t, a):
    ga = a * vis(t, T_P3 - 0.4, T_L1 - 0.2, 0.4, 0.5)
    if ga <= 0.003:
        return
    u = zoom_u(t)
    F, z = zoom_cam(u)
    lab = 1.0 - vis(t, TWOS[0] - 0.75, T_NEVERFRAC + 0.35, 0.25, 0.3)       # labels hide while the camera dives
    for cv in (ctx.c, ctx.g):
        cv.save(); cv.translate(SC0[0], SC0[1]); cv.rotate(TURN * u); cv.scale(z, z); cv.translate(-F[0], -F[1])
    try:
        _square_geom(ctx, t, ga, z, lab, u)
    finally:
        ctx.c.restore(); ctx.g.restore()
    _square_text(ctx, t, ga, u)


def _w(px, k, z):
    """a stroke for the k-th copy: as thick on screen as the first square's when that copy fills the frame,
    never thinner than a hairline and never a fat bar"""
    return clamp(px * RHO ** k * z, 1.4, px * 1.6) / z


def _anc(k, u):
    """a copy bigger than the one the camera is on fades away, so each level reads as the first picture again"""
    return 1.0 - smooth(clamp((u - k - 0.3) / 0.5))


def _square_geom(ctx, t, ga, z, lab, u):
    c = ctx.c
    (Aq, Bq, Cq, Dq) = SQS[0]
    s = math.dist(Aq, Bq)
    d = math.dist(Aq, Cq)
    draw = smooth(clamp((t - (T_P3 - 0.25)) / max(0.8, T_SQUARE - T_P3 + 0.2)))
    pth, _ = path_upto([Aq, Bq, Cq, Dq, Aq], draw)
    Wd.stroke(ctx, pth, WHITE, ga * _anc(0, u), _w(6, 0, z))
    da = ga * appear(t, T_DIAG - 0.2, 0.4) * _anc(0, u)
    if da > 0.003:
        Wd.stroke(ctx, Wd.poly([Aq, Cq], False), CREAM, da, _w(4, 0, z), glow=0.2)
        A.text(ctx, "diagonal", (Aq[0] + Cq[0]) / 2 - 90, (Aq[1] + Cq[1]) / 2 - 20, 36, CREAM, da * lab, "c", "disp_sb")
        A.text(ctx, "side", (Aq[0] + Bq[0]) / 2, Aq[1] + 56, 36, WHITE, da * lab, "c", "disp_sb")
    # the side swung onto the diagonal: once
    sw = smooth(clamp((t - (T_DIAG + 0.3)) / 1.0))
    E = SQS[1][1]
    fa = ga * lab                                            # the first round's working fades while the camera dives
    if sw > 0 and fa > 0.003:
        ang = math.radians(lerp(0.0, -45.0, sw))
        P = (Aq[0] + s * math.cos(ang), Aq[1] + s * math.sin(ang))
        c.drawLine(*Aq, *P, kit.paint(YEL, fa, 10))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(Aq[0] - s, Aq[1] - s, 2 * s, 2 * s), 0, -45 * sw)
        pe = kit.paint(YEL, 0.6 * fa, 3); pe.setPathEffect(skia.DashPathEffect.Make([12, 10], 0))
        c.drawPath(arc, pe)
    if t > T_ONCE - 0.2:
        A.pop_chip(ctx, "×1", (Aq[0] + E[0]) / 2 - 50, (Aq[1] + E[1]) / 2 + 10, 40, t, T_ONCE - 0.2, WHITE, YEL, fa)
    la = fa * appear(t, T_ONCE + 0.1, 0.3)
    if la > 0.003:
        c.drawLine(*E, *Cq, kit.paint(BAD, la, 10))
        ctx.g.drawLine(*E, *Cq, kit.paint(BAD, 0.5 * la, 16))
    # the leftover laid along the side, from B up towards C: twice, and a little more
    if t > T_LEFT - 0.3 and fa > 0.003:
        r = d - s
        for k in range(2):
            tk = T_TWICE - 0.5 + 0.35 * k
            if t < tk:
                continue
            u = smooth(clamp((t - tk) / 0.3))
            p0 = (Bq[0], Bq[1] - k * r)
            p1 = (Bq[0], Bq[1] - (k + u) * r)
            c.drawLine(p0[0] + 14, p0[1], p1[0] + 14, p1[1], kit.paint(BAD, fa, 10))
        if t > T_TWICE - 0.1:
            A.pop_chip(ctx, "×2", Bq[0] + 90, Bq[1] - r, 40, t, T_TWICE - 0.1, WHITE, BAD, fa)
    # the leftover square: a smaller copy, tilted; then copies inside copies
    for k in range(1, len(SQS)):
        tk = T_COPY - 0.4 if k == 1 else (TWOS[k - 2] - 0.2 if k - 2 < len(TWOS) else TWOS[-1] + 0.4 + 0.12 * (k - 5))
        if t < tk:
            continue
        qa = ga * appear(t, tk, 0.35) * _anc(k, u)
        if qa <= 0.003:
            continue
        Aq2, Bq2, Cq2, Dq2 = SQS[k]
        hot = clamp(1.0 - abs(k - (u + 1.0)))                 # the copy just inside the camera's square is yellow
        col = tuple(lerp(p_, q_, hot) for p_, q_ in zip(CREAM, YEL))
        Wd.stroke(ctx, Wd.poly([Aq2, Bq2, Cq2, Dq2]), col, qa, _w(6, k, z))
        Wd.stroke(ctx, Wd.poly([Aq2, Cq2], False), col, 0.7 * qa, _w(4, k, z), glow=0.2)
    if t > T_COPY - 0.3:
        A.pop_chip(ctx, "a smaller copy", 1320, 470, 40, t, T_COPY - 0.3, WHITE, YEL,
                   ga * lab * (1 - appear(t, T_FOREVER - 0.3, 0.3)))


def _square_text(ctx, t, ga, u):
    """screen-space words: they stay put while the camera dives"""
    if t > T_FOREVER - 0.2:
        A.text(ctx, "forever:", 1240, 170, 44, CREAM, ga * appear(t, T_FOREVER - 0.2, 0.3), "c", "disp_sb")
    for k in range(len(TWOS)):
        A.word(ctx, "2", 1330 + 90 * k, 260, 80, YEL, t, TWOS[k] - 0.1, ga, "c", "black")
    if u > 0.02:                                             # how deep the camera is
        A.text(ctx, f"zoom ×{(1.0 / RHO) ** u:.1f}", 1240, 1000, 34, DIM, ga * clamp(u * 3), "c", "mono_sb")
    if t > T_NEVERFRAC - 0.3:
        A.card(ctx, 420, 830, 1080, 130, ga * appear(t, T_NEVERFRAC - 0.3, 0.4), YEL, INK0, 18, 3)
        A.fm(ctx, "diagonal ÷ side = √2: never a fraction", 960, 915, 52, WHITE, ga * appear(t, T_NEVERFRAC - 0.3, 0.4),
             cols={19: YEL, 20: YEL})


def path_upto(pts, u):
    return Wd.path_upto(pts, u) if hasattr(Wd, "path_upto") else _path_upto(pts, u)


def _path_upto(pts, u):
    L = [0.0]
    for a_, b_ in zip(pts[:-1], pts[1:]):
        L.append(L[-1] + math.dist(a_, b_))
    s_ = clamp(u) * L[-1]
    pth = skia.Path(); pth.moveTo(*pts[0])
    end = pts[0]
    for k in range(1, len(pts)):
        if L[k] <= s_:
            pth.lineTo(*pts[k]); end = pts[k]
        else:
            f = (s_ - L[k - 1]) / max(1e-9, L[k] - L[k - 1])
            end = (lerp(pts[k - 1][0], pts[k][0], f), lerp(pts[k - 1][1], pts[k][1], f))
            pth.lineTo(*end)
            break
    return pth, end


# ================================================================================================ Lambert, and no pattern
PI_CF = ["7", "15", "1", "292", "1", "1", "1", "2"]


def lambert(ctx, t, a):
    la = a * vis(t, T_L1 - 0.4, T_END, 0.4, 0.4)
    if la <= 0.003:
        return
    A.name_card(ctx, "Johann Lambert", "1761", 960, 210, t, T_LAMBERT - 0.3, T_END, CREAM, a)
    # pi's game: the numbers so far, and the dots that never end
    y = 480.0
    A.text(ctx, "π", 300, y + 16, 64, YEL, la, "c", "pib")
    A.text(ctx, "3;", 380, y + 16, 54, YEL, la, "l", "mono_sb")
    x = 470.0
    for k, s in enumerate(PI_CF):
        tk = SAID_T[k]
        lit = vis(t, tk - 0.05, tk + 0.6, 0.05, 0.4) if t > T_PATTERN - 0.2 else 0.0
        size = 54 * (1 + 0.25 * lit)
        rgb = tuple(lerp(p, q, lit) for p, q in zip(CREAM, YEL))
        A.text(ctx, s + ",", x, y + 16, size, rgb, la, "l", "mono_sb")
        x += kit.width(s + ", ", 54, "mono_sb")
    dots = 0.5 + 0.5 * math.sin(2 * math.pi * 1.5 * t)
    A.text(ctx, "…", x, y + 16, 54, YEL, la * (0.4 + 0.6 * dots), "l", "mono_sb")
    if t > T_LAMBERT + 0.6:
        A.pop_chip(ctx, "never ends", 1500, y - 60, 40, t, T_LAMBERT + 0.6, WHITE, YEL, la)
    # the square's game, for contrast: a pattern
    sa = la * appear(t, T_UNLIKE - 0.3, 0.4)
    if sa > 0.003:
        y2 = 660.0
        A.text(ctx, "√2", 300, y2 + 16, 56, CREAM, sa, "c", "pib")
        A.text(ctx, "1;", 380, y2 + 16, 54, CREAM, sa, "l", "mono_sb")
        A.text(ctx, "2, 2, 2, 2, 2, 2, 2, 2, …", 470, y2 + 16, 54, CREAM, sa, "l", "mono_sb")
        A.pop_chip(ctx, "a pattern", 1500, y2 - 40, 38, t, T_UNLIKE, WHITE, CREAM, sa)
    if t > T_PATTERN - 0.3:
        A.pop_chip(ctx, "no known pattern", 960, 820, 48, t, T_PATTERN - 0.3, WHITE, YEL, la)
    na = la * vis(t, T_L2 - 0.2, T_UNLIKE - 0.1, 0.3, 0.3)
    if na > 0.003:
        A.fm(ctx, "no fraction = π", 960, 880, 64, BAD, na)


def draw_NEVER(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    question(ctx, t, a)
    euclid(ctx, t, a)
    square_game(ctx, t, a)
    lambert(ctx, t, a)
    A.draw_pip(ctx, pip, t, a)
