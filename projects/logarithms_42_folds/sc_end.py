"""END (6:40-7:13): bookend and the next question. Back to the sheet on the desk with the Moon; the stack grows in
jumps; the jumps melt into a smooth curve; only e^x has a slope equal to its height; end screen. Original staging.
Timing follows audio/timing.json (planned until the END narration is recorded, then measured)."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit
from sc_hook import draw_desk, draw_moon
from sc_ch5 import e_power, trim, dashed

FL = 1000.0
DX0, DX1, DTOP = 300.0, 900.0, 860.0
GX0, GY0 = 1080.0, 820.0                     # chart origin
def GY(v): return GY0 - v * 62.0


class EndMixin:
    def end_stack(self, t):
        folds = [wt("z2", "fold") - 0.1, wt("z2", "doubled") + 0.15, wt("z2", "stack") + 0.2]
        D, L0, SXc = 0.4, 400.0, 600.0
        k, fold = 0, 0.0
        for i, tf in enumerate(folds):
            if t >= tf + D: k = i + 1
            elif t >= tf: k, fold = i, (t - tf) / D; break
            else: break
        length = L0 / 2 ** k
        return 2 ** k, fold, length, SXc - length / 2, folds

    def draw_END(self, ctx, t):
        c = ctx.c
        if t < S("z1") - 1.2: return
        w = wt
        scene = 1 - smooth((t - (C.narration_end + 0.1)) / 0.6)
        if scene > 0.01:
            draw_moon(c, 1700, 170, 56, scene)
            # desk, sheet, stack (the opening scene returns)
            draw_desk(c, scene, x0=DX0, x1=DX1, top=DTOP)
            layers, fold, length, xl, folds = self.end_stack(t)
            stack_side(c, xl, DTOP, length, layers, 12.0, fold, scene)
            if t > w("z1", "sheet") - 0.1 and t < S("z2"):
                pencil_ellipse(c, 600, DTOP - 8, 240, 34, clamp((t - w("z1", "sheet") + 0.1) / 0.4), seed=60, a=scene)
            conduct = max([math.sin(math.pi * clamp((t - tf + 0.05) / 0.5)) for tf in folds] + [0.0])
            px = 190.0
            pose = dict(x=px, y=FL, face=1, scale=1.1, seed=0.2, look=(8, -3 - 5 * conduct), mouth="o" if conduct > 0.6 else "smile",
                        hand_r=(px + 120 + 20 * conduct, FL - 230 - 170 * conduct))
            if t > S("z3"): pose.update(hand_r=(px + 150, FL - 380), look=(9, -8), mouth="smile", brow=0.6)
            draw_pleat(c, pose, t, scene)
            # the chart: jumps, then no jumps
            ca = scene * clamp((t - w("z2", "fold")) / 0.4)
            if ca > 0.01:
                c.drawLine(GX0, GY0, GX0, 280, paint(INK, ca, stroke=2.6)); c.drawLine(GX0, GY0, 1780, GY0, paint(INK, ca, stroke=2.6))
                eyebrow(c, "size", GX0 - 16, 300, ca, size=20, align="r"); eyebrow(c, "time", 1780, GY0 + 40, ca, size=20, align="r")
                melt = smooth((t - w("z2", "growth")) / 1.4)
                to_e = smooth((t - w("z3", "only")) / 1.0)
                sx = lerp(220.0, 660.0 / math.log(8), to_e)            # px per unit time
                def f(x):
                    v2 = 2 ** x; ve = math.exp(x)
                    return lerp(v2, ve, to_e)
                def stair(x):
                    return 2 ** min(3, math.floor(x + 1e-9))
                xmax = lerp(3.0, math.log(8), to_e)
                nf = sum(1 for tf in folds if t > tf + 0.2)
                p = skia.Path(); first = True
                for i in range(181):
                    x = xmax * i / 180
                    if melt <= 0 and x > nf: break
                    v = lerp(stair(x) if melt < 1 else f(x), f(x), melt)
                    X, Y = GX0 + x * sx, GY(v)
                    if first: p.moveTo(X, Y); first = False
                    else: p.lineTo(X, Y)
                col = mix(INK, TEAL, to_e)
                c.drawPath(p, paint(col, ca, stroke=lerp(3.4, 5.0, to_e)))
                if melt < 0.5:
                    for k in range(nf + 1):
                        stamp_text(c, str(2 ** k), min(1770.0, GX0 + (k + 0.5) * 220), GY(2 ** k) - 16, "ch_b", 34, INK, t, (folds[k - 1] + 0.3) if k else w("z2", "fold"), ca * (1 - melt * 2))
                if t > w("z2", "jumps") - 0.1 and melt < 0.3:
                    pencil_ellipse(c, GX0 + 2 * 220, GY(3), 30, 90, clamp((t - w("z2", "jumps") + 0.1) / 0.4), seed=61, a=ca * (1 - melt * 3))
                # growing every instant, by its own size: arrows whose length follows the height
                ga = ca * window(t, w("z2", "growing") - 0.1, w("z3", "slope") - 0.1, 0.3, 0.3)
                if ga > 0.01:
                    for k, x in enumerate((0.4, 1.0, 1.6, 2.2)):
                        if x > xmax: continue
                        u = clamp((t - w("z2", "growing") - 0.3 * k) / 0.4)
                        v = f(x); X, Y = GX0 + x * sx, GY(v)
                        slope_px = (v * math.log(2) * (1 - to_e) + v * to_e) * 62 / sx
                        L = 60 + 26 * v
                        ang = math.atan(slope_px)
                        pencil_path(c, [(X, Y), (X + L * math.cos(ang), Y - L * math.sin(ang))], u, rgb=VERM, w=3.5, arrow=True, a=ga)
                # its slope always equals its height
                if t > w("z3", "slope") - 0.3:
                    sa = ca * clamp((t - w("z3", "slope") + 0.3) / 0.3) * (1 - smooth((t - (C.narration_end - 0.3)) / 0.4))
                    xp = lerp(0.35, 1.35, in_out_cubic(clamp((t - w("z3", "slope")) / 2.4)))
                    v = math.exp(xp); X, Y = GX0 + xp * sx, GY(v)
                    run = 0.5
                    Xr = X + run * sx
                    rise = v * run
                    c.drawLine(X - 0.6 * sx, Y + 0.6 * v * 62, Xr + 0.2 * sx, GY(v + v * (run + 0.2)), paint(INK, sa * 0.7, stroke=2))
                    c.drawLine(X, GY0, X, Y, paint(INK, sa, stroke=5))
                    c.drawLine(X, Y, Xr, Y, paint(INK, sa * 0.6, stroke=2))
                    c.drawLine(Xr, Y, Xr, GY(v + rise), paint(VERM, sa, stroke=5))
                    c.drawCircle(X, Y, 9, paint(TEAL, sa))
                    text(c, "height", X - 14, (GY0 + Y) / 2, "ch_b", 34, INK, sa, "r")
                    text(c, "slope", Xr + 14, (Y + GY(v + rise)) / 2 + 12, "ch_b", 34, VERM, sa)
                    if t > w("z3", "equals") - 0.1:
                        rich(c, [("slope  ", "ch_b", 52, VERM), ("=", "stx_r", 56, INK), ("  height", "ch_b", 52, INK)], 1430, 240,
                             sa * clamp((t - w("z3", "equals") + 0.1) / 0.3), align="c")
                # that is e to the x
                if t > w("z3", "e") - 0.15:
                    xa = ca * clamp((t - w("z3", "e") + 0.15) / 0.3)
                    e_power(c, GX0 + 60, 420, 150, "x", xa)
                if t > w("z3", "next") - 0.15:
                    stamp_text(c, "next", GX0 + 330, 400, "ch_b", 70, VERM, t, w("z3", "next"), ca, align="l", shadow_a=0.2)
        # ================= end screen
        es = smooth((t - (C.narration_end - 0.2)) / 0.7)
        if es > 0.01:
            u = out_back(clamp((t - (C.narration_end - 0.2)) / 0.6), 1.3)
            dy = 60 * (1 - u)
            card(c, 120, 120 + dy, 760, 520, es, lift=0.4, r=18, fill=SHEET)
            eyebrow(c, "next episode", 500, 200 + dy, es, size=28, rgb=VERM)
            e_power(c, 380, 430 + dy, 220, "x", es)
            text(c, "the curve that is", 500, 540 + dy, "ch_i", 48, INK, es, "c")
            text(c, "its own slope", 500, 600 + dy, "ch_i", 48, INK, es, "c")
            for k, lab in enumerate(("up next", "from this series")):
                y = 110 + k * 470
                fr = rrect(1080, y, 680, 383, 14)
                d = paint(INK, es * 0.45, stroke=2.4); d.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                c.drawPath(fr, paint(PAPER_SHADE, es * 0.35)); c.drawPath(fr, d)
                eyebrow(c, lab, 1080, y - 18, es, size=22, align="l")
            draw_pleat(c, dict(x=320, y=FL, face=1, scale=0.85, seed=0.5, look=(6, -4), hand_r=(380, FL - 330 + 20 * math.sin(t * 6))), t, es)
            draw_bit(c, dict(x=640, y=FL, face=-1, scale=0.95, look=(-5, -4), hand_l=(590, FL - 170 + 18 * math.sin(t * 6 + 1))), t, es)
            c.drawLine(120, FL, 880, FL, paint(INK, es * 0.5, stroke=2))
