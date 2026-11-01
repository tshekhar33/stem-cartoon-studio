"""END (5:44-7:15): the fair objection (a real speedometer counts wheel pulses over a window and divides), the honest
footnote (the needle trails a hard brake), the error h/4 (2.5 cm/s at a tenth of a second), back to the frozen
instant, one idea in two directions, the unfreeze, next time, the comment question, the sign-off and end screen."""
import math

import skia

from film_base import *
import kit
from kit import paint, text, runs, card, underline, CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE, NAVY, NAVY_D, PIP, hx
from mograph.stickrig3 import Actor3, POSES, P
import sh_hook
import sh_onedial

# ================================================================================================================
# OBJECTION
pip_ob = Actor3(H=200.0, x=260.0, ground=900.0, face=1.0, color=PIP, cap=True)
pip_ob.key(C("o1") - 1.0, POSES["stand"])
pip_ob.key(C("objection") + 0.1, POSES["point_up"], hold=1.2)
pip_ob.key(C("objection") + 1.8, POSES["stand"])
pip_ob.key(C.word_time("o1", "average") + 0.05, POSES["point"], hold=1.0)
pip_ob.key(C.word_time("o1", "average") + 1.5, POSES["stand"])
pip_ob.key(C("o2") + 0.1, POSES["shrug"], hold=0.6)
pip_ob.key(C("o2") + 1.2, POSES["stand"])
pip_ob.key(C("cm") + 0.3, POSES["hands_hips"], hold=1.0)
pip_ob.key(C("cm") + 2.0, POSES["stand"])
pip_ob.look(C("objection"), C("o3") + 20, lambda t: (wheel_xy(t)[0], wheel_xy(t)[1]) if t < C("o2") else (1300, 520))
pip_ob.bake(t_end=C("c1") + 1)

TEETH = 40
REV_S = 0.45          # revolutions a second (display)


def wheel_xy(t):
    k = smoother(clamp((t - C("o2") + 0.2) / 0.9))
    return lerp(980, 560, k), lerp(500, 380, k), lerp(230, 140, k)


def pulse_times(t0, t1):
    rate = TEETH * REV_S
    k0, k1 = int(math.ceil(t0 * rate)), int(math.floor(t1 * rate))
    return [k / rate for k in range(k0, k1 + 1)]


def draw_wheel(ctx, t, cx, cy, r, a):
    c = ctx.c
    ang = 2 * math.pi * REV_S * t
    c.drawCircle(cx, cy, r, paint(hx("#1A2A44"), a)); c.drawCircle(cx, cy, r, paint(CREAM, 0.8 * a, 3))
    for k in range(TEETH):
        an = ang + 2 * math.pi * k / TEETH
        x0, y0 = cx + r * math.cos(an), cy + r * math.sin(an)
        x1, y1 = cx + (r + 16) * math.cos(an), cy + (r + 16) * math.sin(an)
        c.drawLine(x0, y0, x1, y1, paint(CREAM, 0.8 * a, 7))
    for k in range(6):
        an = ang + 2 * math.pi * k / 6
        c.drawLine(cx, cy, cx + 0.8 * r * math.cos(an), cy + 0.8 * r * math.sin(an), paint(CREAM, 0.25 * a, 5))
    c.drawCircle(cx, cy, 22, paint(CREAM, 0.9 * a))
    # sensor at the top
    sx, sy = cx, cy - r - 52
    c.drawRect(skia.Rect.MakeXYWH(sx - 26, sy - 30, 52, 44), paint(NAVY_D, a)); c.drawRect(skia.Rect.MakeXYWH(sx - 26, sy - 30, 52, 44), paint(TEAL, a, 3))
    ph = (t * TEETH * REV_S) % 1.0
    blip = math.exp(-ph * 9)
    c.drawCircle(sx, sy - 8, 8, paint(YELLOW, a * (0.25 + 0.75 * blip)))
    ctx.g.drawCircle(sx, sy - 8, 22, paint(YELLOW, a * blip))
    text(ctx, "sensor", sx + 40, sy, 24, TEAL, a, "l", "disp_m")


