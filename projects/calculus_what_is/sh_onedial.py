"""ONE DIAL (4:34-5:44): slope and area are the same dial read two ways. Two graphs stacked on one clock, Pip
carries the lantern (the now-line) along it, the area behind the lantern is the height above, one step adds one
sliver, the two arrows that undo each other, the fundamental theorem, two chapters folding into one dashboard,
and the shortcut: t^2/4 at 40 s is 400."""
import math

import skia

from film_base import *
import kit
from kit import paint, text, runs, card, underline, CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE, NAVY, NAVY_D, PIP
from mograph.stickrig3 import Actor3, POSES, P
import sh_zoom

s = sh_zoom.s


def v(t):
    return t / 2.0


PT = kit.Plot(300, 470, 1050, 330, 50, 625)        # distance, top
PB = kit.Plot(300, 960, 1050, 330, 50, 25)         # speed, bottom

# ---------------------------------------------------------------------------------------------- Pip and the lantern
HOLD = P(sN=40, eN=40, sF=-4, eF=12, head=4)
LANT_DX = 40.0
pip_l = Actor3(H=118.0, x=PB.X(0) - LANT_DX, ground=PB.oy, face=1.0, color=PIP, cap=True)
pip_l.key(C("f2") - 1.0, POSES["stand"])
pip_l.key(C("lantern") - 0.1, HOLD, hold=0.4)
T_L1 = C("lantern") + 0.45
STOP1 = 30.0
t_l1 = pip_l.walk(T_L1, PB.X(STOP1) - LANT_DX, pace="stroll")
pip_l.key(t_l1 + 0.2, HOLD)
T_STEP = C("step") + 0.6
t_l2 = pip_l.walk(T_STEP, PB.X(STOP1 + 2.5) - LANT_DX, pace="stroll")
pip_l.key(t_l2 + 0.2, HOLD)
T_L3 = C("turns") - 0.2
t_l3 = pip_l.walk(T_L3, PB.X(40) - LANT_DX, pace="stroll")
pip_l.key(t_l3 + 0.2, HOLD)
pip_l.key(C("areabot") + 0.2, POSES["look_up"], hold=1.6)
pip_l.key(C("ftc") - 0.6, POSES["stand"])
pip_l.grip(C("lantern") - 0.3, C("ftc") - 0.7, "N", lambda t: lamp_xy(t))
pip_l.bake(t_end=C("ftc") + 1)


def lamp_xy(t):
    """the lantern hangs a fixed distance ahead of Pip's pelvis, so 'now' only moves when Pip walks"""
    return pip_l.root(t)[0] + LANT_DX, PB.oy - 0.47 * pip_l.H


def t_now(t):
    """the clock the lantern shows (data time under the lantern)"""
    hx_, _ = lamp_xy(t)
    return clamp((hx_ - PB.ox) / PB.w * PB.xmax, 0.0, 50.0)


# ---------------------------------------------------------------------------------------------- f1: icons
def icon_slope(ctx, cx, cy, a, rgb=TEAL):
    Pi = kit.Plot(cx - 60, cy + 45, 120, 90, 10, 10)
    Pi.curve(ctx, lambda x: 0.09 * x * x, 0, 10, CREAM, a, 3)
    kit.pline(ctx, Pi, 6, 0.09 * 36, 0.18 * 6, 3, 9.5, rgb, a, 4)


def icon_area(ctx, cx, cy, a, rgb=GREEN):
    Pi = kit.Plot(cx - 60, cy + 45, 120, 90, 10, 10)
    Pi.area(ctx, lambda x: 0.8 * x, 0, 8, rgb, 0.6 * a)
    Pi.curve(ctx, lambda x: 0.8 * x, 0, 10, CREAM, a, 3)


