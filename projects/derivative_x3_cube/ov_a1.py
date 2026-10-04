"""Act 1 (0:25-0:50): the small case works. Slab dimensions, magnifier lens, calculation ledger, accounting bar (mixin).
Also owns the accounting bar used by Act 2 (it closes at 'close')."""
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from film_base import *

S, E = C.start, C.end
LX = 1130.0                                   # ledger left edge (right-hand explanation zone)
ROWS = dict(r1=312.0, r2=402.0, r3=492.0, r4=612.0)
BAR = dict(x=1130.0, w=620.0, y=756.0, h=20.0)


class A1Overlays:
    def a1_overlays(self, ctx, cam, t, sol):
        self._lbl = getattr(self, "_lbl", {})
        w_end = C("zoom") - 0.1
        # --- slab dimensions (bottom "2" lives in the hook module; the vertical "2" is new)
        pos = self.dim_line(ctx, cam, (0, 0, SIDE), (0, SIDE, SIDE), "2", t, C("two2"), t1=w_end, off=52, flip=True, rid="dim.slab_b")
        if pos: self._lbl["slab_b"] = pos
        self.a1_lens(ctx, cam, t, sol)
        self.a1_ledger(ctx, t)
        self.draw_acct_bar(ctx, t)

    # ------------------------------------------------------------------ magnifier on the slab thickness
    def lens_params(self):
        return (1450.0, 604.0, 142.0)

    def a1_lens(self, ctx, cam, t, sol):
        t_open = C("thick") - 0.15
        p_open = prog(t, t_open, 0.55, linear)
        p_close = 1.0 - prog(t, C("four") + 0.65, 0.40, in_out_cubic)
        p = min(p_open, p_close)
        if p <= 0.01: return
        lx, ly, lr = self.lens_params()
        corner, _ = cam.project(np.array([[SIDE, SIDE, SIDE + 0.005]]))
        anchor = (float(corner[0][0]), float(corner[0][1]))
        camm = Camera(target=(SIDE, SIDE, SIDE), az=cam.az, el=cam.el, dist=0.40, focal=FOCAL, center=(lx, ly))
        self._lbl["lens"] = (lx, ly)

        def inner(c):
            self.draw_world(c, camm, t, sol, glow=False)
            pos = self.dim_line(c, camm, (1.985, 1.985, SIDE), (1.985, 1.985, SIDE + 0.01), "0.01", t, C("thick"), off=26,
                                rgb=ACC, size=30, rid=None, flip=False, lab_off=46)
        self.lens(ctx, (lx, ly), lr, p, inner, anchor=anchor, rid="lens.thickness")
        # caption under the lens
        draw_text(ctx, "MAGNIFIED 25×", lx, ly + lr + 40, "mono_m", 22, BONE, alpha=0.6 * clamp((p - 0.7) / 0.3), align="c",
                  tracking=6, rid="lens.caption")

    # ------------------------------------------------------------------ calculation ledger: labels fly into arithmetic
    def a1_ledger(self, ctx, t):
        a_env = window(t, C("two1") - 0.3, S("a4") - 0.25, 0.01, 0.45)
        if a_env <= 0.01: return
        K, SZ = "math_r", 58
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        side = self._lbl.get("side"); sb = self._lbl.get("slab_b"); ln = self._lbl.get("lens")
        # row 1:  2 x 2 = 4
        r1 = self.tokrow(ctx, [
            dict(text="2", key=K, size=SZ, t0=C("two1") + 0.02, src=side),
            dict(text="×", key=K, size=SZ, t0=(C("two1") + C("two2")) / 2, rgb=GHOST),
            dict(text="2", key=K, size=SZ, t0=C("two2") + 0.02, src=sb),
            dict(text="=", key=K, size=SZ, t0=C("four") - 0.12, rgb=GHOST),
            dict(text="4", key=K, size=SZ, t0=C("four") + 0.02)], LX, ROWS["r1"], t, a_mul=a_env, rid="calc.slab.area")
        # row 2:  4 x 0.01 = 0.04
        src4 = (r1[4]["cx"], r1[4]["y"])
        self.tokrow(ctx, [
            dict(text="4", key=K, size=SZ, t0=C("four") + 0.35, src=src4),
            dict(text="×", key=K, size=SZ, t0=w("a2", "times"), rgb=GHOST),
            dict(text="0.01", key=K, size=SZ, t0=w("a2", "point", 0), src=ln, rgb=ACC, glow=0.35),
            dict(text="=", key=K, size=SZ, t0=w("a2", "point", 1) - 0.14, rgb=GHOST),
            dict(text="0.04", key=K, size=SZ, t0=w("a2", "point", 1))], LX, ROWS["r2"], t, a_mul=a_env, rid="calc.slab.volume")
        # row 3:  0.04 + 0.04 + 0.04   (three slabs)
        t3 = C("three")
        self.tokrow(ctx, [
            dict(text="0.04", key=K, size=52, t0=t3),
            dict(text="+", key=K, size=52, t0=t3 + 0.10, rgb=GHOST),
            dict(text="0.04", key=K, size=52, t0=t3 + 0.20),
            dict(text="+", key=K, size=52, t0=t3 + 0.30, rgb=GHOST),
            dict(text="0.04", key=K, size=52, t0=t3 + 0.40)], LX, ROWS["r3"], t, a_mul=a_env, rid="calc.sum")
        # row 4:  = 0.12  (accent, flare)
        t4 = C("sum12")
        self.tokrow(ctx, [
            dict(text="=", key=K, size=104, t0=t4 - 0.12, rgb=GHOST),
            dict(text="0.12", key="math_r", size=104, t0=t4, rgb=ACC, glow=0.7, dur=0.5)], LX, ROWS["r4"], t, gap=24, a_mul=a_env, rid="calc.result")
        fl = math.exp(-((t - t4 - 0.2) / 0.35) ** 2)
        if fl > 0.02:                                     # anamorphic streak on the result
            self.streak(ctx, LX + 150, ROWS["r4"] - 36, 420, 0.8 * fl * a_env)

    # ------------------------------------------------------------------ accounting bar (A1 'miss' ... A2 'close')
    def draw_acct_bar(self, ctx, t):
        t_in = S("a4") - 0.1
        t_out = S("c1") - 0.15
        env = window(t, t_in, t_out, 0.01, 0.45)
        if env <= 0.01: return
        x0, W, yc, h = BAR["x"], BAR["w"], BAR["y"], BAR["h"]
        wslab = W * 0.12 / 0.120601; wrod = W * 0.0006 / 0.120601
        p_frame = prog(t, t_in + 0.1, 0.55, out_cubic)
        p_slab = prog(t, t_in + 0.45, 0.65, out_cubic)
        # label above
        self.label(ctx, "GAIN", x0, yc - 34, t, t_in + 0.1, alpha=0.62 * env, size=22, rid="bar.label")
        p_miss = prog(t, C("miss"), 0.5, out_cubic)
        # frame (a measured region: total gain 0.120601)
        fp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Color=sk(BONE))
        fp.setAlphaf(0.38 * env * min(1, p_frame * 2))
        ctx.c.drawRect(skia.Rect.MakeXYWH(x0 - 3, yc - h / 2 - 3, (W + 6) * p_frame, h + 6), fp)
        if p_slab > 0:
            sp = skia.Paint(AntiAlias=True, Color=sk(ACC)); sp.setAlphaf(0.95 * env)
            ctx.c.drawRect(skia.Rect.MakeXYWH(x0, yc - h / 2, wslab * p_slab, h), sp)
            gp = skia.Paint(AntiAlias=True, Color=sk(ACC)); gp.setAlphaf(0.5 * env)
            ctx.g.drawRect(skia.Rect.MakeXYWH(x0, yc - h / 2, wslab * p_slab, h), gp)
            draw_text(ctx, "SLABS  0.12", x0, yc + 54, "mono_sb", 26, ACC, alpha=env * clamp((p_slab - 0.8) * 5), align="l", rid="bar.slabs")
        ex = x0 + wslab                                    # right end of the slab segment
        # the sliver: the missing 0.000601 (A1), then rods (A2) and speck
        if p_miss > 0:
            rp = skia.Paint(AntiAlias=True, Color=sk(BONE)); rp.setAlphaf(env)
            ctx.c.drawRect(skia.Rect.MakeXYWH(ex, yc - h / 2, max(wrod, 3.0) * p_miss, h), rp)
            gp = skia.Paint(AntiAlias=True, Color=sk(BONE)); gp.setAlphaf(0.9 * env * (0.6 + 0.4 * pulse(t, 0.9)))
            ctx.g.drawRect(skia.Rect.MakeXYWH(ex - 3, yc - h / 2 - 6, 10, h + 12), gp)
        p_split = prog(t, C("rods3"), 0.5, out_cubic)
        p_sp = prog(t, C("speck"), 0.5, out_cubic)
        p_close = prog(t, C("close"), 0.7, in_out_cubic)
        end_x = x0 + W
        ly = yc + 52
        # callouts under the right end (right aligned, stacked)
        def callout(txt, sub, y, a, rgb=BONE):
            if a <= 0.01: return
            draw_text(ctx, txt, end_x, y, "mono_sb", 30, rgb, alpha=a * env, align="r", rid="bar.callout")
            draw_text(ctx, sub, end_x, y + 26, "mono_m", 20, BONE, alpha=0.55 * a * env, align="r", tracking=5, rid="bar.callout.sub")
        lead = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Color=sk(BONE))
        if p_miss > 0 and p_split < 0.5:
            lead.setAlphaf(0.7 * env * p_miss * (1 - p_split * 2)); pth = skia.Path(); pth.moveTo(ex + 1.5, yc + h / 2); pth.lineTo(end_x - 70, yc + 62)
            ctx.c.drawPath(pth, lead)
            callout("0.000601", "MISSING", yc + 96, p_miss * (1 - p_split * 2) * (0.75 + 0.25 * pulse(t, 1.0)))
        if p_split > 0:
            lead.setAlphaf(0.7 * env * p_split)
            pth = skia.Path(); pth.moveTo(ex + 1.5, yc + h / 2); pth.lineTo(end_x - 150, yc + 62); ctx.c.drawPath(pth, lead)
            callout("0.0006", "RODS", yc + 96, p_split)
        if p_sp > 0:
            lead.setAlphaf(0.7 * env * p_sp)
            pth = skia.Path(); pth.moveTo(ex + 3.2, yc - h / 2); pth.lineTo(end_x - 20, yc - 58); ctx.c.drawPath(pth, lead)
            dp = skia.Paint(AntiAlias=True, Color=sk(ACC_LIT)); dp.setAlphaf(env * p_sp); ctx.c.drawCircle(ex + 3.2, yc - h / 2 - 2, 3.4, dp)
            draw_text(ctx, "0.000001", end_x, yc - 68, "mono_sb", 30, ACC, alpha=p_sp * env, align="r", glow=0.4, rid="bar.speck")
            draw_text(ctx, "SPECK", end_x, yc - 98, "mono_m", 20, BONE, alpha=0.55 * p_sp * env, align="r", tracking=5, rid="bar.speck.sub")
        if p_close > 0:                                   # exact closure: total locks (the ledger carries the number)
            lk = math.exp(-((t - C("close") - 0.55) / 0.30) ** 2)
            if lk > 0.02:
                lp = skia.Paint(AntiAlias=True, Color=sk(ACC_LIT)); lp.setAlphaf(0.6 * lk * env)
                ctx.g.drawRect(skia.Rect.MakeXYWH(x0 - 12, yc - h / 2 - 12, W + 24, h + 24), lp)

    # ------------------------------------------------------------------ anamorphic streak (glow pass only + faint main)
    def streak(self, ctx, x, y, length, a):
        if a <= 0.01: return
        sh = skia.GradientShader.MakeLinear([(x - length / 2, y), (x + length / 2, y)],
                                            [sk(ACC_LIT, 0.0), sk(ACC_LIT, 1.0), sk(ACC_LIT, 0.0)], [0, 0.5, 1])
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0, Shader=sh); p.setAlphaf(min(1.0, a))
        path = skia.Path(); path.moveTo(x - length / 2, y); path.lineTo(x + length / 2, y)
        ctx.g.drawPath(path, p)
