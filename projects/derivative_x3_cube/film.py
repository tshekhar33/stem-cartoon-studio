"""Why the Derivative of x^3 Is 3x^2 -- the film (core: director's timeline, camera, world, stage).
Overlays live in ov_*.py mixins. Everything is a pure function of absolute time t, keyed to narration cues."""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
from ov_common import Common
from ov_hook import HookOverlays
from ov_a1 import A1Overlays
from ov_a2 import A2Overlays
from ov_a3 import A3Overlays
from ov_a4 import A4Overlays
from ov_a5 import A5Overlays
from ov_a6 import A6Overlays

S, E = C.start, C.end

def tiny(st):
    st.fade_tiny = True
    return st


class Film(Common, HookOverlays, A1Overlays, A2Overlays, A3Overlays, A4Overlays, A5Overlays, A6Overlays):
    fps = 30

    def __init__(self, scale=1.0):
        self.scale = scale
        self.duration = C.duration
        self._tracks()

    # ------------------------------------------------------------------ timing model
    # motion-blur windows: (t0, t1, samples). Shutter 216 deg (0.6 frame); sub-frames are full renders at t+offset.
    def _blur_windows(self):
        return [(C("push") - 0.1, C("push") + 0.9, 4), (S("a1") - 0.5, S("a1") + 1.0, 4),
                (C("zoom") - 0.1, C("zoom") + 1.8, 6), (C("speck") - 0.3, C("speck") + 1.2, 4),
                (C("close") - 0.2, C("close") + 2.0, 5), (C("shrink") - 0.2, C("shrink") + 1.2, 4),
                (S("o1") - 0.7, S("o1") + 1.0, 4), (S("d1") - 0.4, S("d1") + 1.1, 4),
                (S("d2") + 0.1, S("d2") + 1.7, 4), (S("d3") + 0.1, S("d3") + 1.5, 4), (C("t3") - 0.9, C("t3") - 0.0, 3),
                (C("only") - 0.15, C("only") + 1.2, 4), (S("e1") - 0.3, S("e1") + 1.0, 4), (C("at3") + 0.3, C("at3") + 2.6, 3),
                (S("f1") - 0.3, S("f1") + 0.4, 3), (C("rect") - 0.3, C("rect") + 0.9, 3)]

    def blur_samples(self, t):
        for a, b, n in getattr(self, "_bw", None) or self._cache_bw():
            if a <= t <= b:
                return [((i / (n - 1) - 0.5) * 0.6 / self.fps, 1.0 / n) for i in range(n)]
        return [(0.0, 1.0)]

    def _cache_bw(self):
        self._bw = self._blur_windows(); return self._bw

    # ------------------------------------------------------------------ impact punches (the editor's "hit" on the sentence that lands)
    PUNCH_CUES = ("not6", "miss", "speckh", "same12", "t1", "div", "gone", "same", "at3", "three_fac", "four_fac", "nfac")

    def punch(self, t):
        """0..1: 40 ms attack, ~0.2 s decay after each landing cue. Drives a 2.2% camera punch-in, bloom swell and a chroma burst."""
        v = 0.0
        for k in self.PUNCH_CUES:
            dt = t - C(k)
            if 0.0 <= dt < 1.4: v += clamp(dt / 0.04) * math.exp(-dt / 0.2)
        return min(1.0, v)

    def bloom(self, t):
        p = self.punch(t)
        return (1.0 + 0.9 * p, 1.0 + 1.3 * p)

    def post_params(self, t):
        return dict(grain=0.018, chroma=0.9 + 2.0 * self.punch(t))

    # ------------------------------------------------------------------ director's timeline
    def _tracks(self):
        push = C("push")
        # --- the nudge dx (world units): the hook push, the dial of Act 3, symbolic dx in Act 4
        self.nudge = (Track(0.0).go(push, push + 0.8, 0.01, lambda u: spring(u, 0.5, 2.0))
                      .go(C("r2") - 0.5, C("r2") + 0.9, 0.001, in_out_cubic)
                      .go(C("twelve") - 0.3, C("twelve") + 1.3, 0.0001, in_out_cubic)
                      .go(S("o1") - 1.1, S("o1") - 0.3, 0.01, in_out_cubic)
                      .go(C("sx"), C("sx") + 0.9, 0.18, in_out_cubic)
                      .go(S("e1") - 0.4, S("e1") + 0.4, 0.01, in_out_cubic))
        # --- camera: composition shots
        self.cam_cx = (Track(1180.0).go(S("a1") - 0.5, S("a1") + 0.9, 700.0, in_out_cubic)
                       .go(C("zoom") - 0.2, C("zoom") + 1.4, 640.0, in_out_cubic)
                       .go(C("close") - 0.2, C("close") + 1.8, 430.0, in_out_cubic)
                       .go(C("shrink") - 0.3, C("shrink") + 1.0, 560.0, in_out_cubic)
                       .go(S("o1") - 0.7, S("o1") + 0.7, 700.0, in_out_cubic)
                       .go(S("d1") - 0.4, S("d1") + 1.0, 620.0, in_out_cubic)
                       .go(S("e1") - 0.3, S("e1") + 0.9, 430.0, in_out_cubic)
                       .go(S("f1") - 0.4, S("f1") + 0.9, 960.0, in_out_cubic))
        self.cam_cy = (Track(585.0).go(S("a1") - 0.5, S("a1") + 0.9, 590.0, in_out_cubic)
                       .go(S("d1") - 0.4, S("d1") + 1.0, 600.0, in_out_cubic)
                       .go(S("e1") - 0.3, S("e1") + 0.9, 700.0, in_out_cubic)
                       .go(S("f1") - 0.4, S("f1") + 0.9, 610.0, in_out_cubic))
        self.cam_dist = (Track(10.6).go(0.0, 25.0, 9.7, smooth)
                         .go(S("a1") - 0.5, S("a1") + 0.9, 9.0, in_out_cubic)
                         .go(C("zoom"), C("zoom") + 1.5, 0.55, in_out_expo)
                         .go(C("speck") - 0.3, C("speck") + 1.1, 0.24, in_out_cubic)
                         .go(C("close") - 0.2, C("close") + 1.8, 4.6, in_out_cubic)
                         .go(C("shrink") - 0.2, C("shrink") + 1.1, 1.3, in_out_cubic)
                         .go(S("o1") - 0.7, S("o1") + 0.9, 9.0, in_out_cubic)
                         .go(S("d1") - 0.4, S("d1") + 1.0, 12.0, in_out_cubic)
                         .go(S("e1") - 0.3, S("e1") + 0.9, 14.8, in_out_cubic)
                         .go(S("f1") - 0.4, S("f1") + 0.9, 13.0, in_out_cubic))
        self.cam_target = (Track([1, 1, 1]).go(C("zoom"), C("zoom") + 1.5, [2, 2, 2], in_out_expo)
                           .go(C("speck") - 0.3, C("speck") + 1.1, [2.004, 2.004, 2.004], in_out_cubic)
                           .go(C("close") - 0.2, C("close") + 1.8, [1.5, 1.5, 1.5], in_out_cubic)
                           .go(C("shrink") - 0.2, C("shrink") + 1.1, [2, 2, 2], in_out_cubic)
                           .go(S("o1") - 0.7, S("o1") + 0.9, [1, 1, 1], in_out_cubic)
                           .go(S("e1") - 0.3, S("e1") + 0.9, [1.05, 1.0, 1.05], in_out_cubic)
                           .go(C("at3") + 0.3, C("at3") + 2.5, [1.55, 1.5, 1.55], in_out_cubic))
        self.cam_az = (Track(31.0).go(0.0, 25.0, 38.0, smooth).go(S("a3"), E("a3"), 46.0, smooth)
                       .go(C("zoom") - 0.2, C("zoom") + 1.7, 14.0, in_out_cubic)
                       .go(S("o1") - 0.7, S("o1") + 0.9, 40.0, in_out_cubic))
        self.cam_el = (Track(21.0).go(S("a1") - 0.5, S("a1") + 0.9, 22.0, smooth)
                       .go(C("only") - 0.3, C("only") + 1.3, 33.0, in_out_cubic).go(S("e1") - 0.3, S("e1") + 0.9, 24.0, in_out_cubic))
        # --- stage and isolation
        self.floor_a = (Track(1.0).go(C("zoom") + 0.2, C("zoom") + 1.0, 0.0, smooth)
                        .go(C("shrink") - 0.3, C("shrink") + 0.4, 0.0, smooth)
                        .go(S("o1") - 0.6, S("o1") + 0.5, 1.0, smooth)
                        .go(S("f1") - 0.6, S("f1") + 0.4, 0.30, smooth))
        self.dim_cube = (Track(0.0).go(C("slabs3") - 0.15, C("slabs3") + 0.45, 0.86, smooth)
                         .go(S("a3"), S("a3") + 0.9, 0.15, smooth)
                         .go(C("zoom") - 0.3, C("zoom") + 0.6, 0.36, smooth)
                         .go(S("o1") - 0.6, S("o1") + 0.4, 0.0, smooth))
        self.xray = (Track(0.0).go(C("not6") - 0.1, C("not6") + 0.25, 1.0, out_cubic)
                     .go(C("not6") + 0.9, C("not6") + 1.5, 0.0, smooth)
                     .go(C("obj"), C("obj") + 0.5, 1.0, out_cubic).go(C("six") + 2.0, C("six") + 2.8, 0.0, smooth))
        self.slab_glass = (Track(0.0).go(C("push") - 0.05, C("push") + 0.15, 0.14, linear)
                           .go(S("a1") + 0.2, S("a1") + 1.0, 0.30, smooth)
                           .go(C("zoom") - 0.2, C("zoom") + 0.8, 0.07, smooth).go(S("o1") - 0.6, S("o1") + 0.5, 0.18, smooth)
                           .go(S("d1"), S("d1") + 1.0, 0.45, smooth))
        self.slab_hot = (Track(0.0).go(C("slabs3") - 0.15, C("slabs3") + 0.45, 1.0, smooth)
                         .go(S("a3"), S("a3") + 0.9, 0.12, smooth).go(C("zoom") - 0.2, C("zoom") + 0.8, 0.0, smooth)
                         .go(S("o1") - 0.6, S("o1") + 0.5, 0.1, smooth)
                         .go(S("d1"), S("d1") + 1.0, 0.35, smooth))
        # per-slab focus during Act 1 (the front slab is the one being measured)
        self.slab_focus = [Track(1.0).go(S("a1"), S("a1") + 0.6, 0.55, smooth).go(C("three") - 0.15, C("three") + 0.3, 1.0, smooth),
                           Track(1.0).go(S("a1"), S("a1") + 0.6, 0.55, smooth).go(C("three") - 0.15, C("three") + 0.3, 1.0, smooth),
                           Track(1.0)]
        # --- rods and speck: ghost presence, then lit at their cues (macro corner scene)
        self.rod_present = (Track(0.0).go(C("zoom"), C("zoom") + 1.0, 1.0, smooth).go(S("o1") - 0.6, S("o1") + 0.2, 0.0, smooth)
                            .go(C("sx") + 0.8, C("sx") + 1.6, 1.0, smooth).go(C("only") + 0.9, C("only") + 1.7, 0.0, smooth))
        self.rod_lit = [Track(0.0).go(C("rod") - 0.15, C("rod") + 0.35, 1.0, smooth).go(S("o1") - 0.7, S("o1") + 0.1, 0.0, smooth),
                        Track(0.0).go(C("rods3") + 0.55, C("rods3") + 1.05, 1.0, smooth).go(S("o1") - 0.7, S("o1") + 0.1, 0.0, smooth),
                        Track(0.0).go(C("rods3") + 0.95, C("rods3") + 1.45, 1.0, smooth).go(S("o1") - 0.7, S("o1") + 0.1, 0.0, smooth)]
        self.speck_lit = Track(0.0).go(C("speck") - 0.15, C("speck") + 0.4, 1.0, smooth).go(S("o1") - 0.7, S("o1") + 0.1, 0.0, smooth)
        self.slab_vis = (Track(1.0).go(C("six") - 0.2, C("six") + 0.3, 0.0, smooth).go(S("d1") - 0.4, S("d1") + 0.4, 1.0, smooth)
                         .go(S("e1") - 0.3, S("e1") + 0.5, 1.0, smooth))
        # --- Act 4: exploded view (slabs, rods, speck peel off along their axes) and reassembly at "only"
        self.side = Track(SIDE).go(C("at3") + 0.3, C("at3") + 2.5, 3.0, in_out_cubic)
        self.ex_slab = Track(0.0).go(S("d2") + 0.1, S("d2") + 1.6, 1.0, in_out_cubic).go(C("only") - 0.15, C("only") + 1.1, 0.0, in_out_cubic)
        self.ex_rod = Track(0.0).go(S("d3") + 0.1, S("d3") + 1.4, 1.0, in_out_cubic).go(C("only") - 0.15, C("only") + 1.0, 0.0, in_out_cubic)
        self.ex_speck = Track(0.0).go(C("t3") - 0.9, C("t3") - 0.1, 1.0, in_out_cubic).go(C("only") - 0.15, C("only") + 1.0, 0.0, in_out_cubic)

    def camera(self, t):
        breath = 1.4 * math.sin(2 * math.pi * t / 6.0)
        tg = self.cam_target(t)
        return Camera(target=tuple(float(x) for x in tg), az=float(self.cam_az(t)) + breath, el=float(self.cam_el(t)),
                      dist=float(self.cam_dist(t)) * (1.0 - 0.022 * self.punch(t)), focal=FOCAL,
                      center=(float(self.cam_cx(t)), float(self.cam_cy(t))))

    # ------------------------------------------------------------------ world objects
    def solids(self, t, d=None):
        s = float(self.side(t))
        d = float(self.nudge(t)) if d is None else d
        es, er, ek = float(self.ex_slab(t)), float(self.ex_rod(t)), float(self.ex_speck(t))
        r2 = 1.0 / math.sqrt(2.0); r3 = 1.0 / math.sqrt(3.0)
        def mv(sol, v, e):
            return sol if e < 1e-4 else sol.transformed(T=np.array(v) * e)
        return {"cube": Solid.box((0, 0, 0), (s, s, s), "cube"),
                "slab.x": mv(Solid.box((s, 0, 0), (s + d, s, s), "slab.x"), (1.15, 0, 0), es),
                "slab.y": mv(Solid.box((0, s, 0), (s, s + d, s), "slab.y"), (0, 1.15, 0), es),
                "slab.z": mv(Solid.box((0, 0, s), (s, s, s + d), "slab.z"), (0, 0, 1.15), es),
                "rod.xy": mv(Solid.box((s, s, 0), (s + d, s + d, s), "rod.xy"), (1.3 * r2, 1.3 * r2, 0), er),
                "rod.yz": mv(Solid.box((0, s, s), (s, s + d, s + d), "rod.yz"), (0, 1.3 * r2, 1.3 * r2), er),
                "rod.xz": mv(Solid.box((s, 0, s), (s + d, s, s + d), "rod.xz"), (1.3 * r2, 0, 1.3 * r2), er),
                "speck": mv(Solid.box((s, s, s), (s + d, s + d, s + d), "speck"), (1.5 * r3, 1.5 * r3, 1.5 * r3), ek)}

    ROD_NAMES = ("rod.xy", "rod.yz", "rod.xz")

    def draw_world(self, ctx, cam, t, sol, glow=True):
        """Cube, slabs, rods, speck (and the x-ray) for the current track state."""
        gl = 1.0 if glow else 0.0
        dim = float(self.dim_cube(t))
        draw_solid(ctx, cam, sol["cube"], Style(dim=dim))
        self.cube_sweep(ctx, cam, t, sol["cube"], 1.0 - min(1.0, dim * 1.6))
        xr = float(self.xray(t))
        if xr > 0.01:
            draw_solid(ctx, cam, sol["cube"], Style(light=GHOST, dark=GHOST, alpha=0.10 * xr, edge=BONE, edge_a=0.85 * xr,
                                                    edge_w=1.6, cull=False, dash=(8, 6),
                                                    only=None if self.six_view(t) else (0, 2, 4)))
        vis = prog(t, C("push") - 0.05, 0.15, linear) * float(self.slab_vis(t))
        hot = float(self.slab_hot(t)); glass = float(self.slab_glass(t))
        pulse_k = 0.65 + 0.35 * pulse(t, 1.6)
        for k, name in enumerate(("slab.x", "slab.y", "slab.z")):
            boost = math.exp(-((t - (C("slabs3") + k * 0.12) - 0.1) / 0.25) ** 2)
            fm = float(self.slab_focus[k](t))
            st = accent_style(alpha=min(0.95, (glass + 0.58 * hot + 0.25 * boost) * (0.4 + 0.6 * fm)),
                              glow=gl * min(1.4, (0.70 + 0.55 * boost + 0.25 * hot) * pulse_k * (0.35 + 0.65 * fm)),
                              edge_a=1.0, edge_w=1.8, inner=gl * hot * fm)
            draw_solid(ctx, cam, sol[name], st, alpha_mul=vis)
        rp = float(self.rod_present(t))
        if rp > 0.01:
            for k, name in enumerate(self.ROD_NAMES):
                lit = float(self.rod_lit[k](t))
                if lit < 0.99: draw_solid(ctx, cam, sol[name], tiny(ghost_style(alpha=0.30, edge_a=0.9)), alpha_mul=rp * (1 - lit))
                if lit > 0.01: draw_solid(ctx, cam, sol[name], tiny(accent_style(alpha=0.92, glow=gl * 1.2 * pulse_k, edge_a=1.0, edge_w=1.6)), alpha_mul=rp * lit)
            lit = float(self.speck_lit(t))
            if lit < 0.99: draw_solid(ctx, cam, sol["speck"], tiny(ghost_style(alpha=0.35, edge_a=1.0)), alpha_mul=rp * (1 - lit))
            if lit > 0.01: draw_solid(ctx, cam, sol["speck"], tiny(accent_style(alpha=1.0, glow=gl * 1.6 * pulse_k, edge_a=1.0, edge_w=1.4)), alpha_mul=rp * lit)

    def cube_sweep(self, ctx, cam, t, cube, k):
        """Soft specular band crossing the visible faces every 7 s (first sweep at t=0.1): keeps holds alive."""
        if k <= 0.02: return
        ph = ((t - 0.1) % 7.0) / 1.5
        if ph > 1.0 or t < 0.0: return
        P, _ = cam.project(cube.v)
        for fi in range(6):
            q, c0, n = cube.face_geom(fi)
            if not cam.facing(n, c0): continue
            pts = [tuple(P[i]) for i in cube.faces[fi]]
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            x0_, x1_ = min(xs), max(xs); y0_, y1_ = min(ys), max(ys)
            u = in_out_cubic(ph); span = (x1_ - x0_) + (y1_ - y0_)
            cx_ = x0_ - 0.2 * span + u * 1.4 * span
            path = skia.Path(); path.moveTo(*pts[0])
            for p in pts[1:]: path.lineTo(*p)
            path.close()
            sh = skia.GradientShader.MakeLinear([(cx_ - 0.22 * span, y1_), (cx_ + 0.22 * span, y0_)],
                                                [sk(BONE, 0.0), sk(BONE, 0.34 * k), sk(BONE, 0.0)], [0, 0.5, 1])
            ctx.c.save(); ctx.c.clipPath(path, doAntiAlias=True)
            ctx.c.drawRect(skia.Rect.MakeLTRB(x0_, y0_, x1_, y1_), skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kPlus))
            ctx.c.restore()

    def six_view(self, t):
        return C("obj") - 0.2 < t < C("six") + 3.0

    # ------------------------------------------------------------------ stage
    def draw_bg(self, ctx, cam, t):
        sh = skia.GradientShader.MakeRadial((cam.center[0] - 60, cam.center[1] - 120), 1250,
                                            [sk(BG1), sk(lerpc(BG1, BG0, 0.55)), sk(BG0)], [0.0, 0.5, 1.0])
        ctx.c.drawPaint(skia.Paint(Shader=sh))

    def draw_floor(self, ctx, cam, t, alpha=1.0):
        if alpha <= 0.01: return
        F = np.array([SIDE / 2, 0.0, SIDE / 2])
        fc, _ = cam.project(F)
        pool = skia.GradientShader.MakeRadial((float(fc[0][0]), float(fc[0][1]) + 10), 560,
                                              [sk((0.30, 0.22, 0.44), 0.55 * alpha), sk((0.30, 0.22, 0.44), 0.0)], [0, 1])
        ctx.c.drawPaint(skia.Paint(Shader=pool))
        lo, hi, n = -5.0, 9.0, 18
        ss = np.linspace(lo, hi, n + 1)
        for axis in (0, 1):
            for k in range(int(lo), int(hi) + 1):
                if axis == 0: pts = np.stack([ss, np.zeros_like(ss), np.full_like(ss, k)], 1)
                else: pts = np.stack([np.full_like(ss, k), np.zeros_like(ss), ss], 1)
                P, Z = cam.project(pts)
                dperp = (k - (F[2] if axis == 0 else F[0]))
                prof = np.exp(-((ss - (F[0] if axis == 0 else F[2])) ** 2 + dperp ** 2) / (2 * 4.6 ** 2))
                major = (k % 5 == 0)
                a0 = (0.26 if (k == 0) else 0.20 if major else 0.13) * alpha
                cols = [sk(BONE, float(a0 * p)) for p in prof]
                seg = np.sqrt(((P[1:] - P[:-1]) ** 2).sum(1)); cum = np.concatenate([[0], np.cumsum(seg)])
                if cum[-1] < 1: continue
                pos = (cum / cum[-1]).tolist()
                shader = skia.GradientShader.MakeLinear([tuple(P[0]), tuple(P[-1])], cols, pos)
                path = skia.Path(); path.moveTo(*P[0]); path.lineTo(*P[-1])
                ctx.c.drawPath(path, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.3, Shader=shader))

    def draw_shadow(self, ctx, cam, sol_list, t, alpha=1.0):
        if alpha <= 0.01: return
        pts = []
        for sol in sol_list:
            for v in sol.v:
                pts.append(v - LIGHT * (v[1] / LIGHT[1]))
        P, _ = cam.project(np.array(pts))
        h = hull(P)
        if len(h) < 3: return
        path = skia.Path(); path.moveTo(*h[0])
        for q in h[1:]: path.lineTo(*q)
        path.close()
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, 1), ImageFilter=skia.ImageFilters.Blur(26, 14))
        p.setAlphaf(0.50 * alpha); ctx.c.drawPath(path, p)
        sd = float(self.side(t)); base = [(0, 0, 0), (sd, 0, 0), (sd, 0, sd), (0, 0, sd)]
        Pb, _ = cam.project(np.array(base)); hb = hull(Pb)
        pb = skia.Path(); pb.moveTo(*hb[0])
        for q in hb[1:]: pb.lineTo(*q)
        pb.close()
        p2 = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, 1), ImageFilter=skia.ImageFilters.Blur(7, 5))
        p2.setAlphaf(0.55 * alpha); ctx.c.drawPath(pb, p2)

    # ------------------------------------------------------------------ main draw
    def draw(self, ctx, t):
        cam = self.camera(t)
        self.draw_bg(ctx, cam, t)
        fa = float(self.floor_a(t))
        self.draw_floor(ctx, cam, t, fa)
        sol = self.solids(t)
        self.draw_shadow(ctx, cam, [sol["cube"], sol["slab.x"], sol["slab.y"], sol["slab.z"]], t, fa)
        if self.world_visible(t):
            self.draw_world(ctx, cam, t, sol)
        for fn in (self.hook_overlays, self.a1_overlays, self.a2_overlays, self.a3_overlays, self.a3b_overlays,
                   self.a4_overlays, self.a5_overlays, self.a6_overlays):
            fn(ctx, cam, t, sol)

    def world_visible(self, t):
        return t < S("f1") - 0.2
