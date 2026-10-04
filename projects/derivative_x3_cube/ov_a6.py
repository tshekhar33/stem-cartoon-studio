"""Act 6 (2:58-3:48): counting. Which factor takes the nudge? n x^(n-1). Then the rectangle: the next question (mixin)."""
import itertools
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from film_base import *

S, E = C.start, C.end
K = "math_r"
BW, BH, OPW = 166.0, 166.0, 92.0            # box, operator gap
ROW_Y = 450.0


def _rot4(a, i, j):
    R = np.eye(4); R[i, i] = R[j, j] = math.cos(a); R[i, j] = -math.sin(a); R[j, i] = math.sin(a); return R


class A6Overlays:
    # ---------------------------------------------------------------- primitives
    def box(self, ctx, cx, cy, w, h, label, t, alpha=1.0, hl=0.0, rid=None, size=92, breathe=0.0):
        if alpha <= 0.01: return
        r = skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h)
        hh = clamp(hl + breathe)
        fp = skia.Paint(AntiAlias=True, Color=sk(lerpc(BONE, ACC, hh))); fp.setAlphaf((0.07 + 0.10 * hh) * alpha)
        ctx.c.drawRoundRect(r, 16, 16, fp)
        sp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.6 + 1.6 * hh, Color=sk(lerpc(BONE, ACC, hh)))
        sp.setAlphaf((0.78 + 0.2 * hh) * alpha); ctx.c.drawRoundRect(r, 16, 16, sp)
        if hh > 0.02:
            gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.0, Color=sk(ACC)); gp.setAlphaf(0.85 * hh * alpha)
            ctx.g.drawRoundRect(r, 16, 16, gp)
        if label: draw_text(ctx, label, cx, cy + size * 0.30, "math_i", size, lerpc(BONE, ACC_LIT, hl), alpha=alpha, align="c", glow=0.5 * hl, reg=False)
        if rid and alpha > 0.35: ctx.reg(rid, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, "box")

    def box_sweep(self, ctx, t, rects, a, period=1.9, phase=0.0):
        """closed motion cycle on a resolved hold: a soft specular band sweeps across the boxes, clipped to their outlines (reading targets stay put)."""
        if a <= 0.01 or not rects: return
        xl = min(r[0] for r in rects); xr = max(r[0] + r[2] for r in rects)
        yt = min(r[1] for r in rects); yb = max(r[1] + r[3] for r in rects)
        u = ((t + phase) % period) / period
        span = (xr - xl) + 320.0
        cx = xl - 160.0 + span * in_out_cubic(clamp(u * 1.25))
        for surf, amp in ((ctx.c, 0.24), (ctx.g, 0.26)):
            surf.save()
            clip = skia.Path()
            for (x, y, w_, h_) in rects: clip.addRoundRect(skia.Rect.MakeXYWH(x, y, w_, h_), 16, 16)
            surf.clipPath(clip, doAntiAlias=True)
            sh = skia.GradientShader.MakeLinear([(cx - 90, yb), (cx + 90, yt)], [sk(BONE, 0.0), sk(BONE, amp * a), sk(BONE, 0.0)], [0.0, 0.5, 1.0])
            surf.drawRect(skia.Rect.MakeLTRB(xl - 4, yt - 4, xr + 4, yb + 4), skia.Paint(Shader=sh))
            surf.restore()

    def brace(self, ctx, x0, x1, y, a, label, rgb=ACC):
        if a <= 0.01: return
        bp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0, StrokeCap=skia.Paint.kRound_Cap, Color=sk(rgb)); bp.setAlphaf(0.9 * a)
        p = skia.Path(); p.moveTo(x0, y - 12); p.lineTo(x0, y); p.lineTo(x1, y); p.lineTo(x1, y - 12); ctx.c.drawPath(p, bp)
        draw_text(ctx, label, (x0 + x1) / 2, y + 66, "math_i", 64, rgb, alpha=a, align="c", glow=0.5, rid="brace.label")

    def tesseract(self, ctx, t, cx, cy, size, a):
        """Rotating 4D hypercube shadow: the thing you cannot draw. Closed motion cycle; the 4th-axis edges are the accent."""
        if a <= 0.01: return
        V = np.array(list(itertools.product((-1, 1), repeat=4)), float)
        R = _rot4(0.50 * t, 0, 3) @ _rot4(0.34 * t, 1, 2) @ _rot4(0.21 * t, 0, 1)
        v = V @ R.T
        k4 = 1.0 / (2.6 - 0.8 * v[:, 3]); p3 = v[:, :3] * k4[:, None] * 2.0
        ya = 0.35 * t; ca, sa = math.cos(ya), math.sin(ya)
        x3 = p3[:, 0] * ca + p3[:, 2] * sa; z3 = -p3[:, 0] * sa + p3[:, 2] * ca; y3 = p3[:, 1]
        k3 = 1.0 / (3.2 - z3 * 0.9)
        sx = cx + x3 * k3 * size; sy = cy - y3 * k3 * size
        for i, j in itertools.combinations(range(16), 2):
            d = i ^ j
            if d & (d - 1): continue                        # edges join corners differing in exactly one coordinate
            along_w = (d == 1)                              # product() index bit0 = 4th coordinate
            depth = 0.5 * (z3[i] + z3[j])
            al = a * (0.38 + 0.30 * (depth + 1.2) / 2.4)
            col = ACC if along_w else BONE
            pth = skia.Path(); pth.moveTo(float(sx[i]), float(sy[i])); pth.lineTo(float(sx[j]), float(sy[j]))
            lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.6, StrokeCap=skia.Paint.kRound_Cap, Color=sk(col))
            lp.setAlphaf(clamp(al) * (1.0 if along_w else 0.85)); ctx.c.drawPath(pth, lp)
            gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.2, Color=sk(col)); gp.setAlphaf(clamp(al) * (0.9 if along_w else 0.25)); ctx.g.drawPath(pth, gp)

    @staticmethod
    def keypos(t, keys):
        """piecewise eased path through (t, x, y, scale) keys."""
        if t <= keys[0][0]: return keys[0][1:]
        for (t0, x0, y0, s0), (t1, x1, y1, s1) in zip(keys[:-1], keys[1:]):
            if t0 <= t <= t1:
                u = in_out_cubic((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, s0 + (s1 - s0) * u
        return keys[-1][1:]

    def chip(self, ctx, t, keys, show, label="dx"):
        if t < keys[0][0] or t > keys[-1][0] or show <= 0.01: return
        x, y, sc = self.keypos(t, keys)
        a = show * min(clamp((t - keys[0][0]) / 0.25), clamp((keys[-1][0] - t) / 0.25))
        hgt = BH * sc
        rr = skia.Rect.MakeXYWH(x - 9, y - hgt / 2, 18, hgt)
        cp = skia.Paint(AntiAlias=True, Color=sk(ACC)); cp.setAlphaf(a); ctx.c.drawRoundRect(rr, 6, 6, cp)
        gp = skia.Paint(AntiAlias=True, Color=sk(ACC)); gp.setAlphaf(0.9 * a * (0.8 + 0.2 * pulse(t, 1.2))); ctx.g.drawRoundRect(rr, 6, 6, gp)
        draw_text(ctx, label, x, y - hgt / 2 - 16, "math_i", 40, ACC, alpha=a, align="c", glow=0.6, reg=False)

    # ---------------------------------------------------------------- act
    def a6_overlays(self, ctx, cam, t, sol):
        t_in = S("f1") - 0.3
        if t < t_in: return
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        env = clamp(prog(t, t_in, 0.5, smooth))
        # ---- f1: x^4 cannot be drawn: a rotating shadow of a hypercube, and the question
        a1 = env * window(t, C("x4") - 0.2, S("f2") - 0.1, 0.4, 0.5)
        if a1 > 0.01:
            drift = 1.0 + 0.05 * prog(t, C("x4"), 5.0, linear)
            self.tesseract(ctx, t, 960.0, 510.0, 250.0 * drift, a1)
            self.tokrow(ctx, [dict(text="x", key="math_i", size=170, t0=C("x4") + 0.1, gb=0),
                              dict(text="4", key=K, size=100, t0=C("x4") + 0.2, dy=-84, gb=4),
                              dict(text="?", key="disp_xb", size=170, t0=C("x4") + 0.6, rgb=GHOST, gb=50)], 960.0, 590.0, t, align="c", a_mul=a1, rid="f1.x4")
            self.label(ctx, "FOUR DIMENSIONS · NO PICTURE", 960, 880, t, w("f1", "cannot") - 0.1, alpha=0.6 * a1, size=24, align="c", rid="f1.tag")
        show = window(t, w("f2", "x", 0) - 0.15, C("nfac") + 0.2, 0.3, 0.5) * env
        if show > 0.01:
            self.a6_boxes(ctx, t, show, w)
        if t >= C("nfac") - 0.3 and t < C("rect") - 0.4:
            self.a6_general(ctx, t, env, w)
        self.a6_rect(ctx, t, env)

    # three / four boxes, the nudge chip travelling over the factors
    def a6_boxes(self, ctx, t, show, w):
        t4 = w("f3", "fourth")
        n4 = prog(t, t4 - 0.1, 0.5, out_back)
        n = 3 + (1 if n4 > 0.02 else 0)
        n_cont = 3 + clamp(n4)
        total = n_cont * BW + (n_cont - 1) * OPW
        x0 = 960.0 - total / 2 + BW / 2
        edge = lambda k: x0 + k * (BW + OPW) + BW / 2 + 13.0
        gen = prog(t, C("nfac") - 0.3, 0.5, smooth)
        show = show * (1.0 - gen)
        if show <= 0.01: return
        reveal = [w("f2", "x", 1), w("f2", "x", 2), w("f2", "x", 3), t4]
        times_op = [w("f2", "times", 0), w("f2", "times", 1), t4 + 0.05]
        # choice schedule (3 boxes, then 4)
        if t < t4 - 0.3:
            starts = [w("f2", "one") + 0.1, w("f2", "factor") + 0.7, w("f2", "other") + 0.5]; step = 1.0; cnt = 3; leave = "x²"
            keys = [(w("f2", "nudge") - 0.4, 960.0, ROW_Y - 430, 0.5), (w("f2", "nudge") + 0.35, 960.0, ROW_Y - 255, 0.5),
                    (starts[0] - 0.3, 960.0, ROW_Y - 255, 0.5), (starts[0], edge(0), ROW_Y, 1.0),
                    (starts[1] - 0.28, edge(0), ROW_Y, 1.0), (starts[1], edge(1), ROW_Y, 1.0),
                    (starts[2] - 0.28, edge(1), ROW_Y, 1.0), (starts[2], edge(2), ROW_Y, 1.0),
                    (starts[2] + step, edge(2), ROW_Y, 1.0), (starts[2] + step + 0.45, edge(2), ROW_Y - 330, 0.5)]
        else:
            starts = [w("f3", "four", 0) + 0.55 * k for k in range(4)]; step = 0.55; cnt = 4; leave = "x³"
            keys = [(starts[0] - 0.75, 960.0, ROW_Y - 430, 0.5), (starts[0] - 0.3, 960.0, ROW_Y - 255, 0.5),
                    (starts[0], edge(0), ROW_Y, 1.0)]
            for k in range(1, 4):
                keys += [(starts[k] - 0.3, edge(k - 1), ROW_Y, 1.0), (starts[k], edge(k), ROW_Y, 1.0)]
            keys += [(starts[3] + step, edge(3), ROW_Y, 1.0), (starts[3] + step + 0.45, edge(3), ROW_Y - 330, 0.5)]
        sel = -1; prog_sel = 0.0
        for k, s0 in enumerate(starts):
            if s0 <= t < s0 + step: sel = k; prog_sel = (t - s0) / step
        done = [t >= s0 + step for s0 in starts]
        # prefix  x^3 = / x^4 =   (cross-fades at "fourth")
        left = x0 - BW / 2
        sw = prog(t, t4 - 0.1, 0.3, smooth)
        for txt, sup, a_p in (("x", "3", 1.0 - sw), ("x", "4", sw)):
            ts = (w("f2", "x", 0), w("f2", "cubed"), w("f2", "is")) if sup == "3" else (t4 + 0.05, t4 + 0.10, t4 + 0.23)
            if a_p > 0.01:
                self.tokrow(ctx, [dict(text=txt, key="math_i", size=96, t0=ts[0], rgb=BONE),
                                  dict(text=sup, key=K, size=58, t0=ts[1], dy=-46, gb=3),
                                  dict(text="=", key=K, size=84, t0=ts[2], rgb=GHOST, gb=22)], left - 150, ROW_Y + 30, t,
                           align="r", a_mul=show * a_p, rid="f2.prefix" if sup == "3" else "f3.prefix")
        for k in range(n):
            cx = x0 + k * (BW + OPW)
            hl = 0.0
            if sel >= 0 and k != sel: hl = 0.9
            pin = out_back(clamp((t - reveal[k]) / 0.5)) if k < 3 else n4
            br = 0.16 * pulse(t + 0.37 * k, 2.1) * (1.0 if sel < 0 else 0.0)
            self.box(ctx, cx, ROW_Y, BW, BH, "x", t, alpha=show * min(1.0, max(0.0, pin)), hl=hl, rid=f"fac.{k}", breathe=br)
            if k < n - 1:
                po = clamp((t - times_op[k]) / 0.3)
                draw_text(ctx, "×", cx + (BW + OPW) / 2, ROW_Y + 22, K, 64, GHOST, alpha=show * po * min(1.0, max(0.0, pin)), align="c", reg=False)
        self.chip(ctx, t, keys, show)
        if sel < 0:
            rects = [(x0 + k * (BW + OPW) - BW / 2, ROW_Y - BH / 2, BW, BH) for k in range(n)
                     if t >= reveal[k] + 0.5 and (k < 3 or n4 > 0.9)]
            self.box_sweep(ctx, t, rects, show, period=1.9)
        if sel >= 0:
            others = [k for k in range(n) if k != sel]
            lab_a = show * clamp(prog_sel * 6)
            if sel == 0 or sel == n - 1:
                xa = x0 + others[0] * (BW + OPW) - BW / 2; xb = x0 + others[-1] * (BW + OPW) + BW / 2
                self.brace(ctx, xa, xb, ROW_Y + BH / 2 + 28, lab_a, leave)
            else:
                self.brace(ctx, x0 - BW / 2, x0 + BW / 2, ROW_Y + BH / 2 + 28, lab_a, "x")
                self.brace(ctx, x0 + (n - 1) * (BW + OPW) - BW / 2, x0 + (n - 1) * (BW + OPW) + BW / 2, ROW_Y + BH / 2 + 28, lab_a, "x")
        for k in range(cnt):
            fillk = 1.0 if done[k] else (clamp(prog_sel * 3) if sel == k else 0.0)
            dpx = 960.0 + (k - (cnt - 1) / 2) * 44
            op = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.4, Color=sk(BONE)); op.setAlphaf(0.7 * show * clamp((t - reveal[0] + 0.1) * 2.5))
            ctx.c.drawCircle(dpx, 720.0, 11, op)
            if fillk > 0.01:
                fp = skia.Paint(AntiAlias=True, Color=sk(ACC)); fp.setAlphaf(show * fillk); ctx.c.drawCircle(dpx, 720.0, 11 * fillk, fp)
                gp = skia.Paint(AntiAlias=True, Color=sk(ACC)); gp.setAlphaf(0.8 * show * fillk); ctx.g.drawCircle(dpx, 720.0, 13 * fillk, gp)
        if C("choices") - 0.2 <= t < t4 - 0.2:
            self.tokrow(ctx, [dict(text="3", key=K, size=104, t0=C("choices"), rgb=ACC, glow=0.5),
                              dict(text="×", key=K, size=80, t0=C("choices") + 0.12, rgb=GHOST),
                              dict(text="x", key="math_i", size=104, t0=C("choices") + 0.22, rgb=ACC, glow=0.5, gb=10),
                              dict(text="2", key=K, size=62, t0=C("choices") + 0.3, rgb=ACC, dy=-44, glow=0.5, gb=3)], 960.0, 860.0, t, align="c", a_mul=show, rid="f2.result")
        if t >= w("f3", "four", 1) - 0.2:
            self.tokrow(ctx, [dict(text="4", key=K, size=104, t0=w("f3", "four", 1), rgb=ACC, glow=0.5),
                              dict(text="×", key=K, size=80, t0=w("f3", "four", 1) + 0.1, rgb=GHOST),
                              dict(text="x", key="math_i", size=104, t0=w("f3", "x", 2), rgb=ACC, glow=0.5, gb=10),
                              dict(text="3", key=K, size=62, t0=w("f3", "cubed", 1), rgb=ACC, dy=-44, glow=0.5, gb=3)], 960.0, 860.0, t, align="c", a_mul=show, rid="f3.result")

    # n boxes: the general rule n * x^(n-1)
    def a6_general(self, ctx, t, env, w):
        a = env * window(t, C("nfac") - 0.3, C("rect") - 0.45, 0.5, 0.5)
        if a <= 0.01: return
        xs = [960 - 3 * (BW * 0.55 + 30) + k * (BW * 0.55 + 30) for k in range(7)]
        # f5 counting pass: 1, 2, 3, ..., n-1, n tick under the boxes (whole numbers), then the row dims at "Roots"
        tc0 = S("f5") + 0.05
        cnt_t = {0: tc0, 1: tc0 + 0.5, 2: tc0 + 1.0, 4: tc0 + 1.7, 5: tc0 + 2.0, 6: tc0 + 2.0}
        cnt_lab = {0: "1", 1: "2", 2: "3", 4: "n−1", 5: "n"}
        dim_row = 1.0 - 0.62 * prog(t, w("f5", "roots") - 0.1, 0.6, smooth)
        for k, xx in enumerate(xs):
            if k == 3:
                draw_text(ctx, "…", xx, ROW_Y + 30, K, 90, GHOST, alpha=a * dim_row, align="c", reg=False)
            else:
                kk = 5 if k == 6 else k
                tk = cnt_t.get(kk)
                hl_c = 0.0
                if tk is not None:
                    hl_c = math.exp(-((t - tk - 0.12) / 0.22) ** 2) * (1.0 - prog(t, w("f5", "roots") - 0.1, 0.4, smooth))
                self.box(ctx, xx, ROW_Y, BW * 0.55, BH * 0.55, "x", t, alpha=a * dim_row * min(1.0, out_back(clamp((t - C("nfac") - 0.1 * k) / 0.4))), size=52,
                         hl=0.9 * hl_c, breathe=0.2 * pulse(t + 0.31 * k, 2.0) * (1.0 - hl_c))
                if k in (0, 1, 2, 4, 6):
                    lk = {0: "1", 1: "2", 2: "3", 4: "n−1", 6: "n"}[k]
                    tt_ = cnt_t[kk if k != 6 else 5]
                    pn = out_back(clamp((t - tt_) / 0.35)) * (1.0 - prog(t, w("f5", "roots") - 0.1, 0.4, smooth))
                    if pn > 0.01 and a > 0.2:
                        draw_text(ctx, lk, xx, ROW_Y + BH * 0.55 / 2 + 62 - (1 - pn) * 16, "mono_sb", 34, ACC, alpha=a * min(1.0, pn * 1.6), align="c", glow=0.4, reg=False)
        rects = [(xx - BW * 0.55 / 2, ROW_Y - BH * 0.55 / 2, BW * 0.55, BH * 0.55) for k, xx in enumerate(xs) if k != 3]
        self.box_sweep(ctx, t, rects, a * max(dim_row, 0.9) * clamp((t - C("nfac") - 0.9) * 2.0), period=2.0, phase=0.5)
        pb = prog(t, w("f4", "n", 0) + 0.2, 0.5, out_cubic)
        if pb > 0.01:
            bp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0, StrokeCap=skia.Paint.kRound_Cap, Color=sk(BONE)); bp.setAlphaf(0.8 * a)
            p = skia.Path(); p.moveTo(xs[0] - 50, ROW_Y - 70); p.lineTo(xs[0] - 50, ROW_Y - 90)
            p.lineTo(xs[0] - 50 + (xs[-1] - xs[0] + 100) * pb, ROW_Y - 90)
            if pb > 0.97: p.lineTo(xs[-1] + 50, ROW_Y - 70)
            ctx.c.drawPath(p, bp)
            draw_text(ctx, "n  boxes", 960, ROW_Y - 116, "mono_sb", 28, BONE, alpha=a * pb, align="c", tracking=3, rid="f4.n")
        tt = w("f4", "choices")
        self.tokrow(ctx, [dict(text="n", key="math_i", size=112, t0=tt, rgb=ACC, glow=0.5 + 0.2 * pulse(t, 1.8)),
                          dict(text="·", key=K, size=96, t0=tt + 0.15, rgb=GHOST),
                          dict(text="x", key="math_i", size=112, t0=tt + 0.3, rgb=ACC, glow=0.5, gb=10),
                          dict(text="n", key="math_i", size=64, t0=w("f4", "n", 2), rgb=ACC, dy=-48, glow=0.5, gb=3),
                          dict(text="−", key=K, size=64, t0=w("f4", "minus"), rgb=ACC, dy=-48, glow=0.5, gb=3),
                          dict(text="1", key=K, size=64, t0=w("f4", "one"), rgb=ACC, dy=-48, glow=0.5, gb=3)], 960.0, 720.0, t, align="c", a_mul=a, rid="f4.result")
        a5 = env * window(t, S("f5"), C("rect") - 0.5, 0.4, 0.5)
        if a5 > 0.01:
            self.label(ctx, "WHOLE n ONLY", 960, 820, t, S("f5") + 0.1, alpha=0.8 * a5 * (0.8 + 0.2 * pulse(t, 1.6)), size=30, align="c", rgb=ACC, rid="f5.tag")
            # the limit: a dashed boundary draws on beneath the ghost examples while they drift (the claim stops here)
            pl = prog(t, w("f5", "roots"), 2.6, in_out_cubic)
            if pl > 0.01:
                dp_ = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0, StrokeCap=skia.Paint.kRound_Cap, Color=sk(GHOST),
                                 PathEffect=skia.DashPathEffect.Make([14, 10], -t * 40.0))
                dp_.setAlphaf(0.75 * a5)
                q = skia.Path(); q.moveTo(960 - 330 * pl, 946); q.lineTo(960 + 330 * pl, 946); ctx.c.drawPath(q, dp_)
            self.tokrow(ctx, [dict(text="√x", key="math_r", size=64, t0=w("f5", "roots"), rgb=GHOST),
                              dict(text=",", key=K, size=64, t0=w("f5", "roots") + 0.2, rgb=GHOST, gb=10),
                              dict(text="x", key="math_i", size=64, t0=w("f5", "fractions"), rgb=GHOST, gb=10),
                              dict(text="2/3", key="math_r", size=40, t0=w("f5", "fractions"), rgb=GHOST, dy=-30, gb=3),
                              dict(text="?", key="disp_xb", size=64, t0=w("f5", "another") + 0.2, rgb=GHOST, gb=30)], 960.0, 900.0, t, align="c", a_mul=a5, rid="f5.ghost")

    # the bridge: a rectangle whose two sides are nudged; calm right-hand zone for the end screen
    def a6_rect(self, ctx, t, env):
        t0 = C("rect")
        a = env * window(t, t0 - 0.3, 1e9, 0.5, 0.0)
        if a <= 0.01: return
        p = out_expo(clamp((t - t0) / 0.9))
        cx, cy, W, H = 560.0, 520.0, 520.0, 330.0
        ww, hh = lerp(150, W, p), lerp(150, H, p)
        r = skia.Rect.MakeXYWH(cx - ww / 2, cy - hh / 2, ww, hh)
        fp = skia.Paint(AntiAlias=True, Color=sk(BONE)); fp.setAlphaf(0.09 * a); ctx.c.drawRect(r, fp)
        sp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0, Color=sk(BONE)); sp.setAlphaf(0.92 * a); ctx.c.drawRect(r, sp)
        if p < 0.6: return
        q = clamp((p - 0.6) / 0.4)
        du = 38.0 * (0.55 + 0.45 * pulse(t, 2.4)); dv = 30.0 * (0.55 + 0.45 * pulse(t + 1.2, 2.4))
        sr = skia.Rect.MakeXYWH(cx + W / 2, cy - H / 2, du, H)
        st = skia.Rect.MakeXYWH(cx - W / 2, cy - H / 2 - dv, W, dv)
        for rr in (sr, st):
            ap = skia.Paint(AntiAlias=True, Color=sk(ACC)); ap.setAlphaf(0.85 * a * q); ctx.c.drawRect(rr, ap)
            gp = skia.Paint(AntiAlias=True, Color=sk(ACC)); gp.setAlphaf(0.9 * a * q); ctx.g.drawRect(rr, gp)
        cr = skia.Rect.MakeXYWH(cx + W / 2, cy - H / 2 - dv, du, dv)
        gp2 = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.0, Color=sk(GHOST), PathEffect=skia.DashPathEffect.Make([6, 5], 0))
        gp2.setAlphaf(0.7 * a * q); ctx.c.drawRect(cr, gp2)
        draw_text(ctx, "u", cx, cy + H / 2 + 74, "math_i", 72, BONE, alpha=a * q, align="c", glow=0.2, rid="rect.u")
        draw_text(ctx, "v", cx - W / 2 - 54, cy + 26, "math_i", 72, BONE, alpha=a * q, align="c", glow=0.2, rid="rect.v")
        draw_text(ctx, "du", cx + W / 2 + du / 2, cy + H / 2 + 74, "math_i", 56, ACC, alpha=a * q, align="c", glow=0.5, rid="rect.du")
        draw_text(ctx, "dv", cx - W / 2 - 54, cy - H / 2 - dv / 2 + 18, "math_i", 56, ACC, alpha=a * q, align="c", glow=0.5, rid="rect.dv")
        draw_text(ctx, "?", cx + W / 2 + 130, cy - H / 2 - 70, "disp_xb", 84, BONE, alpha=0.9 * a * q * (0.75 + 0.25 * pulse(t, 1.7)), align="c", rid="rect.q")
