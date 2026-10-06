"""CH2 (2:02-3:02): count the zeros. Powers of ten whose logs are their zero counts; a log tape where every other
number lands in between; digits minus one; the sheet and the Moon on an ordinary scale and on a log scale; the Moon
in your head (ten folds ~ three zeros); change of base. Original staging."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit
from sc_hook import draw_moon, draw_tower, draw_plane, draw_station

FL = 1000.0
MOON_FOLDS = math.log2(3.844e8 / 1e-4)            # 41.81
MOON_ZEROS = math.log10(3.844e8 / 1e-4)           # 12.585
TEN_DIGIT = "4,815,162,342"
TEN_LOG = math.log10(4815162342)                  # 9.683


def zeros_number(c, s, x, y, size, t, t_hi, a=1.0, align="r", key="ch_b"):
    """a power of ten whose zeros turn vermilion one by one from t_hi (with a small hop)."""
    if a <= 0.01: return 0.0
    wtot = typo.width(s, key, size)
    x0 = x if align == "l" else x - wtot / 2 if align == "c" else x - wtot
    cx = x0; k = 0
    for ch in s:
        cw = typo.width(ch, key, size)
        rgb = INK; dy = 0.0
        if ch == "0" and t_hi is not None:
            u = clamp((t - t_hi - 0.07 * k) / 0.18)
            rgb = mix(INK, VERM, u); dy = -10 * math.sin(math.pi * u)
            k += 1
        text(c, ch, cx, y + dy, key, size, rgb, a)
        cx += cw
    return wtot


def thought_bubble(c, cx, cy, rx, ry, tail_to, p, a=1.0):
    """paper thought bubble that inflates with p (0..1); small puffs trail to tail_to (a head)."""
    if p <= 0.01 or a <= 0.01: return
    s = out_back(clamp(p), 1.4)
    hx_, hy_ = tail_to
    for k, r in enumerate((14, 22, 32)):
        u = (k + 1) / 4.0
        px, py = lerp(hx_, cx - rx * 0.75, u), lerp(hy_, cy + ry * 0.7, u)
        pp = skia.Path(); pp.addCircle(px, py, r * s)
        paper_shape(c, pp, SHEET, a * clamp(p * 3 - k * 0.4), 0.2)
    path = skia.Path()
    n = 14
    for i in range(n):                                   # scalloped outline
        th = 2 * math.pi * i / n
        path.addCircle(cx + rx * 0.86 * math.cos(th) * s, cy + ry * 0.84 * math.sin(th) * s, (rx + ry) * 0.17 * s)
    path.addOval(skia.Rect.MakeLTRB(cx - rx * 0.9 * s, cy - ry * 0.88 * s, cx + rx * 0.9 * s, cy + ry * 0.88 * s))
    path.setFillType(skia.PathFillType.kWinding)
    shadow(c, path, 0.16 * a, 3, 6, 8)
    c.drawPath(path, paint(SHEET, a))
    op = skia.Op(path, path, skia.PathOp.kUnion_PathOp) or path
    c.drawPath(op, paint(INK, a * 0.75, stroke=2.4))


def dog_ear(c, u, a=1.0):
    """the page's bottom-right corner curls up (u 0..1)."""
    if u <= 0.01: return
    d = 190 * out_back(u, 1.3)
    tri = skia.Path(); tri.moveTo(W, H - d); tri.lineTo(W - d, H); tri.lineTo(W, H); tri.close()
    c.drawPath(tri, paint(hx("#B5A992"), a))
    flap = skia.Path(); flap.moveTo(W, H - d); flap.lineTo(W - d, H); flap.lineTo(W - d, H - d); flap.close()
    shadow(c, flap, 0.25 * a, -4, -4, 8)
    sh = skia.GradientShader.MakeLinear([(W - d, H - d), (W - d / 2, H - d / 2)], [sk(PAPER_SHADE, a), sk(SHEET, a)])
    c.drawPath(flap, skia.Paint(AntiAlias=True, Shader=sh))
    c.drawPath(flap, paint(INK, a * 0.6, stroke=1.6))


def minor_ticks(c, x0, step, y, h, decades, a):
    for d in range(decades):
        for m in range(2, 10):
            xx = x0 + (d + math.log10(m)) * step
            c.drawLine(xx, y + h - 3, xx, y + h - (14 if m == 5 else 9), paint(INK, a * 0.45, stroke=1.3))


