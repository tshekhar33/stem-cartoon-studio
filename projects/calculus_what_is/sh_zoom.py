"""ZOOM (1:19-3:09): the journey as a graph, shrinking windows and their honest divisions, 20 m/s = 72 km/h, the
limit, the secant settling into the tangent, the magnifier, the derivative, 20 + h/4, speed = t/2, d/dt t^2 = 2t.

One plot for the whole act; the camera pushes in for the table and pulls back for the tangent (no cuts)."""
import math

import skia

from film_base import *
import kit
from kit import paint, text, runs, card, underline, CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE, NAVY, NAVY_D, PIP
from mograph.stickrig3 import Actor3, POSES
import sh_hook

P1 = kit.Plot(250, 900, 1080, 700, 50, 625)


def s(t):
    return t * t / 4.0


X40, Y400 = P1.P(40, 400)
ZOOM_IN = (C("w1") - 1.2, C("w1") - 0.1)
ZOOM_OUT = (C("d12") - 0.3, C("d12") + 0.9)


def cam_k(t):
    return smoother(clamp((t - ZOOM_IN[0]) / (ZOOM_IN[1] - ZOOM_IN[0]))) * \
        (1 - smoother(clamp((t - ZOOM_OUT[0]) / (ZOOM_OUT[1] - ZOOM_OUT[0]))))


def window_h(t):
    """the window during the table: 1 s, 0.1 s, 0.01 s, 0.001 s (log-eased between)"""
    steps = [(C("w1"), 0.0), (C("w01"), 1.0), (C("w001"), 2.0), (C("w0001"), 3.0)]
    e = 0.0
    for t0, v in steps[1:]:
        e += smoother(clamp((t - t0 + 0.1) / 0.6))
    return 10 ** (-e)


def tn(t):
    """the time the 'now' point sits at (sweeps during d16)"""
    a = C("anyt")
    return kf(t, [(a, 40.0), (a + 1.1, 8.0), (a + 2.8, 48.0), (a + 3.9, 40.0)], in_out_cubic)


def now_pt(t):
    x = tn(t)
    return P1.P(x, s(x))


# Pip watches from the time axis at 40 s
pip_g = Actor3(H=96.0, x=X40 - 34, ground=P1.oy, face=1.0, color=PIP, cap=True)
pip_g.key(C("d3") - 1.0, POSES["stand"])
pip_g.look(0.0, 400.0, lambda t: now_pt(t))
pip_g.key(C("m400") + 0.2, POSES["look_up"], hold=2.0)
pip_g.key(C("m400") + 3.0, POSES["stand"])
pip_g.key(C("touch") + 0.1, POSES["point_up"], hold=1.0)
pip_g.key(C("touch") + 1.8, POSES["stand"])
pip_g.key(C("twenty") + 0.3, POSES["look_up"], hold=1.5)
pip_g.key(C("twenty") + 2.5, POSES["stand"])
pip_g.bake(t_end=C("i1") + 1)


def typed(ctx, s_, x, y, size, rgb, t, t0, align="l", key="disp_sb", dur=0.45, a=1.0):
    if t < t0:
        return
    n = int(round(len(s_) * clamp((t - t0) / dur)))
    if align == "r":
        x = x - kit.width(s_, size, key)
        align = "l"
    text(ctx, s_[:n], x, y, size, rgb, a, align, key)


ROWS = [("w1", "1 s", C.word_time("d4", "twenty", 1), "20.25"),
        ("w01", "0.1 s", C("r01"), "20.025"),
        ("w001", "0.01 s", C("r001"), "20.0025"),
        ("w0001", "0.001 s", C("r0001"), "20.00025")]
TX, TY, TW_, TH_ = 1395.0, 250.0, 480.0, 560.0