def draw_OBJECTION(ctx, t):
    c = ctx.c
    kit.maths_floor(c, 900, 1.0)
    c.drawLine(80, 900, 1840, 900, paint(CREAM, 0.25, 2))
    cx, cy, r = wheel_xy(t)
    wa = smooth(clamp((t - C("objection") + 0.1) / 0.6))
    c.drawLine(cx - 1.6 * r, cy + r + 18, cx + 1.6 * r, cy + r + 18, paint(CREAM, 0.55 * wa, 4))
    c.drawLine(cx - 1.6 * r, cy + r + 30, cx + 1.6 * r, cy + r + 30, paint(CREAM, 0.25 * wa, 2))
    draw_wheel(ctx, t, cx, cy, r, wa)
    kit.label(ctx, "a fair objection", 260, 520, t, C("objection") + 0.1, 36, CORAL, "disp_sb", "c",
              vis(t, C("objection"), C("o2") - 0.2, 0.3, 0.4))
    # the pulse train and the counting window
    pa = vis(t, C("pulses") - 0.2, C("o2") + 0.3, 0.4, 0.5)
    if pa > 0:
        y = 1010
        x_now = 1500
        pps = 220.0                     # px per second on the strip
        c.drawLine(560, y, 1760, y, paint(CREAM, 0.4 * pa, 2))
        for tp in pulse_times(t - (x_now - 560) / pps, t):
            x = x_now - (t - tp) * pps
            c.drawLine(x, y, x, y - 30, paint(YELLOW, pa, 3))
        win = 0.5
        wk = smooth(clamp((t - C.word_time("o1", "window") + 0.2) / 0.4))
        if wk > 0:
            x0 = x_now - win * pps
            c.drawRect(skia.Rect.MakeLTRB(x0, y - 48, x_now, y + 8), paint(TEAL, 0.18 * pa * wk))
            c.drawRect(skia.Rect.MakeLTRB(x0, y - 48, x_now, y + 8), paint(TEAL, pa * wk, 2.5))
            n = len(pulse_times(t - win, t))
            text(ctx, f"{n} pulses in 0.5 s", x0 + win * pps / 2, y - 70, 30, TEAL, pa * wk, "c", "disp_sb")
        dv = smooth(clamp((t - C.word_time("o1", "divides") + 0.05) / 0.4))
        if dv > 0:
            text(ctx, "÷ window  →  speed", 1760, 760, 40, TEAL, pa * dv, "r", "disp_sb")
        av = smooth(clamp((t - C.word_time("o1", "average") + 0.05) / 0.3))
        if av > 0:
            sc, al = kit.pop(t, C.word_time("o1", "average"))
            text(ctx, "an average!", 1760, 840, 56 * sc, CORAL, pa * al, "r", "disp_sb", glow=0.3)
    # the honest footnote: the needle trails a hard brake
    fa = vis(t, C("footnote") - 0.3, C("o3") - 0.1, 0.4, 0.4)
    ea = smooth(clamp((t - C("o3") + 0.2) / 0.6))
    if fa > 0 or ea > 0:
        card(ctx, 960, 150, 880, 700, max(fa, ea), border=SLATE)
    if fa > 0:
        kit.label(ctx, "the honest footnote", 1400, 215, t, C("footnote") - 0.2, 40, CREAM, "disp_sb", "c", fa)
        PF = kit.Plot(1050, 760, 720, 400, 6, 24)
        PF.axes(ctx, fa, "", "", xticks=(), yticks=(0, 20))
        text(ctx, "speed (m/s)", PF.ox + 12, PF.oy - PF.h - 14, 24, CREAM, 0.7 * fa, "l")
        true_v = lambda x: 20.0 if x < 1.5 else max(4.0, 20.0 - 6.0 * (x - 1.5))
        win = 0.6

        def needle_v(x):
            n = 24
            return sum(true_v(x - win * (k + 0.5) / n) for k in range(n)) / n
        dr = smoother(clamp((t - C.word_time("o2", "trail") + 0.4) / 2.2))
        PF.curve(ctx, true_v, 0, 6 * dr, TEAL, fa, 5, 0.3, 300)
        p = PF.path(needle_v, 0, 6 * dr, 300)
        pp = paint(YELLOW, fa, 4); pp.setPathEffect(skia.DashPathEffect.Make([12, 8], 0))
        c.drawPath(p, pp)
        kit.label(ctx, "true speed", 1560, 330, t, C.word_time("o2", "trail"), 28, TEAL, "disp_sb", "l", fa)
        kit.label(ctx, "needle (last window)", 1560, 370, t, C.word_time("o2", "trail") + 0.3, 28, YELLOW, "disp_sb", "l", fa)
        kit.label(ctx, "hard brake", PF.X(2.6), PF.Y(19) - 6, t, C.word_time("o2", "hard"), 26, CREAM, "disp_m", "l", fa)
    # the error, h/4
    if ea > 0:
        kit.label(ctx, "how far off can a window be?", 1400, 215, t, C("o3") - 0.1, 38, CREAM, "disp_sb", "c", ea)
        PE = kit.Plot(1060, 790, 700, 420, 50, 25)
        PE.axes(ctx, ea, "", "", xticks=(0, 40), yticks=(0, 20))
        h = kf(t, [(C("o3"), 8.0), (C.word_time("o3", "tenth") - 0.1, 8.0), (C.word_time("o3", "tenth") + 0.9, 0.1)],
               in_out_cubic)
        band = skia.Path()
        n = 120
        for i in range(n + 1):
            x = 50 * i / n
            (band.moveTo if i == 0 else band.lineTo)(*PE.P(x, x / 2 + h / 4))
        for i in range(n, -1, -1):
            x = 50 * i / n
            band.lineTo(*PE.P(x, x / 2))
        band.close()
        c.drawPath(band, paint(CORAL, 0.55 * ea))
        PE.curve(ctx, lambda x: x / 2, 0, 50, TEAL, ea, 4, 0.3)
        kit.label(ctx, "averages approach the true speed", 1400, 275, t, C.word_time("o3", "approach") - 0.2, 26, TEAL,
                  "disp_m", "c", ea)
        er = smooth(clamp((t - C("err") + 0.1) / 0.4))
        if er > 0:
            runs(ctx, [("off by  ", CREAM, "disp_m"), ("h ÷ 4", CORAL, "math_i"), ("  m/s", CREAM, "disp_m")], 1260, 380,
                 46, ea * er, "c")
        text(ctx, f"h = {h:0.1f} s", 1640, 380, 32, CORAL, ea * appear(t, C("err") - 0.6), "c", "disp_sb")
        cm = smooth(clamp((t - C("cm") + 0.05) / 0.4))
        if cm > 0:
            runs(ctx, [("0.1 s → 0.025 m/s = ", CREAM, "disp_m"), ("2.5 cm/s", YELLOW, "disp_sb")], 1400, 880, 40,
                 cm * ea, "c", glow=0.3)
    pip_ob.draw(c, t)


