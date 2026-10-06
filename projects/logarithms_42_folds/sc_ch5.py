"""CH5 (5:20-6:40): the natural log. ln gets a name badge and a strange base, 2.718... = e; one dollar at 100 %
compounded once, twice, monthly, daily, every instant settles under a ceiling at e; the same machine reversed gives
ln: doubling takes 0.693, so 69.3 / r, rounded to the rule of 72 and checked; 9 % doubles in about 8 years; bacteria,
carbon and loans all count with e. Original staging."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit

FL = 1000.0
CX0, CX1 = 560.0, 1360.0                         # chart: one year across
def VY(v): return 860.0 - (v - 1.0) * 250.0      # value -> y
def TX(u): return CX0 + u * (CX1 - CX0)          # fraction of a year -> x
E = math.e


def bank(c, x, base, a=1.0, s=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    body = skia.Path(); body.addRect(skia.Rect.MakeLTRB(-130, -200, 130, 0))
    paper_shape(c, body, PAPER, a, 0.3)
    ped = skia.Path(); ped.moveTo(-150, -200); ped.lineTo(0, -280); ped.lineTo(150, -200); ped.close()
    paper_shape(c, ped, PAPER_SHADE, a, 0.2)
    c.drawPath(ped, paint(INK, a, stroke=2.4)); c.drawPath(body, paint(INK, a, stroke=2.4))
    for k in range(4):
        cx = -90 + k * 60
        c.drawRect(skia.Rect.MakeLTRB(cx - 12, -172, cx + 12, -20), paint(SHEET, a)); c.drawRect(skia.Rect.MakeLTRB(cx - 12, -172, cx + 12, -20), paint(INK, a, stroke=1.8))
    c.drawLine(-150, 0, 150, 0, paint(INK, a, stroke=3))
    text(c, "BANK", 0, -214, "pc_sb", 26, INK, a, "c", tracking=5)
    c.drawRect(skia.Rect.MakeLTRB(-30, -196, 30, -186), paint(INK, a))          # coin slot
    c.restore()


def coin(c, x, y, a=1.0, r=34, label="$1"):
    p = skia.Path(); p.addCircle(x, y, r)
    paper_shape(c, p, hx("#F2D65C"), a, 0.3, edge=False); c.drawPath(p, paint(INK, a, stroke=2.4))
    c.drawCircle(x, y, r * 0.78, paint(INK, a * 0.5, stroke=1.4))
    text(c, label, x, y + r * 0.36, "ch_b", r * 0.95, INK, a, "c")


def step_path(n, u_end=1.0):
    """compound n times a year at 100 %: value steps (1 + 1/n)^k."""
    p = skia.Path(); p.moveTo(TX(0), VY(1))
    v = 1.0
    for k in range(1, n + 1):
        u = k / n
        p.lineTo(TX(u), VY(v))
        v *= 1 + 1 / n
        p.lineTo(TX(u), VY(v))
    return p


def smooth_path():
    p = skia.Path(); p.moveTo(TX(0), VY(1))
    for i in range(1, 101):
        u = i / 100
        p.lineTo(TX(u), VY(math.exp(u)))
    return p


def trim(c, path, pr, pnt):
    if pr <= 0: return
    pm = skia.PathMeasure(path, False); L = pm.getLength(); seg = skia.Path()
    if pm.getSegment(0, L * clamp(pr), seg, True): c.drawPath(seg, pnt)


def dashed(c, x0, y0, x1, y1, rgb, a, w=2.4, pr=1.0):
    p = paint(rgb, a, stroke=w); p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
    c.drawLine(x0, y0, lerp(x0, x1, clamp(pr)), lerp(y0, y1, clamp(pr)), p)


def e_power(c, x, y, size, sup, a, rgb=TEAL, sup_rgb=INK):
    """e with a raised exponent, e.g. e^t."""
    text(c, "e", x, y, "stx_i", size, rgb, a)
    wd = typo.width("e", "stx_i", size)
    text(c, sup, x + wd + size * 0.02, y - size * 0.42, "stx_i", size * 0.6, sup_rgb, a)
    return wd + typo.width(sup, "stx_i", size * 0.6)


def cell(c, x, y, r, a, split=0.0):
    """a bacterium; split 0..1 pinches it into two."""
    if split <= 0:
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - r * 1.3, y - r, x + r * 1.3, y + r))
        paper_shape(c, p, hx("#DCE8D5"), a, 0.15, edge=False); c.drawPath(p, paint(INK, a, stroke=2))
        return
    d = r * 1.2 * split
    for sx in (-1, 1):
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x + sx * d - r, y - r * (1 - 0.1 * split), x + sx * d + r, y + r * (1 - 0.1 * split)))
        paper_shape(c, p, hx("#DCE8D5"), a, 0.15, edge=False); c.drawPath(p, paint(INK, a, stroke=2))


class Ch5Mixin:
    def draw_CH5(self, ctx, t):
        c = ctx.c
        if t < S("n1") - 1.2: return
        w = wt
        tag(c, "the natural log", 960, -320 * smooth((t - (S("n2") - 0.4)) / 0.4), t, S("n1") - 0.45, length=46, size=26, rgb=TEAL)
        # ================= A: a special name and a strange base (320.2-328.1)
        pa = window(t, S("n1") - 1.2, S("n2") + 0.2, 0.2, 0.45)
        if pa > 0.01:
            c.drawLine(80, FL, 1840, FL, paint(INK, pa * 0.6, stroke=2.4))
            bu = clamp((t - w("n1", "special") + 0.1) / 0.4)
            if bu > 0:
                c.save(); c.translate(1040, 330); c.rotate(-3 + 2 * math.sin(t * 1.3)); s_ = lerp(1.3, 1.0, out_back(bu, 2.0)); c.scale(s_, s_)
                card(c, -280, -110, 560, 230, pa * min(1, bu * 2), lift=0.4, r=16, fill=SHEET)
                c.drawPath(rrect(-280, -110, 560, 70, 16), paint(VERM, pa * min(1, bu * 2)))
                c.drawRect(skia.Rect.MakeLTRB(-280, -60, 280, -40), paint(VERM, pa * min(1, bu * 2)))
                text(c, "HELLO, MY NAME IS", 0, -62, "pc_sb", 30, WHITE, pa * min(1, bu * 2), "c", tracking=4)
                text(c, "ln", 0, 80, "stx_r", 120, INK, pa * min(1, bu * 2), "c")
                c.restore()
                text(c, "the natural log", 1040, 500, "ch_i", 44, INK, pa * clamp((t - w("n1", "name")) / 0.3), "c")
            # the strange base, digit by digit
            if t > w("n1", "strange") - 0.1:
                eyebrow(c, "its base", 1040, 600, pa * clamp((t - w("n1", "strange") + 0.1) / 0.3), size=26, rgb=TEAL)
            digs = [("2", w("n1", "two")), (".", w("n1", "point")), ("7", w("n1", "seven")), ("1", w("n1", "one", 1)), ("8", w("n1", "eight")),
                    ("…", w("n1", "eight") + 0.35)]
            x = 1040 - typo.width("2.718…", "ch_b", 150) / 2 - 90 * clamp((t - w("n1", "number")) / 0.4)
            for ch, tt in digs:
                text(c, ch, x, 780, "ch_b", 150, TEAL, pa * clamp((t - tt) / 0.15))
                x += typo.width(ch, "ch_b", 150)
            if t > w("n1", "e") - 0.15:
                text(c, "=", x + 60, 780, "stx_r", 140, INK, pa * clamp((t - w("n1", "e") + 0.15) / 0.2))
                stamp_text(c, "e", x + 170, 780, "stx_i", 190, TEAL, t, w("n1", "e"), pa, align="l", shadow_a=0.2)
            pt = None
            if w("n1", "special") - 0.1 < t < w("n1", "strange"): pt = (420, 640)
            elif t > w("n1", "strange"): pt = (440, 700)
            draw_pleat(c, dict(x=330, y=FL, face=1, scale=1.15, seed=0.4, look=(9, -6), hand_r=pt,
                               mouth="o" if t > w("n1", "e") else "smile", brow=0.8 if t > w("n1", "strange") else 0.0), t, pa)
        # ================= B: one dollar at 100 %, compounded more and more often (328.0-357.7)
        pb = window(t, S("n2") - 0.3, S("n11") + 0.1, 0.35, 0.5)
        chart_a = pb * (1 - smooth((t - (S("n11") - 0.4)) / 0.5))
        if pb > 0.01:
            bank_a = pb * (1 - smooth((t - (S("n8") - 0.3)) / 0.5))
            if bank_a > 0.01:
                bank(c, 280, 900, bank_a, 1.0)
                c.drawLine(100, 900, 470, 900, paint(INK, bank_a * 0.6, stroke=2.4))
                cd = clamp((t - (w("n2", "dollar") - 0.3)) / 0.7)
                if 0 < cd < 1: coin(c, 280, lerp(240, 690, cd * cd), bank_a)
                if t > w("n2", "hundred") - 0.1:
                    stamp_text(c, "100 % a year", 280, 590, "ch_b", 40, VERM, t, w("n2", "hundred"), bank_a)
            # axes
            ax = chart_a * clamp((t - w("n2", "bank")) / 0.5)
            if ax > 0.01:
                c.drawLine(CX0, 880, CX0, 300, paint(INK, ax, stroke=2.6)); c.drawLine(CX0, 880, CX1 + 40, 880, paint(INK, ax, stroke=2.6))
                for v in (1, 2, 3):
                    c.drawLine(CX0 - 10, VY(v), CX0, VY(v), paint(INK, ax, stroke=2))
                    text(c, f"${v}", CX0 - 18, VY(v) + 12, "ch_b", 34, INK, ax, "r")
                for u, lab in ((0.5, "½"), (1.0, "1 year")):
                    c.drawLine(TX(u), 880, TX(u), 890, paint(INK, ax, stroke=2))
                    text(c, lab, TX(u), 930, "ch_b", 32, INK, ax, "c")
                coin(c, TX(0), VY(1), ax * clamp((t - w("n2", "dollar") - 0.4) / 0.3), r=18, label="")
            # the step curves, each dimming when the next arrives
            curves = [(1, w("n3", "paid") + 0.1), (2, w("n4", "paid") + 0.1), (12, w("n5", "monthly")), (365, w("n5", "daily"))]
            later = [tc for _, tc in curves[1:]] + [w("n6", "pay")]
            for (n, tc), tn in zip(curves, later):
                if t < tc: continue
                fade = 1 - 0.75 * smooth((t - tn) / 0.4)
                trim(c, step_path(n), clamp((t - tc) / 1.0), paint(INK if n > 1 else INK, chart_a * fade, stroke=3.2))
            # every instant: the smooth curve under a ceiling
            if t > w("n6", "pay") - 0.05:
                trim(c, smooth_path(), clamp((t - w("n6", "pay") + 0.05) / 1.2), paint(TEAL, chart_a, stroke=4.5))
            if t > w("n6", "explode") - 0.25:
                dashed(c, CX0, VY(E), CX1 + 40, VY(E), VERM, chart_a, pr=clamp((t - w("n6", "explode") + 0.25) / 0.5))
                eyebrow(c, "never above this", CX0 + 200, VY(E) - 16, chart_a * clamp((t - w("n6", "explode")) / 0.3), size=20, rgb=VERM)
            if t > w("n6", "two") - 0.1:
                text(c, "2.718…", CX1 + 54, VY(E) + 14, "ch_b", 44, TEAL, chart_a * clamp((t - w("n6", "two") + 0.1) / 0.3))
            # the ledger
            rows = [("once", "$2.00", w("n3", "two")), ("twice", "$2.25", w("n4", "two")), ("monthly", "$2.61", w("n5", "two")),
                    ("daily", "$2.71", w("n5", "two", 1)), ("every instant", "$2.718…", w("n6", "two"))]
            led_a = chart_a * (1 - smooth((t - (S("n8") - 0.3)) / 0.5))
            for k, (lab, val, tv) in enumerate(rows):
                if t < tv - 0.6: continue
                y = 200 + k * 66
                la = led_a * clamp((t - tv + 0.6) / 0.3)
                text(c, lab.replace("every ", ""), 112, y, "ch_i", 38, INK, la)
                if t > tv - 0.05:
                    stamp_text(c, val, 490, y, "ch_b", 42, TEAL if k == 4 else INK, t, tv, led_a, align="r")
            if t > w("n6", "e", 0) - 0.1:
                text(c, "=", CX1 + 250, VY(E) + 18, "stx_r", 64, INK, chart_a * clamp((t - w("n6", "e", 0)) / 0.2))
                stamp_text(c, "e", CX1 + 310, VY(E) + 30, "stx_i", 120, TEAL, t, w("n6", "e", 0), chart_a, align="l", shadow_a=0.2)
            # n7: what e means
            if t > w("n7", "hundred") - 0.2:
                na = chart_a * window(t, w("n7", "hundred") - 0.2, S("n8") + 0.3, 0.3, 0.4)
                card(c, 620, 470, 520, 130, na, lift=0.3, r=12, fill=SHEET)
                text(c, "100 % growth,", 880, 524, "ch_b", 44, INK, na, "c")
                text(c, "never stops compounding", 880, 574, "ch_i", 40, TEAL, na * clamp((t - w("n7", "never")) / 0.3), "c")
                pencil_path(c, [(1140, 520), (1190, 520), (TX(0.85), VY(math.exp(0.85)) - 10)], clamp((t - w("n7", "growth")) / 0.4), rgb=TEAL, w=3, arrow=True, a=na)
            # ================= C: ln runs it backwards; doubling time
            if t > S("n8") - 0.4:
                ma = chart_a * window(t, S("n8") - 0.4, S("n10") - 0.05, 0.4, 0.35)
                back = clamp((t - w("n8", "backwards") + 0.1) / 0.55)
                if ma > 0.01:
                    mx, my = 960.0, 190.0
                    card(c, mx - 110, my - 70, 220, 140, ma, lift=0.35, r=16)
                    if back < 0.5:
                        eyebrow(c, "grow", mx, my - 20, ma * (1 - back * 2), size=22)
                        e_power(c, mx - 30, my + 46, 64, "t", ma * (1 - back * 2))
                    else:
                        eyebrow(c, "natural log", mx, my - 20, ma * (back * 2 - 1), size=22, rgb=TEAL)
                        text(c, "ln", mx, my + 44, "stx_r", 70, TEAL, ma * (back * 2 - 1), "c")
                    for side, lab_f, lab_b in ((-1, "time", "amount"), (1, "amount", "time")):
                        c.save(); c.translate(mx + side * 200, my); c.rotate(180 * in_out_cubic(back))
                        ap = paint(INK, ma * 0.85, stroke=4)
                        c.drawLine(-50, 0, 40, 0, ap)
                        hd = skia.Path(); hd.moveTo(22, -14); hd.lineTo(44, 0); hd.lineTo(22, 14); c.drawPath(hd, ap)
                        c.restore()
                        lab = lab_f if back < 0.5 else lab_b
                        text(c, lab, mx + side * 200, my + 60, "ch_i", 36, VERM if lab == "time" else INK, ma * abs(1 - back * 2), "c")
                    text(c, "how long?", mx + 320, my + 18, "ch_b", 52, VERM, ma * clamp((t - w("n8", "how")) / 0.3), "l")
                # n8-n9: the target, and the time to double
                l2 = math.log(2)
                if t > w("n8", "target") - 0.3:
                    ta = chart_a * clamp((t - w("n8", "target") + 0.3) / 0.3) * (1 - smooth((t - (S("n11") - 0.5)) / 0.4))
                    hi2 = t > w("n9", "double") - 0.1
                    text(c, "×2", CX0 - 70, VY(2) + 14, "ch_b", 36, VERM, ta * (1 if hi2 else 0.0), "r")
                    pencil_ellipse(c, CX0 - 34, VY(2) + 2, 40, 28, clamp((t - w("n8", "target") + 0.3) / 0.4), seed=40, a=ta)
                    dashed(c, CX0, VY(2), TX(l2), VY(2), VERM, ta, pr=clamp((t - w("n9", "double")) / 0.5))
                    dashed(c, TX(l2), VY(2), TX(l2), 880, VERM, ta, pr=clamp((t - w("n9", "double") - 0.5) / 0.4))
                    if t > w("n9", "zero") - 0.1:
                        stamp_text(c, "0.693", TX(l2), 960, "ch_b", 56, VERM, t, w("n9", "zero"), ta)
                        rich(c, [("ln 2 = ", "stx_r", 46, INK), ("0.693", "ch_b", 46, VERM)], 1460, 820, ta * clamp((t - w("n9", "six")) / 0.3), align="c")
                # n10: at r percent: 0.693 x 100 / r = 69.3 / r
                if t > S("n10") - 0.2:
                    fa = chart_a * window(t, S("n10") - 0.2, S("n11") + 0.1, 0.3, 0.4)
                    card(c, 560, 120, 1200, 150, fa, lift=0.3, r=12, fill=SHEET)
                    eyebrow(c, "doubling time at r %", 1160, 108, fa, size=22, rgb=VERM)
                    parts = [("0.693", "ch_b", 68, VERM, w("n10", "grow")), ("  ×  ", "stx_r", 64, INK, w("n10", "wait") - 0.1),
                             ("100", "ch_b", 68, INK, w("n10", "hundred")), (" / ", "stx_r", 64, INK, w("n10", "over")), ("r", "stx_i", 72, TEAL, w("n10", "r", 1)),
                             ("   =   ", "stx_r", 64, INK, w("n10", "sixty-nine") - 0.1), ("69.3", "ch_b", 68, VERM, w("n10", "sixty-nine")),
                             (" / ", "stx_r", 64, INK, w("n10", "over", 1)), ("r", "stx_i", 72, TEAL, w("n10", "r", 2))]
                    tot = sum(typo.width(p[0], p[1], p[2]) for p in parts)
                    x = 1160 - tot / 2
                    for s_, key, size, rgb, t0 in parts:
                        u = clamp((t - t0) / 0.2)
                        text(c, s_, x, 222 + 10 * (1 - out_back(u)), key, size, rgb, fa * u)
                        x += typo.width(s_, key, size)
        # ================= D: the rule of 72 (373.9-388.4)
        pd = window(t, S("n11") - 0.3, S("n13") + 0.1, 0.35, 0.45)
        if pd > 0.01:
            # 69.3 rolls up to 72
            roll = clamp((t - w("n11", "seventy-two") + 0.2) / 0.5)
            ya = 330.0
            c.save(); c.clipRect(skia.Rect.MakeLTRB(560, ya - 160, 960, ya + 40))
            if roll < 1: text(c, "69.3", 900, ya - 240 * out_back(roll), "ch_b", 150, dim(INK, 0.5), pd, "r")
            text(c, "72", 900, ya + 160 * (1 - out_back(roll)), "ch_b", 150, VERM, pd, "r")
            c.restore()
            rich(c, [(" / ", "stx_r", 130, INK), ("r", "stx_i", 140, TEAL)], 910, ya, pd)
            eyebrow(c, "bankers round it", 760, ya - 190, pd * clamp((t - w("n11", "round")) / 0.3), size=24)
            # divides nicely
            for k, d in enumerate((2, 3, 4, 6, 8, 9, 12)):
                tk = w("n11", "divides") + 0.07 * k
                u = clamp((t - tk) / 0.25)
                if u <= 0: continue
                cx = 620 + k * 88
                card(c, cx - 42, 400 + 20 * (1 - out_back(u)), 84, 64, pd * u, lift=0.2, r=8, fill=SHEET)
                text(c, f"÷{d}", cx, 446 + 20 * (1 - out_back(u)), "ch_b", 34, INK, pd * u, "c")
            # almost exact near 8 %
            if t > w("n11", "almost") - 0.2:
                ta = pd * clamp((t - w("n11", "almost") + 0.2) / 0.3) * (1 - smooth((t - (S("n12") - 0.3)) / 0.4))
                x0, y0 = 1250.0, 300.0
                card(c, x0 - 30, y0 - 90, 620, 400, ta, lift=0.3, r=12, fill=SHEET)
                for j, hd in enumerate(("rate", "72 / r", "exact")):
                    eyebrow(c, hd, x0 + 70 + j * 200, y0 - 46, ta, size=20)
                for k, (r, a72, ex) in enumerate(((6, "12.0", "11.9"), (8, "9.0", "9.0"), (9, "8.0", "8.0"), (12, "6.0", "6.1"))):
                    y = y0 + 20 + k * 72
                    hi = r == 8 and t > w("n11", "eight") - 0.1
                    col = VERM if hi else INK
                    text(c, f"{r} %", x0 + 70, y, "ch_b", 40, col, ta, "c")
                    text(c, a72, x0 + 270, y, "ch_b", 40, col, ta, "c")
                    text(c, ex, x0 + 470, y, "ch_b", 40, col, ta, "c")
                    if hi: pencil_ellipse(c, x0 + 270, y - 14, 290, 36, clamp((t - w("n11", "eight") + 0.1) / 0.4), seed=50, a=ta)
                eyebrow(c, "years to double, compounded yearly", x0 + 280, y0 + 300, ta, size=18)
            if t > w("n11", "rule") - 0.2:
                tag(c, "the rule of 72", 960, -320 * smooth((t - (S("n13") - 0.6)) / 0.4), t, w("n11", "rule") - 0.15, length=40, size=34, rgb=VERM,
                    key="ch_b", tracking=1, a=pd)
            # n12: nine percent: 72 / 9 = 8 years; the coin stack doubles across eight years
            if t > S("n12") - 0.2:
                na = pd * clamp((t - S("n12") + 0.2) / 0.3)
                rich(c, [("72 ", "ch_b", 80, VERM), ("÷ ", "stx_r", 76, INK), ("9", "ch_b", 80, TEAL)], 1460, 330, na * clamp((t - w("n12", "seventy-two")) / 0.3))
                text(c, "9 % a year", 1460, 240, "ch_i", 44, INK, na * clamp((t - w("n12", "nine")) / 0.3))
                if t > w("n12", "eight") - 0.1:
                    rich(c, [("= 8  ", "ch_b", 80, VERM), ("years", "ch_i", 56, INK)], 1460, 430, na * clamp((t - w("n12", "eight") + 0.1) / 0.3))
                for k in range(9):
                    tk = w("n12", "your") + 0.16 * k
                    u = clamp((t - tk) / 0.25)
                    if u <= 0: continue
                    cx = 560 + k * 130
                    card(c, cx - 56, 560, 112, 96, na * u, lift=0.2, r=8, fill=SHEET)
                    c.drawRect(skia.Rect.MakeLTRB(cx - 56, 560, cx + 56, 584), paint(VERM, na * u))
                    text(c, f"year {k}" if k else "now", cx, 630, "ch_b", 28, INK, na * u, "c")
                    hgt = 1.09 ** k
                    nco = int(round(hgt * 6))
                    for j in range(nco):
                        cy = 930 - j * 13
                        c.drawOval(skia.Rect.MakeLTRB(cx - 34, cy - 8, cx + 34, cy + 8), paint(hx("#F2D65C"), na * u))
                        c.drawOval(skia.Rect.MakeLTRB(cx - 34, cy - 8, cx + 34, cy + 8), paint(INK, na * u * 0.8, stroke=1.4))
                if t > w("n12", "doubles") - 0.05:
                    stamp_text(c, "×2", 560 + 8 * 130 + 80, 760, "ch_b", 64, VERM, t, w("n12", "doubles") + 0.9, na, align="l")
                c.drawLine(480, 940, 1820, 940, paint(INK, na * 0.5, stroke=2))
        # ================= E: bacteria, carbon, loans; e and ln do the counting (388.4-400.3)
        pe = window(t, S("n13") - 0.3, S("z1") - 0.1, 0.35, 0.5)
        if pe > 0.01:
            panels = [("bacteria dividing", w("n13", "bacteria") - 0.1), ("radioactive carbon fading", w("n13", "radioactive") - 0.1),
                      ("a loan growing", w("n13", "loan") - 0.1)]
            for k, (lab, t0) in enumerate(panels):
                u = clamp((t - t0) / 0.35)
                if u <= 0: continue
                cx = 360 + k * 600
                al = pe * u
                card(c, cx - 250, 210 + 30 * (1 - out_back(u)), 500, 420, al, lift=0.3, r=14, fill=SHEET)
                text(c, lab, cx, 600, "ch_i", 36, INK, al, "c")
                tt = t - t0
                if k == 0:                                   # 1 -> 2 -> 4 -> 8 -> 16 cells
                    gen = min(4, int(tt / 0.7))
                    sp = clamp((tt - gen * 0.7) / 0.5) if gen < 4 else 0.0
                    n = 2 ** gen
                    cols = int(math.ceil(math.sqrt(n)))
                    for i in range(n):
                        r_, q = divmod(i, cols)
                        x = cx + (q - (cols - 1) / 2) * 90; y = 400 + (r_ - (math.ceil(n / cols) - 1) / 2) * 70
                        cell(c, x, y, 22 if n < 8 else 18, al, sp if gen < 4 else 0.0)
                elif k == 1:                                 # 32 atoms, half fade per 0.8 s
                    for i in range(32):
                        r_, q = divmod(i, 8)
                        x = cx - 175 + q * 50; y = 320 + r_ * 56
                        life = (i * 0.618) % 1.0
                        alive = 0.5 ** (tt / 0.8) > life
                        c.drawCircle(x, y, 13, paint(VERM if alive else PAPER_SHADE, al))
                        c.drawCircle(x, y, 13, paint(INK, al * (0.8 if alive else 0.3), stroke=1.6))
                else:                                        # a bill that keeps growing
                    amt = 1000 * math.exp(0.35 * tt)
                    card(c, cx - 170, 300, 340, 200, al, lift=0.2, r=6, fill=PAPER)
                    eyebrow(c, "you owe", cx, 352, al, size=22)
                    text(c, f"${amt:,.0f}", cx, 450, "ch_b", 70, VERM, al, "c")
            if t > w("n13", "whenever") - 0.1:
                rich(c, [("change ", "ch_i", 46, INK), ("∝", "stx_r", 54, VERM), (" what is already there", "ch_i", 46, INK)], 960, 730,
                     pe * clamp((t - w("n13", "whenever") + 0.1) / 0.3), align="c")
            if t > w("n13", "e") - 0.15:
                for k, (lab, key) in enumerate((("e", "stx_i"), ("ln", "stx_r"))):
                    u = out_back(clamp((t - w("n13", "e") + 0.15 - 0.25 * k) / 0.4))
                    cx = 880 + 160 * k
                    card(c, cx - 70, 790 + 120 * (1 - u), 140, 140, pe * clamp(u * 2), lift=0.35, r=12, fill=SHEET)
                    text(c, lab, cx, 895 + 120 * (1 - u), key, 90, TEAL, pe * clamp(u * 2), "c")
                if t > w("n13", "counting") - 0.1:
                    c.drawCircle(960, 800, 10, paint(VERM, pe * clamp((t - w("n13", "counting") + 0.1) / 0.2)))
