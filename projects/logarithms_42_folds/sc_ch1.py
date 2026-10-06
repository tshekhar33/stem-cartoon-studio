"""CH1 (0:51-2:02): the backward question. Forward machine (2 x 2 x 2 = 8), the same machine reversed, the three
roles, a ledger of examples, log of 1, cutting to an eighth, and the crease ruler. Original staging."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit

def num_card(c, s, x, y, rgb, t, t0, a=1.0, w=96, h=118, size=86, from_dx=-260.0, lift=0.25):
    """paper number card sliding in with a bounce; (x, y) = card centre."""
    u = clamp((t - t0) / 0.38)
    if u <= 0 or a <= 0.01: return
    xx = x + from_dx * (1 - out_back(u, 1.4))
    al = a * min(1.0, u * 2.5)
    card(c, xx - w / 2, y - h / 2, w, h, al, lift=lift, r=10, fill=SHEET)
    text(c, s, xx, y + size * 0.34, "ch_b", size, rgb, al, "c")

def machine(c, x, y, t, a, back, label_a=1.0):
    """the fold machine: input slot -> [fold x2] -> output slot. back 0..1 reverses the arrow."""
    if a <= 0.01: return
    card(c, x - 130, y - 70, 260, 140, a, lift=0.35, r=16)
    eyebrow(c, "fold", x, y - 18, a * label_a, size=22)
    text(c, "×2", x, y + 40, "ch_b", 58, TEAL, a * label_a, "c")
    ang = 180.0 * in_out_cubic(back)
    for side in (-1, 1):
        cx = x + side * 240
        c.save(); c.translate(cx, y); c.rotate(ang)
        ap = paint(INK, a * 0.85, stroke=4.0)
        c.drawLine(-60, 0, 50, 0, ap)
        hd = skia.Path(); hd.moveTo(30, -16); hd.lineTo(54, 0); hd.lineTo(30, 16)
        c.drawPath(hd, ap)
        c.restore()

def scissors(c, x, y, open_, a=1.0, s=1.0, rot=0.0):
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for sgn in (-1, 1):
        c.save(); c.rotate(sgn * 14 * open_)
        blade = skia.Path(); blade.moveTo(0, 0); blade.lineTo(90, sgn * -6); blade.lineTo(96, 0); blade.lineTo(0, sgn * 6); blade.close()
        c.drawPath(blade, paint((0.86, 0.88, 0.9), a)); c.drawPath(blade, paint(INK, a, stroke=2.0))
        ring = skia.Path(); ring.addOval(skia.Rect.MakeXYWH(-46, sgn * 6 - 13 + sgn * 9, 34, 26))
        c.drawPath(ring, paint(INK, a, stroke=4.0))
        c.restore()
    c.drawCircle(0, 0, 4, paint(INK, a))
    c.restore()

def sheet_face(c, x, y, w, h, a=1.0, lift=0.2):
    paper_shape(c, rrect(x - w / 2, y - h / 2, w, h, 3), SHEET, a, lift)
    c.drawPath(rrect(x - w / 2, y - h / 2, w, h, 3), paint(INK, a * 0.8, stroke=1.6))


class Ch1Mixin:
    def draw_CH1(self, ctx, t):
        c = ctx.c
        if t < S("c1") - 1.2: return
        w = lambda sid, word, n=0: wt(sid, word, n)
        # ---------------- chapter tag (forward, then backward)
        fwd_out = smooth((t - C("back")) / 0.4)
        if t < S("c6"):
            tag(c, "the forward question", 960, -1200 * fwd_out, t, S("c1") - 0.3, length=60, size=26)
            if t > C("back"):
                tag(c, "the backward question", 960, 0, t, C("back") + 0.15, length=60, size=26)
        # ---------------- phase A: the forward row 2 x 2 x 2 = 8, then 2^3 = 8
        phA = window(t, S("c1") - 0.1, S("c3") + 0.6, 0.2, 0.5)
        y_row = 360.0
        merge = in_out_cubic(clamp((t - w("c2", "two")) / 0.6))
        if phA > 0.01:
            xs = [700, 820, 940, 1060, 1180, 1300, 1420]
            twos = [w("c1", "two", 0), w("c1", "two", 1), w("c1", "two", 2)]
            for i, tt in enumerate(twos):
                tx = lerp(xs[2 * i], 760, merge)
                al = phA * (1.0 if i == 0 else 1.0 - smooth((merge - 0.6) / 0.4))
                num_card(c, "2", tx, y_row, TEAL, t, tt, al)
            for i, tt in enumerate((w("c1", "times", 0), w("c1", "times", 1))):
                a2 = phA * clamp((t - tt) / 0.2) * (1 - merge)
                text(c, "×", xs[2 * i + 1], y_row + 22, "stx_r", 70, INK, a2, "c")
            # exponent: the three x2 become the vermilion 3
            if merge > 0.01:
                a3 = phA * clamp((t - w("c2", "three")) / 0.25)
                stamp_text(c, "3", 838, y_row - 48, "ch_b", 64, VERM, t, w("c2", "three"), a3)
            ex = lerp(xs[5], 900, merge); e8 = lerp(xs[6], 1020, merge)
            text(c, "=", ex, y_row + 24, "stx_r", 76, INK, phA * clamp((t - w("c1", "is") + 0.1) / 0.2), "c")
            num_card(c, "8", e8, y_row, INK, t, w("c1", "eight"), phA, from_dx=0)
            # three folds -> eight layers, beside it
            fa = phA * clamp((t - w("c2", "three", 1)) / 0.3)
            if fa > 0.01:
                stack_side(c, 1260, 470, 150, 8, 7.0, 0.0, fa)
                text(c, "3 folds", 1335, 330, "ch_b", 40, VERM, fa, "c")
                text(c, "8 layers", 1335, 530, "ch_b", 40, INK, fa * clamp((t - w("c2", "eight")) / 0.3), "c")
        # ---------------- phase A2: the machine, then reversed
        mA = window(t, w("c3", "machine") - 0.3, S("c5") + 0.3, 0.35, 0.5)
        back = clamp((t - w("c3", "backwards")) / 0.6)
        y_m = 600.0
        if mA > 0.01:
            machine(c, 960, y_m, t, mA, back)
            # output: 8-layer stack; input: "?" then 3
            sa = mA * clamp((t - w("c3", "eight")) / 0.3)
            if sa > 0.01:
                stack_side(c, 1250, y_m + 40, 120, 8, 7.0, 0.0, sa)
                text(c, "8 layers", 1310, y_m + 100, "pc_sb", 26, INK, sa * 0.8, "c")
            qa = mA * window(t, w("c3", "how") - 0.05, w("c4", "three") + 0.05, 0.15, 0.08)
            if qa > 0.01: text(c, "?", 660, y_m + 34, "ch_b", 100, VERM, qa * (0.85 + 0.15 * math.sin(t * 6)), "c")
            if t > w("c4", "three"):
                stamp_text(c, "3", 660, y_m + 34, "ch_b", 100, VERM, t, w("c4", "three"), mA)
                text(c, "folds", 660, y_m + 92, "pc_sb", 26, VERM, mA * 0.8, "c")
        # ---------------- the main equation log2(8) = 3 and the three roles
        rowA = getattr(self, "_c1row", None)
        if rowA is None:
            self._c1row = rowA = MathRow([
                dict(text="log", key="stx_r", size=104, rgb=INK, t0=w("c4", "log") - 0.05, style="ink", dur=0.35),
                dict(text="2", key="stx_r", size=62, rgb=TEAL, t0=w("c4", "two"), dy=22, gb=2, style="pop"),
                dict(text="(", key="stx_r", size=104, rgb=INK, t0=w("c4", "of"), gb=6, style="pop"),
                dict(text="8", key="ch_b", size=100, rgb=INK, t0=w("c4", "eight"), gb=4, style="stamp"),
                dict(text=")", key="stx_r", size=104, rgb=INK, t0=w("c4", "eight") + 0.12, gb=4, style="pop"),
                dict(text="=", key="stx_r", size=104, rgb=INK, t0=w("c4", "equals"), gb=24, style="pop"),
                dict(text="3", key="ch_b", size=100, rgb=VERM, t0=w("c4", "three", 1) - 0.05, gb=24, style="stamp")], gap=8)
        eqA = window(t, w("c4", "log") - 0.2, S("c9") - 0.2, 0.2, 0.5)
        if eqA > 0.01:
            pin = in_out_cubic(clamp((t - (S("c6") - 0.45)) / 0.7))            # shrinks into the pinned rule card
            ex, ey, es = lerp(960, 330, pin), lerp(860, 205, pin), lerp(1.0, 0.5, pin)
            if pin > 0.01:
                card(c, ex - 200, ey - 105, 400, 150, eqA * pin, lift=0.3, r=10)
                c.drawCircle(ex, ey - 92, 8, paint(VERM, eqA * pin)); c.drawCircle(ex, ey - 92, 8, paint(INK, eqA * pin * 0.6, stroke=1.5))
            c.save(); c.translate(ex, ey); c.scale(es, es); c.translate(-ex, -ey)
            lifted = None; dimf = 1.0
            roles = [(w("c5", "base"), {1}), (w("c5", "target"), {3}), (w("c5", "answer"), {6})]
            for tr, idx in roles:
                if tr - 0.1 <= t < S("c6") - 0.4: lifted, dimf = idx, 0.35
            pos = rowA.draw(c, ex, ey, t, eqA, align="c", dimf=dimf, lifted=lifted)
            c.restore()
            # role labels with pencil leaders
            if S("c5") <= t < S("c6") - 0.3 and pos and all(p is not None for p in pos):
                for (tr, idx), (lab, sub, col, tx, ty) in zip(roles, (("base", "what you multiply by", TEAL, 960, y_m - 66),
                                                                     ("target", "where you end up", INK, 1310, y_m + 40),
                                                                     ("answer", "how many times", VERM, 660, y_m - 40))):
                    if t < tr - 0.1: continue
                    p = pos[list(idx)[0]]
                    ax, ay = p[0] + p[2] / 2, p[1] - p[3] * 0.75
                    pr = clamp((t - tr) / 0.45)
                    pencil_path(c, [(ax, ay), ((ax + tx) / 2, (ay + ty) / 2 + 40), (tx, ty + 40)], pr, rgb=col, w=3.0, arrow=True)
                    la = clamp((t - tr - 0.15) / 0.3)
                    text(c, lab.upper(), ax, p[1] + 74, "pc_sb", 26, col, la, "c", tracking=3)
                    text(c, sub, ax, p[1] + 108, "ch_i", 28, col, la * 0.85, "c")
        # ---------------- phase B: ledger of examples (right side)
        led = window(t, S("c6") - 0.1, S("c9") + 0.6, 0.2, 0.5)
        if led > 0.01:
            # each row: (sid, y, [(text, key, size, rgb, t0, dy)], [(text, t0)] expansion)
            rows = [
                ("c6", 300, [("log", "stx_r", 64, INK, w("c6", "log"), 0), ("10", "stx_r", 38, TEAL, w("c6", "ten"), 14),
                             ("(1000)", "ch_b", 60, INK, w("c6", "thousand"), 0), ("=", "stx_r", 64, INK, w("c6", "three") - 0.1, 0),
                             ("3", "ch_b", 62, VERM, w("c6", "three"), 0)],
                 [("10", w("c6", "ten", 1)), ("×", w("c6", "times", 0)), ("10", w("c6", "ten", 2)), ("×", w("c6", "times", 1)),
                  ("10", w("c6", "ten", 3))]),
                ("c7", 470, [("log", "stx_r", 64, INK, w("c7", "log"), 0), ("3", "stx_r", 38, TEAL, w("c7", "three"), 14),
                             ("(81)", "ch_b", 60, INK, w("c7", "eighty-one"), 0), ("=", "stx_r", 64, INK, w("c7", "four", 1) - 0.1, 0),
                             ("4", "ch_b", 62, VERM, w("c7", "four", 1), 0)], None),
                ("c8", 640, [("log", "stx_r", 64, INK, w("c8", "log"), 0), ("5", "stx_r", 38, TEAL, w("c8", "five"), 14),
                             ("(5)", "ch_b", 60, INK, w("c8", "five", 1), 0), ("=", "stx_r", 64, INK, w("c8", "one", 1) - 0.1, 0),
                             ("1", "ch_b", 62, VERM, w("c8", "one", 1), 0)], [("5¹ = 5", w("c8", "one"))]),
            ]
            for ri, (sid, yy, toks, expand) in enumerate(rows):
                if t < S(sid) - 0.05: continue
                fa = led
                x = 640.0
                for txt, key, size, rgb, tt, dy in toks:
                    if key == "ch_b" and rgb == VERM:
                        stamp_text(c, txt, x, yy, key, size, rgb, t, tt, fa, align="l")
                    elif key == "stx_r" and size < 40:
                        text(c, txt, x, yy + dy, key, size, rgb, fa * clamp((t - tt) / 0.2))
                    else:
                        ink_text(c, txt, x, yy + dy, key, size, rgb, clamp((t - tt) / 0.35), fa)
                    x += typo.width(txt, key, size) + (4 if size < 40 else 14)
                if expand:
                    ex0 = 1020.0
                    for txt, tt in expand:
                        u = clamp((t - tt) / 0.25)
                        key = "stx_r" if txt == "×" else "ch_b"
                        text(c, txt, ex0, yy - 4, key, 44, INK if txt == "×" else TEAL, fa * u * 0.9)
                        ex0 += typo.width(txt, key, 44) + 14
            # c7: fold in thirds four times, layers 3 -> 9 -> 27 -> 81
            tf0, tf1 = w("c7", "fold"), w("c7", "eighty-one", 1) - 0.35
            if t > S("c7") - 0.1:
                steps = [tf0 + k * (tf1 - tf0) / 3.0 for k in range(4)]
                n = sum(1 for ts in steps if t >= ts)
                layers = 3 ** n
                th = min(7.0, 150.0 / layers)
                pop = max([clamp(1 - (t - ts) / 0.25) for ts in steps if t >= ts] or [0.0])
                stack_side(c, 1120, 520, 200, layers, th, 0.0, led)
                text(c, f"{layers} layers" if n else "1 sheet", 1440, 500, "ch_b", 40, INK, led, "c")
                for k in range(n):
                    text(c, "×3", 1120 + k * 52, 568, "ch_b", 30, TEAL, led * clamp((t - steps[k]) / 0.2))
                if pop > 0: c.drawLine(1120, 525, 1320, 525, paint(VERM, led * pop, stroke=3))
        # ---------------- phase C: log of 1 and log of 1/8 (centre stage with both characters)
        phC = window(t, S("c9") - 0.2, S("c12") + 0.3, 0.3, 0.5)
        if phC > 0.01:
            fl = 1000.0
            c.drawLine(120, fl, 1800, fl, paint(INK, phC * 0.6, stroke=2.2))
            # Bit brings the "1" card
            bt = clamp((t - S("c9")) / 1.4)
            bx = lerp(1900, 1380, out_cubic(bt))
            draw_bit(c, dict(x=bx, y=fl, face=-1, walk=t * 1.8 if bt < 1 else None, hand_l=(bx - 30, fl - 190), hand_r=(bx + 30, fl - 190),
                             mouth="o" if C("none") - 0.2 < t < C("none") + 0.8 else "smile",
                             look=(-4, -2)), t, phC)
            if t < C("cut") - 0.4:
                num_card(c, "1", bx, fl - 250, INK, t, S("c9") - 0.2, phC, from_dx=0)
            # Pleat holds a sheet; counter of folds
            px = 560.0
            pose = dict(x=px, y=fl, face=1, scale=1.05, hand_l=(px + 70, fl - 300), hand_r=(px + 150, fl - 300), look=(6, -3),
                        mouth="flat" if C("none") - 0.3 < t < C("zero") else "smile")
            draw_pleat(c, pose, t, phC)
            # equations log(1) = ? -> 0 ; log2(1/8) = ? -> -3
            e1 = window(t, w("c9", "log") - 0.1, S("c11") - 0.1, 0.3, 0.4)
            if e1 > 0.01:
                x0 = 960.0
                ink_text(c, "log(1) =", x0 - 40, 360, "stx_r", 96, INK, clamp((t - w("c9", "log")) / 0.5), e1, align="r")
                if t < C("none"): text(c, "?", x0 + 40, 360, "ch_b", 100, VERM, e1 * clamp((t - w("c9", "one")) / 0.3), "c")
                else: stamp_text(c, "0", x0 + 40, 360, "ch_b", 104, VERM, t, C("none"), e1)
                if t > w("c10", "every") - 0.1:
                    cyc = ["any base", "base 2", "base 3", "base 10"][int((t - w("c10", "every")) * 3) % 4]
                    card(c, x0 - 120, 410, 240, 60, e1 * clamp((t - w("c10", "every")) / 0.3), lift=0.2, r=8)
                    text(c, cyc.upper(), x0, 450, "pc_sb", 24, TEAL, e1 * clamp((t - w("c10", "every")) / 0.3), "c", tracking=3)
                # Pleat's single sheet with a fold counter at 0
                sheet_face(c, px + 110, fl - 330, 120, 150, e1)
                text(c, "folds: 0", px + 110, fl - 440, "ch_b", 40, VERM, e1 * clamp((t - w("c10", "folds")) / 0.3), "c")
            e2 = window(t, S("c11") - 0.1, S("c12") + 0.2, 0.3, 0.4)
            if e2 > 0.01:
                x0 = 960.0
                ink_text(c, "log", x0 - 240, 360, "stx_r", 96, INK, clamp((t - w("c11", "log")) / 0.4), e2, align="l")
                text(c, "2", x0 - 104, 384, "stx_r", 58, TEAL, e2 * clamp((t - w("c11", "two")) / 0.2))
                text(c, "(1/8) =", x0 - 70, 360, "ch_b", 90, INK, e2 * clamp((t - w("c11", "eighth")) / 0.3))
                if t < C("minus3") - 0.05: text(c, "?", x0 + 250, 360, "ch_b", 100, VERM, e2 * clamp((t - w("c11", "eighth")) / 0.3), "c")
                else: stamp_text(c, "−3", x0 + 250, 360, "ch_b", 104, VERM, t, C("minus3"), e2)
                # "Do not fold": Bit shakes a crossed-out fold icon
                nf = window(t, w("c11", "do") - 0.05, C("cut") + 0.1, 0.15, 0.2)
                if nf > 0.01:
                    card(c, 1300, 560, 160, 110, nf * e2, lift=0.3, r=10)
                    stack_side(c, 1335, 640, 90, 2, 8.0, 0.6, nf * e2)
                    c.drawLine(1310, 570, 1450, 660, paint(VERM, nf * e2, stroke=5))
                # cut three times: the sheet halves 1 -> 1/2 -> 1/4 -> 1/8
                cuts = [w("c11", "halve"), w("c11", "three") if True else 0, w("c11", "times")]
                cuts = [C("cut") + 0.0, w("c11", "sheet"), w("c11", "times")]
                ncut = sum(1 for tc in cuts if t > tc + 0.25)
                sw_, sh_ = 120.0, 150.0
                for k in range(ncut):
                    if k % 2 == 0: sw_ /= 2
                    else: sh_ /= 2
                sheet_face(c, px + 110, fl - 330, sw_, sh_, e2)
                # the cut-away pieces fall
                for k, tc in enumerate(cuts):
                    if t > tc + 0.25:
                        fall = clamp((t - tc - 0.25) / 0.9)
                        c.save(); c.translate(px + 230 + k * 40, fl - 330 + 600 * fall * fall); c.rotate(40 * fall * (1 if k % 2 else -1))
                        sheet_face(c, 0, 0, 120 / 2 ** ((k + 2) // 2) if k % 2 == 0 else 60 / 2 ** (k // 2), 150 / 2 ** (k // 2) if k % 2 == 0 else 75 / 2 ** (k // 2), e2 * (1 - fall), 0.1)
                        c.restore()
                for k, tc in enumerate(cuts):
                    sc_open = abs(math.sin(math.pi * clamp((t - tc) / 0.3)))
                    if tc - 0.3 < t < tc + 0.5:
                        scissors(c, px + 110, fl - 330 + 6, sc_open, e2, 1.1, rot=90 if k % 2 == 0 else 0)
                    if t > tc + 0.2:
                        text(c, f"−{k + 1}", px + 300 + k * 0, fl - 470 + 0, "ch_b", 54, VERM, e2 * (1.0 if k == ncut - 1 else 0.0), "c")
                if t > w("c11", "holding"):
                    text(c, "1/8", px + 110, fl - 230, "ch_b", 44, INK, e2 * clamp((t - w("c11", "holding")) / 0.3), "c")
        # ---------------- phase D: the crease ruler
        rl = window(t, C("ruler") - 0.2, S("c12") + 30.0, 0.3, 0.5)
        if rl > 0.01 and t < S("d1") + 0.5:
            unroll = out_cubic(clamp((t - C("ruler") + 0.1) / 0.8))
            x0, step = 360.0, 200.0
            vals = ["1/8", "1/4", "1/2", "1", "2", "4", "8"]
            logs = ["−3", "−2", "−1", "0", "1", "2", "3"]
            ticks = [(i * step, vals[i], logs[i]) for i in range(7)]
            hi = set()
            if t > C("one0"): hi.add(3)
            rgt = clamp((t - C("right")) / 1.6); lft = clamp((t - C("left")) / 1.1)
            for k in range(1, 4):
                if rgt > k / 3.0 - 0.01: hi.add(3 + k)
                if lft > k / 3.0 - 0.01: hi.add(3 - k)
            crease_ruler(c, x0, 700, step * 6, ticks, unroll, rl, h=70, hi=hi)
            # Pleat walks the ruler: right on "multiplies", back left on "divides"
            pos_i = 3 + 3 * in_out_cubic(rgt) - 6 * in_out_cubic(lft)
            pxr = x0 + pos_i * step
            walking = (0 < rgt < 1) or (0 < lft < 1)
            face = -1 if lft > 0 else 1
            if t > C("one0") - 0.4:
                draw_pleat(c, dict(x=pxr, y=694, scale=0.62, face=face, walk=t * 2.2 if walking else None, look=(3 * face, 2)), t, rl)
            for k in range(1, 4):
                if rgt > k / 3.0:
                    text(c, "×2", x0 + (3 + k - 0.5) * step, 640, "ch_b", 36, TEAL, rl * clamp((rgt - k / 3.0) * 6) * (1 - lft), "c")
                if lft > k / 3.0:
                    text(c, "÷2", x0 + (3 + 3 - k - 0.5 - 3) * step, 640, "ch_b", 36, TEAL, rl * clamp((lft - k / 3.0) * 6), "c")
