"""Hook overlays (0:00-0:25): odometer readout, dimension bracket, 3-not-6, title equation (mixin)."""
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from film_base import *

class HookOverlays:
    def hook_overlays(self, ctx, cam, t, sol):
        self.draw_side_dim(ctx, cam, t)
        self.draw_nudge_label(ctx, cam, t)
        self.draw_readout(ctx, t)
        self.draw_three_six(ctx, t)
        self.draw_title_eq(ctx, cam, t, sol)

    def draw_side_dim(self, ctx, cam, t):
        fo = (C("push") - 0.3, 0.0)
        # bottom edge of the +z (left) face; visible from the start, bracket draws on at "two units on each side"
        a = window(t, C("side") - 0.1, C("zoom") - 0.1, 0.01, 0.4)
        if a > 0.01:
            pos = self.dim_line(ctx, cam, (0, 0, SIDE), (SIDE, 0, SIDE), "2", t, C("side"), a_mul=a, rid="dim.side")
            if pos:
                self._lbl = getattr(self, "_lbl", {}); self._lbl["side"] = pos

    def draw_nudge_label(self, ctx, cam, t):
        t0 = C("hund")
        a = window(t, t0, C.start("a1") - 0.1, 0.35, 0.45)
        if a < 0.01: return
        A, _ = cam.project(np.array([[SIDE + 0.01, SIDE, SIDE * 0.5]]))
        ax, ay = float(A[0][0]), float(A[0][1])
        p = prog(t, t0, 0.5, out_cubic)
        ex, ey = ax + 120, ay - 105
        lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.0, Color=sk(ACC))
        lp.setAlphaf(0.9 * a); path = skia.Path(); path.moveTo(ax, ay); path.lineTo(ax + (ex - ax) * p, ay + (ey - ay) * p)
        ctx.c.drawPath(path, lp)
        dp = skia.Paint(AntiAlias=True, Color=sk(ACC)); dp.setAlphaf(a); ctx.c.drawCircle(ax, ay, 4.5, dp)
        gp = skia.Paint(AntiAlias=True, Color=sk(ACC)); gp.setAlphaf(0.9 * a); ctx.g.drawCircle(ax, ay, 6, gp)
        if p > 0.7:
            draw_text(ctx, "+0.01", ex + 10, ey - 6, "mono_sb", 34, ACC, alpha=a * clamp((p - 0.7) / 0.3), glow=0.5, rid="dim.nudge")

    def draw_readout(self, ctx, t):
        RX = 96.0
        fade = 1.0 - 0.78 * prog(t, C.start("h5") - 0.1, 0.5, smooth) - 0.22 * prog(t, C.start("a1") - 0.1, 0.5, smooth)   # context level during h5, gone at Act 1
        # VOLUME
        t_vol = C("vol")
        new_vol = prog(t, C("count") - 0.25, 0.3, smooth)
        self.label(ctx, "VOLUME", RX, 104, t, t_vol - 0.2, alpha=0.62 * (1 - new_vol) * fade, rid="readout.volume.label")
        self.label(ctx, "NEW VOLUME", RX, 104, t, C("count") - 0.15, alpha=0.62 * fade, rid="readout.volume.label2")
        chars = list("8.120601")
        w = lambda word, n=0: C.word_time("h3", word, n)
        times = [C.word_time("h1", "eight"), w("point"), w("one", 0), w("two"), w("oh", 0), w("six"), w("oh", 1), w("one", 1)]
        self.number_row(ctx, chars, times, RX, 262, "disp_xb", 150, lambda i: (BONE, fade, 0.0), t, rid="readout.volume")
        # GAIN (? -> 0.120601, "0.12" lights up, the tail dims: it is the part that goes missing later)
        t_gain = C("push") + 0.45
        t_num = w("one", 1) + 0.35
        self.label(ctx, "GAIN", RX, 360, t, t_gain, alpha=0.62 * fade, rid="readout.gain.label")
        q_a = window(t, t_gain, t_num, 0.35, 0.25) * fade
        if q_a > 0.01:
            br = 0.78 + 0.22 * math.sin(2 * math.pi * t / 1.7)
            draw_text(ctx, "?", RX + 6, 484 + (1 - prog(t, t_gain, 0.45, out_expo)) * 40, "disp_xb", 120, BONE, alpha=q_a * br, rid="readout.gain.q")
        gch = list("0.120601")
        gtimes = [t_num + 0.05 * i for i in range(8)]
        hl = prog(t, C("pt12"), 0.35, smooth)
        def gcolor(i):
            if i < 4: return (lerpc(BONE, ACC, hl), fade, 0.55 * hl)
            return (BONE, fade * (1.0 - 0.58 * hl), 0.0)
        self.number_row(ctx, gch, gtimes, RX, 484, "disp_xb", 112, gcolor, t, rid="readout.gain")

    def draw_three_six(self, ctx, t):
        t3 = C.start("h5") + 0.05; t6 = C.word_time("h5", "six") - 0.05
        a = window(t, t3, C.word_time("h5", "derivative") - 0.08, 0.01, 0.28)
        if a < 0.01: return
        p3 = out_expo(clamp((t - t3) / 0.35))
        draw_text(ctx, "3", 96, 648 + (1 - p3) * 70, "disp_xb", 168, ACC, alpha=a * p3, glow=0.6, rid="count.3")
        self.label(ctx, "FACES", 100, 706, t, t3 + 0.1, alpha=0.70 * a, rid="count.label")
        p6 = out_expo(clamp((t - t6) / 0.35))
        if p6 > 0:
            draw_text(ctx, "6", 330, 648 + (1 - p6) * 70, "disp_xb", 168, GHOST, alpha=0.55 * a * p6, rid="count.6")
            ps = prog(t, t6 + 0.18, 0.28, out_cubic)
            if ps > 0:
                sp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap, Color=sk(BONE))
                sp.setAlphaf(0.95 * a); path = skia.Path(); path.moveTo(318, 668); path.lineTo(318 + 98 * ps, 668 - 112 * ps)
                ctx.c.drawPath(path, sp)

    # ---- title equation  d/dx x^3 = 3x^2, built from the slabs' light
    def _eq_tokens(self):
        if hasattr(self, "_eqtok"): return self._eqtok
        M = 88
        def T(txt, key, size, rgb, dy=0.0): return typo.Tok(txt, key, size, rgb, dy)
        toks = [
            ("d", T("d", "math_i", M, BONE)), ("/", T("/", "math_r", M, BONE)), ("dd", T("d", "math_i", M, BONE)), ("dx", T("x", "math_i", M, BONE)),
            ("x", T("x", "math_i", M, BONE)), ("x3", T("3", "math_r", int(M * 0.62), BONE, -M * 0.42)),
            ("eq", T("=", "math_r", M, BONE)),
            ("c3", T("3", "math_r", M, ACC)), ("cx", T("x", "math_i", M, ACC)), ("c2", T("2", "math_r", int(M * 0.62), ACC, -M * 0.42)),
        ]
        gaps = {"d": 2, "/": 2, "dd": 2, "dx": 34, "x": 3, "x3": 30, "eq": 26, "c3": 3, "cx": 3, "c2": 0}
        xs, x = {}, 0.0
        for k, tk in toks:
            xs[k] = x; x += tk.w + gaps[k]
        self._eqtok = ({k: tk for k, tk in toks}, xs, x)
        return self._eqtok

    def _eq_times(self):
        w = lambda word, n=0: C.word_time("h5", word, n)
        return {"d": w("derivative") - 0.05, "/": w("derivative") + 0.05, "dd": w("derivative") + 0.12, "dx": w("derivative") + 0.2,
                "x": w("x", 0), "x3": w("cubed"), "eq": w("is", 1), "c3": w("three", 1), "cx": w("x", 1), "c2": w("squared")}

    def eq_pose(self, t):
        """big at the lower left while it is built, then parked top-right as the course's promise."""
        park = prog(t, C.start("a1") - 0.05, 0.9, in_out_cubic)
        toks, xs, W = self._eq_tokens()
        big = (96.0, 668.0, 1.0)
        sc = 0.56
        parked = (1824.0 - W * sc, 150.0, sc)
        x = big[0] + (parked[0] - big[0]) * park; y = big[1] + (parked[1] - big[1]) * park; s_ = 1 + (sc - 1) * park
        vis = clamp(1.0 - prog(t, C("zoom") - 0.3, 0.4, smooth) + prog(t, C.start("d1") - 0.3, 0.5, smooth))
        hero = prog(t, C("only") + 1.3, 0.5, smooth)
        keep = 1.0 - prog(t, C.start("e1") - 0.35, 0.4, smooth)
        return x, y, s_, (((1.0 - 0.45 * park) * (1 - hero) + hero) * vis) * keep

    def draw_title_eq(self, ctx, cam, t, sol):
        if t < C.word_time("h5", "derivative") - 0.5: return
        toks, xs, W = self._eq_tokens(); times = self._eq_times()
        x0, y0, sc, al = self.eq_pose(t)
        ctx.c.save(); ctx.c.translate(x0, y0); ctx.c.scale(sc, sc)
        ctx.g.save(); ctx.g.translate(x0, y0); ctx.g.scale(sc, sc)
        for k, tk in toks.items():
            p = out_expo(clamp((t - times[k]) / 0.38))
            if p <= 0: continue
            gl = (0.55 + 0.9 * prog(t, C("only") + 1.3, 0.5, smooth)) if k in ("c3", "cx", "c2") else 0.0
            typo.draw_tok(ctx, tk, xs[k], 0 + (1 - p) * 34, alpha=al * min(1.0, p * 1.7), blur=(1 - p) * 5, glow=gl,
                          rid=None)
        ctx.c.restore(); ctx.g.restore()
        ctx.reg("eq.title", x0, y0 - 88 * sc * 0.8, x0 + W * sc, y0 + 88 * sc * 0.22, "text")
        # light trails: the three slabs feed the right-hand side
        tt0 = C.word_time("h5", "cubed")
        for k, name in enumerate(("slab.x", "slab.y", "slab.z")):
            ts = tt0 - 0.35 + k * 0.10; dur = 0.85
            if not (ts <= t <= ts + dur + 0.35): continue
            S0, _ = cam.project(sol[name].center[None, :]); S0 = S0[0]
            tx = x0 + (xs["c3"] + toks["c3"].w / 2) * sc; ty = y0 - 30
            P0 = np.array([float(S0[0]), float(S0[1])]); P2 = np.array([tx, ty]); P1 = (P0 + P2) / 2 + np.array([-110.0, 190.0 + 40 * k])
            for j in range(16):
                tau = in_out_cubic(clamp((t - ts - j * 0.018) / dur))
                if tau <= 0 or tau >= 1: continue
                Pp = (1 - tau) ** 2 * P0 + 2 * (1 - tau) * tau * P1 + tau ** 2 * P2
                a_ = (1 - j / 16) ** 1.5
                cp = skia.Paint(AntiAlias=True, Color=sk(ACC_LIT)); cp.setAlphaf(0.9 * a_)
                ctx.c.drawCircle(float(Pp[0]), float(Pp[1]), 6.0 * (1 - j / 22), cp)
                gp = skia.Paint(AntiAlias=True, Color=sk(ACC_LIT)); gp.setAlphaf(1.0 * a_); ctx.g.drawCircle(float(Pp[0]), float(Pp[1]), 8.0 * (1 - j / 22), gp)
