"""CH4 (4:08-5:20): scales that count. Four stations along one long desk, joined by camera pans: earthquakes
(seismograph swing x10, energy x32, M7 = 1,024 x M5), sound (a trillion folded into 120 dB), acidity (lemon at
pH 2, water at 7, x100,000), and the senses (one candle to two, a hundred to a hundred and one; octaves).
Original staging."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit

FL = 1000.0
PAN4 = 1.0


def block_grid(c, x, y_base, cols, rows, u, t, t0, dur, a, rgb=PAPER, unit=14.0, order="row"):
    """a grid of paper blocks popping in over dur from t0 (bottom-left origin)."""
    n = cols * rows
    for i in range(n):
        r, k = divmod(i, cols)
        ti = t0 + dur * i / max(1, n)
        if t < ti: break
        bx, by = x + k * unit, y_base - (r + 1) * unit
        c.drawRect(skia.Rect.MakeXYWH(bx, by, unit - 1.5, unit - 1.5), paint(rgb, a))
        c.drawRect(skia.Rect.MakeXYWH(bx, by, unit - 1.5, unit - 1.5), paint(INK, a * 0.7, stroke=1.0))


def quake_trace(c, x0, x1, yc, amp, p, a, seed=0, rgb=INK):
    """a seismogram drawn left to right up to progress p."""
    if p <= 0 or a <= 0.01: return
    path = skia.Path()
    n = 260
    for i in range(int(n * clamp(p)) + 1):
        u = i / n
        env = math.exp(-((u - 0.42) / 0.12) ** 2) + 0.35 * math.exp(-((u - 0.6) / 0.15) ** 2)
        y = yc - amp * env * (0.7 * math.sin(2 * math.pi * 38 * u + seed) + 0.3 * math.sin(2 * math.pi * 61 * u + 2 * seed)) \
            - 1.2 * math.sin(2 * math.pi * 7 * u + seed)
        x = lerp(x0, x1, u)
        if i == 0: path.moveTo(x, y)
        else: path.lineTo(x, y)
        last = (x, y)
    c.drawPath(path, paint(rgb, a, stroke=2.2))
    if p < 1:                                             # the pen
        c.drawCircle(last[0], last[1], 6, paint(VERM, a))


def speaker(c, x, y, a, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    box = rrect(-80, -110, 160, 220, 14)
    paper_shape(c, box, PAPER, a, 0.3); c.drawPath(box, paint(INK, a, stroke=2.6))
    for r, yy in ((52, 30), (20, -62)):
        cp = skia.Path(); cp.addCircle(0, yy, r)
        c.drawPath(cp, paint(PAPER_SHADE, a)); c.drawPath(cp, paint(INK, a, stroke=2.2))
        c.drawCircle(0, yy, r * 0.35, paint(INK, a * 0.6, stroke=1.6))
    c.restore()


def lemon(c, x, y, a, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-70, -48, 70, 48))
    tip = skia.Path(); tip.addOval(skia.Rect.MakeLTRB(60, -12, 86, 12)); tip2 = skia.Path(); tip2.addOval(skia.Rect.MakeLTRB(-86, -12, -60, 12))
    for q in (tip, tip2, p):
        paper_shape(c, q, hx("#F2D65C"), a, 0.25, edge=False); c.drawPath(q, paint(INK, a, stroke=2.2))
    c.drawLine(-30, -20, 20, -30, paint(WHITE, a * 0.7, stroke=4))
    c.restore()


def glass(c, x, y_base, a, s=1.0):
    c.save(); c.translate(x, y_base); c.scale(s, s)
    g = skia.Path(); g.moveTo(-50, -150); g.lineTo(50, -150); g.lineTo(40, 0); g.lineTo(-40, 0); g.close()
    w_ = skia.Path(); w_.moveTo(-46, -100); w_.lineTo(46, -100); w_.lineTo(40, 0); w_.lineTo(-40, 0); w_.close()
    c.drawPath(g, paint(SHEET, a * 0.8)); c.drawPath(w_, paint(hx("#CFE3E6"), a)); c.drawPath(g, paint(INK, a, stroke=2.4))
    c.restore()


def candle_small(c, x, base, t, a, s=1.0, seed=0.0, lit=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    body = rrect(-12, -70, 24, 70, 3)
    c.drawPath(body, paint(SHEET, a)); c.drawPath(body, paint(INK, a, stroke=1.8))
    if lit > 0.01:
        fl = 1 + 0.12 * math.sin(t * 13 + seed) + 0.06 * math.sin(t * 29 + 2 * seed)
        p = skia.Path(); p.moveTo(0, -78 - 26 * fl); p.quadTo(10, -84, 0, -74); p.quadTo(-10, -84, 0, -78 - 26 * fl)
        c.drawPath(p, paint(hx("#F2A93B"), a * lit)); c.drawPath(p, paint(INK, a * lit * 0.6, stroke=1.2))
    c.restore()


def ph_tape(c, x0, y, L, a, hi=None, u=1.0):
    if a <= 0.01 or u <= 0: return
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 50, y - 200, x0 - 30 + (L + 80) * u, y + 300))
    r = rrect(x0 - 30, y, L + 60, 96, 6)
    shadow(c, r, 0.15 * a, 2, 4, 5)
    sh = skia.GradientShader.MakeLinear([(x0, y), (x0 + L, y)], [sk(mix(VERM, PAPER, 0.45), a), sk(mix(hx("#F2D65C"), PAPER, 0.4), a),
                                                                    sk(SHEET, a), sk(mix(TEAL, PAPER, 0.45), a)], [0.0, 0.3, 0.5, 1.0])
    c.drawPath(r, skia.Paint(AntiAlias=True, Shader=sh)); c.drawPath(r, paint(INK, a * 0.6, stroke=1.6))
    for k in range(15):
        xx = x0 + k * L / 14
        col = VERM if (hi and k in hi) else INK
        c.drawLine(xx, y + 3, xx, y + 18, paint(INK, a * 0.5, stroke=1.4)); c.drawLine(xx, y + 78, xx, y + 93, paint(INK, a * 0.5, stroke=1.4))
        text(c, str(k), xx, y + 62, "ch_b", 40, col, a, "c")
    c.restore()


def keyboard(c, x0, y, n_white, kw, a, lit=None):
    """a paper piano: n_white keys from C. lit: {white index: glow 0..1}."""
    kh = 210
    for i in range(n_white):
        r = skia.Rect.MakeXYWH(x0 + i * kw, y, kw - 2, kh)
        g = lit.get(i, 0.0) if lit else 0.0
        c.drawRect(r, paint(mix(SHEET, mix(TEAL, PAPER, 0.4), g), a)); c.drawRect(r, paint(INK, a * 0.8, stroke=1.6))
    for i in range(n_white):
        if i % 7 in (2, 6): continue                      # no black key after E and B
        r = skia.Rect.MakeXYWH(x0 + (i + 1) * kw - kw * 0.3, y, kw * 0.6, kh * 0.6)
        c.drawRect(r, paint(INK, a * 0.92))


class Ch4Mixin:
    def ch4_cam(self, t):
        turns = [S("s4") - 0.6, S("s6") - 0.6, S("s7") - 0.6]
        return sum(W * in_out_cubic((t - tt) / PAN4) for tt in turns)

    def draw_CH4(self, ctx, t):
        c = ctx.c
        if t < S("s1") - 1.2: return
        cam = self.ch4_cam(t)
        for k, fn in enumerate((self.ch4_quakes, self.ch4_sound, self.ch4_acid, self.ch4_senses)):
            off = k * W - cam
            if abs(off) >= W: continue
            c.save(); c.translate(off, 0); fn(c, t); c.restore()

    # ---------------------------------------------------------------- station 1: earthquakes
    def ch4_quakes(self, c, t):
        w = wt
        tag(c, "scales that count", 960, -320 * smooth((t - (S("s2") - 0.5)) / 0.4), t, S("s1") - 0.45, length=46, size=26)
        if t > S("s2") - 0.2:
            tag(c, "earthquakes", 960, 0, t, S("s2") - 0.1, length=46, size=26, rgb=VERM)
        # s1: tiny to gigantic (Pleat's hands), counted in steps of ten
        s1a = window(t, S("s1") - 0.4, S("s2") + 0.3, 0.3, 0.5)
        if s1a > 0.01:
            c.drawLine(80, FL, 1840, FL, paint(INK, s1a * 0.6, stroke=2.4))
            px = 960.0
            tiny = window(t, w("s1", "tiny") - 0.15, w("s1", "gigantic") - 0.05, 0.15, 0.1)
            giant = clamp((t - w("s1", "gigantic") + 0.1) / 0.35) * (1 - clamp((t - w("s1", "counting")) / 0.4))
            pose = dict(x=px, y=FL, face=1, scale=1.15, seed=0.3, look=(2, -4), mouth="o" if giant > 0.5 else "smile", brow=giant)
            if tiny > 0.2: pose.update(hand_l=(px - 8, FL - 300), hand_r=(px + 20, FL - 300), look=(3, 2))
            if giant > 0.05:
                pose.update(hand_l=(px - 40 - 110 * giant, FL - 300 - 100 * giant), hand_r=(px + 40 + 110 * giant, FL - 300 - 100 * giant))
            draw_pleat(c, pose, t, s1a)
            text(c, "tiny", px + 130, FL - 330, "ch_i", 44, INK, s1a * tiny, "l")
            pencil_path(c, [(px + 124, FL - 340), (px + 60, FL - 330), (px + 14, FL - 314)], tiny, rgb=INK, w=2, a=s1a * tiny)
            if tiny > 0.2: c.drawCircle(px + 6, FL - 312, 3, paint(VERM, s1a * tiny))
            text(c, "gigantic", px, FL - 520, "ch_i", 64, INK, s1a * giant, "c")
            x0, step, y = 260.0, 1400.0 / 12, 330.0
            u = out_cubic(clamp((t - w("s1", "counting") + 0.2) / 0.6))
            if u > 0.001: crease_ruler(c, x0 - 40, y, 1400 + 80, [(40 + k * step, "", "") for k in range(13)], u, s1a, h=84, inside=True)
            for k in range(12):
                tk = w("s1", "steps") + 0.06 * k
                text(c, "×10", x0 + (k + 0.5) * step, y + 54, "ch_b", 32, TEAL, s1a * u * clamp((t - tk) / 0.12), "c")
                count_token(c, k + 1, x0 + (k + 1) * step, y + 130, t, tk, s1a, r=22)
            if t > w("s1", "ten") - 0.05:
                stamp_text(c, "steps of ten", 960, y - 60, "ch_b", 60, TEAL, t, w("s1", "ten"), s1a)
        # s2: the seismograph: one step up = x10 swing
        sg = window(t, S("s2") - 0.2, S("s3") + 0.6, 0.3, 0.6)
        if sg > 0.01:
            card(c, 140, 230, 980, 520, sg, lift=0.3, r=10, fill=SHEET)
            for k in range(11):
                c.drawLine(160, 260 + k * 46, 1100, 260 + k * 46, paint(hx("#B9CFE0"), sg * 0.45, stroke=1))
            eyebrow(c, "seismograph", 630, 212, sg, size=24)
            t5, t6 = w("s2", "magnitude") - 0.1, w("s2", "ten") - 0.1
            text(c, "M5", 200, 380, "ch_b", 44, INK, sg * clamp((t - t5) / 0.3))
            text(c, "M6", 200, 610, "ch_b", 44, INK, sg * clamp((t - t6) / 0.3))
            quake_trace(c, 290, 1080, 365, 9, clamp((t - t5) / 1.1), sg, seed=1)
            quake_trace(c, 290, 1080, 595, 90, clamp((t - t6) / 1.1), sg, seed=2)
            if t > w("s2", "swing") - 0.1:
                pr = clamp((t - w("s2", "swing") + 0.1) / 0.4)
                xb = 1110
                c.drawLine(xb - 30, 595 - 92, xb - 30, lerp(595 - 92, 595 + 92, pr), paint(VERM, sg, stroke=3))
                c.drawLine(xb - 40, 595 - 92, xb - 20, 595 - 92, paint(VERM, sg * pr, stroke=3)); c.drawLine(xb - 40, 595 + 92, xb - 20, 595 + 92, paint(VERM, sg * pr, stroke=3))
                c.drawLine(xb - 30, 365 - 10, xb - 30, 365 + 10, paint(VERM, sg * pr, stroke=3))
                stamp_text(c, "×10 swing", xb + 4, 500, "ch_b", 44, VERM, t, w("s2", "swing") + 0.2, sg, align="l")
        # s2-s3: energy blocks
        en = window(t, w("s2", "thirty-two") - 0.3, S("s4") - 0.2, 0.3, 0.4)
        if en > 0.01:
            mv = in_out_cubic(clamp((t - (S("s3") - 0.1)) / 0.8))
            unit = lerp(26.0, 14.0, mv)
            yb = lerp(720.0, 840.0, mv)
            x5, x6 = lerp(1290, 260, mv), lerp(1420, 400, mv)
            block_grid(c, x5, yb, 1, 1, 1, t, w("s2", "thirty-two") - 0.25, 0.1, en, unit=unit)
            block_grid(c, x6, yb, 4, 8, 1, t, w("s2", "thirty-two"), 0.6, en, unit=unit)
            text(c, "M5", x5 + unit / 2, yb + 50, "ch_b", 36, INK, en, "c")
            text(c, "M6", x6 + 2 * unit, yb + 50, "ch_b", 36, INK, en, "c")
            eyebrow(c, "energy", lerp(1500, 260, mv), lerp(400, 500, mv), en * (1 - mv), size=24, align="l")
            if t > w("s2", "energy") - 0.1:
                stamp_text(c, "×32 energy", lerp(1580, 560, mv) + 0 * mv, lerp(480, 560, mv), "ch_b", 48, VERM, t, w("s2", "energy"), en * (1 - mv), align="l")
            # s3: M7 is 32 x M6 = 1,024 x M5
            if t > w("s3", "seven") - 0.1:
                x7 = 720.0
                text(c, "M7", x7 + 16 * unit, yb + 50, "ch_b", 36, INK, en * clamp((t - w("s3", "seven") + 0.1) / 0.3), "c")
                c.drawPath(rrect(x7, yb - 32 * unit, 32 * unit, 32 * unit, 2), paint(INK, en * 0.35 * clamp((t - w("s3", "seven")) / 0.3), stroke=1.6))
                ts = w("s3", "thirty-two") - 0.1
                for g in range(32):                                  # 32 copies of the M6 block (4 x 8 each)
                    gc, gr = g % 8, g // 8
                    tg = ts + 0.025 * g
                    if t < tg: break
                    gu = out_back(clamp((t - tg) / 0.2))
                    block_grid(c, x7 + gc * 4 * unit, yb - gr * 8 * unit * gu, 4, 8, 1, t, tg - 1, 0.0, en, unit=unit)
                if t > w("s3", "bit") - 0.1:
                    al = en * clamp((t - w("s3", "bit") + 0.1) / 0.3) * (1 - smooth((t - w("s3", "it") - 0.5) / 0.4))
                    text(c, "a bit stronger?", 1420, 420, "ch_i", 46, INK, al, "c")
                    if t > w("s3", "six") - 0.05:
                        c.drawLine(1260, 404, lerp(1260, 1580, clamp((t - w("s3", "six") + 0.05) / 0.25)), 404, paint(VERM, al, stroke=5))
                if t > ts:
                    pencil_path(c, [(x6 + 4 * unit + 10, yb - 8 * unit - 10), (x7 - 40, yb - 34 * unit), (x7 + 60, yb - 32 * unit - 20)],
                                clamp((t - ts) / 0.5), rgb=VERM, w=3.5, arrow=True, a=en)
                    text(c, "×32", (x6 + x7) / 2 + 40, yb - 34 * unit - 20, "ch_b", 52, VERM, en * clamp((t - ts - 0.3) / 0.3), "c")
                if t > w("s3", "thousand") - 0.1:
                    al = en * clamp((t - w("s3", "thousand") + 0.1) / 0.3)
                    rich(c, [("1,024 ", "ch_b", 56, VERM), ("≈", "stx_r", 60, INK), (" 1,000 × M5", "ch_b", 56, INK)], x7 + 32 * unit + 60, yb - 16 * unit, al)
            bit_a = en * clamp((t - (S("s3") + 0.3)) / 0.4)
            if bit_a > 0.01:
                big = t > w("s3", "thirty-two")
                draw_bit(c, dict(x=1640, y=FL, face=-1, scale=1.2, look=(-8, -8), mouth="o" if big else "smile", brow=1.0 if big else 0.0,
                                 hand_l=(1580, FL - 180) if big else None, hand_r=(1700, FL - 180) if big else None), t, bit_a)
                c.drawLine(80, FL, 1840, FL, paint(INK, bit_a * 0.6, stroke=2.4))

    # ---------------------------------------------------------------- station 2: sound and decibels
    def ch4_sound(self, c, t):
        w = wt
        if t < S("s4") - 1.5: return
        tag(c, "sound", 960, -320 * smooth((t - (w("s5", "count") - 0.4)) / 0.4), t, S("s4") - 0.2, length=46, size=26, rgb=VERM)
        sa = window(t, S("s4") - 1.5, S("s5") + 0.4, 0.2, 0.5)
        if sa > 0.01:
            speaker(c, 260, 560, sa, 1.1)
            quiet = window(t, w("s4", "quietest") - 0.1, w("s4", "loudest") - 0.1, 0.2, 0.2)
            loud = clamp((t - w("s4", "loudest") + 0.1) / 0.3)
            for k in range(4):                                       # sound rings
                ph = ((t * 1.4 + k / 4.0) % 1.0)
                r = 60 + 220 * ph
                amp = quiet * 0.35 + loud * 1.0
                if amp > 0.01:
                    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(330 - r, 560 - r, 330 + r, 560 + r), -40, 80)
                    c.drawPath(arc, paint(INK, sa * amp * (1 - ph), stroke=2 + 5 * loud))
            yq, yl = 400.0, 640.0
            qa = sa * clamp((t - w("s4", "quietest") + 0.1) / 0.3)
            text(c, "quietest you can hear", 640, yq - 30, "ch_i", 42, INK, qa)
            c.drawRect(skia.Rect.MakeXYWH(640, yq, 4, 40), paint(VERM, qa))
            la = sa * clamp((t - w("s4", "loudest") + 0.1) / 0.3)
            text(c, "loudest you can bear", 640, yl - 30, "ch_i", 42, INK, la)
            grow = in_cubic(clamp((t - w("s4", "loudest")) / 1.6))
            c.drawRect(skia.Rect.MakeLTRB(640, yl, 640 + 1500 * grow, yl + 40), paint(VERM, la))
            if t > w("s4", "trillion") - 0.1:
                stamp_text(c, "× 1,000,000,000,000", 1150, 820, "ch_b", 66, VERM, t, w("s4", "trillion"), sa, shadow_a=0.2)
        da = window(t, S("s5") - 0.2, S("s6") + 0.2, 0.35, 0.5)
        if da > 0.01:
            x0, step, y = 260.0, 1400.0 / 12, 620.0
            u = out_cubic(clamp((t - S("s5") + 0.1) / 0.8))
            crease_ruler(c, x0 - 50, y, 1400 + 100, [(50 + k * step, str(10 * k), "") for k in range(13)], u, da, h=86, top_size=34, inside=True)
            eyebrow(c, "decibels", x0 - 40, y - 28, da * u, size=26, align="l", rgb=TEAL)
            for k in range(12):
                tk = w("s5", "every") + 0.1 * k
                text(c, "×10", x0 + (k + 0.5) * step, y + 130, "ch_b", 30, TEAL, da * clamp((t - tk) / 0.15), "c")
                count_token(c, k + 1, x0 + (k + 0.5) * step, y + 190, t, w("s5", "fits") + 0.06 * k, da, r=21)
            for k, (db, lab) in enumerate(((10, "breathing"), (30, "whisper"), (60, "talking"), (110, "concert"))):
                tag(c, lab, x0 + db / 10 * step, 0, t, w("s5", "count") + 0.18 * k, length=330 + 60 * (k % 2), size=26, a=da)
            if t > w("s5", "trillion") - 0.1:
                pr = clamp((t - w("s5", "trillion") + 0.1) / 0.6)
                c.drawLine(x0, y + 250, lerp(x0, x0 + 12 * step, pr), y + 250, paint(VERM, da, stroke=4))
                for xx in (x0, x0 + 12 * step):
                    c.drawLine(xx, y + 236, xx, y + 264, paint(VERM, da * pr, stroke=4))
                rich(c, [("a trillion  =  ", "ch_b", 46, VERM), ("120 dB", "ch_b", 46, INK)], 960, y + 320, da * clamp((t - w("s5", "hundred")) / 0.3), align="c")

    # ---------------------------------------------------------------- station 3: acidity
    def ch4_acid(self, c, t):
        w = wt
        if t < S("s6") - 1.5: return
        tag(c, "acidity", 960, 0, t, S("s6") - 0.2, length=46, size=26, rgb=VERM)
        aa = window(t, S("s6") - 1.5, S("s7") + 0.2, 0.2, 0.5)
        if aa <= 0.01: return
        x0, L, y = 240.0, 1440.0, 600.0
        X = lambda ph: x0 + ph * L / 14
        hi = set()
        if t > w("s6", "two") - 0.05: hi.add(2)
        if t > w("s6", "seven") - 0.05: hi.add(7)
        ph_tape(c, x0, y, L, aa, hi, out_cubic(clamp((t - S("s6") + 0.6) / 0.9)))
        eyebrow(c, "pH", x0 - 60, y + 58, aa, size=26, align="r")
        text(c, "acidic", X(0.5), y + 150, "ch_i", 36, VERM, aa * 0.8, "c")
        text(c, "neutral", X(7), y + 150, "ch_i", 36, INK, aa * 0.8, "c")
        text(c, "basic", X(13.5), y + 150, "ch_i", 36, TEAL, aa * 0.8, "c")
        # lemon over 2, drip
        lu = clamp((t - w("s6", "lemon") + 0.1) / 0.4)
        if lu > 0:
            squeeze = 1 - 0.15 * math.sin(math.pi * clamp((t - w("s6", "ph") + 0.3) / 0.5))
            c.save(); c.translate(X(2), 380); c.scale(1, squeeze); c.translate(-X(2), -380)
            lemon(c, X(2), 380 - 60 * (1 - out_back(lu)), aa * min(1, lu * 2), 1.2)
            c.restore()
            text(c, "lemon juice", X(2), 290, "ch_i", 40, INK, aa * clamp((t - w("s6", "juice")) / 0.3), "c")
            dp = clamp((t - w("s6", "ph") + 0.2) / 0.5)
            if 0 < dp < 1:
                dy = lerp(440, y - 10, dp * dp)
                d = skia.Path(); d.moveTo(X(2), dy - 16); d.quadTo(X(2) + 10, dy, X(2), dy + 6); d.quadTo(X(2) - 10, dy, X(2), dy - 16)
                c.drawPath(d, paint(hx("#F2D65C"), aa)); c.drawPath(d, paint(INK, aa, stroke=1.4))
        gu = clamp((t - w("s6", "water") + 0.1) / 0.4)
        if gu > 0:
            glass(c, X(7), y - 20 - 50 * (1 - out_back(gu)), aa * min(1, gu * 2), 1.0)
            text(c, "pure water", X(7), 390, "ch_i", 40, INK, aa * min(1, gu * 2), "c")
        # five steps apart: x10 each, x100,000
        if t > w("s6", "five") - 0.1:
            for k in range(5):
                tk = w("s6", "five") + 0.13 * k
                xx = X(2 + k + 0.5)
                text(c, "×10", xx, y + 220, "ch_b", 32, TEAL, aa * clamp((t - tk) / 0.15), "c")
                count_token(c, k + 1, xx, y + 270, t, tk, aa, r=21)
            if t > w("s6", "hundred") - 0.1:
                stamp_text(c, "× 100,000", X(4.5), y + 370, "ch_b", 72, VERM, t, w("s6", "hundred"), aa, shadow_a=0.2)
                rich(c, [("more hydrogen ions (H", "ch_i", 36, INK), ("+", "ch_b", 26, INK), (")", "ch_i", 36, INK)], X(4.5), y + 420,
                     aa * clamp((t - w("s6", "hydrogen")) / 0.3), align="c")
            pencil_path(c, [(X(2), y + 186), (X(4.5), y + 170), (X(7), y + 186)], clamp((t - w("s6", "apart")) / 0.4), rgb=VERM, w=3, a=aa)

    # ---------------------------------------------------------------- station 4: the senses
    def ch4_senses(self, c, t):
        w = wt
        if t < S("s7") - 1.5: return
        tag(c, "your senses", 960, -320 * smooth((t - (S("s8") + 0.3)) / 0.4), t, S("s7") - 0.2, length=46, size=26, rgb=VERM)
        ea = window(t, S("s7") - 1.5, S("n1") + 0.6, 0.2, 0.3)
        if ea <= 0.01: return
        c.drawLine(80, FL, 1840, FL, paint(INK, ea * 0.6, stroke=2.4))
        # the dark room (s8): one candle, two candles; then a hundred candles
        dark = smooth((t - w("s8", "dark")) / 0.6) * (1 - smooth((t - (w("s8", "add") - 0.2)) / 0.6))
        bright = smooth((t - (w("s8", "add") - 0.2)) / 0.6) * (1 - smooth((t - (S("s10") - 0.4)) / 0.5))
        c1 = window(t, w("s8", "candle") - 0.1, w("s8", "add") - 0.1, 0.3, 0.4)
        c2 = clamp((t - w("s8", "second") + 0.1) / 0.3) * c1
        if c1 > 0.01:
            candle_small(c, 900, 900, t, ea * c1, 1.6, 0.3)
            if c2 > 0.01: candle_small(c, 1010, 900, t, ea * c2, 1.6, 1.7)
        if bright > 0.01:
            for i in range(100):
                r, k = divmod(i, 20)
                candle_small(c, 560 + k * 46, 760 + r * 48, t, ea * bright * clamp((t - w("s8", "add") - 0.004 * i) / 0.2), 0.55, i * 0.37)
            ex = clamp((t - w("s8", "one", 1) + 0.05) / 0.3)
            if ex > 0: candle_small(c, 560 + 20 * 46 + 10, 760 + 4 * 48, t, ea * ex, 0.55, 3.3)
        # darkness layer with light holes
        if dark > 0.01:
            c.saveLayer(None, None)
            c.drawRect(skia.Rect.MakeWH(W, H), paint(SKY_TOP, ea * 0.88 * dark))
            rad = 230 * c1 + 100 * c2
            if rad > 1:
                for cx in ([900] + ([1010] if c2 > 0.01 else [])):
                    g = skia.GradientShader.MakeRadial((cx, 760), rad * (1.0 if c2 < 0.01 else 1.12), [sk(WHITE, 1.0), sk(WHITE, 0.0)])
                    p = skia.Paint(AntiAlias=True, Shader=g, BlendMode=skia.BlendMode.kDstOut)
                    c.drawCircle(cx, 760, rad * 1.2, p)
            c.restore()
        # Pleat watches
        notice = window(t, w("s8", "notice") - 0.3, w("s8", "add"), 0.15, 0.3)
        shrug = math.sin(math.pi * clamp((t - w("s8", "nothing") + 0.1) / 1.2))
        pose = dict(x=440, y=FL, face=1, scale=1.15, seed=0.6, look=(9, -2), mouth="o" if notice > 0.5 else "smile", brow=notice)
        if window(t, w("s7", "senses") - 0.1, w("s7", "way") + 0.3, 0.2, 0.3) > 0.3: pose.update(hand_r=(480, FL - 390), look=(4, -6))
        if shrug > 0.05: pose.update(hand_l=(330, FL - 260 - 30 * shrug), hand_r=(560, FL - 260 - 30 * shrug), mouth="flat")
        if t > S("s10") - 0.2: pose.update(hand_r=(440 + 30, FL - 330) if t < w("s10", "octave") + 2 else None, look=(8, -4))
        draw_pleat(c, pose, t, ea)
        # labels in the dark: 1 -> 2 is x2
        if t > w("s8", "doubles") - 0.1 and dark > 0.01:
            al = ea * dark * clamp((t - w("s8", "doubles") + 0.1) / 0.3)
            rich(c, [("1  ", "ch_b", 64, WHITE), ("→", "stx_r", 68, WHITE), ("  2", "ch_b", 64, WHITE), ("    ×2", "ch_b", 64, hx("#F6C453"))], 955, 520, al, align="c")
        # s9: ratios, not differences
        ra = window(t, w("s8", "one", 1) + 0.2, S("s10") - 0.1, 0.3, 0.4)
        if ra > 0.01:
            for k, (lab, diff, ratio, big) in enumerate((("1  →  2", "+1", "×2", True), ("100  →  101", "+1", "×1.01", False))):
                cx = 760 + k * 620
                card(c, cx - 250, 170, 500, 330, ra if k == 1 or t > S("s9") - 0.3 else 0.0, lift=0.3, r=12, fill=SHEET)
                if k == 0 and t < S("s9") - 0.3: continue
                text(c, lab, cx, 250, "ch_b", 60, INK, ra, "c")
                text(c, diff, cx, 340, "ch_b", 54, INK, ra, "c")
                text(c, ratio, cx, 440, "ch_b", 74 if big else 54, VERM if big else dim(INK, 0.6), ra, "c")
                if t > w("s9", "ratios") - 0.05:
                    pencil_ellipse(c, cx, 420, 120, 46, clamp((t - w("s9", "ratios") + 0.05) / 0.35), seed=30 + k, a=ra)
                if t > w("s9", "differences") - 0.05:
                    c.drawLine(cx - 60, 322, lerp(cx - 60, cx + 60, clamp((t - w("s9", "differences") + 0.05) / 0.25)), 322, paint(VERM, ra, stroke=5))
            eyebrow(c, "you notice ratios, not differences", 1070, 140, ra * clamp((t - S("s9")) / 0.3), size=26, rgb=VERM)
        # s10: pitch: octaves double the frequency, yet sound like equal steps
        pa = window(t, S("s10") - 0.3, S("n1") + 0.6, 0.35, 0.3)
        if pa > 0.01:
            kx, kw, ky = 640.0, 52.0, 760.0
            notes = [(0, w("s10", "octave"), "131 Hz"), (7, w("s10", "doubles"), "262 Hz"), (14, w("s10", "frequency"), "523 Hz")]
            lit = {}
            for idx, tn, lab in notes:
                lit[idx] = math.exp(-max(0.0, t - tn) * 1.5) if t > tn else 0.0
            keyboard(c, kx, ky, 21, kw, pa, lit)
            for idx, nm in ((0, "C3"), (7, "C4"), (14, "C5")):
                text(c, nm, kx + idx * kw + kw / 2, ky + 250, "pc_sb", 28, INK, pa * 0.9, "c")
            # linear frequency line: the gaps double
            fx0, fy = 640.0, 330.0
            FX = lambda f: fx0 + f * 1.9
            c.drawLine(fx0, fy, FX(560), fy, paint(INK, pa * 0.8, stroke=2.5))
            eyebrow(c, "frequency", fx0 - 30, fy + 8, pa, size=20, align="r")
            for k, (idx, tn, lab) in enumerate(notes):
                f = 130.8 * 2 ** k
                al = pa * clamp((t - tn) / 0.2)
                c.drawLine(FX(f), fy - 16, FX(f), fy + 16, paint(VERM, al, stroke=3))
                text(c, lab, FX(f), fy - 30, "ch_b", 34, VERM, al, "c")
                pencil_path(c, [(kx + idx * kw + kw / 2, ky - 10), (FX(f), fy + 24)], clamp((t - tn) / 0.3), rgb=VERM, w=2,
                            a=al * 0.6 * (1 - smooth((t - w("s10", "same") + 0.4) / 0.3)))
                if k > 0:
                    text(c, "×2", (FX(f) + FX(f / 2)) / 2, fy + 58, "ch_b", 34, TEAL, al, "c")
            # equal steps on the crease ruler
            if t > w("s10", "same") - 0.2:
                su = out_cubic(clamp((t - w("s10", "same") + 0.2) / 0.5))
                crease_ruler(c, kx - 20, 520, 14 * kw + 40, [(20, "C3", ""), (20 + 7 * kw, "C4", ""), (20 + 14 * kw, "C5", "")], su, pa, h=70, top_size=30, inside=True)
                for k in range(2):
                    text(c, "same step", kx + (3.5 + 7 * k) * kw, 630, "ch_i", 34, TEAL, pa * su, "c")