def draw_table(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    slide = 1 - smoother(clamp((t - C("d12") + 0.3) / 0.7))
    ox = (1 - slide) * 700
    card(ctx, TX + ox, TY, TW_, TH_, a)
    text(ctx, "window", TX + 34 + ox, TY + 58, 26, CREAM, 0.7 * a, "l", "disp_m")
    text(ctx, "average speed", TX + TW_ - 30 + ox, TY + 58, 26, CREAM, 0.7 * a, "r", "disp_m")
    text(ctx, "m/s", TX + TW_ - 30 + ox, TY + 90, 22, CREAM, 0.5 * a, "r", "disp_m")
    c.drawLine(TX + 24 + ox, TY + 108, TX + TW_ - 24 + ox, TY + 108, paint(CREAM, 0.25 * a, 1.5))
    hi = smooth(clamp((t - C.word_time("d9", "number")) / 0.6))
    for i, (tag, win, t_ans, ans) in enumerate(ROWS):
        y = TY + 170 + 86 * i
        if t < C(tag) - 0.05:
            continue
        typed(ctx, win, TX + 34 + ox, y, 44, CREAM, t, C(tag), a=a)
        if i == 3 and t < t_ans:
            pulse = 0.55 + 0.45 * math.sin(2 * math.pi * 1.6 * (t - C(tag)))
            text(ctx, "?", TX + TW_ - 30 + ox, y, 50, YELLOW, a * pulse * appear(t, C(tag) + 0.4), "r", "disp_sb", glow=0.4)
        elif t >= t_ans:
            xr = TX + TW_ - 30 + ox
            if hi <= 0:
                typed(ctx, ans, xr, y, 44, TEAL, t, t_ans, "r", a=a)
            else:
                head, tail = ans[:2], ans[2:]
                wt_ = kit.width(tail, 44, "disp_sb")
                text(ctx, tail, xr, y, 44, TEAL, a * (1 - 0.6 * hi), "r", "disp_sb")
                text(ctx, head, xr - wt_, y, 44, tuple(lerp(p, q, hi) for p, q in zip(TEAL, YELLOW)), a, "r", "disp_sb")
    # no zeros anywhere
    nz = vis(t, C("nozero") - 0.1, C("nozero") + 1.6, 0.2, 0.5)
    if nz > 0:
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(TX + 18 + ox, TY + 122, 180, 360), 12, 12)
        c.drawRRect(r, paint(YELLOW, 0.8 * nz * a, 3)); ctx.g.drawRRect(r, paint(YELLOW, 0.5 * nz * a, 5))
        text(ctx, "never zero", TX + 108 + ox, TY + 520, 26, YELLOW, nz * a, "c", "disp_sb")
    # heading for 20
    tw20 = C.word_time("d9", "twenty")
    ha = smooth(clamp((t - tw20) / 0.4))
    if ha > 0:
        y = TY + TH_ - 34
        runs(ctx, [("→ ", YELLOW, "disp_sb"), ("20", YELLOW, "disp_sb"), (" m/s", CREAM, "disp_m")],
             TX + TW_ - 30 + ox, y, 54, ha * a, "r", glow=0.3)
        underline(ctx, TX + TW_ - 30 + ox - kit.width("20 m/s", 54, "disp_m") - 6,
                  TX + TW_ - 30 + ox - kit.width(" m/s", 54, "disp_m"), y + 14, ha * a)
    hd = vis(t, C("heading") - 0.3, C("d12") - 0.2, 0.3, 0.4)
    if hd > 0:
        for i in range(4):
            y = TY + 192 + 86 * i + 18 * ((t * 1.4 + i * 0.25) % 1.0)
            xx = TX + TW_ - 90 + ox
            c.drawLine(xx - 12, y, xx, y + 12, paint(YELLOW, hd * a, 3)); c.drawLine(xx, y + 12, xx + 12, y, paint(YELLOW, hd * a, 3))