def draw_ICONS(ctx, t):
    c = ctx.c
    m = smoother(clamp((t - C("same")) / 1.2))
    y = 470
    a = smooth(clamp((t - C("f1") + 0.2) / 0.5))
    xs = lerp(700, 960, m)
    xo = lerp(1220, 960, m)
    r_s = lerp(170, 200, m)
    kit.speed_dial(ctx, xs, y, r_s, 72.0, a, label_txt="speedometer" if m < 0.5 else None, show_num=m < 0.4)
    if m < 0.999:
        kit.odo_dial(ctx, xo, y, lerp(170, 60, m), 400.0, a * (1 - m), label_txt="odometer")
    if m > 0.3:
        k = smooth(clamp((m - 0.3) / 0.5))
        kit.odometer(ctx, 960 - 6, y + 110, 400.0, a * k, size=34, digits=5, label="")
        text(ctx, "72 km/h", 960, y + 62, 30, YELLOW, a * k, "c", "disp_sb")
        text(ctx, "one dial: needle and counter", 960, y + r_s + 52, 26, CREAM, 0.75 * a * k, "c", "disp_m")
    sa = smooth(clamp((t - C("slope") + 0.1) / 0.4))
    aa = smooth(clamp((t - C("area") + 0.1) / 0.4))
    cs, ca_ = lerp(xs, 820, m), lerp(xo, 1100, m)
    cy0 = lerp(700, 790, m)
    card(ctx, cs - 110, cy0, 220, 170, sa, border=TEAL)
    icon_slope(ctx, cs, cy0 + 72, sa)
    text(ctx, "slope", cs, cy0 + 150, 32, TEAL, sa, "c", "disp_sb")
    card(ctx, ca_ - 110, cy0, 220, 170, aa, border=GREEN)
    icon_area(ctx, ca_, cy0 + 72, aa)
    text(ctx, "area", ca_, cy0 + 150, 32, GREEN, aa, "c", "disp_sb")
    if m > 0:
        kit.glow_ring(ctx, 960, y, r_s + 10, YELLOW, 0.6 * there_and_back(clamp((t - C("same")) / 1.8)))
        kit.label(ctx, "the same dial, read two ways", 960, 170, t, C("same") + 0.6, 50, YELLOW, "disp_sb", "c", 1.0,
                  glow=0.25)