# ================================================================================================================
# CLOSE: back to the frozen instant, then the unfreeze
pip_c = kit.make_pip(232.0, 980.0, sh_hook.GROUND, 1.0)
pip_c.key(C("c1") - 1.0, POSES["stand"])
pip_c.look(C("c1"), C("now") - 0.3, sh_hook.HUD_S)
pip_c.key(C.word_time("c1", "zero") + 0.1, POSES["point"], hold=1.4)
pip_c.key(C.word_time("c1", "seventy-two") + 0.3, POSES["stand"])
pip_c.key(C("every2") + 0.3, POSES["look_up"], hold=1.6)
pip_c.key(C("c2") + 0.4, POSES["stand"])
pip_c.key(C("twoch") + 0.2, POSES["think"], hold=1.6)
pip_c.key(C("twoch") + 2.6, POSES["stand"])
TU = sh_hook.T_UNFREEZE
pip_c.look(TU - 0.2, TU + 3.0, lambda t: (sh_hook.nose(t) - 300, 520.0))
for k in range(5):
    pip_c.key(TU + 0.5 + 0.42 * k, POSES["wave_b"] if k % 2 == 0 else POSES["wave_a"])
pip_c.key(TU + 2.8, POSES["stand"])
pip_c.key(C("next") + 1.2, POSES["think"], hold=2.0)
pip_c.key(C("c4") + 0.2, POSES["stand"])
pip_c.bake(t_end=C.end("c5") + 14)