def draw_plot_world(ctx, t):
    """Everything that lives in plot space (moves with the camera)."""
    c = ctx.c
    g0 = C("graph")
    grow = smoother(clamp((t - g0 + 0.1) / 1.3))
    # the rail becoming the time axis
    if grow < 1:
        u = grow
        y = lerp(sh_hook.RAIL_Y, P1.oy, u)
        c.drawLine(lerp(-100, P1.ox, u), y, lerp(2020, P1.ox + P1.w + 30, u), y, paint(CREAM, 0.6 * (1 - u), 3))
        off = 0.0
        for k in range(-2, 40):
            x = lerp(k * 52.0, P1.X(k * 10.0) if 0 <= k <= 5 else -200, u)
            c.drawLine(x, y + 4, x + 16 * (1 - u), y + 16 - 6 * u, paint(CREAM, 0.12 * (1 - u), 4))
    P1.axes(ctx, grow, "", "", xticks=range(0, 51, 10), yticks=range(0, 601, 100), grow=grow)
    kit.label(ctx, "time (s)", P1.ox + P1.w + 30, P1.oy + 80, t, C("taxis"), 30, CREAM, "disp_sb", "r")
    kit.label(ctx, "distance from the platform (m)", P1.ox + 20, P1.oy - P1.h - 26, t, C("saxis"), 30, CREAM, "disp_sb", "l",
              1.0 - cam_k(t))
    # second-by-second dots, then the curve
    d0 = C("d2") + 0.2
    for k in range(0, 26):
        x = 2.0 * k
        td = d0 + 0.085 * k
        if t > td:
            al = smooth(clamp((t - td) / 0.15))
            small = smooth(clamp((t - C("bends") - 1.4) / 0.6))
            P1.dot(ctx, x, s(x), YELLOW, al * (1 - 0.75 * small), 7, 0.4 * (1 - small))
    cu = smoother(clamp((t - C("bends")) / 1.6))
    P1.curve(ctx, s, 0, 50 * cu, CREAM, 1.0, 4.5, 0.25)
    # now-line, 40 s, 400 m
    na = smooth(clamp((t - C("at40")) / 0.5))
    if na > 0:
        x = tn(t)
        nx, ny = P1.P(x, s(x))
        top = P1.oy - P1.h - 10
        c.drawLine(nx, P1.oy, nx, lerp(P1.oy, top, na), paint(YELLOW, 0.75 * na, 3))
        ctx.g.drawLine(nx, P1.oy, nx, lerp(P1.oy, top, na), paint(YELLOW, 0.4 * na, 4))
        if abs(x - 40) < 0.05:
            text(ctx, "40 s", nx, P1.oy + 76, 30, YELLOW, na, "c", "disp_sb")
        ma = smooth(clamp((t - C("m400")) / 0.6))
        if ma > 0:
            kit.dashed(c, P1.ox, Y400, lerp(P1.ox, X40, ma), Y400, YELLOW, 0.8 * ma, 2.5)
            text(ctx, "400 m", P1.ox + 16, Y400 - 14, 30, YELLOW, ma * (1 - cam_k(t) * 0.0), "l", "disp_sb")
        P1.dot(ctx, x, s(x), YELLOW, na, 9, 0.6)
    # ---- the shrinking windows (table phase)
    if C("w1") - 0.2 < t < C("d12") + 0.2:
        wa = vis(t, C("w1") - 0.1, C("d12"), 0.3, 0.4)
        h = window_h(t)
        x1 = 40 + h
        p1x, p1y = P1.P(x1, s(x1))
        by = Y400 + 40
        c.drawLine(X40, by - 8, X40, by + 8, paint(TEAL, wa, 2.5))
        c.drawLine(p1x, by - 8, p1x, by + 8, paint(TEAL, wa, 2.5))
        c.drawLine(X40, by, p1x, by, paint(TEAL, wa, 2.5))
        lbl = ["1 s", "0.1 s", "0.01 s", "0.001 s"][min(3, int(round(-math.log10(h))))]
        text(ctx, "window " + lbl, max(p1x, X40) + 18, by + 8, 20, TEAL, wa, "l", "disp_sb")
        text(ctx, "now = 40 s", X40 + 10, P1.oy - P1.h + 14, 20, YELLOW, wa, "l", "disp_sb")
        kit.dashed(c, p1x, P1.oy, p1x, p1y, TEAL, 0.5 * wa, 1.6, 6, 6)
        P1.dot(ctx, x1, s(x1), TEAL, wa, 6, 0.4)
        ra = vis(t, C("r1"), C("w01") + 0.3, 0.3, 0.3) * wa
        if ra > 0:
            c.drawLine(p1x + 10, Y400, p1x + 10, p1y, paint(TEAL, ra, 3))
            text(ctx, "20.25 m", p1x + 22, (Y400 + p1y) / 2 + 8, 20, TEAL, ra, "l", "disp_sb")
        sa = smooth(clamp((t - C("r1")) / 0.5)) * wa
        if sa > 0:
            with _clip(ctx):
                kit.pline(ctx, P1, 40, 400, 20 + h / 4, 20, 50, TEAL, sa * 0.9, 3)
    # ---- d12: the secant swings into the tangent
    if C("d12") < t < C("i1") + 0.5:
        hs = secant_h(t)
        ta = vis(t, C("d12") + 0.6, C("zoomin") - 0.1, 0.4, 0.3)
        if ta > 0 and hs < -1e-3:
            x2 = 40 + hs
            with _clip(ctx):
                kit.pline(ctx, P1, 40, 400, 20 + hs / 4, 0, 50, TEAL, ta, 4)
            P1.dot(ctx, x2, s(x2), TEAL, ta, 8, 0.4)
        tg = smooth(clamp((t - C("touch") + 0.2) / 0.3)) * (1 - smooth(clamp((t - C("anyh") + 0.6) / 0.5)))
        if tg > 0:
            with _clip(ctx):
                kit.pline(ctx, P1, 40, 400, 20.0, 0, 50, TEAL, tg, 5, glow=0.6)
        kit.label(ctx, "just touches at 40 s", X40 - 330, Y400 - 60, t, C("touch") + 0.35, 28, TEAL, "disp_sb", "l",
                  vis(t, C("touch"), C("zoomin") - 0.2, 0.3, 0.3))
    # ---- d14: the slope triangle
    st = vis(t, C("steep") - 0.1, C("anyh") - 0.4, 0.3, 0.4)
    if st > 0:
        u = smoother(clamp((t - C("steep")) / 0.8))
        a_ = P1.P(40, 400); b = P1.P(50, 400); cc = P1.P(50, 600)
        c.drawLine(*a_, lerp(a_[0], b[0], u), b[1], paint(TEAL, st, 3))
        if u > 0.5:
            v = smoother(clamp((u - 0.5) / 0.5))
            c.drawLine(*b, b[0], lerp(b[1], cc[1], v), paint(TEAL, st, 3))
        text(ctx, "run 10 s", (a_[0] + b[0]) / 2, b[1] + 38, 26, TEAL, st * u, "c", "disp_sb")
        text(ctx, "rise 200 m", b[0] + 16, (b[1] + cc[1]) / 2, 26, TEAL, st * smooth(clamp((u - 0.6) / 0.4)), "l", "disp_sb")
    # ---- d15: the window slider on the plot
    if C("anyh") - 0.6 < t < C("anyt"):
        h = slider_h(t)
        sa = vis(t, C("anyh") - 0.5, C("anyt") - 0.1, 0.3, 0.4)
        with _clip(ctx):
            kit.pline(ctx, P1, 40, 400, 20 + h / 4, 0, 50, TEAL, sa, 4, glow=0.3 if h < 0.05 else 0.0)
        x1 = 40 + h
        P1.dot(ctx, x1, s(x1), CORAL, sa, 8, 0.4)
        p1x = P1.X(x1)
        c.drawLine(X40, P1.oy + 26, p1x, P1.oy + 26, paint(CORAL, sa, 4))
        text(ctx, "h", (X40 + p1x) / 2, P1.oy + 64, 30, CORAL, sa * clamp(h / 1.5), "c", "math_i")
    # ---- d16: the tangent rides along
    if C("anyt") - 0.3 < t < C("i1") + 0.5:
        ra = vis(t, C("anyt") - 0.3, C("i1") + 0.2, 0.3, 0.4)
        x = tn(t)
        with _clip(ctx):
            kit.pline(ctx, P1, x, s(x), x / 2, x - 7, x + 7, TEAL, ra, 5, glow=0.5)
    # ---- d17: every point at once
    ea = vis(t, C("every") - 0.1, C("i1") + 0.2, 0.25, 0.4)
    if ea > 0:
        for k in range(1, 11):
            x = 5.0 * k
            kk = smooth(clamp((t - C("every") - 0.04 * k) / 0.3))
            with _clip(ctx):
                kit.pline(ctx, P1, x, s(x), x / 2, x - 3.0, x + 3.0, TEAL, ea * kk, 3.5, glow=0.4)
            P1.dot(ctx, x, s(x), TEAL, ea * kk, 5, 0.3)
    pip_g.draw(c, t, alpha=smooth(clamp((t - C("at40") - 0.2) / 0.5)) * (1 - smooth(clamp((t - C("i1") + 0.2) / 0.5))))