# ---------------------------------------------------------------------------------------------- f2-f7: the stack
def draw_STACK(ctx, t):
    c = ctx.c
    ta = smooth(clamp((t - C("f2") + 0.1) / 0.6))
    ba = smooth(clamp((t - C("f2") - 0.5) / 0.6))
    rise_t = (1 - smoother(clamp((t - C("f2") + 0.1) / 0.8))) * 60
    with kit.cam(ctx, W / 2, H / 2, W / 2, H / 2 + rise_t, 1.0):
        PT.axes(ctx, ta, "", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 200, 400, 600))
        text(ctx, "distance (m)", PT.ox + 18, PT.oy - PT.h - 22, 28, GREEN, ta, "l", "disp_sb",
             glow=0.9 * there_and_back(clamp((t - C("top") + 0.2) / 0.9)))
        PT.curve(ctx, s, 0, 50, CREAM, ta, 4.5, 0.25)
    rise_b = (1 - smoother(clamp((t - C("f2") - 0.5) / 0.8))) * -60
    with kit.cam(ctx, W / 2, H / 2, W / 2, H / 2 + rise_b, 1.0):
        PB.axes(ctx, ba, "", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 10, 20))
        text(ctx, "speed (m/s)", PB.ox + 18, PB.oy - PB.h - 22, 28, TEAL, ba, "l", "disp_sb",
             glow=0.9 * there_and_back(clamp((t - C("bottom") + 0.2) / 0.9)))
        PB.curve(ctx, v, 0, 50, CREAM, ba, 4.5, 0.25)
    text(ctx, "time (s)", PB.ox + PB.w + 30, PB.oy + 80, 26, CREAM, 0.8 * ba, "r", "disp_m")
    # the shared clock (the lantern's light)
    ca = smooth(clamp((t - C("clock") + 0.2) / 0.5))
    tn_ = t_now(t) if t > C("lantern") - 0.2 else 0.0
    x = PB.X(tn_)
    if ca > 0:
        y_top = lerp(PB.oy, PT.oy - PT.h - 10, smoother(ca))
        kit.dashed(c, x, PB.oy, x, y_top, YELLOW, 0.85 * ca, 3, 12, 8)
        ctx.g.drawLine(x, PB.oy, x, y_top, paint(YELLOW, 0.25 * ca, 4))
    # f4: the area behind the lantern, and the height above
    aa = smooth(clamp((t - C("behind") + 0.2) / 0.6))
    if aa > 0:
        PB.area(ctx, v, 0, tn_, GREEN, 0.5 * aa)
        PB.curve(ctx, v, 0, 50, CREAM, aa, 4.5)
        text(ctx, f"area = {s(tn_):0.0f} m", PB.X(tn_ * 0.62), PB.Y(v(tn_) * 0.28), 30, CREAM, aa * clamp(tn_ / 12),
             "c", "disp_sb")
    ha = smooth(clamp((t - C("height") + 0.2) / 0.6))
    if ha > 0:
        top = PT.Y(s(tn_))
        c.drawRect(skia.Rect.MakeLTRB(x - 9, top, x + 9, PT.oy), paint(GREEN, 0.75 * ha))
        ctx.g.drawRect(skia.Rect.MakeLTRB(x - 9, top, x + 9, PT.oy), paint(GREEN, 0.3 * ha))
        PT.dot(ctx, tn_, s(tn_), GREEN, ha, 8, 0.5)
        text(ctx, f"{s(tn_):0.0f} m", x - 18, top - 16, 30, GREEN, ha, "r", "disp_sb")
    # f5: one step adds one sliver
    sl = vis(t, C("sliver") - 0.2, C("turns") - 0.2, 0.3, 0.5)
    if sl > 0:
        x0, x1 = STOP1, STOP1 + 2.5
        r = skia.Rect.MakeLTRB(PB.X(x0), PB.Y(v(x0)), PB.X(x1), PB.oy)
        c.drawRect(r, paint(YELLOW, 0.75 * sl)); ctx.g.drawRect(r, paint(YELLOW, 0.4 * sl))
        hl = vis(t, C.word_time("f5", "height") - 0.1, C("turns") - 0.2, 0.3, 0.4)
        kit.arrow(ctx, (PB.X(x1) + 150, PB.Y(v(x1)) - 70), (PB.X(x1) + 12, PB.Y(v(x1) * 0.6)), YELLOW, hl, 3, 14)
        text(ctx, "height = the speed right now", PB.X(x1) + 160, PB.Y(v(x1)) - 80, 28, YELLOW, hl, "l", "disp_sb")
        wl = vis(t, C.word_time("f5", "width") - 0.1, C("turns") - 0.2, 0.3, 0.4)
        c.drawLine(PB.X(x0), PB.oy + 22, PB.X(x1), PB.oy + 22, paint(YELLOW, wl, 3))
        text(ctx, "width = the tiny step", PB.X(x1) + 30, PB.oy + 60, 28, YELLOW, wl, "l", "disp_sb")
    # f6: the slope on top is the height below
    sa = vis(t, C("slopetop") - 0.2, C("ftc") - 0.5, 0.35, 0.4)
    if sa > 0:
        with _clip(ctx, PT):
            kit.pline(ctx, PT, tn_, s(tn_), v(tn_), tn_ - 8, tn_ + 8, TEAL, sa, 5, glow=0.5)
        c.drawLine(x + 16, PB.Y(v(tn_)), x + 16, PB.oy, paint(TEAL, sa, 8))
        ctx.g.drawLine(x + 16, PB.Y(v(tn_)), x + 16, PB.oy, paint(TEAL, 0.4 * sa, 8))
        text(ctx, f"slope {v(tn_):0.0f} m/s", x + 30, PT.Y(s(tn_)) + 50, 28, TEAL, sa, "l", "disp_sb")
        text(ctx, f"height {v(tn_):0.0f} m/s", x + 30, PB.Y(v(tn_)) - 14, 28, TEAL, sa, "l", "disp_sb")
    # f7: the two arrows
    a1 = vis(t, C("f7") - 0.1, C("ftc") - 0.4, 0.35, 0.4)
    a2 = vis(t, C("areabot") - 0.1, C("ftc") - 0.4, 0.35, 0.4)
    spin = smoother(clamp((t - C("undo")) / 0.9))
    ax = 1640
    if a1 > 0:
        kit.arrow(ctx, (ax - 40, 330), (ax - 40, 690), TEAL, a1, 6, 22, glow=0.5, bend=0.18)
        text(ctx, "slope", ax - 110, 500, 30, TEAL, a1, "r", "disp_sb")
        text(ctx, "derivative", ax - 110, 536, 24, TEAL, 0.8 * a1, "r", "disp_m")
    if a2 > 0:
        kit.arrow(ctx, (ax + 40, 690), (ax + 40, 330), GREEN, a2, 6, 22, glow=0.5, bend=0.18)
        text(ctx, "area", ax + 110, 500, 30, GREEN, a2, "l", "disp_sb")
        text(ctx, "integral", ax + 110, 536, 24, GREEN, 0.8 * a2, "l", "disp_m")
    if spin > 0:
        kit.glow_ring(ctx, ax, 510, 150, YELLOW, 0.6 * there_and_back(spin) * a2)
        kit.label(ctx, "they undo each other", ax, 780, t, C("undo"), 32, YELLOW, "disp_sb", "c", a2)
    # HUD: odometer turns with the steps, speedometer shows the height
    hu = vis(t, C("turns") - 0.3, C("ftc") - 0.3, 0.4, 0.4)
    if hu > 0:
        kit.odo_dial(ctx, 1690, 150, 78, s(tn_), hu)
        kit.speed_dial(ctx, 1460, 150, 78, 3.6 * v(tn_), hu)
    # the lantern and Pip
    pa = smooth(clamp((t - C("lantern") + 0.4) / 0.5))
    pip_l.draw(c, t, alpha=pa)
    if pa > 0:
        lx, ly = lamp_xy(t)
        kit.lantern(ctx, lx, ly, pa, 1.0)


