"""CH3 (3:02-4:08): the superpower. The times sign turns into a plus; five folds = three folds + two folds while the
layers multiply; the product and quotient rules; Napier's twenty years (no portrait); a long multiplication by hand
and one slip; a log-table lookup; Oughtred's two sliding log rulers: 2 x 3 = 6; pocket and Apollo. Original staging."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit
from sc_hook import draw_desk

FL = 1000.0
A_NUM, B_NUM = 637142, 271828
PROD = A_NUM * B_NUM                                   # 173,193,035,576
LA, LB = round(math.log10(A_NUM), 5), round(math.log10(B_NUM), 5)
LSUM = round(LA + LB, 5)                               # 11.23853
SR_X0, SR_L = 300.0, 1320.0                            # slide-rule scales: 1 at x0, 10 at x0 + L


def calendar(c, x, y, year, t, t0, a=1.0, s=1.0):
    """a tear-off year calendar block that drops in at t0."""
    u = clamp((t - t0) / 0.4)
    if u <= 0 or a <= 0.01: return
    yy = y - 60 * (1 - out_back(u, 1.6))
    c.save(); c.translate(x, yy); c.scale(s, s)
    card(c, -120, -130, 240, 260, a * min(1, u * 2), lift=0.35, r=10, fill=SHEET)
    c.drawPath(rrect(-120, -130, 240, 64, 10), paint(VERM, a * min(1, u * 2)))
    c.drawRect(skia.Rect.MakeLTRB(-120, -86, 120, -66), paint(VERM, a * min(1, u * 2)))
    for k in (-60, 60):
        c.drawCircle(k, -130, 9, paint(PAPER, a)); c.drawCircle(k, -130, 9, paint(INK, a, stroke=2))
    eyebrow(c, "year", 0, -86, a * min(1, u * 2), size=22, rgb=WHITE)
    text(c, year, 0, 52, "ch_b", 96, INK, a * min(1, u * 2), "c")
    c.restore()


def candle(c, x, base, t, a=1.0):
    body = rrect(x - 16, base - 120, 32, 120, 4)
    paper_shape(c, body, SHEET, a, 0.2); c.drawPath(body, paint(INK, a, stroke=2))
    c.drawLine(x, base - 120, x, base - 132, paint(INK, a, stroke=2))
    fl = 1 + 0.12 * math.sin(t * 13) + 0.06 * math.sin(t * 29)
    p = skia.Path(); p.moveTo(x, base - 132 - 34 * fl); p.quadTo(x + 13, base - 140, x, base - 128); p.quadTo(x - 13, base - 140, x, base - 132 - 34 * fl)
    glow = skia.Paint(AntiAlias=True, Color=sk(hx("#F6C453"), 0.35 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
    c.drawCircle(x, base - 145, 34, glow)
    c.drawPath(p, paint(hx("#F2A93B"), a)); c.drawPath(p, paint(INK, a * 0.8, stroke=1.6))


def quill(c, x, y, a=1.0, ang=-35.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(0, 0); p.cubicTo(30, -14, 120, -30, 170, -10); p.cubicTo(120, 6, 40, 8, 0, 0); p.close()
    c.drawPath(p, paint(SHEET, a)); c.drawPath(p, paint(INK, a, stroke=1.8))
    c.drawLine(0, 0, 160, -9, paint(INK, a * 0.7, stroke=1.2))
    c.restore()


def book_cover(c, x, y, a=1.0, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    cov = rrect(-150, -190, 300, 380, 8)
    paper_shape(c, cov, hx("#E9DFC9"), a, 0.4); c.drawPath(cov, paint(INK, a, stroke=2.4))
    c.drawLine(-128, -190, -128, 190, paint(INK, a * 0.5, stroke=2))
    c.drawPath(rrect(-104, -150, 232, 300, 4), paint(INK, a * 0.5, stroke=1.4))
    for k, line in enumerate(("MIRIFICI", "LOGARITHMORUM", "CANONIS", "DESCRIPTIO")):
        text(c, line, 12, -84 + k * 40, "ch_b", 24 if k != 1 else 20, INK, a, "c", tracking=2)
    c.drawLine(-50, 90, 74, 90, paint(INK, a * 0.6, stroke=1.4))
    text(c, "1614", 12, 136, "ch_b", 30, VERM, a, "c")
    c.restore()


def log_rule_scale(c, x0, y, L, a, h=88, labels_at_top=True, hi=None, offset=0.0):
    """a crease tape with log spacing 1..10 (the slide-rule scale), shifted right by offset px."""
    ticks = [(60 + math.log10(n) * L, str(n), "") for n in range(1, 11)]
    crease_ruler(c, x0 - 60 + offset, y, L + 120, ticks, 1.0, a, h=h, top_size=40, inside=True, hi=hi)
    for d in range(1, 10):                                   # half-steps 1.5, 2.5, ...
        xx = x0 + offset + math.log10(d + 0.5) * L
        yy0, yy1 = (y + h - 3, y + h - 14) if labels_at_top else (y + 3, y + 14)
        c.drawLine(xx, yy0, xx, yy1, paint(INK, a * 0.45, stroke=1.3))


def shirt_pocket(c, x, y, a=1.0):
    p = skia.Path(); p.moveTo(x - 130, y - 110); p.lineTo(x + 130, y - 110); p.lineTo(x + 130, y + 90); p.lineTo(x, y + 130)
    p.lineTo(x - 130, y + 90); p.close()
    paper_shape(c, p, PAPER, a, 0.25); c.drawPath(p, paint(INK, a, stroke=2.6))
    d = paint(INK, a * 0.5, stroke=1.4); d.setPathEffect(skia.DashPathEffect.Make([7, 6], 0))
    q = skia.Path(); q.moveTo(x - 116, y - 96); q.lineTo(x + 116, y - 96); q.lineTo(x + 116, y + 82); q.lineTo(x, y + 116); q.lineTo(x - 116, y + 82); q.close()
    c.drawPath(q, d)


def capsule(c, x, y, a=1.0, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, 70); p.lineTo(70, 70); p.lineTo(30, -50); p.lineTo(-30, -50); p.close()
    paper_shape(c, p, PAPER, a, 0.3); c.drawPath(p, paint(INK, a, stroke=2.6))
    c.drawPath(rrect(-26, -76, 52, 26, 6), paint(PAPER_SHADE, a)); c.drawPath(rrect(-26, -76, 52, 26, 6), paint(INK, a, stroke=2.2))
    c.drawLine(-62, 52, 62, 52, paint(INK, a * 0.6, stroke=1.6))
    win = skia.Path(); win.addCircle(0, 6, 16)
    c.drawPath(win, paint(hx("#DCE3E2"), a)); c.drawPath(win, paint(INK, a, stroke=2.2))
    c.restore()


def mini_rule(c, x, y, wdt, a=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawPath(rrect(-wdt / 2, -18, wdt, 36, 4), paint(SHEET, a)); c.drawPath(rrect(-wdt / 2, -18, wdt, 36, 4), paint(INK, a, stroke=2))
    c.drawLine(-wdt / 2, 0, wdt / 2, 0, paint(INK, a * 0.6, stroke=1.4))
    for k in range(1, 10):
        xx = -wdt / 2 + math.log10(k) * wdt
        c.drawLine(xx, -18, xx, -10, paint(INK, a * 0.6, stroke=1.2)); c.drawLine(xx, 18, xx, 10, paint(INK, a * 0.6, stroke=1.2))
    c.drawLine(-wdt * 0.1, -22, -wdt * 0.1, 22, paint(VERM, a, stroke=2))
    c.restore()


class Ch3Mixin:
    def ch3_stack(self, t):
        """(layers, fold, length, xl): 3 folds at start, two more on 'two more folds', unfolded twice on 'unfold'."""
        L0, SX = 720.0, 1580.0
        fwd = [wt("m2", "more") - 0.05, wt("m2", "folds", 1) + 0.15]
        back = [C("unfold") + 0.05, C("unfold") + 0.5]
        D = 0.42
        k, fold = 3, 0.0
        for tf in fwd:
            if t >= tf + D: k += 1
            elif t >= tf: fold = (t - tf) / D; break
        unf = 0.0
        for tb in back:
            if t >= tb + D: k -= 1
            elif t >= tb: unf = (t - tb) / D; break
        if unf > 0:                                      # unfolding = the last fold played backwards
            return 2 ** (k - 1), 1.0 - unf, L0 / 2 ** (k - 1), SX - L0 / 2 ** (k - 1) / 2
        length = L0 / 2 ** k
        return 2 ** k, fold, length, SX - length / 2

    def draw_CH3(self, ctx, t):
        c = ctx.c
        if t < S("m1") - 1.2: return
        w = wt
        tag(c, "the superpower", 960, -320 * smooth((t - (S("m2") - 0.4)) / 0.5), t, S("m1") - 0.45, length=46, size=26, rgb=VERM)
        # ================= phase 1: x turns into + (182.2-187.6)
        p1 = window(t, S("m1") - 1.2, S("m2") + 0.1, 0.2, 0.45)
        if p1 > 0.01:
            c.drawLine(80, FL, 1840, FL, paint(INK, p1 * 0.6, stroke=2.4))
            # "log" gets a superhero cape, then becomes a small badge
            lg_in = clamp((t - S("m1") + 0.1) / 0.5)
            up = in_out_cubic(clamp((t - (w("m1", "they") - 0.15)) / 0.6))
            lx, ly, ls = 960, lerp(560, 250, up), lerp(1.0, 0.45, up)
            if lg_in > 0:
                c.save(); c.translate(lx, ly); c.scale(ls, ls)
                cape_u = out_back(clamp((t - (w("m1", "superpower") - 0.1)) / 0.45), 1.5)
                if cape_u > 0.01:
                    fl = 14 * math.sin(t * 6.0)
                    cp = skia.Path(); cp.moveTo(-150, -150); cp.lineTo(-70, -150)
                    cp.quadTo(-200 * cape_u - 60, -60, -330 * cape_u - 60, -10 + fl); cp.quadTo(-240, -40 - fl, -150 - 90 * cape_u, 40 + fl * 0.5); cp.close()
                    paper_shape(c, cp, VERM, p1 * min(1, cape_u * 2), 0.3, edge=False)
                    c.drawPath(cp, paint(INK, p1 * 0.6 * min(1, cape_u * 2), stroke=2.4))
                ink_text(c, "log", 0, 0, "stx_r", 240, INK, lg_in, p1, align="c")
                c.restore()
            mo = clamp((t - (w("m1", "adding") - 0.1)) / 0.45)
            ang = 45.0 * out_back(mo, 1.8)
            col = mix(INK, VERM, mo)
            ap = p1 * clamp((t - (w("m1", "multiplying") - 0.2)) / 0.25)
            c.save(); c.translate(960, 560); c.rotate(ang)
            L = 150 * lerp(0.4, 1.0, out_back(clamp((t - (w("m1", "multiplying") - 0.2)) / 0.35)))
            for sgn in (-1, 1):
                c.drawLine(-L * 0.707, -L * 0.707 * sgn, L * 0.707, L * 0.707 * sgn, paint(col, ap, stroke=38))
            c.restore()
            text(c, "multiplying", 960, 810, "ch_i", 60, INK, ap * (1 - clamp(mo * 4)), "c")
            text(c, "adding", 960, 810, "ch_i", 60, VERM, p1 * clamp(mo * 2 - 0.6), "c")
            surprised = mo > 0.1
            draw_pleat(c, dict(x=420, y=FL, face=1, scale=1.1, seed=0.5, look=(9, -6), mouth="o" if surprised else "smile",
                               brow=1.0 if surprised else 0.2, hand_r=(560, 640) if t > w("m1", "superpower") else None), t, p1)
            draw_bit(c, dict(x=1500, y=FL, face=-1, scale=1.2, look=(-7, -6), mouth="o" if surprised else "smile",
                             hand_l=(1440, FL - 170) if surprised else None, hand_r=(1560, FL - 170) if surprised else None), t, p1)
        # ================= phase 2: folds add while layers multiply; the rules (187.4-207.7)
        p2 = window(t, S("m2") - 0.2, S("m6") - 0.3, 0.3, 0.5)
        if p2 > 0.01:
            draw_desk(c, p2, x0=1360, x1=1800, top=860)
            layers, fold, length, xl = self.ch3_stack(t)
            sa = p2 * clamp((t - S("m2") + 0.1) / 0.3)
            stack_side(c, xl, 860, length, layers, 7.0, fold, sa)
            H = layers * 7.0
            text(c, f"{layers} layers", 1580, 860 - H - 24, "ch_b", 40, INK, sa, "c")
            conduct = max([math.sin(math.pi * clamp((t - tf + 0.1) / 0.55)) for tf in (w("m2", "more") - 0.05, w("m2", "folds", 1) + 0.15,
                                                                                         C("unfold") + 0.05, C("unfold") + 0.5)] + [0.0])
            px = 1250.0
            draw_pleat(c, dict(x=px, y=FL, face=1, seed=0.2, look=(7, -3 - 5 * conduct), mouth="o" if conduct > 0.6 else "smile",
                               hand_r=(px + 100 + 20 * conduct, FL - 190 - 160 * conduct)), t, p2)
            # the two rows: layers multiply, folds add
            xr = 300.0; yl, yf = 330.0, 480.0
            ra = p2
            eyebrow(c, "layers", xr, yl - 86, ra * clamp((t - w("m2", "eight")) / 0.3), size=24, align="l")
            eyebrow(c, "folds", xr, yf - 86, ra * clamp((t - S("m2")) / 0.3), size=24, align="l", rgb=VERM)
            def piece(s, x, y, key, size, rgb, t0, style="pop"):
                if t < t0: return
                if style == "stamp": stamp_text(c, s, x, y, key, size, rgb, t, t0, ra, align="l")
                else:
                    u = clamp((t - t0) / 0.2)
                    text(c, s, x, y + 12 * (1 - out_back(u)), key, size, rgb, ra * u)
            piece("8", xr, yl, "ch_b", 96, INK, w("m2", "eight"), "stamp")
            piece("×", xr + 90, yl, "stx_r", 96, INK, w("m2", "times"))
            piece("4", xr + 170, yl, "ch_b", 96, INK, w("m2", "four"), "stamp")
            piece("=", xr + 260, yl, "stx_r", 96, INK, w("m3", "thirty-two") - 0.1)
            piece("32", xr + 350, yl, "ch_b", 96, INK, w("m3", "thirty-two"), "stamp")
            piece("3", xr, yf, "ch_b", 96, VERM, S("m2"), "stamp")
            piece("+", xr + 90, yf, "stx_r", 96, VERM, w("m2", "two"))
            piece("2", xr + 170, yf, "ch_b", 96, VERM, w("m2", "two"), "stamp")
            piece("=", xr + 260, yf, "stx_r", 96, VERM, w("m3", "five") - 0.1)
            piece("5", xr + 350, yf, "ch_b", 96, VERM, w("m3", "five"), "stamp")
            glow = math.sin(math.pi * clamp((t - w("m3", "three")) / 1.0))
            if glow > 0.01:
                pencil_path(c, [(xr - 10, yf + 22), (xr + 120, yf + 34), (xr + 250, yf + 22)], clamp((t - w("m3", "three")) / 0.5), w=4, a=ra)
            if t > w("m4", "multiplied") - 0.1:
                pencil_ellipse(c, xr + 120, yl - 30, 52, 52, clamp((t - w("m4", "multiplied") + 0.1) / 0.4), seed=11, rgb=INK, a=ra)
            if t > w("m4", "added") - 0.1:
                pencil_ellipse(c, xr + 120, yf - 30, 52, 52, clamp((t - w("m4", "added") + 0.1) / 0.4), seed=12, a=ra)
            # the rules
            def rule(y, op_txt, op2, t0s, ra_):
                parts = [("log(", "stx_r", 72, INK, t0s[0]), ("a", "stx_i", 72, INK, t0s[1]), (f" {op_txt} ", "stx_r", 72, INK, t0s[1]),
                         ("b", "stx_i", 72, INK, t0s[1]), (")", "stx_r", 72, INK, t0s[1]), (" = ", "stx_r", 72, INK, t0s[2]),
                         ("log ", "stx_r", 72, INK, t0s[3]), ("a", "stx_i", 72, INK, t0s[3]), (f" {op2} ", "stx_r", 72, VERM, t0s[4]),
                         ("log ", "stx_r", 72, INK, t0s[4]), ("b", "stx_i", 72, INK, t0s[4])]
                x = xr
                for s, key, size, rgb, t0 in parts:
                    u = clamp((t - t0) / 0.25)
                    text(c, s, x, y, key, size, rgb, ra_ * u)
                    x += typo.width(s, key, size)
            r1 = [w("m4", "log") - 0.05, w("m4", "product"), w("m4", "is"), w("m4", "sum"), w("m4", "logs") - 0.1]
            r2 = [w("m5", "dividing"), w("m5", "dividing"), w("m5", "becomes"), w("m5", "subtracting"), w("m5", "subtracting") + 0.2]
            rule(680, "×", "+", r1, p2)
            rule(820, "÷", "−", r2, p2)
        # ================= phase 3: Napier, the hand computers, the log table (207.6-229.2)
        p3 = window(t, S("m6") - 0.3, S("m9") + 0.1, 0.35, 0.45)
        if p3 > 0.01:
            na = p3 * (1 - smooth((t - (S("m7") - 0.3)) / 0.5))
            if na > 0.01:
                calendar(c, 330, 380, "1614", t, w("m6", "sixteen") - 0.1, na)
                tag(c, "John Napier", 960, 0, t, w("m6", "john") - 0.1, length=110, size=34, rgb=INK, key="ch_b", tracking=1, a=na)
                if t > w("m6", "published") - 0.15:
                    u = clamp((t - w("m6", "published") + 0.15) / 0.4)
                    book_cover(c, 960, 560 + 80 * (1 - out_back(u)), na * min(1, u * 2), 1.05)
                draw_desk(c, na, x0=1250, x1=1790, top=860)
                candle(c, 1700, 860, t, na)
                quill(c, 1580, 780, na, ang=-55)
                n = int(clamp((t - w("m6", "twenty")) / 1.0) * 40)
                if t > S("m6"): stack_side(c, 1290, 860, 200, max(1, n), 3.0, 0.0, na)
                if t > w("m6", "twenty") - 0.05:
                    stamp_text(c, "20 years", 1390, 860 - max(1, n) * 3 - 34, "ch_b", 48, VERM, t, w("m6", "years"), na)
            # m7: a long multiplication by hand, and one slip
            ma = p3 * window(t, S("m7") - 0.3, S("m9") + 0.1, 0.35, 0.4)
            shift = in_out_cubic(clamp((t - (S("m8") - 0.2)) / 0.7))
            if ma > 0.01:
                dimv = 1 - 0.55 * shift
                c.save(); c.translate(-1400 * shift, 0)
                card(c, 640, 120, 600, 830, ma * dimv, lift=0.35, r=6, fill=SHEET)
                for k in range(16):
                    c.drawLine(670, 200 + k * 46, 1210, 200 + k * 46, paint(hx("#B9CFE0"), ma * dimv * 0.5, stroke=1))
                xr, y0, lh = 1180.0, 230.0, 56.0
                key, sz = "pc_m", 48
                def num(s, row, t0, rgb=INK, xoff=0):
                    u = clamp((t - t0) / 0.2)
                    text(c, s, xr - xoff, y0 + row * lh, key, sz, rgb, ma * dimv * u, "r")
                num(f"{A_NUM}", 0, w("m7", "spent"))
                num(f"× {B_NUM}", 1, w("m7", "days"))
                if t > w("m7", "days") + 0.2: c.drawLine(820, y0 + lh + 18, 1190, y0 + lh + 18, paint(INK, ma * dimv, stroke=2.5))
                digit_w = typo.width("0", key, sz)
                parts = [A_NUM * int(d) for d in str(B_NUM)[::-1]]
                for k, pp in enumerate(parts):
                    tk = w("m7", "multiplying") + 0.25 * k
                    s = str(pp)
                    if k == 2 and t > w("m7", "slip") - 0.05:                # the slip: one wrong digit
                        s = s[:3] + "4" + s[4:]
                    num(s, 2 + k, tk, xoff=digit_w * k)
                    if k == 2 and t > w("m7", "slip") - 0.05:
                        cx = xr - digit_w * k - digit_w * (len(s) - 3.5)
                        pencil_ellipse(c, cx, y0 + 4 * lh - 16, 22, 30, clamp((t - w("m7", "slip") + 0.05) / 0.35), seed=4, a=ma * dimv)
                tres = w("m7", "hand") + 0.1
                if t > tres: c.drawLine(700, y0 + 7 * lh + 18, 1190, y0 + 7 * lh + 18, paint(INK, ma * dimv, stroke=2.5))
                wrong = f"{PROD + 3 * 10 ** 6:,}".replace(",", "")
                num(wrong, 8, tres + 0.1)
                if t > w("m7", "ruin") - 0.05:
                    pr = clamp((t - w("m7", "ruin") + 0.05) / 0.3)
                    c.drawLine(lerp(700, 700, pr), y0 + 8 * lh - 16, lerp(700, 1190, pr), y0 + 8 * lh - 16, paint(VERM, ma * dimv, stroke=5))
                    xu = out_back(clamp((t - w("m7", "weeks")) / 0.25), 2.0)
                    if xu > 0:
                        for sg in (-1, 1):
                            c.drawLine(1230 - 22 * xu, y0 + 8 * lh - 40 - 22 * sg * xu, 1230 + 22 * xu, y0 + 8 * lh - 40 + 22 * sg * xu, paint(VERM, ma * dimv, stroke=7))
                c.restore()
                # who did this work
                tag(c, "astronomers", 330, -600 * shift, t, w("m7", "astronomers") - 0.1, length=280, size=30, a=ma)
                tag(c, "navigators", 1590, -600 * shift, t, w("m7", "navigators") - 0.05, length=280, size=30, a=ma)
            # m8: the book of logarithms
            ba = p3 * window(t, w("m8", "book") - 0.3, S("m9") + 0.1, 0.35, 0.4)
            if ba > 0.01:
                bx, by = 1330.0, 470.0
                u = out_back(clamp((t - w("m8", "book") + 0.2) / 0.5), 1.2)
                c.save(); c.translate(bx, by); c.scale(lerp(0.6, 1.12, u), lerp(0.6, 1.12, u))
                for side in (-1, 1):
                    pg = rrect(0 if side > 0 else -330, -300, 330, 560, 6)
                    paper_shape(c, pg, SHEET, ba, 0.35); c.drawPath(pg, paint(INK, ba * 0.7, stroke=1.6))
                c.drawLine(0, -300, 0, 260, paint(INK, ba * 0.6, stroke=2.4))
                flip = clamp((t - (w("m8", "look", 1) - 0.25)) / 0.4)
                pages = [(6.37139, "left"), (2.71825, "right")] if flip < 0.5 else [(1.73190, "left"), (1.73195, "right")]
                for base_n, side in pages:
                    ox = -300 if side == "left" else 30
                    eyebrow(c, "n        log n", ox + 135, -250, ba, size=18)
                    for k in range(9):
                        n = base_n + k * 1e-5 if base_n > 2 else base_n + k * 1e-5
                        yy = -200 + k * 52
                        text(c, f"{n:.5f}", ox + 20, yy, "pc_m", 32, INK, ba * 0.85)
                        text(c, f"{math.log10(n):.5f}", ox + 160, yy, "pc_m", 32, dim(INK, 0.75), ba * 0.85)
                if flip > 0.01 and flip < 0.99:                     # a page turning
                    pw_ = 330 * math.cos(math.pi * flip)
                    pg = rrect(min(0, pw_), -300, abs(pw_), 560, 6)
                    paper_shape(c, pg, SHEET, ba, 0.5); c.drawPath(pg, paint(INK, ba * 0.7, stroke=1.6))
                # highlights
                def hl(side, k, t0, seed):
                    ox = -300 if side == "left" else 30
                    pencil_ellipse(c, ox + 145, -200 + k * 52 - 11, 150, 26, clamp((t - t0) / 0.35), seed=seed, a=ba)
                if flip < 0.5:
                    if t > w("m8", "two") - 0.1: hl("left", 3, w("m8", "two") - 0.1, 21)
                    if t > w("m8", "numbers") - 0.05: hl("right", 3, w("m8", "numbers") - 0.05, 22)
                elif t > w("m8", "answer") - 0.1:
                    hl("left", 3, w("m8", "answer") - 0.1, 23)
                c.restore()
                # the arithmetic, on the left
                xl, ya = 200.0, 300.0
                def line(parts, y, t0):
                    u = clamp((t - t0) / 0.25)
                    if u > 0: rich(c, parts, xl + 30 * (1 - out_cubic(u)), y, ba * u)
                line([("log ", "stx_r", 54, INK), (f"{A_NUM:,}", "ch_b", 54, INK), (" = ", "stx_r", 54, INK), (f"{LA:.5f}", "ch_b", 54, VERM)], ya, w("m8", "two") + 0.15)
                line([("log ", "stx_r", 54, INK), (f"{B_NUM:,}", "ch_b", 54, INK), (" = ", "stx_r", 54, INK), (f"{LB:.5f}", "ch_b", 54, VERM)], ya + 80, w("m8", "numbers") + 0.2)
                if t > w("m8", "add") - 0.1:
                    c.drawLine(xl + 390, ya + 112, xl + 650, ya + 112, paint(INK, ba * clamp((t - w("m8", "add") + 0.1) / 0.2), stroke=3))
                    text(c, "+", xl - 14, ya + 80, "stx_r", 54, VERM, ba * clamp((t - w("m8", "add") + 0.1) / 0.2), "r")
                line([("add:  ", "ch_i", 46, INK), (f"{LSUM:.5f}", "ch_b", 54, VERM)], ya + 170, w("m8", "add") + 0.15)
                line([("answer ", "ch_i", 46, INK), ("≈ ", "stx_r", 54, INK), ("173,193,000,000", "ch_b", 54, INK)], ya + 270, w("m8", "answer") + 0.1)
                # a day of multiplying became a minute of adding
                da = ba * clamp((t - w("m8", "day") + 0.1) / 0.3)
                if da > 0.01:
                    card(c, xl, 700, 520, 130, da, lift=0.3, r=12)
                    text(c, "1 day", xl + 140, 790, "ch_b", 64, INK, da * (1 - 0.6 * clamp((t - w("m8", "minute")) / 0.3)), "c")
                    if t > w("m8", "minute") - 0.05:
                        c.drawLine(xl + 60, 768, xl + 220, 768, paint(VERM, da * clamp((t - w("m8", "minute") + 0.05) / 0.2), stroke=5))
                        stamp_text(c, "1 minute", xl + 380, 790, "ch_b", 56, VERM, t, w("m8", "minute") + 0.1, da)
        # ================= phase 4: two log rulers side by side; the slide rule (229.2-248.0)
        p4 = window(t, S("m9") - 0.3, S("s1") + 0.6, 0.35, 0.3)
        if p4 > 0.01:
            ra = p4 * (1 - smooth((t - (w("m11", "slide") - 0.1)) / 0.5))
            if ra > 0.01:
                calendar(c, 1660, 220, "1622", t, w("m9", "sixteen") - 0.1, ra, s=0.75)
                tag(c, "William Oughtred", 960, 0, t, w("m9", "william") - 0.1, length=80, size=34, rgb=INK, key="ch_b", tracking=1, a=ra)
                yt, h = 430.0, 90.0
                meet = out_cubic(clamp((t - (w("m9", "side") - 0.2)) / 0.6))
                yb = lerp(780.0, yt + h + 4, meet)
                ua = ra * clamp((t - w("m9", "log") + 0.1) / 0.4)
                demo = math.sin(math.pi * clamp((t - w("m10", "one")) / 1.2)) * 180
                sl = in_out_cubic(clamp((t - w("m10", "slide", 1) + 0.15) / 0.6))
                off = demo + sl * math.log10(2) * SR_L
                hi_b = set(); hi_t = set()
                if t > w("m10", "two") - 0.05: hi_b.add(1)
                if t > w("m10", "three") - 0.05: hi_t.add(2)
                if t > w("m10", "six") - 0.05: hi_b.add(5)
                log_rule_scale(c, SR_X0, yt, SR_L, ua, h=h, labels_at_top=True, hi=hi_t, offset=off)
                log_rule_scale(c, SR_X0, yb, SR_L, ua, h=h, labels_at_top=False, hi=hi_b)
                # Pleat pushes the top rule
                if t > S("m10") - 0.4:
                    pa = ra * clamp((t - S("m10") + 0.4) / 0.4)
                    pxp = SR_X0 + off - 20
                    vel = math.cos(math.pi * clamp((t - w("m10", "one")) / 1.2)) if 0 < t - w("m10", "one") < 1.2 else 0.0
                    if 0.02 < sl < 0.98: vel = 1.0
                    draw_pleat(c, dict(x=pxp, y=yt, scale=0.72, face=1, seed=0.7, look=(6, -2), lean=-14 * vel,
                                       hand_l=(pxp - 60, yt - 150) if abs(vel) > 0.2 else None, hand_r=(pxp + 70, yt - 160) if abs(vel) > 0.2 else None,
                                       mouth="o" if abs(vel) > 0.2 else "smile"), t, pa)
                eyebrow(c, "add lengths  →  multiply numbers", 960, 930, ra * clamp((t - w("m10", "adding")) / 0.3), size=26, rgb=TEAL)
                # read: the hairline through C's 3 lands on D's 6
                if t > w("m10", "read") - 0.15:
                    xc = SR_X0 + math.log10(6) * SR_L
                    pr = clamp((t - w("m10", "read") + 0.15) / 0.35)
                    c.drawLine(xc, yt - 30, xc, lerp(yt - 30, yb + h + 30, pr), paint(VERM, ra, stroke=3))
                # the two lengths, added
                yb2 = yb + h + 60
                if t > w("m10", "slide", 1):
                    x2 = SR_X0 + math.log10(2) * SR_L
                    pr = clamp((t - w("m10", "slide", 1)) / 0.5)
                    c.drawRect(skia.Rect.MakeLTRB(SR_X0, yb2, lerp(SR_X0, x2, pr), yb2 + 18), paint(TEAL, ra * 0.85))
                    text(c, "log 2", (SR_X0 + x2) / 2, yb2 + 60, "ch_b", 36, TEAL, ra * pr, "c")
                if t > w("m10", "read") - 0.1:
                    x2 = SR_X0 + math.log10(2) * SR_L; x6 = SR_X0 + math.log10(6) * SR_L
                    pr = clamp((t - w("m10", "read") + 0.1) / 0.5)
                    c.drawRect(skia.Rect.MakeLTRB(x2 + 4, yb2, lerp(x2 + 4, x6, pr), yb2 + 18), paint(mix(TEAL, INK, 0.35), ra * 0.85))
                    text(c, "log 3", (x2 + x6) / 2, yb2 + 60, "ch_b", 36, mix(TEAL, INK, 0.35), ra * pr, "c")
                if t > w("m10", "six") - 0.05:
                    rich(c, [("2 × 3 = ", "ch_b", 80, INK), ("6", "ch_b", 80, VERM)], 1380, yb2 + 80, ra * clamp((t - w("m10", "six") + 0.05) / 0.25))
            # m11: into the pocket for three centuries; Apollo
            qa = p4 * clamp((t - (w("m11", "slide") - 0.2)) / 0.4)
            if qa > 0.01:
                shrink = in_out_cubic(clamp((t - (w("m11", "slide") - 0.2)) / 0.7))
                shirt_pocket(c, 760, 640, qa * shrink)
                eyebrow(c, "engineers' pockets", 760, 470, qa * clamp((t - w("m11", "engineers")) / 0.3), size=26)
                dive = in_out_cubic(clamp((t - w("m11", "pockets") + 0.4) / 0.7))
                c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, lerp(2000, 560, dive)))
                mini_rule(c, lerp(960, 760, shrink), lerp(520, 400, shrink) + 240 * dive, lerp(1320, 340, shrink), qa, ang=lerp(0, -8, shrink) + 98 * dive)
                c.restore()
                if t > w("m11", "three") - 0.1:
                    eyebrow(c, "1622  →  1970s", 760, 860, qa * clamp((t - w("m11", "three") + 0.1) / 0.3), size=28, rgb=INK)
                    text(c, "about three centuries", 760, 920, "ch_i", 40, INK, qa * clamp((t - w("m11", "centuries")) / 0.3), "c")
                ap = qa * clamp((t - w("m11", "flew") + 0.3) / 0.4)
                if ap > 0.01:
                    for k in range(14):
                        sx = 1250 + (k * 137) % 520; sy = 220 + (k * 89) % 420
                        c.drawCircle(sx, sy, 2.2, paint(INK, ap * 0.5))
                    capsule(c, 1440, 460 + 8 * math.sin(t * 1.2), ap, 2.1)
                    mini_rule(c, 1660, 300 + 10 * math.sin(t * 1.7), 190, ap, ang=-20 + 8 * math.sin(t))
                    stamp_text(c, "Apollo", 1440, 720, "ch_b", 64, VERM, t, w("m11", "apollo"), ap)