class Ch2Mixin:
    def draw_CH2(self, ctx, t):
        c = ctx.c
        if t < S("d1") - 1.2: return
        w = wt
        tag(c, "base ten", 960, -320 * smooth((t - (S("d3") - 0.5)) / 0.5), t, S("d1") - 0.45, length=46, size=26, rgb=TEAL)
        # ================= phase 1: powers of ten; the log counts the zeros (122.6-133.6)
        p1 = window(t, S("d1") - 1.2, S("d3") + 0.4, 0.2, 0.5)
        rows_y = [300, 440, 580, 720]
        nums = ["10", "100", "1000", "10000"]
        t_num = [w("d2", "ten"), w("d2", "hundred"), w("d2", "thousand"), w("d2", "ten", 1)]
        t_log = [w("d2", "one"), w("d2", "two"), w("d2", "three"), w("d2", "four")]
        if p1 > 0.01:
            # Pleat introduces the column
            px = 300.0
            pt = None
            for k in range(4):
                if t_num[k] - 0.1 <= t < t_num[k] + 0.5: pt = (840, rows_y[k] - 40)
                if t_log[k] - 0.1 <= t < t_log[k] + 0.4: pt = (1120, rows_y[k] - 40)
            pose = dict(x=px, y=FL, face=1, seed=0.4, look=(8, -6), mouth="smile")
            card10 = window(t, w("d1", "ten") - 0.15, C("tens") - 0.1, 0.25, 0.3)
            if card10 > 0.01: pose.update(hand_r=(px + 70, FL - 380), look=(6, -10), lean=-4 if t > w("d1", "easy") else 0.0)
            if pt: pose.update(hand_r=pt, look=(9, -8))
            if w("d2", "log", 0) - 0.1 < t < w("d2", "zeros") + 0.6: pose.update(mouth="o", brow=0.8)
            draw_pleat(c, pose, t, p1)
            if card10 > 0.01:
                u = clamp((t - w("d1", "ten") + 0.15) / 0.35)
                c.save(); c.translate(px + 70, FL - 460); c.rotate(-6 + 4 * math.sin(t * 2.2)); c.scale(lerp(0.5, 1.0, out_back(u)), lerp(0.5, 1.0, out_back(u)))
                card(c, -90, -70, 180, 120, p1 * card10, lift=0.3, r=12, fill=SHEET)
                text(c, "×10", 0, 14, "ch_b", 76, TEAL, p1 * card10, "c")
                c.restore()
                eyebrow(c, "almost too easy", px + 70, FL - 560, p1 * card10 * clamp((t - w("d1", "easy")) / 0.3), size=22)
            t_z = w("d2", "counts") - 0.1
            for k in range(4):
                if t < t_num[k] - 0.05: continue
                u = clamp((t - t_num[k] + 0.05) / 0.3)
                c.save(); c.translate(980 - 40 * (1 - out_back(u)), 0)
                zeros_number(c, nums[k], 0, rows_y[k], 96, t, t_z + 0.25 * k, p1 * min(1.0, u * 2), align="r")
                c.restore()
                al = p1 * clamp((t - t_log[k] + 0.25) / 0.25)
                pencil_path(c, [(1030, rows_y[k] - 30), (1090, rows_y[k] - 42), (1150, rows_y[k] - 30)], clamp((t - t_log[k] + 0.3) / 0.25),
                            rgb=INK, w=3.0, arrow=True, a=p1)
                eyebrow(c, "log", 1090, rows_y[k] - 58, al, size=18)
                stamp_text(c, str(k + 1), 1230, rows_y[k], "ch_b", 96, VERM, t, t_log[k], p1)
            eyebrow(c, "log", 1230, 200, p1 * clamp((t - w("d2", "logs")) / 0.3), size=26, rgb=VERM)
            if t > t_z:
                eyebrow(c, "the log counts the zeros", 1000, 840, p1 * clamp((t - t_z) / 0.3), size=28, rgb=VERM)
        # ================= phase 2: the log tape; in between; digits minus one (133.6-149.4)
        p2 = window(t, S("d3") - 0.3, S("d6") + 0.2, 0.3, 0.5)
        if p2 > 0.01:
            x0, ry, rh = 260.0, 560.0, 86.0
            comp = in_out_cubic(clamp((t - (C("tendigit") - 0.15)) / 0.8))
            ext = in_out_cubic(clamp((t - (w("d5", "ruler") - 0.1)) / 1.2))
            step = lerp(350.0, 132.0, comp)
            N = 4 + 6 * comp + 4 * ext
            unroll = out_cubic(clamp((t - S("d3") + 0.2) / 0.8))
            big = ["1", "10", "100", "1000", "10000"]
            small = ["1", "10", "100", "1k", "10k", "100k", "1M", "10M", "100M", "1B", "10B", "100B", "1T", "10T", "100T"]
            labs = big if comp < 0.5 else small
            hi = set()
            five = w("d3", "five")
            if w("d3", "three") - 0.05 < t < C("tendigit"): hi |= {3, 4} if t > w("d3", "four") - 0.05 else {3}
            if w("d3", "nine") - 0.05 < t < S("d5") + 0.5: hi |= {9, 10} if t > w("d3", "ten") - 0.05 else {9}
            nt = int(N + 1e-6) + 1
            ticks = [(70 + k * step, labs[k] if k < len(labs) else "", str(k)) for k in range(nt)]
            crease_ruler(c, x0 - 70, ry, N * step + 140, ticks, unroll, p2, h=rh, hi=hi,
                         top_size=lerp(44, 32, smooth((comp - 0.4) / 0.2)), bot_size=40, inside=True)
            minor_ticks(c, x0, step, ry, rh, 4, p2 * unroll * (1 - comp) * clamp((t - w("d3", "other")) / 0.4))
            eyebrow(c, "log", x0 - 110, ry + rh + 48, p2 * unroll, size=20, rgb=VERM)
            # Pleat stands at 1 and watches
            draw_pleat(c, dict(x=x0, y=ry, scale=0.66, face=1, seed=0.8, look=(7, -4),
                               mouth="o" if C("tendigit") < t < C("tendigit") + 0.9 else "smile"), t, p2 * clamp((t - S("d3")) / 0.4))
            # 5,000 hangs at log 3.7
            l5 = math.log10(5000)
            x5 = x0 + l5 * step
            a5 = p2 * (1 - smooth((t - (w("d5", "ruler") - 0.3)) / 0.4))
            up5 = -420 * smooth((t - (S("d4") - 0.4)) / 0.5)
            if t > five - 0.1 and a5 > 0.01:
                tag(c, "5,000", x5, up5, t, five - 0.1, length=330, size=34, rgb=INK, key="ch_b", tracking=0, a=a5)
                mk = skia.Path(); mk.moveTo(x5, ry - 4); mk.lineTo(x5 - 11, ry - 22); mk.lineTo(x5 + 11, ry - 22); mk.close()
                c.drawPath(mk, paint(VERM, a5 * clamp((t - five) / 0.3)))
                c.drawLine(x5, ry, x5, ry + rh, paint(VERM, a5 * clamp((t - five) / 0.3), stroke=3))
                text(c, "3.7", x5, ry + rh + 92, "ch_b", 40, VERM, a5 * clamp((t - w("d3", "four")) / 0.3), "c")
            # the ten-digit number hangs at log 9.68
            xt = x0 + TEN_LOG * step
            if t > C("tendigit") + 0.3 and a5 > 0.01:
                tag(c, TEN_DIGIT, xt, 0, t, C("tendigit") + 0.3, length=330, size=34, rgb=INK, key="ch_b", tracking=1, a=a5)
                al = a5 * clamp((t - C("tendigit") - 0.6) / 0.3)
                mk = skia.Path(); mk.moveTo(xt, ry - 4); mk.lineTo(xt - 11, ry - 22); mk.lineTo(xt + 11, ry - 22); mk.close()
                c.drawPath(mk, paint(VERM, al)); c.drawLine(xt, ry, xt, ry + rh, paint(VERM, al, stroke=3))
            # d4: count the digits, minus one
            dg = a5 * window(t, S("d4") - 0.1, w("d5", "ruler") + 0.1, 0.3, 0.4)
            if dg > 0.01:
                digits = TEN_DIGIT.replace(",", "")
                cw_, x_s = 64.0, 960 - 5 * 70
                for k, ch in enumerate(digits):
                    cx = x_s + k * 70 + 32
                    u = clamp((t - S("d4") - 0.03 * k) / 0.25)
                    card(c, cx - cw_ / 2, 150 + 20 * (1 - out_back(u)), cw_, 80, dg * u, lift=0.2, r=6, fill=SHEET)
                    text(c, ch, cx, 208 + 20 * (1 - out_back(u)), "ch_b", 54, INK, dg * u, "c")
                    count_token(c, k + 1, cx, 118, t, w("d4", "number") + 0.045 * k, dg, r=20)
                if t > w("d4", "minus") - 0.05:
                    cx = x_s + 9 * 70 + 32
                    pencil_path(c, [(cx - 22, 96), (cx + 22, 140)], clamp((t - w("d4", "minus") + 0.05) / 0.2), w=4, a=dg)
                    text(c, "10 digits − 1 = 9", x_s + 10 * 70 + 30, 208, "ch_b", 44, VERM, dg * clamp((t - w("d4", "minus")) / 0.3))
            if t > w("d4", "one") - 0.05 and a5 > 0.01:
                al = a5 * clamp((t - w("d4", "one") + 0.05) / 0.3)
                text(c, "9", xt - 6, ry + rh + 94, "ch_b", 46, VERM, al, "r")
                text(c, ".68", xt - 6, ry + rh + 94, "ch_b", 46, dim(INK, 0.6), al, "l")
            # d5: the tape runs off the page; the corner curls
            dog_ear(c, clamp((t - (w("d5", "page") - 0.2)) / 0.5) * (1 - smooth((t - S("d6") + 0.1) / 0.3)), p2)
            if t > w("d5", "things") - 0.1:
                eyebrow(c, "a ruler for things too big for the page", 960, 860, p2 * clamp((t - w("d5", "things") + 0.1) / 0.4), size=26)
        # ================= phase 3: the sheet and the Moon, ordinary scale vs log scale (149.2-160.0)
        p3 = window(t, S("d6") - 0.1, S("d8") + 0.1, 0.3, 0.5)
        if p3 > 0.01:
            ax0, ax1, ay = 160.0, 1760.0, 700.0
            lg = in_out_cubic(clamp((t - (C("logscale") + 0.1)) / 0.7))
            moon_a = p3 * clamp((t - w("d6", "moon") + 0.1) / 0.3)
            # ordinary scale
            lin_a = p3 * (1 - lg)
            if lin_a > 0.01:
                dr = clamp((t - w("d6", "moon") + 0.1) / 0.9)
                c.drawLine(ax0, ay, lerp(ax0, ax1, dr), ay, paint(INK, lin_a, stroke=3))
                for k in range(11):
                    xx = ax0 + k * (ax1 - ax0) / 10
                    if xx <= lerp(ax0, ax1, dr): c.drawLine(xx, ay - 10, xx, ay + 10, paint(INK, lin_a * 0.7, stroke=2))
                text(c, "0", ax0, ay + 52, "ch_b", 36, INK, lin_a * dr, "c")
                text(c, "384,400 km", ax1 + 40, ay + 52, "ch_b", 36, INK, lin_a * dr, "r")
                eyebrow(c, "ordinary scale", 960, 520, lin_a * dr, size=26)
                # magnifier on the sheet at 0
                mg = lin_a * clamp((t - w("d6", "sheet") + 0.1) / 0.35)
                if mg > 0.01:
                    mx, my, mr = 470.0, 360.0, 120.0
                    c.drawLine(ax0 + 6, ay - 6, mx - mr * 0.7, my + mr * 0.7, paint(INK, mg * 0.7, stroke=2.4))
                    lens = skia.Path(); lens.addCircle(mx, my, mr)
                    paper_shape(c, lens, SHEET, mg, 0.3)
                    c.save(); c.clipPath(lens, doAntiAlias=True)
                    c.drawLine(mx - mr, my + 40, mx + mr, my + 40, paint(INK, mg, stroke=4))
                    gone = smooth((t - w("d6", "vanishes")) / 0.5)
                    c.drawRect(skia.Rect.MakeXYWH(mx - 3, my - 30, 6, 70), paint(VERM, mg * (1 - gone)))
                    c.restore()
                    c.drawPath(lens, paint(INK, mg, stroke=5))
                    c.drawLine(mx + mr * 0.7, my - mr * 0.7 - 0, mx + mr * 0.7, my - mr * 0.7, paint(INK, mg, stroke=1))
                    if t < w("d6", "vanishes"):
                        text(c, "the sheet: 0.1 mm", mx, my + mr + 46, "ch_b", 32, VERM, mg, "c")
                    else:
                        text(c, "0.000 000 000 000 26", mx, my + mr + 46, "ch_b", 32, VERM, mg * gone, "c")
                        text(c, "of the way to the Moon", mx, my + mr + 84, "ch_i", 30, INK, mg * gone, "c")
            # log scale
            if lg > 0.01:
                step = (ax1 - ax0) / MOON_ZEROS
                tape_y, th_ = ay - 30, 76.0
                dists = ["0.1 mm", "1 mm", "1 cm", "10 cm", "1 m", "10 m", "100 m", "1 km", "10 km", "100 km", "1,000 km", "10,000 km", "100,000 km"]
                ticks = [(40 + k * step, "", "") for k in range(13)]
                crease_ruler(c, ax0 - 40, tape_y, step * MOON_ZEROS + 80, ticks, lg, p3, h=th_, inside=True)
                eyebrow(c, "log scale", 960, 250, p3 * lg, size=30, rgb=VERM)
                for k in range(13):
                    text(c, dists[k], ax0 + k * step, tape_y + th_ + (40 if k % 2 == 0 else 78), "pc_sb", 26, dim(INK, 0.8), p3 * lg, "c")
                for k in range(12):
                    tk = w("d7", "each") + 0.11 * k
                    text(c, "×10", ax0 + (k + 0.5) * step, tape_y + th_ / 2 + 11, "ch_b", 30, TEAL, p3 * lg * clamp((t - tk) / 0.15), "c")
                for k in range(12):
                    count_token(c, k + 1, ax0 + (k + 1) * step, tape_y + th_ + 136, t, w("d7", "twelve") + 0.04 * k, p3, r=22)
                if t > w("d7", "half") - 0.05:
                    count_token(c, "½", ax0 + MOON_ZEROS * step, tape_y + th_ + 136, t, w("d7", "half"), p3, r=22)
                    text(c, "sheet to Moon: 12½ ticks", 960, tape_y + th_ + 230, "ch_b", 52, VERM, p3 * clamp((t - w("d7", "ticks")) / 0.3), "c")
                # what lives on it (hook callback)
                base = tape_y
                objs = [(math.log10(1.7 / 1e-4), "pleat"), (math.log10(828 / 1e-4), "tower"), (math.log10(11000 / 1e-4), "plane"),
                        (math.log10(420000 / 1e-4), "station")]
                for k, (lv, kind) in enumerate(objs):
                    oa = p3 * clamp((t - C("logscale") - 0.6 - 0.15 * k) / 0.3)
                    if oa <= 0.01: continue
                    xx = ax0 + lv * step
                    if kind == "pleat": draw_pleat(c, dict(x=xx, y=base, scale=0.5, face=1, look=(4, -6)), t, oa)
                    elif kind == "tower": draw_tower(c, xx, base, 250, INK, oa)
                    elif kind == "plane": draw_plane(c, xx, base - 130, 130, INK, oa)
                    else: draw_station(c, xx, base - 170, 130, INK, oa)
                if t > w("d7", "sheet") - 0.1:
                    pencil_ellipse(c, ax0, base - 32, 40, 52, clamp((t - w("d7", "sheet") + 0.1) / 0.35), seed=70, a=p3)
                if t > w("d7", "moon") - 0.1:
                    pencil_ellipse(c, ax1, base - 90, 110, 110, clamp((t - w("d7", "moon") + 0.1) / 0.35), seed=71, a=p3)
                sh_a = p3 * clamp((t - C("logscale") - 0.4) / 0.3)
                sheet = rrect(ax0 - 12, base - 56, 24, 50, 3)
                paper_shape(c, sheet, SHEET, sh_a, 0.2); c.drawPath(sheet, paint(VERM, sh_a, stroke=2.4))
            mxp = ax1 + (0 if lg <= 0 else 0)
            draw_moon(c, mxp, lerp(ay - 76, ay - 30 - 90, lg) - 30 * (1 - out_back(clamp((t - w("d6", "moon") + 0.1) / 0.4))), lerp(54, 76, lg), moon_a)
        # ================= phase 4: the Moon in your head; change of base (160.2-182.3)
        p4 = window(t, S("d8") - 0.2, S("d11") + 0.1, 0.3, 0.45)
        if p4 > 0.01:
            c.drawLine(80, FL, 1840, FL, paint(INK, p4 * 0.6, stroke=2.4))
            px = 300.0
            think = clamp((t - C("inhead") + 0.3) / 0.6)
            pose = dict(x=px, y=FL, face=1, scale=1.1, seed=0.9, look=(7, -9), mouth="flat" if t < C("fortytwo") else "smile",
                        hand_l=(px + 34, FL - 330) if think > 0.5 else None, brow=0.6 if think > 0.5 else 0.0)
            if t > w("d10", "forty-two") - 0.1: pose.update(hand_r=(px + 90, FL - 420), mouth="o", brow=1.0)
            draw_pleat(c, pose, t, p4)
            bx, by, brx, bry = 1120.0, 460.0, 660.0, 330.0
            thought_bubble(c, bx, by, brx, bry, (px + 60, FL - 420), think, p4)
            ba = p4 * clamp((think - 0.6) / 0.4)
            if ba > 0.01:
                # d8: ten folds -> 1,024 -> call it 1,000
                r1 = ba * (1 - 0.6 * smooth((t - S("d10")) / 0.4))
                t10 = C("tenfolds")
                if t > t10 - 0.05:
                    u = clamp((t - t10 + 0.05) / 0.35)
                    stack_side(c, 600, 350, 150, 32, 4.0, 0.0, r1 * u)
                    text(c, "10 folds", 675, 196, "ch_b", 40, VERM, r1 * u, "c")
                    pencil_path(c, [(790, 300), (850, 284), (910, 300)], clamp((t - w("d8", "give")) / 0.3), rgb=INK, w=3.5, arrow=True, a=r1)
                    if t < C("callit") + 0.3:
                        text(c, "1,024", 1080, 330, "ch_b", 84, INK, r1 * clamp((t - w("d8", "twenty-four") + 0.3) / 0.3), "c")
                    else:
                        text(c, "1,024", 1080, 330, "ch_b", 84, dim(INK, 0.35), r1, "c")
                        c.drawLine(970, 304, 1190, 304, paint(VERM, r1 * clamp((t - C("callit") - 0.3) / 0.2), stroke=4))
                        c.save(); c.translate(0, 0)
                        text(c, "≈", 1250, 330, "stx_r", 80, INK, r1 * clamp((t - w("d8", "thousand", 1)) / 0.2), "c")
                        zeros_number(c, "1,000", 1310, 330, 84, t, w("d8", "thousand", 1) + 0.2, r1 * clamp((t - w("d8", "thousand", 1)) / 0.25), align="l")
                        c.restore()
                # d9: every ten folds adds three zeros
                if t > S("d9") - 0.05:
                    for k in range(4):
                        tk = w("d9", "every") + 0.28 * k
                        u = clamp((t - tk) / 0.3)
                        if u <= 0: continue
                        cx = 650 + k * 225
                        card(c, cx - 100, 440 - 40 * (1 - out_back(u)), 200, 84, r1 * u, lift=0.25, r=8, fill=SHEET)
                        text(c, "+10 folds", cx, 496 - 40 * (1 - out_back(u)), "ch_b", 38, VERM, r1 * u, "c")
                        zeros_number(c, "000", cx, 596, 66, t, w("d9", "three") + 0.1 * k, r1 * clamp((t - w("d9", "adds")) / 0.3), align="c")
                    text(c, "…", 1560, 500, "ch_b", 64, INK, r1 * clamp((t - w("d9", "every") - 1.1) / 0.3), "c")
                # d10: 12.5 zeros x 10/3 = about 42 folds
                if t > S("d10") - 0.05:
                    y10 = 700.0
                    zt = clamp((t - S("d10") + 0.05) / 0.3)
                    text(c, "12.5", 640, y10, "ch_b", 80, VERM, ba * zt)
                    text(c, "zeros", 640 + typo.width("12.5", "ch_b", 80) + 12, y10, "ch_i", 44, INK, ba * clamp((t - w("d10", "zeros")) / 0.3))
                    text(c, "×", 1000, y10, "stx_r", 80, INK, ba * clamp((t - w("d10", "times")) / 0.2), "c")
                    text(c, "10", 1090, y10 - 36, "ch_b", 52, INK, ba * clamp((t - w("d10", "ten")) / 0.2), "c")
                    c.drawLine(1050, y10 - 22, 1130, y10 - 22, paint(INK, ba * clamp((t - w("d10", "over")) / 0.2), stroke=3))
                    text(c, "3", 1090, y10 + 26, "ch_b", 52, INK, ba * clamp((t - w("d10", "three")) / 0.2), "c")
                    text(c, "≈", 1190, y10, "stx_r", 80, INK, ba * clamp((t - w("d10", "about")) / 0.2), "c")
                    stamp_text(c, "42", 1330, y10 + 8, "ch_b", 130, VERM, t, w("d10", "forty-two"), ba, shadow_a=0.3)
                    text(c, "folds", 1430, y10, "ch_i", 44, INK, ba * clamp((t - w("d10", "folds")) / 0.3))
        # change of base: two tapes, one distance
        p5 = window(t, S("d11") - 0.2, S("m1") + 0.5, 0.35, 0.3)
        if p5 > 0.01:
            x0, L = 220.0, 1480.0
            u = out_cubic(clamp((t - w("d11", "change")) / 0.8))
            eyebrow(c, "change of base", 960, 200, p5 * u, size=30, rgb=TEAL)
            yt, yb, h = 330.0, 690.0, 100.0
            fsel = clamp((t - w("d11", "folds")) / 0.3) * (1 - 0.5 * clamp((t - w("d11", "zeros")) / 0.3))
            zsel = clamp((t - w("d11", "zeros")) / 0.3)
            ft = [(40 + f / MOON_FOLDS * L, str(f), "") for f in (0, 10, 20, 30, 40)]
            zt_ = [(40 + z / MOON_ZEROS * L, str(z), "") for z in (0, 3, 6, 9, 12)]
            crease_ruler(c, x0 - 40, yt, L + 80, ft, u, p5, h=h, top_size=50, inside=True, hi={1, 2, 3, 4} if fsel > 0.5 else None)
            crease_ruler(c, x0 - 40, yb, L + 80, zt_, u, p5, h=h, top_size=50, inside=True, hi={1, 2, 3, 4} if zsel > 0.5 else None)
            eyebrow(c, "folds  (base 2)", x0, yt - 28, p5 * u, size=28, align="l", rgb=VERM if fsel > 0.5 else INK)
            eyebrow(c, "zeros  (base 10)", x0, yb - 28, p5 * u, size=28, align="l", rgb=VERM if zsel > 0.5 else INK)
            # ends: the sheet on the left, the Moon on the right
            for yy in (yt, yb):
                sh = rrect(x0 - 100, yy + 20, 26, 60, 3)
                paper_shape(c, sh, SHEET, p5 * u, 0.2); c.drawPath(sh, paint(VERM, p5 * u, stroke=2))
            draw_moon(c, x0 + L + 120, (yt + yb + h) / 2, 66, p5 * u)
            # same distance: 10 folds line up with 3 zeros
            sd = clamp((t - w("d11", "same")) / 0.6)
            for k in range(1, 5):
                xx = x0 + k * 10 / MOON_FOLDS * L
                pr = clamp(sd * 4 - (k - 1))
                if pr <= 0: continue
                p = paint(TEAL, p5 * 0.85, stroke=2.4); p.setPathEffect(skia.DashPathEffect.Make([8, 7], 0))
                c.drawLine(xx, yt + h + 4, xx, lerp(yt + h + 4, yb - 4, pr), p)
            if sd > 0.3:
                rich(c, [("10 folds ", "ch_b", 38, TEAL), ("≈", "stx_r", 44, TEAL), (" 3 zeros", "ch_b", 38, TEAL)],
                     x0 + 10 / MOON_FOLDS * L + 16, (yt + h + yb) / 2 + 14, p5 * clamp((sd - 0.3) * 3))
            # multiply by 3.3
            xm = clamp((t - C("x33")) / 0.3)
            if xm > 0.01:
                pencil_path(c, [(x0 + L, yb - 6), (x0 + L + 60, (yt + yb) / 2 + 40), (x0 + L, yt + h + 6)], clamp((t - C("x33")) / 0.5), rgb=VERM, w=4, arrow=True, a=p5)
                stamp_text(c, "× 3.3", x0 + L - 170, (yt + h + yb) / 2 + 26, "ch_b", 80, VERM, t, w("d11", "three") - 0.05, p5, shadow_a=0.2)