class _clip:
    def __init__(self, ctx):
        self.ctx = ctx

    def __enter__(self):
        r = skia.Rect.MakeLTRB(P1.ox, P1.oy - P1.h - 30, P1.ox + P1.w + 30, P1.oy)
        for cv in (self.ctx.c, self.ctx.g):
            cv.save(); cv.clipRect(r, True)

    def __exit__(self, *e):
        self.ctx.c.restore(); self.ctx.g.restore()


def secant_h(t):
    u = smoother(clamp((t - C("secant") + 0.2) / (C("touch") - C("secant") + 0.15)))
    return -36.0 * (1 - u)


def slider_h(t):
    a, b, m = C("anyh"), C("t20h"), C("melts")
    return kf(t, [(a - 0.5, 8.0), (a + 0.2, 8.0), (a + 0.9, 2.5), (a + 1.7, 9.0), (b - 0.2, 6.0), (m - 1.7, 6.0),
                  (m + 0.4, 0.0)], in_out_cubic)


def magnifier_zoom(t):
    z = 1.0
    for tag_t, f in ((C.word_time("d13", "point") - 0.1, 3.0), (C.word_time("d13", "straightens") + 0.1, 10.0 / 3.0),
                     (C("cant") - 0.1, 4.0)):
        z *= f ** in_out_cubic(clamp((t - tag_t) / 0.7))
    return z