KMH_W = [("1 s", 72.9), ("0.1 s", 72.09), ("0.01 s", 72.009), ("0.001 s", 72.0009)]


def draw_CLOSE(ctx, t):
    c = ctx.c
    dim = 1.0 - 0.55 * vis(t, C("twoch") - 0.3, TU - 0.1, 0.5, 0.6)
    sh_hook.draw_world(ctx, t, dim)
    pip_c.draw(c, t, alpha=dim ** 0.5)
    # the frozen claims again
    za = vis(t, C.word_time("c1", "move") - 0.1, C("every2") - 0.4, 0.3, 0.4)
    if za > 0:
        sh_hook._ruler(ctx, sh_hook.XF_F - 6, 742, za)
        kit.stopwatch(ctx, *sh_hook.WATCH, 60, "0.000 s", za)
    na = vis(t, C.word_time("c1", "seventy-two") - 0.1, C("c2") - 0.2, 0.3, 0.4)
    if na > 0:
        card(ctx, 80, 58, 700, 140, na)
        runs(ctx, [("72", YELLOW, "disp_sb"), ("  is not  ", CREAM, "disp_m"), ("0 m ÷ 0 s", CORAL, "disp_sb")], 430, 150,
             50, na, "c")
    # the speedometer grows; the honest divisions converge on 72
    grow = vis(t, C("every2") - 0.6, C("c2") + 0.2, 0.7, 0.6)
    sx, sy = lerp(sh_hook.HUD_S[0], 1380, grow), lerp(sh_hook.HUD_S[1], 360, grow)
    r = lerp(sh_hook.HUD_R, 200, grow)
    ghosts = []
    for i, (lab, v) in enumerate(KMH_W):
        tg = C("every2") + 0.3 * i
        ga = smooth(clamp((t - tg) / 0.25)) * grow
        if ga > 0:
            if i == 0:
                card(ctx, 560, 240, 560, 330, grow)
            ghosts.append((v, 0.55 * ga, CREAM))
            text(ctx, f"{lab}  →  {v:g} km/h", 1050, 300 + 56 * i, 36, CREAM, ga, "r", "disp_sb")
    if grow > 0:
        text(ctx, "→ 72", 1050, 300 + 56 * 4 + 10, 52, YELLOW, smooth(clamp((t - C("every2") - 1.3) / 0.4)) * grow, "r",
             "disp_sb", glow=0.3)
    # the dashboard of one idea
    da = vis(t, C("twoch") - 0.2, TU - 0.2, 0.4, 0.5)
    if da > 0:
        sh_onedial.chapters(ctx, t, C("twoch"), C.word_time("c2", "idea"), 600, da)
        nw = vis(t, C("now") - 0.2, TU - 0.2, 0.3, 0.4)
        kit.glow_ring(ctx, 960 - 175, 590, 130, TEAL, nw * da)
        kit.label(ctx, "how fast, right now?", 960 - 175, 840, t, C("now") - 0.1, 34, TEAL, "disp_sb", "c", da)
        sf = vis(t, C("sofar") - 0.2, TU - 0.2, 0.3, 0.4)
        kit.glow_ring(ctx, 960 + 175, 590, 130, GREEN, sf * da)
        kit.label(ctx, "how much, so far?", 960 + 175, 840, t, C("sofar") - 0.1, 34, GREEN, "disp_sb", "c", da)
    # the unfreeze: a colour ripple from the needle
    kit.ring(ctx, *sh_hook.HUD_S, t, TU, YELLOW, 30, 1500, 1.4, 8)
    ha = 1.0 - max(grow, 0.0)
    sh_hook.hud(ctx, t, (sx, sy), sh_hook.HUD_O, r, 1.0, ha * (1 - da), 400.0 if t < TU else sh_hook.s_of(sh_hook.tw(t)),
                ghost=ghosts or None)
    # next time
    nx = vis(t, C("next") - 0.1, C("c4") - 0.2, 0.4, 0.4)
    if nx > 0:
        card(ctx, 560, 260, 800, 330, nx, border=TEAL)
        text(ctx, "NEXT TIME", 960, 330, 26, TEAL, nx, "c", "disp_sb", tracking=4)
        PN = kit.Plot(640, 540, 330, 170, 10, 20)
        PN.axes(ctx, nx, "", "", xticks=(), yticks=())
        PN.curve(ctx, lambda x: 20 - 2 * x, 0, 10, CREAM, nx, 4)
        kit.pline(ctx, PN, 5, 10, -2, 2.5, 7.5, TEAL, nx * appear(t, C("next") + 0.3), 5, glow=0.4)
        text(ctx, "speed while braking", PN.ox + 8, PN.oy - PN.h - 10, 22, CREAM, 0.7 * nx, "l")
        kit.label(ctx, "slope of speed = ?", 1030, 440, t, C("next") + 0.3, 44, TEAL, "disp_sb", "l", nx, glow=0.3)
        kit.label(ctx, "and why your stomach feels it", 1030, 500, t, C.word_time("c3", "stomach") - 0.2, 26, CREAM,
                  "disp_m", "l", nx)


