"""Act 3 (1:16-1:49): shrink the nudge. Ratio table, log-scale decade chart, 3 x 2^2 = 12, the derivative at 2 (mixin)."""
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from film_base import *

S, E = C.start, C.end
K = "math_r"


class A3Overlays:
    def a3_overlays(self, ctx, cam, t, sol):
        t_in, t_out = S("c1") - 0.25, S("o1") - 0.25
        env = window(t, t_in, t_out, 0.4, 0.45)
        if env <= 0.01: return
        self.scrim(ctx, 900.0, 1920.0, env * 0.95)
        self.a3_nudge_readout(ctx, t, env)
        self.a3_table(ctx, t, env)
        self.a3_chart(ctx, t, env)
        self.a3_results(ctx, t, env)

    # ------------------------------------------------------------------ nudge readout (the dial's value), bottom-left
    def a3_nudge_readout(self, ctx, t, env):
        sh = skia.GradientShader.MakeRadial((250, 872), 330, [sk(BG0, 0.62 * env), sk(BG0, 0.0)], [0, 1])
        ctx.c.drawRect(skia.Rect.MakeLTRB(0, 530, 600, 1080), skia.Paint(Shader=sh))
        self.label(ctx, "NUDGE", 96, 800, t, S("c1"), alpha=0.7 * env, size=24, rid="nudge.label")
        sw = [(S("c1"), "0.01"), (C("r2") + 0.2, "0.001"), (C("twelve") + 0.45, "0.0001")]
        for i, (t0, s) in enumerate(sw):
            t1 = sw[i + 1][0] if i + 1 < len(sw) else 1e9
            pin = out_expo(clamp((t - t0 - (0.16 if i else 0.0)) / 0.45)); pout = prog(t, t1, 0.18, in_cubic) if t1 < 1e8 else 0.0
            if pin <= 0 or pout >= 1: continue
            draw_text(ctx, s, 96, 898 + (1 - pin) * 36 - pout * 36, "disp_b", 76, ACC, alpha=min(1.0, pin * 1.6) * (1 - pout) * env,
                      blur=(1 - pin) * 4 + pout * 5, glow=0.45, rid=f"nudge.value.{i}")

    # ------------------------------------------------------------------ gain / nudge table
    def a3_table(self, ctx, t, env):
        comp = prog(t, C("tenth") - 0.5, 0.6, in_out_cubic)
        x1, x2 = 1420.0, 1470.0
        hy = lerp(222.0, 208.0, comp)
        sz = lerp(58.0, 44.0, comp)
        rows_y = [lerp(318.0, 268.0, comp), lerp(408.0, 330.0, comp), lerp(498.0, 392.0, comp)]
        dim = 1.0 - 0.45 * prog(t, C("tenth") - 0.3, 0.5, smooth) + 0.45 * prog(t, C("twelve") - 0.1, 0.5, smooth)
        self.label(ctx, "NUDGE", x1, hy, t, S("c1"), alpha=0.62 * env * dim, size=22, align="r", rid="table.h1")
        self.label(ctx, "GAIN ÷ NUDGE", x2, hy, t, S("c1") + 0.1, alpha=0.62 * env * dim, size=22, align="l", rid="table.h2")
        data = [("0.01", "12.", "0601", C("r1")), ("0.001", "12.", "006001", C("r2")), ("0.0001", "12.", "00060001", C("r2") + 2.4)]
        for (n, head, tail, t0), y in zip(data, rows_y):
            p = out_expo(clamp((t - t0) / 0.45))
            if p <= 0: continue
            a = env * dim * min(1.0, p * 1.7)
            dy = (1 - p) * 26
            draw_text(ctx, n, x1, y + dy, K, sz, ACC, alpha=a, align="r", blur=(1 - p) * 4, glow=0.25, rid=f"table.nudge.{n}")
            wh = typo.width(head, K, sz)
            draw_text(ctx, head, x2, y + dy, K, sz, BONE, alpha=a, blur=(1 - p) * 4, rid=f"table.head.{n}")
            draw_text(ctx, tail, x2 + wh, y + dy, K, sz, BONE, alpha=a * 0.45, blur=(1 - p) * 4, rid=f"table.tail.{n}")
        # final row: nudge -> 0 gives 12
        p4 = out_expo(clamp((t - C("twelve")) / 0.55))
        if p4 > 0:
            y4 = 458.0
            a4 = env * min(1.0, p4 * 1.6)
            draw_text(ctx, "→ 0", x1, y4 + (1 - p4) * 28, K, 46, ACC, alpha=a4, align="r", blur=(1 - p4) * 4, rid="table.final.nudge")
            draw_text(ctx, "12", x2, y4 + (1 - p4) * 28, K, 64, ACC, alpha=a4, glow=0.8, blur=(1 - p4) * 4, rid="table.final")
            fl = math.exp(-((t - C("twelve") - 0.35) / 0.35) ** 2)
            if fl > 0.02: self.streak(ctx, x2 + 40, y4 - 22, 360, 0.8 * fl * env)

    # ------------------------------------------------------------------ log chart: decades dropped by slabs, rods, speck
    def a3_chart(self, ctx, t, env):
        a_env = window(t, C("tenth") - 0.2, C("twelve") - 0.15, 0.4, 0.35) * env
        if a_env <= 0.01: return
        X0, W, AX = 1290.0, 520.0, 742.0
        xv = lambda v: X0 + (math.log10(v) + 9.0) / 9.0 * W
        # axis with decade ticks
        ap = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.8, Color=sk(BONE)); ap.setAlphaf(0.5 * a_env)
        path = skia.Path(); path.moveTo(X0, AX); path.lineTo(X0 + W, AX); ctx.c.drawPath(path, ap)
        for k in range(10):
            xx = X0 + k * W / 9.0
            tk = skia.Path(); tk.moveTo(xx, AX - 7); tk.lineTo(xx, AX + 7); ctx.c.drawPath(tk, ap)
        self.pow10(ctx, -9, X0, AX + 44, 30, BONE, 0.7 * a_env, rid="chart.lo")
        self.pow10(ctx, -1, X0 + 8.0 * W / 9.0, AX + 44, 30, BONE, 0.7 * a_env, rid="chart.hi")
        self.label(ctx, "VOLUME, LOG SCALE", X0 + W / 2, AX + 92, t, C("tenth"), alpha=0.55 * a_env, size=22, align="c", rid="chart.caption")
        rows = [("SLABS", 0.12, 0.012, "÷10", C("tenth"), 560.0),
                ("RODS", 0.0006, 0.000006, "÷100", C("rodsh"), 636.0),
                ("SPECK", 1e-6, 1e-9, "÷1000", C("speckh"), 712.0)]
        for name, vb, va, fac, t0, y in rows:
            pin = prog(t, t0 - 0.15, 0.35, out_cubic)
            if pin <= 0: continue
            self.label(ctx, name, 1130, y + 8, t, t0 - 0.15, alpha=0.7 * a_env, size=22, rid=f"chart.row.{name}")
            xb, xa = xv(vb), xv(va)
            slide = in_out_cubic(clamp((t - t0 - 0.35) / 0.85))
            xc = lerp(xb, xa, slide)
            # arrow trail
            if slide > 0.01:
                lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0, StrokeCap=skia.Paint.kRound_Cap, Color=sk(ACC))
                lp.setAlphaf(0.9 * a_env * pin)
                pa = skia.Path(); pa.moveTo(xb - 10, y); pa.lineTo(xc + 12, y); ctx.c.drawPath(pa, lp)
                if slide > 0.95:
                    hd = skia.Path(); hd.moveTo(xa + 12, y); hd.lineTo(xa + 26, y - 9); hd.moveTo(xa + 12, y); hd.lineTo(xa + 26, y + 9); ctx.c.drawPath(hd, lp)
            # before ring, current dot
            rp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.6, Color=sk(BONE)); rp.setAlphaf(0.85 * a_env * pin)
            ctx.c.drawCircle(xb, y, 9, rp)
            dp = skia.Paint(AntiAlias=True, Color=sk(ACC)); dp.setAlphaf(a_env * pin)
            ctx.c.drawCircle(xc, y, 8, dp)
            gp = skia.Paint(AntiAlias=True, Color=sk(ACC)); gp.setAlphaf(0.9 * a_env * pin); ctx.g.drawCircle(xc, y, 10, gp)
            lab = prog(t, t0 + 1.0, 0.4, out_back)
            if lab > 0.01:
                mx = (xb + xa) / 2
                ctx.c.save(); ctx.c.translate(mx, y - 24); ctx.c.scale(lab, lab)
                draw_text(ctx, fac, 0, 0, "mono_sb", 30, ACC, alpha=min(1.0, lab) * a_env, align="c", glow=0.4, reg=False)
                ctx.c.restore()
                if lab > 0.9 and a_env > 0.35:
                    wd = typo.width(fac, "mono_sb", 30); ctx.reg(f"chart.fac.{name}", mx - wd / 2, y - 24 - 24, mx + wd / 2, y - 24 + 7, "text")

    # ------------------------------------------------------------------ 3 x 2^2 = 12 ; the derivative at two
    def a3_results(self, ctx, t, env):
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        y = 622.0; SZ = 84
        a = env * (1.0 - 0.0)
        self.tokrow(ctx, [
            dict(text="3", key=K, size=SZ, t0=w("c5", "three"), rgb=ACC, glow=0.3),
            dict(text="×", key=K, size=SZ, t0=w("c5", "times"), rgb=GHOST),
            dict(text="2", key=K, size=SZ, t0=w("c5", "two")),
            dict(text="2", key=K, size=int(SZ * 0.6), t0=w("c5", "squared"), dy=-36, gb=3),
            dict(text="=", key=K, size=SZ, t0=w("c5", "squared") + 0.35, rgb=GHOST),
            dict(text="12", key=K, size=SZ, t0=w("c5", "squared") + 0.50, rgb=ACC, glow=0.8)], 1130.0, y, t, gap=14, a_mul=a,
            rid="calc.twelve")
        sub_p = prog(t, w("c5", "area"), 0.45, out_cubic)
        self.label(ctx, "THREE SLABS · PER UNIT OF NUDGE", 1130, y + 58, t, w("c5", "area"), alpha=0.62 * a, size=22, rid="calc.twelve.sub")
        tc = S("c6")
        self.tokrow(ctx, [
            dict(text="d", key="math_i", size=58, t0=w("c6", "derivative"), rgb=BONE),
            dict(text="/", key="math_r", size=58, t0=w("c6", "derivative") + 0.06, rgb=BONE),
            dict(text="dx", key="math_i", size=58, t0=w("c6", "derivative") + 0.12, rgb=BONE),
            dict(text="x", key="math_i", size=58, t0=w("c6", "cubed") - 0.12, rgb=BONE),
            dict(text="3", key=K, size=36, t0=w("c6", "cubed"), rgb=BONE, dy=-24, gb=3),
            dict(text="at x = 2", key="mono_m", size=26, t0=w("c6", "two"), rgb=GHOST),
            dict(text="=", key=K, size=58, t0=w("c6", "two") + 0.3, rgb=GHOST),
            dict(text="12", key=K, size=58, t0=w("c6", "two") + 0.42, rgb=ACC, glow=0.6)], 1130.0, 800.0, t, gap=12, a_mul=a,
            rid="calc.derivative.at2")