def draw_magnifier(ctx, t):
    ma = vis(t, C("zoomin") - 0.2, C("steep") - 0.25, 0.3, 0.35)
    if ma <= 0:
        return
    zm = magnifier_zoom(t)
    R = 250.0
    cx, cy = X40, Y400

    def content(ctx_):
        cv = ctx_.c
        with kit.cam(ctx_, X40, Y400, cx, cy, zm):
            span = (R + 40) / (P1.w / P1.xmax) / zm
            # the gap between the curve and the line
            pth = skia.Path()
            n = 80
            for i in range(n + 1):
                x = 40 - span + 2 * span * i / n
                (pth.moveTo if i == 0 else pth.lineTo)(*P1.P(x, s(x)))
            for i in range(n, -1, -1):
                x = 40 - span + 2 * span * i / n
                pth.lineTo(*P1.P(x, 400 + 20 * (x - 40)))
            pth.close()
            cv.drawPath(pth, paint(CORAL, 0.55))
            p = P1.path(s, 40 - span, 40 + span, 120)
            cv.drawPath(p, paint(CREAM, 1.0, 5.0 / zm))
            kit.pline(ctx_, P1, 40, 400, 20.0, 40 - span, 40 + span, TEAL, 0.95, 4.0 / zm)
            cv.drawCircle(X40, Y400, 8.0 / zm, paint(YELLOW, 1.0))

    kit.magnifier(ctx, cx, cy, R * (0.6 + 0.4 * smoother(ma)), ma, content)
    zlab = f"× {zm:0.0f}"
    text(ctx, zlab, cx, cy - R - 22, 40, TEAL, ma, "c", "disp_sb", glow=0.3)
    gap = 0.25 * ((R / (P1.w / P1.xmax) / zm) ** 2) * (P1.h / P1.ymax) * zm
    text(ctx, "gap", cx - R + 30, cy + 40, 26, CORAL, ma * clamp(gap / 6.0), "l", "disp_sb")