# ================================================================================================================
# QUESTION: the comment prompt
def draw_QUESTION(ctx, t):
    c = ctx.c
    kit.sky(c, 720, 0.10, 1.0, t)
    kit.rails(c, 0.0, 0.5)
    kit.platform(c, 0.9, 760.0)
    a = smooth(clamp((t - C("c4") + 0.2) / 0.5))
    # comment bubble
    sc, al = kit.pop(t, C("c4"))
    bx, by = 960, 150
    if al > 0:
        c.save(); c.translate(bx, by); c.scale(sc, sc); c.translate(-bx, -by)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 230, by - 52, 460, 96), 48, 48)
        c.drawRRect(r, paint(CREAM, 0.95 * al))
        tail = skia.Path(); tail.moveTo(bx - 60, by + 40); tail.lineTo(bx - 90, by + 80); tail.lineTo(bx - 20, by + 42); tail.close()
        c.drawPath(tail, paint(CREAM, 0.95 * al))
        text(ctx, "tell me in the comments", bx, by + 12, 36, NAVY, al, "c", "disp_sb")
        c.restore()
    st = smooth(clamp((t - C("stop") + 0.1) / 0.5))
    kit.label(ctx, "the train brakes to a stop at the next station", 960, 300, t, C("stop") - 0.1, 38, CREAM, "disp_m",
              "c", a)
    for i, (tag_w, lab) in enumerate((("speedometer", "reads?"), ("odometer", "doing?"))):
        x = 680 + 560 * i
        tq = C.word_time("c4", tag_w)
        if i == 0:
            kit.speed_dial(ctx, x, 530, 160, 0.0, a, label_txt="speedometer", show_num=False, needle=False)
        else:
            kit.odo_dial(ctx, x, 530, 160, 2000.0, a, label_txt="odometer", blank=True)
        q = kit.pop(t, tq)
        if t > tq:
            bx_, by_ = x + 125, 400
            c.drawCircle(bx_, by_, 58 * q[0], paint(NAVY_D, 0.95 * q[1] * a))
            c.drawCircle(bx_, by_, 58 * q[0], paint(YELLOW, q[1] * a, 4))
            text(ctx, "?", bx_, by_ + 30 * q[0], 86 * q[0], YELLOW, q[1] * a, "c", "disp_sb", glow=0.4)
    sign = smooth(clamp((t - C("stop") + 0.1) / 0.6))
    if sign > 0:
        c.drawLine(1700, 760, 1700, 600, paint(CREAM, 0.85 * sign, 4))
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1610, 540, 180, 64), 10, 10)
        c.drawRRect(r, paint(CREAM, 0.95 * sign))
        text(ctx, "STATION", 1700, 584, 30, NAVY, sign, "c", "disp_b")
    pip_q.draw(c, t)


