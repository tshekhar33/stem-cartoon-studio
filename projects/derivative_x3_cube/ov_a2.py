"""Act 2 (0:51-1:15): zoom into the corner; rods, speck, and the exact accounting (mixin)."""
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from film_base import *

S, E = C.start, C.end
LX = 1130.0
RY = dict(r1=262.0, r2=342.0, r3=422.0, r4a=506.0, r4b=626.0)


class A2Overlays:
    def world_label(self, ctx, cam, pt, text, t, t0, t1, off=(70.0, -120.0), rgb=ACC, size=26, rid=None):
        """Label on a real world point (projected), with an elbow-free leader; used for ROD / SPECK callouts."""
        a = window(t, t0, t1, 0.3, 0.3)
        if a <= 0.01: return
        P, _ = cam.project(np.array([pt]))
        px, py = float(P[0][0]), float(P[0][1])
        p = prog(t, t0, 0.45, out_cubic)
        ex, ey = px + off[0] * p, py + off[1] * p
        lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.8, Color=sk(rgb)); lp.setAlphaf(0.85 * a)
        pth = skia.Path(); pth.moveTo(px, py); pth.lineTo(ex, ey); ctx.c.drawPath(pth, lp)
        dp = skia.Paint(AntiAlias=True, Color=sk(rgb)); dp.setAlphaf(a); ctx.c.drawCircle(px, py, 4.5, dp)
        gp = skia.Paint(AntiAlias=True, Color=sk(rgb)); gp.setAlphaf(0.9 * a); ctx.g.drawCircle(px, py, 6.5, gp)
        if p > 0.6:
            al = a * clamp((p - 0.6) / 0.4)
            draw_text(ctx, text, ex + (8 if off[0] >= 0 else -8), ey - 8, "mono_sb", size, rgb, alpha=al, align="l" if off[0] >= 0 else "r",
                      tracking=4, glow=0.35, rid=rid)

    def a2_overlays(self, ctx, cam, t, sol):
        if t < C("zoom") - 0.2 or t > S("c1"): return
        s = SIDE; d = float(self.nudge(t))
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        env = window(t, C("rod") - 0.6, S("c1") - 0.35, 0.4, 0.45)
        K, SZ = "math_r", 54
        # ---- object labels pinned to the real geometry
        self.world_label(ctx, cam, (s + d / 2, s + d / 2, 1.9), "ROD", t, C("rod") - 0.1, C("rods3") + 0.2, off=(-170.0, -120.0), rid="label.rod")
        self.world_label(ctx, cam, (s + d / 2, s + d / 2, 1.9), "3 RODS", t, C("rods3") + 0.2, C("speck") - 0.4, off=(-170.0, -120.0), rid="label.rods")
        self.world_label(ctx, cam, (s + d / 2, s + d / 2, s + d / 2), "SPECK", t, C("speck") + 0.1, C("close") - 0.1, off=(-190.0, -140.0), rid="label.speck")
        if env <= 0.01: return
        self.scrim(ctx, 900.0, 1920.0, env * 0.95)
        # ---- ledger (right zone)
        end_b2 = E("b2")
        r1 = self.tokrow(ctx, [
            dict(text="2", key=K, size=SZ, t0=w("b2", "two", 1)),
            dict(text="×", key=K, size=SZ, t0=w("b2", "by", 0), rgb=GHOST),
            dict(text="0.01", key=K, size=SZ, t0=w("b2", "point", 0), rgb=ACC, glow=0.3),
            dict(text="×", key=K, size=SZ, t0=w("b2", "by", 1), rgb=GHOST),
            dict(text="0.01", key=K, size=SZ, t0=w("b2", "point", 1), rgb=ACC, glow=0.3),
            dict(text="=", key=K, size=SZ, t0=end_b2 - 0.55, rgb=GHOST),
            dict(text="0.0002", key=K, size=SZ, t0=end_b2 - 0.30)], LX, RY["r1"], t, a_mul=env, rid="calc.rod")
        src = (r1[6]["cx"], r1[6]["y"])
        self.tokrow(ctx, [
            dict(text="3", key=K, size=SZ, t0=w("b3", "three")),
            dict(text="×", key=K, size=SZ, t0=w("b3", "three") + 0.22, rgb=GHOST),
            dict(text="0.0002", key=K, size=SZ, t0=w("b3", "three") + 0.35, src=src),
            dict(text="=", key=K, size=SZ, t0=w("b3", "point") - 0.12, rgb=GHOST),
            dict(text="0.0006", key=K, size=SZ, t0=w("b3", "point"), glow=0.3)], LX, RY["r2"], t, a_mul=env, rid="calc.rods")
        self.tokrow(ctx, [
            dict(text="0.01", key=K, size=SZ, t0=w("b4", "hundredth"), rgb=ACC, glow=0.3),
            dict(text="3", key=K, size=int(SZ * 0.6), t0=w("b4", "cubed"), dy=-26, gb=3),
            dict(text="=", key=K, size=SZ, t0=w("b4", "cubed") + 0.30, rgb=GHOST),
            dict(text="0.000001", key=K, size=SZ, t0=w("b4", "millionth"), glow=0.3)], LX, RY["r3"], t, gap=10, a_mul=env, rid="calc.speck")
        tc = C("close")
        self.tokrow(ctx, [
            dict(text="0.12", key=K, size=50, t0=tc, rgb=ACC),
            dict(text="+", key=K, size=50, t0=tc + 0.18, rgb=GHOST),
            dict(text="0.0006", key=K, size=50, t0=tc + 0.30),
            dict(text="+", key=K, size=50, t0=tc + 0.48, rgb=GHOST),
            dict(text="0.000001", key=K, size=50, t0=tc + 0.60)], LX, RY["r4a"], t, a_mul=env, rid="calc.sum.all")
        self.tokrow(ctx, [
            dict(text="=", key=K, size=96, t0=tc + 1.00, rgb=GHOST),
            dict(text="0.120601", key=K, size=96, t0=tc + 1.12, rgb=ACC, glow=0.75, dur=0.55)], LX, RY["r4b"], t, gap=22, a_mul=env, rid="calc.total")
        fl = math.exp(-((t - tc - 1.4) / 0.35) ** 2)
        if fl > 0.02: self.streak(ctx, LX + 260, RY["r4b"] - 34, 520, 0.8 * fl * env)
