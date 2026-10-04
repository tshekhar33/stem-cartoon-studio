"""Act 5 (2:39-2:57): volume against the side. The tangent's slope is the slabs' area (mixin)."""
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from film_base import *

S, E = C.start, C.end
K = "math_r"
OX, OY = 1090.0, 790.0                      # graph origin (px)
SX, SY = 175.0, 17.5                        # px per unit of side / per unit of volume


def gp_(x):                                 # graph point for side x (V = x^3)
    return OX + x * SX, OY - x ** 3 * SY


class A5Overlays:
    def a5_overlays(self, ctx, cam, t, sol):
        t_in, t_out = S("e1") - 0.3, S("f1") - 0.25
        env = window(t, t_in, t_out, 0.3, 0.5)
        if env <= 0.01: return
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        x = float(self.side(t))
        # ---------------- panel wipe-in (matte)
        pw = prog(t, S("e1"), 0.9, in_out_cubic)
        ctx.c.save(); ctx.c.clipRect(skia.Rect.MakeLTRB(980, 120, 980 + 880 * pw, 900), doAntiAlias=True)
        ctx.g.save(); ctx.g.clipRect(skia.Rect.MakeLTRB(980, 120, 980 + 880 * pw, 900), doAntiAlias=True)
        self.scrim(ctx, 960.0, 1920.0, env * 0.6)
        # ---------------- axes
        pa = prog(t, S("e1") + 0.1, 0.7, out_cubic)
        axp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2, StrokeCap=skia.Paint.kRound_Cap, Color=sk(BONE))
        axp.setAlphaf(0.62 * env)
        ctx.c.drawPath(self._line(OX - 14, OY, OX - 14 + (3.55 * SX + 14) * pa, OY), axp)
        ctx.c.drawPath(self._line(OX, OY + 14, OX, OY + 14 - (OY + 14 - 190) * pa), axp)
        for k in (1, 2, 3):
            ctx.c.drawPath(self._line(OX + k * SX, OY - 6, OX + k * SX, OY + 6), axp)
            draw_text(ctx, str(k), OX + k * SX, OY + 44, K, 30, BONE, alpha=0.7 * env * pa, align="c", reg=False)
        for v in (8, 27):
            ctx.c.drawPath(self._line(OX - 6, OY - v * SY, OX + 6, OY - v * SY), axp)
            draw_text(ctx, str(v), OX - 18, OY - v * SY + 10, K, 30, BONE, alpha=0.7 * env * pa, align="r", reg=False)
        self.label(ctx, "SIDE", OX + 3.55 * SX, OY + 44, t, S("e1") + 0.3, alpha=0.62 * env, size=22, align="r", rid="graph.xlabel")
        self.label(ctx, "VOLUME", OX + 18, 196, t, S("e1") + 0.3, alpha=0.62 * env, size=22, align="l", rid="graph.ylabel")
        # ---------------- the curve V = x^3 (trim-path draw-on)
        pc = prog(t, S("e1") + 0.6, 1.5, in_out_cubic)
        path = skia.Path(); xs = np.linspace(0, 3.12, 120)
        path.moveTo(*gp_(0.0))
        for xv in xs[1:]: path.lineTo(*gp_(float(xv)))
        pm = skia.PathMeasure(path, False); seg = skia.Path()
        pm.getSegment(0, pm.getLength() * pc, seg, True)
        cp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5.5, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color=sk(BONE))
        cp.setAlphaf(env); ctx.c.drawPath(seg, cp)
        cg = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5.0, Color=sk(BONE)); cg.setAlphaf(0.28 * env); ctx.g.drawPath(seg, cg)
        draw_text(ctx, "V = x³", OX + 3.12 * SX - 12, 236, "math_i", 40, BONE, alpha=0.8 * env * clamp((pc - 0.85) * 7), align="r", reg=False)
        # ---------------- point, tangent, slope triangle
        t_s = C("slope2")
        pp = out_back(clamp((t - t_s) / 0.45))
        px, py = gp_(x)
        slope = 3 * x * x
        if pp > 0.01:
            m = slope * SY / SX
            d = np.array([1.0, -m]); d = d / np.linalg.norm(d)
            pt_ = prog(t, t_s + 0.1, 0.55, out_cubic)
            half = 250.0 * pt_
            tp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.2, StrokeCap=skia.Paint.kRound_Cap, Color=sk(ACC))
            tp.setAlphaf(0.95 * env)
            ctx.c.drawPath(self._line(px - d[0] * half, py - d[1] * half, px + d[0] * half, py + d[1] * half), tp)
            tg = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5.0, Color=sk(ACC)); tg.setAlphaf(0.55 * env)
            ctx.g.drawPath(self._line(px - d[0] * half, py - d[1] * half, px + d[0] * half, py + d[1] * half), tg)
            dp = skia.Paint(AntiAlias=True, Color=sk(ACC_LIT)); dp.setAlphaf(env); ctx.c.drawCircle(px, py, 11 * pp * (1 + 0.12 * pulse(t, 1.4)), dp)
            gd = skia.Paint(AntiAlias=True, Color=sk(ACC_LIT)); gd.setAlphaf(0.9 * env); ctx.g.drawCircle(px, py, 14 * pp, gd)
            # slope triangle (run 1, rise = slope), only while x = 2
            tri = prog(t, t_s + 0.45, 0.6, out_cubic) * (1.0 - prog(t, C("at3") + 0.1, 0.6, in_cubic))
            if tri > 0.01:
                hx, hy = px + SX * tri, py
                vx, vy = hx, py - slope * SY * tri
                hp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.8, Color=sk(BONE), PathEffect=skia.DashPathEffect.Make([10, 7], 0))
                hp.setAlphaf(0.9 * env); ctx.c.drawPath(self._line(px, py, hx, hy), hp)
                vp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.0, StrokeCap=skia.Paint.kRound_Cap, Color=sk(ACC_LIT)); vp.setAlphaf(env)
                ctx.c.drawPath(self._line(hx, hy, vx, vy), vp)
                vg = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5.0, Color=sk(ACC_LIT)); vg.setAlphaf(0.6 * env)
                ctx.g.drawPath(self._line(hx, hy, vx, vy), vg)
                a12 = env * tri * clamp((t - w("e2", "twelve") + 0.1) * 6)
                draw_text(ctx, "12", hx + 22, (hy + vy) / 2 + 20, K, 62, ACC_LIT, alpha=a12, glow=0.8, rid="graph.rise")
                a1 = env * tri * clamp((t - w("e2", "one") + 0.1) * 6)
                draw_text(ctx, "1", (px + hx) / 2, hy + 44, K, 40, BONE, alpha=a1, align="c", rid="graph.run")
            else:
                # slope label rides the point while it moves
                sl = env * prog(t, C("at3") + 0.3, 0.6, out_cubic)
                draw_text(ctx, f"{slope:.0f}", px + 36, py + 8, K, 62, ACC_LIT, alpha=sl, glow=0.8, rid="graph.slope")
                self.label(ctx, "SLOPE", px + 36, py - 62, t, C("at3") + 0.3, alpha=0.6 * env, size=22, rid="graph.slope.label")
        ctx.c.restore(); ctx.g.restore()
        # ---------------- the link: slope == slabs (top-left readout)
        self.a5_readout(ctx, t, env, x, slope)
        # ---------------- face-area numbers on the cube's three visible faces (from the geometry)
        a_f = env * window(t, C("same") - 0.1, S("f1") - 0.4, 0.4, 0.4)
        if a_f > 0.01:
            cube = sol["cube"]
            for fi in (1, 3, 5):
                q, c0, n = cube.face_geom(fi)
                Pp, _ = cam.project(c0[None, :])
                kk = 0.75 + 0.25 * pulse(t - 0.15 * (fi // 2), 1.6)
                draw_text(ctx, f"{x * x:.0f}", float(Pp[0][0]), float(Pp[0][1]) + 18, K, 54, ACC_LIT, alpha=a_f * kk, align="c", glow=0.9, rid=f"face.area.{fi}")

    def a5_readout(self, ctx, t, env, x, slope):
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        t_same = C("same")
        a = env * window(t, t_same - 0.5, S("f1") - 0.25, 0.4, 0.5)
        if a <= 0.01: return
        RX = 96.0
        v = f"{slope:.0f}"
        p1 = out_expo(clamp((t - (t_same - 0.4)) / 0.5))
        self.label(ctx, "SLOPE", RX, 150, t, t_same - 0.4, alpha=0.62 * a, size=24, rid="ro.slope.label")
        draw_text(ctx, v, RX, 248 + (1 - p1) * 30, "disp_xb", 98, ACC, alpha=a * min(1, p1 * 1.6), glow=0.55, blur=(1 - p1) * 4, rid="ro.slope")
        p2 = out_expo(clamp((t - (t_same + 0.35)) / 0.5))
        if p2 > 0.01:
            draw_text(ctx, "=", RX + 4, 298, K, 50, GHOST, alpha=a * min(1, p2 * 1.6), reg=False)
            self.label(ctx, "THREE SLABS  3x²", RX, 352, t, t_same + 0.35, alpha=0.62 * a, size=24, rid="ro.slabs.label")
            draw_text(ctx, v, RX, 454 + (1 - p2) * 30, "disp_xb", 98, ACC, alpha=a * min(1, p2 * 1.6), glow=0.55, blur=(1 - p2) * 4, rid="ro.slabs")

    @staticmethod
    def _line(x0, y0, x1, y1):
        p = skia.Path(); p.moveTo(x0, y0); p.lineTo(x1, y1); return p