pip_q = kit.make_pip(220.0, 260.0, 935.0, 1.0)
pip_q.key(C("c4") - 1.0, POSES["stand"])
pip_q.key(C.word_time("c4", "speedometer") + 0.1, POSES["point"], hold=1.0)
pip_q.key(C.word_time("c4", "odometer") + 0.1, POSES["shrug"], hold=0.8)
pip_q.key(C.end("c4") + 0.3, POSES["stand"])
pip_q.bake(t_end=C.end("c5") + 2)


# ================================================================================================================
# SIGNOFF and ENDCARD
T_EC = C.narration_end + 0.3
pip_e = kit.make_pip(230.0, 330.0, 1000.0, 1.0)
pip_e.key(C("signoff") - 1.0, POSES["stand"])
pip_e.key(T_EC + 0.6, POSES["wave_a"], hold=0.1)
for k in range(5):
    pip_e.key(T_EC + 1.0 + 0.42 * k, POSES["wave_b"] if k % 2 == 0 else POSES["wave_a"])
pip_e.key(T_EC + 3.4, POSES["stand"])
pip_e.look(T_EC + 4.0, T_EC + 12, (900.0, 500.0))
pip_e.key(T_EC + 6.2, POSES["point"], hold=1.0)
pip_e.key(T_EC + 7.8, POSES["stand"])
pip_e.key(T_EC + 8.6, POSES["wave_a"], hold=0.1)
for k in range(4):
    pip_e.key(T_EC + 9.0 + 0.42 * k, POSES["wave_b"] if k % 2 == 0 else POSES["wave_a"])
pip_e.key(T_EC + 11.0, POSES["stand"])
pip_e.bake(t_end=C.duration + 1)


def draw_SIGNOFF(ctx, t):
    c = ctx.c
    kit.sky(c, 900, 0.08, 1.0, t)
    a = 1.0 - smooth(clamp((t - T_EC + 0.2) / 0.5))
    kit.label(ctx, "Neutron & Numbers", 960, 520, t, C("signoff"), 92, CREAM, "disp_sb", "c", a, glow=0.15)
    kit.label(ctx, "Making the complex, simple.", 960, 600, t, C.word_time("c5", "making"), 40, YELLOW, "disp_m", "c", a)
    underline(ctx, 960 - 360, 960 + 360, 548, smooth(clamp((t - C("signoff") - 0.4) / 0.8)) * a)
    # end screen
    e = smooth(clamp((t - T_EC) / 0.6))
    if e > 0:
        kit.label(ctx, "Keep riding", 960, 200, t, T_EC + 0.1, 56, CREAM, "disp_sb", "c", e)
        for i, lab in enumerate(("watch next", "for you")):
            x = 200 + i * 820
            r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, 270, 700, 394), 22, 22)
            c.drawRRect(r, paint(NAVY_D, 0.7 * e))
            p = paint(CREAM, 0.35 * e, 2.5); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
            c.drawRRect(r, p)
            text(ctx, lab, x + 350, 480, 30, CREAM, 0.45 * e, "c", "disp_m")
        br = 1.0 + 0.04 * math.sin(2 * math.pi * t / 1.7)
        c.drawCircle(960, 860, 92 * br, paint(CORAL, 0.15 * e)); c.drawCircle(960, 860, 92 * br, paint(CORAL, 0.7 * e, 3))
        text(ctx, "subscribe", 960, 870, 28, CREAM, 0.8 * e, "c", "disp_sb")
        c.drawLine(80, 1000, 1840, 1000, paint(CREAM, 0.25 * e, 2))
        pip_e.draw(c, t, alpha=e)
        kit.speed_dial(ctx, 1640, 870, 80, 72.0 + 6.0 * math.sin(2 * math.pi * (t - T_EC) / 5.0), e)
