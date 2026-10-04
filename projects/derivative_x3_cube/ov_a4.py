"""Act 3b (the six-faces objection) and Act 4 (any cube: peel, derive, survive) (mixin)."""
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from mograph.solids import Solid, accent_style, ghost_style, draw_solid
from film_base import *

S, E = C.start, C.end
K = "math_r"
LX = 1130.0


class A4Overlays:
    # ====================================================================== Act 3b: "a cube has six faces"
    def a3b_overlays(self, ctx, cam, t, sol):
        t_in, t_out = S("o1") - 0.4, S("d1") - 0.15
        env = window(t, t_in, t_out, 0.4, 0.4)
        if env <= 0.01: return
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        # --- centred growth: six slabs of half thickness (true scale) around the cube
        six = prog(t, C("six") - 0.1, 0.5, out_cubic)
        if six > 0.01:
            s = SIDE; h = 0.005
            faces = {"-x": ((-h, 0, 0), (0, s, s)), "+x": ((s, 0, 0), (s + h, s, s)),
                     "-y": ((0, -h, 0), (s, 0, s)), "+y": ((0, s, 0), (s, s + h, s)),
                     "-z": ((0, 0, -h), (s, s, 0)), "+z": ((0, 0, s), (s, s, s + h))}
            for k, (name, (lo, hi)) in enumerate(faces.items()):
                st = accent_style(alpha=0.28, glow=1.0 * (0.7 + 0.3 * pulse(t, 1.6)), edge_a=1.0, edge_w=1.7, inner=0.5)
                st.cull = name.startswith("+")
                draw_solid(ctx, cam, Solid.box(lo, hi, "cslab" + name), st, alpha_mul=six * env)
            # outward arrows (annotation, not to scale) on the three visible faces
            cen = {"+x": (s, s / 2, s / 2), "+y": (s / 2, s, s / 2), "+z": (s / 2, s / 2, s)}
            nrm = {"+x": (1, 0, 0), "+y": (0, 1, 0), "+z": (0, 0, 1)}
            for k, (name, c0) in enumerate(cen.items()):
                p = prog(t, C("six") + 0.3 + 0.12 * k, 0.5, out_cubic)
                if p <= 0: continue
                P, _ = cam.project(np.array([c0, np.array(c0) + np.array(nrm[name]) * 0.62 * p]))
                lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.4, StrokeCap=skia.Paint.kRound_Cap, Color=sk(ACC_LIT))
                lp.setAlphaf(0.95 * env); path = skia.Path(); path.moveTo(*P[0]); path.lineTo(*P[1]); ctx.c.drawPath(path, lp)
                v = P[1] - P[0]; L = float(np.linalg.norm(v))
                if L > 8:
                    u = v / L; n = np.array([-u[1], u[0]])
                    hd = skia.Path(); hd.moveTo(*(P[1] - u * 14 + n * 8)); hd.lineTo(*P[1]); hd.lineTo(*(P[1] - u * 14 - n * 8)); ctx.c.drawPath(hd, lp)
                gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.5, Color=sk(ACC_LIT)); gp.setAlphaf(0.8 * env)
                pg = skia.Path(); pg.moveTo(*P[0]); pg.lineTo(*P[1]); ctx.g.drawPath(pg, gp)
        # --- right zone: "6 FACES", then the arithmetic
        self.scrim(ctx, 1000.0, 1920.0, env * 0.8)
        p6 = out_expo(clamp((t - C("obj")) / 0.45))
        if p6 > 0:
            keep = 1.0 - 0.45 * prog(t, C("six"), 0.5, smooth)
            draw_text(ctx, "6", LX, 332 + (1 - p6) * 60, "disp_xb", 176, BONE, alpha=env * keep * min(1.0, p6 * 1.8), blur=(1 - p6) * 5, rid="count.six")
            self.label(ctx, "FACES", LX + 128, 332, t, C("obj") + 0.1, alpha=0.7 * env * keep, size=26, rid="count.six.label")
        SZ = 52
        self.tokrow(ctx, [
            dict(text="2", key=K, size=SZ, t0=w("o3", "slabs") + 0.05),
            dict(text="×", key=K, size=SZ, t0=w("o3", "slabs") + 0.25, rgb=GHOST),
            dict(text="2", key=K, size=SZ, t0=w("o3", "slabs") + 0.40),
            dict(text="×", key=K, size=SZ, t0=w("o3", "point", 0) - 0.15, rgb=GHOST),
            dict(text="0.005", key=K, size=SZ, t0=w("o3", "point", 0), rgb=ACC, glow=0.3),
            dict(text="=", key=K, size=SZ, t0=w("o3", "thick") - 0.2, rgb=GHOST),
            dict(text="0.02", key=K, size=SZ, t0=w("o3", "thick") - 0.05)], LX, 470.0, t, a_mul=env, rid="calc.six.slab")
        self.tokrow(ctx, [
            dict(text="6", key=K, size=SZ, t0=w("o3", "same", 0) - 0.1, rgb=ACC),
            dict(text="×", key=K, size=SZ, t0=w("o3", "same", 0) + 0.12, rgb=GHOST),
            dict(text="0.02", key=K, size=SZ, t0=w("o3", "same", 0) + 0.25),
            dict(text="=", key=K, size=SZ, t0=w("o3", "one") - 0.1, rgb=GHOST),
            dict(text="0.12", key=K, size=SZ + 14, t0=w("o3", "two") - 0.05, rgb=ACC, glow=0.6)], LX, 562.0, t, a_mul=env, rid="calc.six.total")
        p12 = out_expo(clamp((t - w("o3", "twelve")) / 0.5))
        if p12 > 0:
            self.label(ctx, "SAME", LX, 690, t, w("o3", "same", 1), alpha=0.7 * env, size=26, rid="calc.six.same")
            draw_text(ctx, "12", LX + 150, 700 + (1 - p12) * 40, K, 124, ACC, alpha=env * min(1.0, p12 * 1.6), glow=0.9, blur=(1 - p12) * 5, rid="calc.six.twelve")
            fl = math.exp(-((t - w("o3", "twelve") - 0.3) / 0.35) ** 2)
            if fl > 0.02: self.streak(ctx, LX + 230, 664, 460, 0.8 * fl * env)

    # ====================================================================== Act 4: any cube
    def plate_dims(self, ctx, cam, sol, t, env):
        """x, x, dx brackets anchored on the actual (exploded) slab.z plate geometry."""
        v = sol["slab.z"].v                       # box vertices: bit0=x, bit1=y, bit2=z
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        a = env * window(t, w("d2", "x", 0) - 0.2, C("t1") + 0.6, 0.01, 0.4)
        if a <= 0.01: return
        self.dim_line(ctx, cam, v[4], v[5], "x", t, w("d2", "x", 0), off=44, a_mul=a, size=32, rid="plate.x1")
        self.dim_line(ctx, cam, v[4], v[6], "x", t, w("d2", "x", 1), off=44, flip=True, a_mul=a, size=32, rid="plate.x2")
        self.dim_line(ctx, cam, v[0], v[4], "dx", t, w("d2", "dx", 0), off=34, a_mul=a, rgb=ACC, size=30, rid="plate.dx", lab_off=34)

    def a4_overlays(self, ctx, cam, t, sol):
        t_in, t_out = S("d1") - 0.3, S("e1") - 0.3
        env = window(t, t_in, t_out, 0.4, 0.45)
        if env <= 0.01: return
        w = lambda sid, word, n=0: C.word_time(sid, word, n)
        # --- cube dims become "x"; then the plate carries them
        a_c = env * window(t, C("sx"), w("d2", "each", 0) + 1.2, 0.01, 0.35)
        if a_c > 0.01:
            pos = self.dim_line(ctx, cam, (0, 0, SIDE), (SIDE, 0, SIDE), "x", t, C("sx"), a_mul=a_c, size=34, rid="dim.x.bottom")
            self.dim_line(ctx, cam, (0, 0, SIDE), (0, SIDE, SIDE), "x", t, C("sx") + 0.25, off=52, flip=True, a_mul=a_c, size=34, rid="dim.x.left")
        self.plate_dims(ctx, cam, sol, t, env)
        # --- honest scale tag
        self.label(ctx, "NOT TO SCALE", 96, 120, t, C("sx") + 0.6, alpha=0.55 * env, size=22, align="l", rid="tag.scale")
        # --- ledger
        self.scrim(ctx, 1000.0, 1920.0, env * 0.7)
        SZ = 56
        l1 = window(t, w("d2", "three", 0) - 0.3, S("e1") - 0.3, 0.3, 0.45)
        dimL1 = 1.0 - 0.55 * prog(t, C("div"), 0.5, smooth)
        a1 = env * dimL1
        r1 = self.tokrow(ctx, [
            dict(text="Δ", key="math_r", size=SZ, t0=w("d2", "three", 0) - 0.15),
            dict(text="V", key="math_i", size=SZ, t0=w("d2", "three", 0) - 0.10, gb=2),
            dict(text="=", key=K, size=SZ, t0=w("d2", "three", 0) - 0.05, rgb=GHOST, gb=20),
            dict(text="3", key=K, size=SZ, t0=w("d2", "three", 0) + 0.05, rgb=ACC, glow=0.35, gb=20),
            dict(text="x", key="math_i", size=SZ, t0=w("d2", "x", 2), rgb=ACC, glow=0.35, gb=2),
            dict(text="2", key=K, size=int(SZ * 0.6), t0=w("d2", "squared"), rgb=ACC, dy=-24, glow=0.35, gb=2),
            dict(text="dx", key="math_i", size=SZ, t0=w("d2", "dx", 1), rgb=ACC, glow=0.35, gb=6),
            dict(text="+", key=K, size=SZ, t0=w("d3", "three", 0), rgb=GHOST, gb=18),
            dict(text="3", key=K, size=SZ, t0=w("d3", "three", 1), rgb=GHOST, gb=18),
            dict(text="x", key="math_i", size=SZ, t0=w("d3", "x", 1), rgb=GHOST, gb=2),
            dict(text="dx", key="math_i", size=SZ, t0=w("d3", "dx", 2), rgb=GHOST, gb=6),
            dict(text="2", key=K, size=int(SZ * 0.6), t0=w("d3", "squared"), rgb=GHOST, dy=-24, gb=2),
            dict(text="+", key=K, size=SZ, t0=C("t3") - 0.1, rgb=GHOST, gb=18),
            dict(text="dx", key="math_i", size=SZ, t0=w("d3", "dx", 3), rgb=GHOST, gb=18),
            dict(text="3", key=K, size=int(SZ * 0.6), t0=w("d3", "cubed"), rgb=GHOST, dy=-24, gb=2)], LX, 330.0, t, a_mul=a1, rid="eq.ledger.1")
        # --- divide by dx: copies of each term fly down and lose one dx
        yb = 470.0
        td = C("div")
        gone = prog(t, C("gone"), 0.7, in_out_cubic)
        def fly(i): return (r1[i]["cx"], r1[i]["y"])
        ghost_a = env * (1.0 - gone)
        self.tokrow(ctx, [
            dict(text="Δ", key="math_r", size=SZ, t0=td + 0.05),
            dict(text="V", key="math_i", size=SZ, t0=td + 0.10, gb=2),
            dict(text="/", key=K, size=SZ, t0=td + 0.20, rgb=GHOST, gb=4),
            dict(text="dx", key="math_i", size=SZ, t0=w("d4", "dx", 0), rgb=ACC, gb=4),
            dict(text="=", key=K, size=SZ, t0=w("d4", "dx", 0) + 0.25, rgb=GHOST, gb=20)], LX, yb, t, a_mul=env, rid="eq.ledger.3.lhs")
        lhs_w = sum(typo.width(x, k, SZ) for x, k in (("Δ", "math_r"), ("V", "math_i"), ("/", K), ("dx", "math_i"), ("=", K))) + 2 + 4 + 4 + 20
        x_t1 = LX + lhs_w + 26
        survive_extra = prog(t, C("only"), 0.6, in_out_cubic)
        self.tokrow(ctx, [
            dict(text="3", key=K, size=SZ, t0=w("d4", "dx", 0) + 0.40, rgb=ACC, glow=0.45, src=fly(3)),
            dict(text="x", key="math_i", size=SZ, t0=w("d4", "dx", 0) + 0.40, rgb=ACC, glow=0.45, src=fly(4), gb=2),
            dict(text="2", key=K, size=int(SZ * 0.6), t0=w("d4", "dx", 0) + 0.40, rgb=ACC, dy=-24, glow=0.45, src=fly(5), gb=2)], x_t1, yb, t,
            a_mul=env, rid="eq.ledger.3.keep")
        x_t2 = x_t1 + typo.width("3", K, SZ) + typo.width("x", "math_i", SZ) + typo.width("2", K, int(SZ * 0.6)) + 4
        self.tokrow(ctx, [
            dict(text="+", key=K, size=SZ, t0=w("d4", "dx", 0) + 0.65, rgb=GHOST, gb=0),
            dict(text="3", key=K, size=SZ, t0=w("d4", "dx", 0) + 0.8, rgb=GHOST, src=fly(8), gb=18),
            dict(text="x", key="math_i", size=SZ, t0=w("d4", "dx", 0) + 0.8, rgb=GHOST, src=fly(9), gb=2),
            dict(text="dx", key="math_i", size=SZ, t0=w("d4", "dx", 0) + 0.8, rgb=GHOST, src=fly(10), gb=6),
            dict(text="+", key=K, size=SZ, t0=w("d4", "dx", 0) + 1.0, rgb=GHOST, gb=18),
            dict(text="dx", key="math_i", size=SZ, t0=w("d4", "dx", 0) + 1.1, rgb=GHOST, src=fly(13), gb=18),
            dict(text="2", key=K, size=int(SZ * 0.6), t0=w("d4", "dx", 0) + 1.1, rgb=GHOST, dy=-24, src=fly(14), gb=2)],
            x_t2 + 14, yb + 0.0, t, a_mul=ghost_a * (1.0 - 0.0), rid="eq.ledger.3.ghost")
        # the dissolving terms leave dust
        if 0.0 < gone < 1.0:
            for i in range(26):
                ang = (i * 2.399963) % (2 * math.pi); rr = 30 + (i * 37) % 90
                px = x_t2 + 40 + (i * 53) % 330 + math.cos(ang) * rr * gone * 0.4
                py = yb - 26 - gone * (30 + (i * 11) % 46) + math.sin(ang) * rr * gone * 0.25
                dp = skia.Paint(AntiAlias=True, Color=sk(BONE)); dp.setAlphaf(0.7 * (1 - gone) * env)
                ctx.c.drawCircle(px, py, 2.2 * (1 - gone) + 0.6, dp)
        # --- "as dx shrinks": the dial; survivor takes the stage and flies into the title
        self.label(ctx, "AS dx SHRINKS", LX, 580, t, C("gone") - 1.4, C("only") + 0.2, alpha=0.62, size=24, rid="label.shrinks", fo=0.4)
        # survivor flight: 3x^2 copy -> title equation
        t_f0, t_f1 = C("only") + 0.2, C("only") + 1.5
        pf = in_out_cubic(clamp((t - t_f0) / (t_f1 - t_f0)))
        if pf > 0.0:
            ex0, ey0, esc, eal = self.eq_pose(t)
            toks, xs, Wd = self._eq_tokens()
            tx = ex0 + (xs["c3"] + (toks["c3"].w + toks["cx"].w + toks["c2"].w) / 2) * esc
            ty = ey0 - 28
            sx0, sy0 = x_t1 + 60, yb - 14
            px = lerp(sx0, tx, pf); py = lerp(sy0, ty, pf) - math.sin(math.pi * pf) * 120
            sc = lerp(1.4, 0.7, pf)
            ctx.c.save(); ctx.c.translate(px, py); ctx.c.scale(sc, sc)
            draw_text(ctx, "3x²", 0, 0, "math_i", 78, ACC, alpha=env * (1.0 - clamp((pf - 0.9) * 10)), align="c", glow=0.9, reg=False)
            ctx.c.restore()
            if pf > 0.95:
                fl = math.exp(-((t - t_f1 - 0.15) / 0.4) ** 2)
                if fl > 0.02:
                    sh = skia.GradientShader.MakeRadial((tx, ty + 8), 120, [sk(ACC_LIT, 0.55 * fl), sk(ACC_LIT, 0.0)], [0, 1])
                    ctx.g.drawCircle(tx, ty + 8, 120, skia.Paint(Shader=sh))
        # --- the three faces' area: x^2 on each visible face, computed from the cube geometry
        a_f = env * window(t, C("only") + 1.0, S("e1") - 0.4, 0.5, 0.45)
        if a_f > 0.01:
            cube = sol["cube"]
            for fi in (1, 3, 5):                                # +x, +y, +z
                q, c0, n = cube.face_geom(fi)
                P, _ = cam.project(c0[None, :])
                pulse_k = 0.7 + 0.3 * pulse(t - 0.15 * (fi // 2), 1.6)
                x_, y_ = float(P[0][0]), float(P[0][1])
                draw_text(ctx, "x", x_ - 18, y_ + 14, "math_i", 60, ACC_LIT, alpha=a_f * pulse_k, align="c", glow=0.9, rid=f"face.x2.{fi}")
                draw_text(ctx, "2", x_ + 14, y_ - 12, K, 36, ACC_LIT, alpha=a_f * pulse_k, align="c", glow=0.9, reg=False)
