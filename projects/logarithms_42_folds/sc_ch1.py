"""CH1 (0:51-2:02): the backward question. Pleat folds a sheet three times while 2 x 2 x 2 = 8 builds above it;
the same fold machine runs backwards; log2(8) = 3 is assembled from the machine's own parts; the three roles; a
ledger with the count shown as tokens; log of 1; cutting to an eighth; the crease ruler. Original staging."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit
from sc_hook import draw_desk

FL = 1000.0                                  # floor line
L0, TH1, SX, DESK = 720.0, 16.0, 1060.0, 860.0
ROW_Y = 380.0                                # forward-row baseline centre (cards)
MX, MY, MS = 960.0, 560.0, 1.4               # the fold machine
IN_X, IN_Y = 450.0, 600.0                    # machine input slot (the count)
OUT_X, OUT_Y = 1470.0, 640.0                 # machine output slot (the stack), base line
EQ_SIZE = 116.0


def num_card(c, s, x, y, rgb, a=1.0, w=130, h=160, size=120, lift=0.25, sc=1.0, fill=SHEET):
    if a <= 0.01 or sc <= 0.01: return
    c.save(); c.translate(x, y); c.scale(sc, sc)
    card(c, -w / 2, -h / 2, w, h, a, lift=lift, r=12, fill=fill)
    text(c, s, 0, size * 0.34, "ch_b", size, rgb, a, "c")
    c.restore()


def machine(c, x, y, t, a, back, s=1.0, label_a=1.0):
    """the fold machine: [fold x2] with an arrow either side. back 0..1 turns both arrows around."""
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    card(c, -130, -70, 260, 140, a, lift=0.35, r=16)
    for k in range(3):                                         # little crease rollers on the lid
        c.drawLine(-96 + k * 18, -70, -96 + k * 18, -58, paint(PAPER_EDGE, a, stroke=2))
    eyebrow(c, "fold", 0, -18, a * label_a, size=22)
    text(c, "×2", 0, 42, "ch_b", 60, TEAL, a * label_a, "c")
    ang = 180.0 * in_out_cubic(back)
    for side in (-1, 1):
        c.save(); c.translate(side * 228, 0); c.rotate(ang)
        ap = paint(INK, a * 0.85, stroke=4.5)
        c.drawLine(-58, 0, 50, 0, ap)
        hd = skia.Path(); hd.moveTo(30, -16); hd.lineTo(54, 0); hd.lineTo(30, 16)
        c.drawPath(hd, ap)
        c.restore()
    c.restore()


def scissors(c, x, y, open_, a=1.0, s=1.0, rot=0.0):
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for sgn in (-1, 1):
        c.save(); c.rotate(sgn * 16 * open_)
        blade = skia.Path(); blade.moveTo(0, -5 * sgn); blade.lineTo(92, -2 * sgn); blade.lineTo(98, 0); blade.lineTo(0, 5 * sgn); blade.close()
        c.drawPath(blade, paint((0.88, 0.90, 0.92), a)); c.drawPath(blade, paint(INK, a, stroke=2.0))
        ring = skia.Path(); ring.addOval(skia.Rect.MakeXYWH(-50, sgn * 12 - 13, 36, 26))
        c.drawPath(ring, paint(VERM, a, stroke=5.0))
        c.restore()
    c.drawCircle(0, 0, 4, paint(INK, a))
    c.restore()


def sheet_rect(c, x, y, w, h, a=1.0, lift=0.2, dash=False):
    """front-facing sheet with its top-left corner at (x, y)."""
    if a <= 0.01: return
    r = rrect(x, y, w, h, 3)
    if dash:
        p = paint(INK, a * 0.5, stroke=2.0); p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        c.drawPath(r, p); return
    paper_shape(c, r, SHEET, a, lift)
    c.drawPath(r, paint(INK, a * 0.85, stroke=2.0))


def hand_disc(c, x, y, a, s=1.0):
    hp = skia.Path(); hp.addCircle(x, y, 8.5 * s)
    c.drawPath(hp, paint(PAPER, a)); c.drawPath(hp, paint(INK, a, stroke=2.2 * s))


def fold_sign(c, x, y, a):
    """a small card: a folding stack, crossed out."""
    card(c, x - 80, y - 60, 160, 120, a, lift=0.35, r=10)
    stack_side(c, x - 50, y + 24, 100, 2, 10.0, 0.55, a)
    c.drawLine(x - 62, y - 44, x + 62, y + 44, paint(VERM, a, stroke=6))
    c.drawLine(x - 62, y + 44, x + 62, y - 44, paint(VERM, a, stroke=6))


class Ch1Mixin:
    # ------------------------------------------------------------------ the folding stack of phase A
    def ch1_stack(self, t):
        folds = [wt("c1", "two", k) - 0.15 for k in range(3)]
        D = 0.5
        k, fold = 0, 0.0
        for i, tf in enumerate(folds):
            if t >= tf + D: k = i + 1
            elif t >= tf: k, fold = i, (t - tf) / D; break
            else: break
        length = L0 / 2 ** k
        xl = SX - length / 2
        if fold == 0 and k > 0:
            prev = SX - (L0 / 2 ** (k - 1)) / 2
            xl = lerp(prev, xl, smooth((t - folds[k - 1] - D) / 0.3))
        return 2 ** k, fold, length, xl

    def draw_CH1(self, ctx, t):
        c = ctx.c
        if t < S("c1") - 1.2: return
        w = wt
        # ================= chapter tags: the forward question, then the backward question
        lift_tag = -300 * smooth((t - (S("c6") - 0.6)) / 0.5)
        if t < S("c6"):
            fwd_out = smooth((t - C("back")) / 0.35)
            tag(c, "the forward question", 960, -900 * fwd_out, t, S("c1") - 0.6, length=46, size=26)
            if t > C("back"):
                tag(c, "the backward question", 960, lift_tag, t, C("back") + 0.1, length=46, size=26, rgb=VERM)
        # ================= phase A: Pleat folds, the cards build 2 x 2 x 2 = 8, then 2^3 = 8 (51.0-62.0)
        t_lv = w("c3", "logarithm") + 0.2                  # row and desk leave
        phA = window(t, S("c1") - 1.3, w("c3", "machine") + 0.2, 0.2, 0.6)
        if phA > 0.01:
            desk_a = phA * (1 - smooth((t - t_lv) / 0.5))
            layers, fold, length, xl = self.ch1_stack(t)
            # Pleat conducts each fold from the left of the desk
            px = 420.0 - 260 * smooth((t - t_lv) / 0.9)
            walking = t_lv < t < t_lv + 0.9
            conduct = max([math.sin(math.pi * clamp((t - (w("c1", "two", k) - 0.2)) / 0.6)) for k in range(3)] + [0.0])
            sx, sy = px + 30, FL - 232
            pose = dict(x=px, y=FL, face=-1 if walking else 1, seed=0.3, walk=t * 1.9 if walking else None,
                        hand_r=None if walking else (sx + 70 + 30 * conduct, sy + 50 - 160 * conduct),
                        look=(7, -2 - 6 * conduct), mouth="o" if conduct > 0.6 else "smile", brow=0.5 * conduct)
            if not walking and t > w("c2", "two") - 0.2 and t < t_lv:              # points at the new notation
                pose.update(hand_r=(px + 150, FL - 330), look=(8, -8), mouth="smile")
            draw_pleat(c, pose, t, phA)
            # desk and stack (the stack later slides into the machine's output slot)
            mv = in_out_cubic(clamp((t - t_lv) / 0.8))
            if desk_a > 0.01: draw_desk(c, desk_a, x0=660, x1=1460, top=DESK)
            if mv <= 0:
                stack_side(c, xl, DESK, length, layers, TH1, fold, phA)
            H = layers * TH1
            # layer count above the stack
            for i, n in enumerate((2, 4, 8)):
                tf = w("c1", "two", i) - 0.15 + 0.5
                nxt = w("c1", "two", i + 1) - 0.15 + 0.5 if i < 2 else 1e9
                if tf <= t < nxt and mv <= 0:
                    stamp_text(c, f"{n} layers", SX, DESK - H - 26, "ch_b", 46, INK, t, tf, desk_a)
            # the forward row: each 2 flies up out of its fold
            m = in_out_cubic(clamp((t - (w("c2", "power") - 0.35)) / 0.6))       # merge into 2^3
            row_out = smooth((t - t_lv) / 0.6)
            ry = ROW_Y - 240 * in_back(clamp((t - t_lv) / 0.6), 1.2)
            ra = phA * (1 - row_out)
            slots = [640, 880, 1120]
            for i in range(3):
                tw0 = w("c1", "two", i)
                if t < tw0 - 0.1: continue
                (fx, fy), u = fly(t, tw0 - 0.1, tw0 + 0.35, (SX, DESK - 60), (slots[i], ry), arc=-60)
                if i == 0:
                    num_card(c, "2", lerp(fx, 860, m), fy, TEAL, ra, sc=lerp(0.45, 1.0, u))
                else:                                       # the repeated x2 cards shrink into the exponent
                    num_card(c, "2", lerp(fx, 938, m), lerp(fy, ry - 100, m), TEAL, ra * (1 - smooth((m - 0.6) / 0.4)),
                             sc=lerp(0.45, 1.0, u) * lerp(1.0, 0.35, m))
            for i, tt in enumerate((w("c1", "times", 0), w("c1", "times", 1))):
                text(c, "×", 760 + 240 * i, ry + 26, "stx_r", 76, INK, ra * clamp((t - tt) / 0.2) * (1 - m), "c")
            text(c, "=", lerp(1240, 1000, m), ry + 28, "stx_r", 84, INK, ra * clamp((t - w("c1", "is") + 0.05) / 0.2), "c")
            if t > w("c1", "eight") - 0.1:
                (fx, fy), u = fly(t, w("c1", "eight") - 0.1, w("c1", "eight") + 0.3, (SX, DESK - 60), (1360, ry), arc=-50)
                num_card(c, "8", lerp(fx, 1130, m), fy, INK, ra, sc=lerp(0.45, 1.0, u))
            # exponent 3 (the count), with the two meanings underneath
            t3 = w("c2", "three")
            exp_pos = (938, ry - 76)
            if m > 0.01 and t < t_lv + 0.2:
                stamp_text(c, "3", exp_pos[0], exp_pos[1], "ch_b", 86, VERM, t, t3, ra)
            if t > w("c2", "three", 1) - 0.1 and t < t_lv + 0.3:
                pencil_ellipse(c, exp_pos[0], exp_pos[1] - 30, 42, 50, clamp((t - w("c2", "three", 1) + 0.1) / 0.4), seed=3, a=ra)
                text(c, "3 folds", SX - 75, DESK - 50, "ch_b", 46, VERM, desk_a * clamp((t - w("c2", "three", 1)) / 0.3), "r")
            if t > w("c2", "eight") - 0.1 and t < t_lv + 0.3:
                pencil_ellipse(c, 1130, ry - 4, 82, 96, clamp((t - w("c2", "eight") + 0.1) / 0.4), seed=5, rgb=INK, a=ra * 0.8)
        # ================= phase A2: the same machine, run backwards (62.0-72.0)
        mA = window(t, w("c3", "machine") - 0.25, S("c5") + 0.7, 0.3, 0.6)
        back = clamp((t - w("c3", "backwards")) / 0.55)
        t_lv = w("c3", "logarithm") + 0.2
        mv = in_out_cubic(clamp((t - t_lv) / 0.8))
        if mv > 0 and t < S("c5") + 0.7:
            sa = 1.0 if t < S("c5") else 1 - smooth((t - S("c5")) / 0.6)
            # stack glides from the desk to the output slot
            bounce = 1 + 0.14 * math.sin(math.pi * clamp((t - w("c3", "eight") + 0.05) / 0.4))
            sx0 = lerp(SX, OUT_X, mv); sy0 = lerp(DESK, OUT_Y, mv)
            c.save(); c.translate(sx0, sy0); c.scale(bounce, bounce); c.translate(-sx0, -sy0)
            stack_side(c, sx0 - 45, sy0, 90, 8, TH1, 0.0, sa)
            c.restore()
            la = sa * clamp((t - w("c3", "machine")) / 0.3)
            text(c, "8 layers", OUT_X, OUT_Y + 56, "ch_b", 40, INK, la, "c")
        if mA > 0.01:
            machine(c, MX, MY, t, mA, back, s=MS)
            # input slot: the 3 flies in from the exponent, turns into "?" when the machine reverses, then back to 3
            t3in0, t3in1 = t_lv - 0.1, t_lv + 0.7
            if t < w("c3", "backwards") + 0.15:
                (fx, fy), u = fly(t, t3in0, t3in1, (938, ROW_Y - 76), (IN_X, IN_Y), arc=-90)
                if t > t3in0:
                    gone = smooth((t - w("c3", "backwards")) / 0.15)
                    text(c, "3", fx, fy, "ch_b", lerp(86, 150, u), VERM, mA * (1 - gone), "c")
            elif t < w("c4", "three") - 0.02:
                qs = 1 + 0.18 * math.sin(math.pi * clamp((t - w("c3", "how")) / 0.35))
                c.save(); c.translate(IN_X, IN_Y - 50); c.scale(qs, qs); c.rotate(6 * math.sin(t * 5)); c.translate(-IN_X, -(IN_Y - 50))
                stamp_text(c, "?", IN_X, IN_Y, "ch_b", 150, VERM, t, w("c3", "backwards") + 0.12, mA)
                c.restore()
            else:
                ans_fly = w("c4", "three", 1) - 0.4
                if t < ans_fly: stamp_text(c, "3", IN_X, IN_Y, "ch_b", 150, VERM, t, w("c4", "three"), mA)
            text(c, "folds", IN_X, IN_Y + 56, "ch_b", 40, VERM, mA * clamp((t - t3in1) / 0.3), "c")
            if back > 0.5:
                eyebrow(c, "runs backwards", MX, MY - 150, mA * clamp((back - 0.5) * 3) * (1 - smooth((t - S("c4")) / 0.4)), size=24, rgb=VERM)
        # ================= the equation, assembled from the machine's parts (67.2-80.4)
        eqA = window(t, w("c4", "log") - 0.3, S("c9") - 0.2, 0.2, 0.5)
        if eqA > 0.01:
            times = dict(log=w("c4", "log"), base=w("c4", "two"), arg=w("c4", "eight"), eq=w("c4", "equals"))
            ans = [(w("c4", "three", 1), "3")]
            rise = in_out_cubic(clamp((t - (S("c5") + 0.2)) / 0.9))
            pin = in_out_cubic(clamp((t - (S("c6") - 0.5)) / 0.75))
            ex = lerp(960, 280, pin)
            ey = lerp(lerp(900, 610, rise), 158, pin)
            es = lerp(lerp(1.0, 1.3, rise), 0.42, pin)
            if pin > 0.01:
                pa = eqA * pin
                card(c, 70, 70, 420, 130, pa, lift=0.3, r=10)
                c.drawCircle(280, 84, 9, paint(VERM, pa)); c.drawCircle(280, 84, 9, paint(INK, pa * 0.6, stroke=1.5))
                eyebrow(c, "the rule", 280, 112, pa * 0.9, size=16)
            focus = None
            roles = [(w("c5", "base") - 0.1, "base"), (w("c5", "target") - 0.1, "arg"), (w("c5", "answer") - 0.1, "ans")]
            for tr, role in roles:
                if tr <= t < w("c5", "times") + 0.3: focus = role
            c.save(); c.translate(ex, ey); c.scale(es, es)
            pos = log_expr(c, t, 0, 0, EQ_SIZE, "2", "8", ans, times=times, a=eqA, align="c", focus=focus)
            c.restore()
            P = lambda k: (ex + (pos[k][0] + pos[k][2] / 2) * es, ey + (-EQ_SIZE * 0.3) * es)  # role centre (canvas)
            # flying parts: 2 from the machine label, 8 from the stack, 3 from the input slot
            for role, src, tarr, txt, rgb, sz in (("base", (MX, MY + 56), times["base"], "2", TEAL, 84),
                                                  ("arg", (OUT_X, OUT_Y - 90), times["arg"], "8", INK, 100),
                                                  ("ans", (IN_X, IN_Y - 50), ans[0][0], "3", VERM, 150)):
                if tarr - 0.4 < t < tarr:
                    (fx, fy), u = fly(t, tarr - 0.4, tarr, src, P(role), arc=-70)
                    text(c, txt, fx, fy + sz * 0.35 * (1 - u) + 30 * u, "ch_b", lerp(sz, EQ_SIZE * 0.9, u), rgb, eqA, "c")
            # the three roles, with pencil leaders (c5)
            lab_a = eqA * (1 - smooth((t - (S("c6") - 0.7)) / 0.3))
            if lab_a > 0.01 and t > roles[0][0]:
                specs = {"base": ("BASE", "what you multiply by", TEAL, -230, 250),
                         "arg": ("TARGET", "where you end up", INK, 0, -250),
                         "ans": ("ANSWER", "how many times", VERM, 230, 250)}
                for tr, role in roles:
                    if t < tr: continue
                    lab, sub, col, dx, dy = specs[role]
                    ax, ay = P(role)
                    lx, ly = ax + dx, ay + dy
                    act = 1.0 if focus in (None, role) else 0.45
                    pr = clamp((t - tr) / 0.4)
                    y_from = ay + (70 if dy > 0 else -95)
                    y_to = ly - (60 if dy > 0 else -40)
                    pencil_path(c, [(ax, y_from), ((ax + lx) / 2 + (30 if dx else 40), (y_from + y_to) / 2), (lx, y_to)], pr,
                                rgb=col, w=3.2, arrow=True, a=lab_a * act)
                    la = lab_a * act * clamp((t - tr - 0.15) / 0.3)
                    text(c, lab, lx, ly - 10, "pc_sb", 34, col, la, "c", tracking=6)
                    text(c, sub, lx, ly + 40, "ch_i", 46, col, la * 0.9, "c")
        # Pleat walks in to present the three parts (c5)
        pr_a = window(t, S("c5") - 0.1, S("c6") - 0.2, 0.3, 0.5)
        if pr_a > 0.01:
            px = lerp(-120, 230, out_cubic(clamp((t - S("c5")) / 1.3)))
            walking = t < S("c5") + 1.2
            pose = dict(x=px, y=FL, face=1, seed=0.6, walk=t * 1.9 if walking else None, look=(8, -6))
            tgt = None
            if not walking:
                pt = {"base": (700, 560), "arg": (900, 520), "ans": (1200, 560)}
                for tr, role in ((w("c5", "base") - 0.1, "base"), (w("c5", "target") - 0.1, "arg"), (w("c5", "answer") - 0.1, "ans")):
                    if t >= tr: tgt = pt[role]
            if tgt: pose.update(hand_r=tgt, look=(9, -9), mouth="smile")
            draw_pleat(c, pose, t, pr_a)
        # ================= phase B: the ledger; the count shown as tokens (80.1-96.7)
        led = window(t, S("c6") - 0.1, S("c9") + 0.2, 0.2, 0.6)
        if led > 0.01:
            up = 160 * in_back(clamp((t - (S("c9") - 0.4)) / 0.6), 1.2)
            c.save(); c.translate(0, -up)
            rows = [("c6", 380, "10", "1000", w("c6", "three")), ("c7", 590, "3", "81", w("c7", "four", 1)),
                    ("c8", 800, "5", "5", w("c8", "one", 1))]
            for ri, (sid, yy, b, g, ta) in enumerate(rows):
                if t < S(sid) - 0.05: continue
                nxt = rows[ri + 1][0] if ri + 1 < len(rows) else None
                ra = led * (1 - 0.55 * smooth((t - S(nxt)) / 0.4)) if nxt else led
                times = dict(log=w(sid, "log"), base=w(sid, ["ten", "three", "five"][ri]),
                             arg=w(sid, ["thousand", "eighty-one", "five"][ri], 1 if sid == "c8" else 0), eq=ta - 0.12)
                log_expr(c, t, 300, yy, 92, b, g, [(ta, ["3", "4", "1"][ri])], times=times, a=ra)
            # c6: ten, times ten, times ten -> three cards, three tokens
            if t > S("c6"):
                ra = led * (1 - 0.55 * smooth((t - S("c7")) / 0.4))
                for k in range(3):
                    tk = w("c6", "ten", k + 1)
                    if t < tk - 0.05: continue
                    u = clamp((t - tk + 0.05) / 0.3)
                    cx = 1180 + k * 190
                    num_card(c, "10", cx, 350, TEAL, ra, w=124, h=110, size=64, sc=lerp(0.6, 1.0, out_back(u)))
                    count_token(c, k + 1, cx, 268, t, tk + 0.05, ra, r=26)
                for k in range(2):
                    text(c, "×", 1275 + k * 190, 372, "stx_r", 56, INK, ra * clamp((t - w("c6", "times", k)) / 0.2), "c")
            # c7: fold in thirds four times: 3, 9, 27, 81 layers
            if t > S("c7"):
                ra = led * (1 - 0.55 * smooth((t - S("c8")) / 0.4))
                t0f, t1f = w("c7", "fold") - 0.1, w("c7", "times") + 0.15
                steps = [t0f + k * (t1f - t0f) / 3.0 for k in range(4)]
                n = sum(1 for ts in steps if t >= ts)
                layers = 3 ** n
                th = min(14.0, 160.0 / layers)
                sq = max([math.sin(math.pi * clamp((t - ts) / 0.3)) for ts in steps if t >= ts] + [0.0])
                c.save(); c.translate(1330, 640); c.scale(1 + 0.08 * sq, 1 - 0.1 * sq); c.translate(-1330, -640)
                stack_side(c, 1180, 640, 300, layers, th, 0.0, ra)
                c.restore()
                for k, ts in enumerate(steps):
                    count_token(c, k + 1, 1560 + k * 62, 540, t, ts, ra, r=26)
                lab = f"{layers} layers" if n else "1 sheet"
                text(c, lab, 1650, 624, "ch_b", 44, INK, ra, "c")
                if t > w("c7", "eighty-one", 1) - 0.05:
                    pencil_ellipse(c, 1650, 608, 126, 38, clamp((t - w("c7", "eighty-one", 1) + 0.05) / 0.4), seed=7, a=ra)
            # c8: one step
            if t > S("c8"):
                tk = w("c8", "one")
                if t > tk - 0.05:
                    u = clamp((t - tk + 0.05) / 0.3)
                    num_card(c, "5", 1180, 770, TEAL, led, w=110, h=110, size=64, sc=lerp(0.6, 1.0, out_back(u)))
                    count_token(c, 1, 1180, 688, t, tk + 0.05, led, r=26)
                    text(c, "one step", 1260, 790, "ch_i", 40, INK, led * clamp((t - w("c8", "step")) / 0.3))
            c.restore()
        # ================= phase C: log of 1, and log of 1/8 by cutting (96.4-115.2)
        phC = window(t, S("c9") - 0.3, S("c12") + 0.4, 0.3, 0.6)
        if phC > 0.01:
            c.drawLine(80, FL, 1840, FL, paint(INK, phC * 0.6, stroke=2.4))
            px = 560.0
            t_cut = [C("cut") + 0.05, w("c11", "sheet") - 0.05, w("c11", "times") + 0.15]
            holding = S("c11") + 0.2 < t
            shrug = math.sin(math.pi * clamp((t - C("none") + 0.1) / 1.1))
            pose = dict(x=px, y=FL, face=1, scale=1.1, seed=0.1, look=(8, -3), mouth="smile")
            if shrug > 0.01 and not holding:
                pose.update(hand_l=(px - 110, FL - 250 - 30 * shrug), hand_r=(px + 120, FL - 250 - 30 * shrug), brow=shrug, mouth="flat")
            # the sheet Pleat holds (c11), cut three times
            pw_, ph_ = 160.0, 210.0
            ncut = sum(1 for tc in t_cut if t > tc + 0.3)
            cw, chh = pw_, ph_
            for k in range(ncut):
                if k % 2 == 0: cw /= 2
                else: chh /= 2
            shx, shy = px + 78, FL - 380
            hold_a = phC * smooth((t - S("c11") - 0.1) / 0.4)
            if holding:
                pose.update(hand_r=(shx, shy + min(chh, ph_) * 0.4), look=(9, 2))
            draw_pleat(c, pose, t, phC)
            if holding and hold_a > 0.01:
                if t > w("c11", "holding") - 0.1:
                    sheet_rect(c, shx, shy, pw_, ph_, hold_a * clamp((t - w("c11", "holding") + 0.1) / 0.3), dash=True)
                sheet_rect(c, shx, shy, cw, chh, hold_a)
                hand_disc(c, shx, shy + min(chh, ph_) * 0.4, hold_a, 1.1)
                # scissors and the falling halves
                for k, tc in enumerate(t_cut):
                    w_before, h_before = pw_, ph_
                    for j in range(k):
                        if j % 2 == 0: w_before /= 2
                        else: h_before /= 2
                    if tc - 0.25 < t < tc + 0.45:
                        u = clamp((t - tc + 0.1) / 0.4)
                        op = abs(math.sin(math.pi * 3 * u))
                        sa_ = clamp((t - tc + 0.25) / 0.15) * (1 - clamp((t - tc - 0.3) / 0.15))
                        if k % 2 == 0:                             # vertical cut at mid-width, top to bottom
                            scissors(c, shx + w_before / 2, shy - 30 + (h_before + 40) * u, op, hold_a * sa_, 1.0, rot=90)
                        else:                                      # horizontal cut at mid-height
                            scissors(c, shx - 30 + (w_before + 40) * u, shy + h_before / 2, op, hold_a * sa_, 1.0, rot=0)
                    if t > tc + 0.3:
                        fall = clamp((t - tc - 0.3) / 0.75)
                        if k % 2 == 0: fx0, fy0, fw, fh = shx + w_before / 2, shy, w_before / 2, h_before
                        else: fx0, fy0, fw, fh = shx, shy + h_before / 2, w_before, h_before / 2
                        landed = smooth((fall - 0.72) / 0.28)
                        sq = lerp(1, 0.2, landed)
                        cy_end = FL - 4 - fh * sq / 2
                        yy = lerp(fy0 + fh / 2, cy_end, fall * fall)
                        xx = fx0 + fw / 2 + 70 * (k + 1) * fall + 14 * math.sin(fall * 9)
                        c.save(); c.translate(xx, yy); c.rotate((25 + 20 * k) * fall * (1 - landed) * (1 if k % 2 else -1))
                        c.scale(1, sq)
                        sheet_rect(c, -fw / 2, -fh / 2, fw, fh, hold_a, lift=0.1)
                        c.restore()
                if t > w("c11", "holding") - 0.05:
                    text(c, "1/8", shx + pw_ + 26, shy + 60, "ch_b", 56, INK, hold_a * clamp((t - w("c11", "holding")) / 0.3))
            # the fold counter above Pleat
            fc = phC * clamp((t - C("none") + 0.1) / 0.3)
            if fc > 0.01:
                card(c, px - 95, FL - 590, 190, 120, fc, lift=0.3, r=10)
                eyebrow(c, "folds", px, FL - 556, fc, size=20)
                val, t_v, rgb = "0", C("none"), INK
                for k, tc in enumerate(t_cut):
                    if t > tc + 0.3: val, t_v, rgb = f"−{k + 1}", tc + 0.3, VERM
                stamp_text(c, val, px, FL - 492, "ch_b", 62, rgb, t, t_v, fc)
            # Bit brings the "1"; later holds up "do not fold"
            bt = clamp((t - S("c9")) / 1.3)
            bx = lerp(2050, 1340, out_cubic(bt))
            t_one = w("c9", "one", 1)
            card_fly0 = t_one - 0.4
            carrying = t < card_fly0
            nf = window(t, w("c11", "do") - 0.1, C("cut") + 0.35, 0.2, 0.25)
            bpose = dict(x=bx, y=FL, face=-1, scale=1.15, walk=t * 2.0 if bt < 1 else None, look=(-6, -3),
                         mouth="o" if (C("none") - 0.2 < t < C("none") + 0.8 or C("cut") < t < C("cut") + 0.6) else "smile")
            if carrying or nf > 0.05:
                bpose.update(hand_l=(bx - 40, FL - 205), hand_r=(bx + 40, FL - 205), look=(-2, -8))
            draw_bit(c, bpose, t, phC)
            if carrying:
                num_card(c, "1", bx, FL - 268, INK, phC, w=110, h=130, size=96)
            if nf > 0.01: fold_sign(c, bx, FL - 280, phC * nf)
            # equations
            e1 = phC * (1 - smooth((t - (S("c11") - 0.1)) / 0.35))
            if e1 > 0.01:
                t1 = dict(log=w("c9", "log"), arg=t_one, eq=t_one + 0.2)
                pos1 = log_expr(c, t, 960, 330, 120, "", "1", [(t_one + 0.25, "?"), (C("zero"), "0")], times=t1, a=e1, align="c")
                if card_fly0 < t < t_one:
                    (fx, fy), u = fly(t, card_fly0, t_one, (bx, FL - 268), (pos1["arg"][0] + pos1["arg"][2] / 2, 290), arc=-60)
                    num_card(c, "1", fx, fy, INK, phC, w=110, h=130, size=96, sc=lerp(1.0, 0.55, u))
                # one sheet -> one sheet: how many folds?
                dsp = e1 * window(t, w("c10", "folds") - 0.1, S("c11") + 0.2, 0.3, 0.3)
                if dsp > 0.01:
                    sheet_rect(c, 790, 470, 80, 104, dsp * clamp((t - w("c10", "one", 0)) / 0.25))
                    sheet_rect(c, 1050, 470, 80, 104, dsp * clamp((t - w("c10", "one", 1)) / 0.25))
                    pencil_path(c, [(900, 522), (960, 500), (1020, 522)], clamp((t - w("c10", "turn")) / 0.35), rgb=INK, w=3.5, arrow=True, a=dsp)
                    if t < C("none"):
                        text(c, "? folds", 960, 470, "ch_b", 36, VERM, dsp * clamp((t - w("c10", "turn")) / 0.3), "c")
                    else:
                        stamp_text(c, "0 folds", 960, 470, "ch_b", 36, VERM, t, C("none"), dsp)
                # every base
                eb = e1 * clamp((t - w("c10", "every")) / 0.3)
                if eb > 0.01:
                    card(c, 960 - 200, 630, 400, 100, eb, lift=0.25, r=10)
                    k = int(max(0.0, t - w("c10", "every")) * 3.2) % 4
                    bb = ["2", "3", "10", "7"][k]
                    log_expr(c, t, 960, 700, 58, bb, "1", "0", a=eb, align="c")
            e2 = phC * smooth((t - (S("c11") + 0.1)) / 0.3)
            if e2 > 0.01:
                t2 = dict(log=w("c11", "log"), base=w("c11", "two"), arg=w("c11", "eighth"), eq=w("c11", "eighth") + 0.2)
                log_expr(c, t, 960, 330, 120, "2", "1/8", [(w("c11", "eighth") + 0.25, "?"), (C("minus3"), "−3")], times=t2, a=e2, align="c")
        # ================= phase D: the crease ruler (115.0-122.6)
        rl = window(t, C("ruler") - 0.3, S("d1") + 1.0, 0.3, 0.3)
        if rl > 0.01:
            unroll = out_cubic(clamp((t - C("ruler") + 0.15) / 0.9))
            x0, step, ry, rh = 240.0, 240.0, 560.0, 86.0
            vals = ["1/8", "1/4", "1/2", "1", "2", "4", "8"]
            logs = ["−3", "−2", "−1", "0", "1", "2", "3"]
            t_r0, t_r1 = C("right") + 0.05, C("right") + 1.85
            t_l0, t_l1 = C("left") + 0.0, C("left") + 1.05
            rgt = clamp((t - t_r0) / (t_r1 - t_r0)); lft = clamp((t - t_l0) / (t_l1 - t_l0))
            hi = set()
            if t > C("one0"): hi.add(3)
            for k in range(1, 4):
                if rgt >= k / 3.0 - 1e-3: hi.add(3 + k)
                if lft >= k / 3.0 - 1e-3: hi.add(3 - k)
            crease_ruler(c, x0 - 70, ry, step * 6 + 140, [(70 + i * step, vals[i], logs[i]) for i in range(7)], unroll, rl, h=rh, hi=hi,
                         top_size=46, bot_size=42, inside=True)
            eyebrow(c, "multiply by 2  →", x0 + 4.5 * step, ry + rh + 150, rl * clamp((t - t_r0) / 0.4), size=22, rgb=TEAL)
            eyebrow(c, "←  divide by 2", x0 + 1.5 * step, ry + rh + 150, rl * clamp((t - t_l0) / 0.4), size=22, rgb=TEAL)
            for k in range(1, 4):
                if rgt > (k - 0.5) / 3.0:
                    text(c, "×2", x0 + (2.5 + k) * step, ry + rh + 100, "ch_b", 40, TEAL, rl * clamp((rgt - (k - 0.5) / 3.0) * 6), "c")
                if lft > (k - 0.5) / 3.0:
                    text(c, "÷2", x0 + (3.5 - k) * step, ry + rh + 100, "ch_b", 40, TEAL, rl * clamp((lft - (k - 0.5) / 3.0) * 6), "c")
            # Pleat drops onto 1 and walks right; Bit drops onto 1 and walks left
            if t > C("one0") - 0.3:
                d = clamp((t - C("one0") + 0.3) / 0.45)
                yy = lerp(-200, ry, out_back(d, 1.3)) if d < 1 else ry
                xr = x0 + (3 + 3 * in_out_cubic(rgt)) * step
                walking = 0 < rgt < 1
                draw_pleat(c, dict(x=xr, y=yy, scale=0.72, face=1, walk=t * 2.4 if walking else None, look=(6, 2),
                                   mouth="o" if d < 1 else "smile"), t, rl)
            tb = C("left") - 0.5
            if t > tb:
                d = clamp((t - tb) / 0.4)
                yy = lerp(-200, ry, out_back(d, 1.3)) if d < 1 else ry
                xb = x0 + (3 - 3 * in_out_cubic(lft)) * step
                draw_bit(c, dict(x=xb, y=yy, scale=0.85, face=-1, walk=t * 3.0 if 0 < lft < 1 else None, look=(-5, 2)), t, rl)