class _clip:
    def __init__(self, ctx, P_):
        self.ctx, self.P = ctx, P_

    def __enter__(self):
        P_ = self.P
        r = skia.Rect.MakeLTRB(P_.ox, P_.oy - P_.h - 20, P_.ox + P_.w + 20, P_.oy)
        for cv in (self.ctx.c, self.ctx.g):
            cv.save(); cv.clipRect(r, True)

    def __exit__(self, *e):
        self.ctx.c.restore(); self.ctx.g.restore()


# ---------------------------------------------------------------------------------------------- f8: the theorem
def chapters(ctx, t, t_two, t_dash, y=640, a=1.0):
    """two textbook chapters that fold into one dashboard"""
    c = ctx.c
    ca = smooth(clamp((t - t_two + 0.1) / 0.5)) * a
    fold = smoother(clamp((t - t_dash + 0.2) / 0.9))
    if ca <= 0:
        return
    for i, (title, sub, rgb) in enumerate((("Derivatives", "CHAPTER 3", TEAL), ("Integrals", "CHAPTER 5", GREEN))):
        x = lerp(700 + 520 * i, 960, fold)
        sc = 1 - 0.35 * fold
        c.save(); c.translate(x, y); c.scale(sc * (1 - fold), sc); c.translate(-x, -y)
        kit.book(ctx, x, y, 420, 300, title, sub, rgb, ca * (1 - fold))
        c.restore()
    if fold > 0:
        dx = 960
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(dx - 380, y - 170, 760, 340), 40, 40)
        c.drawRRect(r, paint(kit.hx("#13203A"), 0.96 * fold * a)); c.drawRRect(r, paint(CREAM, 0.6 * fold * a, 3))
        kit.speed_dial(ctx, dx - 175, y - 10, 130 * fold, 72.0, fold * a, label_txt=None)
        kit.odo_dial(ctx, dx + 175, y - 10, 130 * fold, 400.0, fold * a, label_txt="")
        text(ctx, "one dashboard", dx, y + 150, 30, CREAM, fold * a, "c", "disp_sb")