def draw_DERIV(ctx, t):
    c = ctx.c
    k = cam_k(t)
    z = lerp(1.0, 1.6, k)
    sx, sy = lerp(X40, 860, k), lerp(Y400, 600, k)
    with kit.cam(ctx, X40, Y400, sx, sy, z):
        draw_plot_world(ctx, t)
    # labels in screen space
    kit.label(ctx, "s = t² ÷ 4", 330, 300, t, C("quarter"), 56, CREAM, "math_i", "l",
              vis(t, C("quarter"), C("i1") + 0.2, 0.35, 0.4))
    # mini speedometer during the table
    sa = vis(t, C("at40") + 1.1, C("d11") - 0.1, 0.4, 0.5)
    if sa > 0:
        kit.speed_dial(ctx, 1745, 140, 78, 72.0, sa)
        if t > C("k72"):
            kit.glow_ring(ctx, 1745, 140, 78, YELLOW, vis(t, C("k72") + 0.2, C("d11") - 0.3, 0.3, 0.6))
    ta = vis(t, C("w1") - 0.2, C("d12") + 0.6, 0.4, 0.3)
    draw_table(ctx, t, ta)
    # x 3.6 = 72
    xa = vis(t, C("x36") - 0.1, C("rush") - 0.2, 0.3, 0.4)
    if xa > 0:
        k1 = smooth(clamp((t - C("x36")) / 0.4))
        k2 = smooth(clamp((t - C("k72")) / 0.4))
        runs(ctx, [("20 m/s × 3.6", CREAM, "disp_sb")], TX + TW_ / 2, 900, 46, xa * k1, "c")
        runs(ctx, [("= ", CREAM, "disp_m"), ("72", YELLOW, "disp_sb"), (" km/h", CREAM, "disp_m")], TX + TW_ / 2, 970, 56,
             xa * k2, "c", glow=0.3)
    # the textbook rushing past
    ru = clamp((t - C("rush") + 0.3) / 1.0)
    if 0 < ru < 1:
        x = lerp(2300, -500, in_out_cubic(ru))
        c.save(); c.translate(x, 560); c.rotate(-6 + 12 * ru); c.translate(-x, -560)
        for j in (2, 1):
            r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 210 + 10 * j, 410 + 8 * j, 420, 300), 14, 14)
            c.drawRRect(r, paint(kit.hx("#1A2A44"), 0.96)); c.drawRRect(r, paint(SLATE, 0.6, 2))
        kit.book(ctx, x, 560, 420, 300, "Limits", "CHAPTER 2", SLATE, 1.0)
        c.restore()
    nd = vis(t, C.word_time("d11", "never"), C.word_time("d11", "asked") + 0.3, 0.25, 0.4)
    if nd > 0:
        text(ctx, "÷ 0", 1120, 800, 80, CORAL, nd, "c", "disp_sb")
        dd = smoother(clamp((t - C.word_time("d11", "zero")) / 0.3))
        c.drawLine(1050, 790, lerp(1050, 1190, dd), lerp(790, 750, dd), paint(CORAL, nd, 7))
        text(ctx, "never needed", 1120, 860, 30, CORAL, nd, "c", "disp_m")
    la = vis(t, C("limit") - 0.05, C("d12") + 0.6, 0.3, 0.4)
    if la > 0:
        kit.label(ctx, "limit", TX + TW_ / 2, 935, t, C("limit") - 0.05, 80, YELLOW, "disp_sb", "c", la, glow=0.4)
        kit.label(ctx, "where the honest divisions are heading", TX + TW_ / 2, 990, t, C("limit") + 0.3, 24, CREAM,
                  "disp_m", "c", la * 0.85)
    # d12: the swinging line, as a number
    sw = vis(t, C("secant") - 0.4, C("zoomin") - 0.2, 0.3, 0.4)
    if sw > 0:
        hs = secant_h(t)
        card(ctx, 1405, 300, 470, 280, sw)
        text(ctx, "line through two points", 1640, 362, 28, CREAM, 0.8 * sw, "c", "disp_m")
        text(ctx, f"slope {20 + hs / 4:0.1f} m/s", 1640, 450, 52, TEAL, sw, "c", "disp_sb")
        text(ctx, f"second point at {40 + hs:0.1f} s", 1640, 510, 26, CREAM, 0.7 * sw, "c", "disp_m")
        if t > C("touch"):
            kit.label(ctx, "the tangent", 1640, 650, t, C("touch"), 46, TEAL, "disp_sb", "c", sw, glow=0.3)
    zl = vis(t, C("zoomin") - 0.1, C("steep") - 0.3, 0.3, 0.4)
    if zl > 0:
        kit.label(ctx, "zoom in on 40 s", 1640, 420, t, C("zoomin"), 40, CREAM, "disp_sb", "c", zl)
        kit.label(ctx, "the curve straightens", 1640, 480, t, C.word_time("d13", "straightens"), 30, CORAL, "disp_m", "c", zl)
        kit.label(ctx, "until it is the line", 1640, 530, t, C("cant"), 30, TEAL, "disp_m", "c", zl)
    # magnifier
    draw_magnifier(ctx, t)
    # the derivative
    dv = vis(t, C("steep") + 1.0, C("anyh") - 0.4, 0.4, 0.4)
    if dv > 0:
        kit.label(ctx, "steepness", 1640, 330, t, C("steep") + 1.0, 34, CREAM, "disp_m", "c", dv)
        kit.label(ctx, "200 m ÷ 10 s = 20 m/s", 1640, 390, t, C("steep") + 1.5, 34, TEAL, "disp_sb", "c", dv)
        kit.label(ctx, "= the speed at 40 s", 1640, 440, t, C("steep") + 2.2, 28, CREAM, "disp_m", "c", dv * 0.85)
        kit.label(ctx, "derivative", 1640, 580, t, C("derivative") - 0.05, 76, TEAL, "disp_sb", "c", dv, glow=0.4)
    # d15: every window at once
    fa = vis(t, C("anyh") - 0.3, C("anyt") - 0.1, 0.35, 0.4)
    if fa > 0:
        h = slider_h(t)
        card(ctx, 1405, 250, 470, 520, fa)
        text(ctx, "over any window h", 1640, 315, 30, CREAM, 0.8 * fa, "c", "disp_m")
        k1 = smooth(clamp((t - C("t20h") + 0.1) / 0.4))
        if k1 > 0:
            melt = clamp(h / 6.0) if t > C("melts") - 1.7 else 1.0
            x0 = 1640 - 150
            text(ctx, "20", x0, 410, 66, TEAL, fa * k1, "l", "disp_sb")
            sz = 66 * (0.35 + 0.65 * melt)
            text(ctx, "+ h/4", x0 + 92, 410, sz, CORAL, fa * k1 * (0.15 + 0.85 * melt), "l", "disp_sb")
            text(ctx, "average speed (m/s)", 1640, 456, 22, CREAM, 0.6 * fa * k1, "c", "disp_m")
        # slider
        y = 650
        c.drawLine(1460, y, 1820, y, paint(CREAM, 0.4 * fa, 4))
        kx = lerp(1460, 1820, h / 10.0)
        c.drawLine(1460, y, kx, y, paint(CORAL, fa, 6))
        c.drawCircle(kx, y, 14, paint(CORAL, fa)); ctx.g.drawCircle(kx, y, 18, paint(CORAL, 0.5 * fa))
        text(ctx, "0", 1460, y + 42, 22, CREAM, 0.6 * fa, "c"); text(ctx, "10 s", 1820, y + 42, 22, CREAM, 0.6 * fa, "c")
        text(ctx, f"h = {h:0.1f} s", 1640, y - 34, 28, CORAL, fa, "c", "disp_sb")
        text(ctx, f"average = {20 + h / 4:0.2f} m/s", 1640, 745, 30, TEAL, fa, "c", "disp_sb")
        if t > C("melts") + 0.3:
            text(ctx, "→ 20", 1640, 540, 50, YELLOW, fa * smooth(clamp((t - C("melts") - 0.3) / 0.4)), "c", "disp_sb",
                 glow=0.3)
    # d16: speed = t/2 traced in an inset
    va = vis(t, C("anyt") - 0.2, C("i1") + 0.2, 0.35, 0.4)
    if va > 0:
        PV = kit.Plot(1470, 900, 360, 240, 50, 25)
        card(ctx, 1400, 600, 480, 380, va)
        PV.axes(ctx, va, "", "", xticks=(0, 50), yticks=(0, 25))
        a_ = C("anyt")
        lo, hi = 40.0, 40.0
        for tt in [a_ + 0.05 * i for i in range(int(clamp(t - a_, 0, 4.0) / 0.05) + 1)]:
            lo, hi = min(lo, tn(tt)), max(hi, tn(tt))
        if t > C("every") - 0.1:
            k = smooth(clamp((t - C("every")) / 0.6)); lo, hi = lerp(lo, 0, k), lerp(hi, 50, k)
        PV.curve(ctx, lambda x: x / 2, lo, hi, TEAL, va, 4.5, 0.4)
        x = tn(t)
        PV.dot(ctx, x, x / 2, YELLOW, va, 7, 0.5)
        kit.label(ctx, "speed = t ÷ 2", 1640, 648, t, C("half"), 36, TEAL, "disp_sb", "c", va, glow=0.3)
    # d17: the memorised rule
    ra = vis(t, C.word_time("d17", "rule") + 0.2, C("i1") + 0.2, 0.35, 0.4)
    if ra > 0:
        lit = smooth(clamp((t - C("every")) / 0.5))
        rgb = tuple(lerp(p, q, lit) for p, q in zip(SLATE, TEAL))
        card(ctx, 1400, 250, 480, 300, ra, border=rgb)
        text(ctx, "the rule you memorised", 1640, 305, 24, CREAM, 0.7 * ra, "c", "disp_m")
        k1 = smooth(clamp((t - C("rule")) / 0.4))
        runs(ctx, [("d/dt (t²) = 2t", tuple(lerp(p, q, lit) for p, q in zip((0.72, 0.78, 0.86), TEAL)), "math_i")],
             1640, 395, 58, ra * k1, "c", glow=0.4 * lit)
        if t > C("every") + 0.6:
            k2 = smooth(clamp((t - C("every") - 0.6) / 0.35))
            runs(ctx, [("so  ", CREAM, "disp_m"), ("t²/4", CREAM, "math_i"), ("  →  ", CREAM, "disp_m"),
                       ("t/2", TEAL, "math_i")], 1640, 470, 34, ra * k2, "c")
        kit.label(ctx, "the zoom, at every point", 1640, 520, t, C("every") + 1.0, 24, TEAL, "disp_m", "c", ra)