def draw_FTC(ctx, t):
    c = ctx.c
    a = 1.0 - smooth(clamp((t - C("shortcut") + 0.3) / 0.5))
    f0 = C("ftc")
    kit.label(ctx, "The fundamental theorem of calculus", 960, 240, t, f0 - 0.05, 66, CREAM, "disp_sb", "c", a)
    underline(ctx, 960 - 520, 960 + 520, 268, smooth(clamp((t - f0 - 0.6) / 0.7)) * a)
    runs(ctx, [("slope of distance = speed", TEAL, "disp_m"), ("     ", CREAM, "disp_m"),
               ("area under speed = distance", GREEN, "disp_m")], 960, 340, 34, a * appear(t, f0 + 0.9, 0.5), "c")
    chapters(ctx, t, C("two"), C("dash"), 660, a)


# ---------------------------------------------------------------------------------------------- f9: the shortcut
def draw_SHORTCUT(ctx, t):
    c = ctx.c
    t0 = C("shortcut")
    kit.label(ctx, "the shortcut", 960, 170, t, t0 - 0.1, 40, YELLOW, "disp_sb", "c", 1.0)
    w = lambda wd, k=0: C.word_time("f9", wd, k)
    PS = kit.Plot(250, 860, 620, 420, 50, 25)
    pa = smooth(clamp((t - w("add") + 0.1) / 0.5))
    PS.axes(ctx, pa, "", "", xticks=(0, 40), yticks=(0, 20))
    PS.curve(ctx, v, 0, 50, CREAM, pa, 4)
    ar = smooth(clamp((t - w("speed")) / 1.2))
    PS.area(ctx, v, 0, 40 * ar, GREEN, 0.45 * pa)
    text(ctx, "speed t ÷ 2", PS.X(50), PS.Y(25) - 10, 28, TEAL, pa, "r", "disp_sb")
    kit.label(ctx, "area from 0 to 40 s = ?", 560, 270, t, w("from"), 38, GREEN, "disp_sb", "c")
    # no strips needed
    ns = vis(t, w("need") - 0.1, w("ask") + 0.3, 0.3, 0.4)
    if ns > 0:
        PS.strips(ctx, v, 0, 40, 8, "left", GREEN, 0.4 * ns, CREAM, 0.6)
        x0, y0, x1, y1 = PS.X(0), PS.Y(22), PS.X(40), PS.oy
        dd = smoother(clamp((t - w("strip")) / 0.3))
        c.drawLine(x0, y0, lerp(x0, x1, dd), lerp(y0, y1, dd), paint(CORAL, ns, 7))
    # the question and the answer, on the right
    X0 = 1050
    kit.label(ctx, "Which distance has slope t ÷ 2 ?", X0, 380, t, w("ask"), 42, CREAM, "disp_m", "l")
    qa = smooth(clamp((t - C("qt2") + 0.05) / 0.4))
    if qa > 0:
        runs(ctx, [("s = t² ÷ 4", TEAL, "math_i")], X0, 500, 80, qa, "l", glow=0.35)
        text(ctx, "(its slope is t ÷ 2: the zoom from before)", X0, 556, 26, CREAM, 0.7 * qa, "l", "disp_m")
    fa = smooth(clamp((t - w("forty", 1) + 0.05) / 0.4))
    if fa > 0:
        runs(ctx, [("at 40 s:  ", CREAM, "disp_m"), ("40² ÷ 4", CREAM, "math_i")], X0, 680, 52, fa, "l")
        r4 = smooth(clamp((t - C("f400b")) / 0.35))
        runs(ctx, [("= ", CREAM, "disp_m"), ("400 m", YELLOW, "disp_sb")], X0 + 430, 680, 64, r4, "l", glow=0.35)
        underline(ctx, X0 + 470, X0 + 660, 700, r4)
    da = kit.pop(t, w("done"))
    if t > w("done"):
        text(ctx, "Done.", X0 + 560, 830, 64 * da[0], YELLOW, da[1], "c", "disp_sb", glow=0.3)
