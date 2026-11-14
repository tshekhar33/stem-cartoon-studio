"""The radians Short: 9:16, 60 fps, 34.3 s. A follow-up to "Why Calculus Needs Radians".

Beats (Short clock, every cue is a word of the owner's recording, see short_timeline.py):
  0.0  hook      close-up of the DEG/RAD switch flipping with a flash; camera pulls out to the
                 calculator and the rule d/dx sin x = cos x; at "breaks" the = shatters into a red =/=
  5.8  test      radian mode, sin(0.01) typed key by key, 0.0099998, "almost exactly what you typed"
 12.6  degrees   result moves to the board, switch to DEG, retype, the guess with a countdown
 18.9  reveal    0.0001745, 57x stamp, bars 57 times apart, one silent second
 22.1  why       whip pan to a sine graph: the tangent's slope traces cos x in radians; in degrees
                 the curve stretches 57 times and the slope collapses
 27.6  question  a radius wrapped onto the rim with a "?": where does the 57 come from?
 32.2  call      the full video's thumbnail and an arrow to YouTube's Related-video link

Render (from projects/radians_short): see README.md. Env SHORT_RANGE="t0,t1" renders part of
the timeline and SHORT_TIMES="t1,t2,..." renders single frames at those times (for QA sheets).
"""
import os
import pathlib
import sys

import numpy as np
from manim import *

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from short_theme import *  # noqa: E402
from engine import *  # noqa: E402,F401
from fx import (Burst, LightHit, Ring, Shards, Sparks, Streaks, Sweep, Trim, kinetic,  # noqa: E402
                stamp)
from hero_calc import HeroCalc, decoder_nodes  # noqa: E402
from short_timeline import DURATION, FPS, w  # noqa: E402

config.frame_width = 8
config.frame_height = 8 * 16 / 9
config.background_color = STAGE_BOT

THUMB = pathlib.Path(__file__).resolve().parents[2] / "radians_long/packaging/thumbnail_A_v1.png"

# ------------------------------------------------------------------ cue times (Short clock)
T_ONE, T_SETTING, T_QUIET = w("one"), w("setting"), w("quietly")
T_BREAKS, T_A, T_RULE = w("breaks"), w("a", after=w("breaks")), w("rule")
T_EVERY, T_CALCULUS, T_STUDENT, T_MEM = w("every"), w("calculus"), w("student"), w("memorises")
T_GRAB, T_RADIAN, T_MODE = w("Grab"), w("Radian"), w("mode", after=w("Radian"))
T_SINE = w("Sine")
_tp = w("point")
RAD_KEYS = [(w("Sine"), "sin"), (w("of", after=T_SINE), "("), (w("zero", after=T_SINE), "0"),
            (_tp, "."), (w("zero", after=_tp), "0"), (w("one", after=_tp), "1"),
            (w("one", after=_tp) + 0.2, ")")]
T_YOUGET, T_EXACT = w("You get"), w("exactly")
T_WHAT, T_YOU2, T_TYPED = w("what", after=T_EXACT), w("you", after=T_EXACT), w("typed")
T_NOW, T_DEGREES = w("Now"), w("degrees")
_t0, _t1 = w("type the"), w("thing", after=w("type the"), end=True)
DEG_KEYS = [(_t0 + k * (_t1 - _t0) / 6.5, lab) for k, lab in enumerate(["sin", "(", "0", ".", "0", "1", ")"])]
T_BEFORE, T_PRESS, T_GUESS = w("Before"), w("press"), w("guess")
T_SAME, T_ANSWER = w("same answer"), w("answer", after=w("same answer"))
T_57 = w("Fifty-seven")
T_HIT = T_57 - 0.08                      # "=" lands with the impact, just before the word
T_STAMP = T_57 + 0.1
T_SMALLER, T_SMALLER_END = w("smaller"), w("smaller", end=True)
T_THAT = w("That", after=T_SMALLER)
T_57B = w("fifty-seven", after=T_THAT)
T_SLOPE, T_COSINE = w("slope"), w("cosine")
T_SINE2 = w("sine", after=T_SLOPE)
T_ONEMODE, T_NOTOTHER = w("one mode"), w("not the other")
T_AND, T_WHERE, T_DOES = w("And", after=T_NOTOTHER), w("where"), w("the", after=w("where"))
T_57C = w("fifty-seven", after=T_WHERE)
T_COMES, T_FROM, T_FROM_END = w("comes"), w("from", after=T_WHERE), w("from", after=T_WHERE, end=True)
T_YOULL, T_NEVER, T_MEMORISE = w("you'll"), w("never"), w("memorise")
T_THE2, T_AGAIN = w("the", after=T_MEMORISE), w("again")
T_AGAIN_END = w("again", end=True)
T_CTA = T_AGAIN_END + 0.05
TICKS = list(np.arange(T_GUESS, T_57 - 0.2, 0.5))      # same clock ticks as the audio

# Phrase lookup is case- and punctuation-insensitive, so a repeated word ("that", "and") can match
# too early. The spoken order is known; any cue out of order means a lookup needs an `after=`.
_ORDER = [T_ONE, T_SETTING, T_QUIET, T_BREAKS, T_A, T_RULE, T_EVERY, T_CALCULUS, T_STUDENT, T_MEM,
          T_GRAB, T_RADIAN, T_MODE, *[t for t, _ in RAD_KEYS], T_YOUGET, T_EXACT, T_WHAT, T_YOU2,
          T_TYPED, T_NOW, T_DEGREES, *[t for t, _ in DEG_KEYS], T_BEFORE, T_PRESS, T_GUESS, T_SAME,
          T_ANSWER, T_57, T_SMALLER, T_SMALLER_END, T_THAT, T_57B, T_SLOPE, T_SINE2, T_COSINE,
          T_ONEMODE, T_NOTOTHER, T_AND, T_WHERE, T_DOES, T_57C, T_COMES, T_FROM, T_FROM_END,
          T_YOULL, T_NEVER, T_MEMORISE, T_THE2, T_AGAIN, T_AGAIN_END]
assert all(a < b for a, b in zip(_ORDER, _ORDER[1:])), "a cue phrase matched out of spoken order"

T_PAN0, T_PAN1 = T_THAT - 0.13, T_THAT + 0.19          # whip pan to the graph
T_CUT = 27.62                                          # zoom cut to the circle

# ------------------------------------------------------------------ world layout
CALC = HeroCalc(scale=1.25, pos=(-0.35, 1.05))
GX, CXW = 14.0, 28.0                                   # graph and circle live off to the right
GO = np.array([GX - 3.3, 0.8])                         # graph origin (world)
XS, YS, XMAX = 0.86, 1.4, 6.6
CIRC_C, RC = np.array([CXW - 0.35, 1.3]), 2.1
RULE_C = np.array([-0.35, 5.08])


def focus(P, S, z):
    """Camera centre that puts world point P at screen point S with zoom z."""
    return np.asarray(P, float) - np.asarray(S, float) / z


C_HOOK = focus(CALC.switch_center, (-0.35, 0.25), 2.2)
C_DISP = focus(CALC.display_center, (-0.35, 2.3), 1.18)
C_BOARD = np.array([0.0, -0.3])
C_CTA = focus(CIRC_C, (-0.35, 2.55), 0.62)

ZOOM = Track((0, 2.2), (0.12, 2.2), (0.80, 1.0, out_expo), (T_GRAB, 1.05, inout_sine),
             (T_GRAB + 0.7, 1.18, inout_cubic), (T_NOW - 0.1, 1.22, inout_sine),
             (T_NOW + 0.55, 1.0, inout_cubic), (T_BEFORE, 1.0), (T_HIT - 0.04, 1.05, inout_sine),
             (T_HIT, 1.05), (T_HIT + 0.4, 1.0, out_expo), (T_PAN0, 1.0), (T_PAN1, 1.0),
             (T_CUT - 0.22, 1.03, inout_sine), (T_CUT, 2.1, in_expo), (T_CUT + 1e-4, 0.78),
             (T_CUT + 0.5, 1.0, out_expo), (T_CTA, 1.04, inout_sine), (T_CTA + 0.45, 0.62, out_expo),
             (DURATION, 0.64, inout_sine))
CENTER = Track((0, C_HOOK), (0.12, C_HOOK), (0.80, (0, 0), out_expo), (T_GRAB, (0, 0.1), inout_sine),
               (T_GRAB + 0.7, C_DISP, inout_cubic), (T_NOW - 0.1, C_DISP + (0, 0.05), inout_sine),
               (T_NOW + 0.55, C_BOARD, inout_cubic), (T_PAN0, C_BOARD),
               (T_PAN1, (GX, 0.0), inout_expo), (T_CUT - 0.22, (GX, 0.05), inout_sine),
               (T_CUT, (GX - 0.35, 1.2), in_expo), (T_CUT + 1e-4, (CXW, 0.0)),
               (T_CUT + 0.5, (CXW, 0.0), out_expo), (T_CTA, (CXW, 0.05), inout_sine),
               (T_CTA + 0.45, C_CTA, out_expo), (DURATION, C_CTA + (0, 0.03), inout_sine))

SHAKES = [(0.0, 0.10, 0.20), (T_BREAKS - 0.02, 0.07, 0.15), (T_RADIAN, 0.02, 0.10),
          (T_DEGREES, 0.02, 0.10), (T_HIT, 0.15, 0.25), (T_STAMP, 0.06, 0.15),
          (T_SMALLER, 0.05, 0.15), (T_NOTOTHER, 0.03, 0.15), (T_CTA, 0.07, 0.20)]


def shake(T):
    x = y = 0.0
    for t0, a, tau in SHAKES:
        t = T - t0
        if 0 <= t < 6 * tau:
            e = a * np.exp(-t / tau)
            x += e * (0.6 * np.sin(TAU * 23 * t) + 0.4 * np.sin(TAU * 13 * t + 1.0))
            y += e * (0.6 * np.sin(TAU * 19 * t + 2.0) + 0.4 * np.sin(TAU * 11 * t + 0.5))
    return np.array([x, y])


def to_screen(P, T):
    """Where world point P appears on screen at time T (without shake)."""
    z, c = float(ZOOM(T)), CENTER(T)
    return z * (np.asarray(P, float) - c)


MODE = Track((-1, 0.0), (0.0, 0.0), (0.09, 1.0, out_back), (T_RADIAN, 1.0),
             (T_RADIAN + 0.12, 0.0, out_back), (T_DEGREES, 0.0), (T_DEGREES + 0.12, 1.0, out_back))


def mode_col(T, rad=RAD, deg=DEG):
    return mix(rgb(rad), rgb(deg), float(np.clip(MODE(T), 0, 1)))


def hits(T, times, rise=0.02, decay=0.2):
    return max([pulse(T, t, rise, decay) for t in times] + [0.0])


# ------------------------------------------------------------------ the scene
class RadiansShort(Scene):
    def __init__(self, **kw):
        super().__init__(camera_class=FXCamera, **kw)

    def construct(self):
        self.screen = Node(fn=lambda T: {"x": 0.6 * shake(T)[0], "y": 0.6 * shake(T)[1]}, pivot=(0, 0))
        self.world = Node(fn=self.world_fn, pivot=(0, 0))
        self.stage = Node(fn=self.stage_fn, pivot=(0, 0))

        self.build_stage()
        self.build_calculator()
        self.build_hook()
        self.build_demo_overlays()
        self.build_reveal()
        self.build_graph()
        self.build_circle()
        self.build_cta()
        self.screen.add(LightHit([(0.03, 0.32, 0.10), (T_BREAKS, 0.14, 0.08), (T_HIT, 0.42, 0.12),
                               (T_CTA, 0.18, 0.10)]))
        self.screen.add(Streaks(T_PAN0 + 0.02, dur=T_PAN1 - T_PAN0 + 0.05))

        self.roots = [self.stage, self.world, self.screen]
        anchor = Rectangle(width=0.01, height=0.01, stroke_width=0, fill_opacity=0).move_to([0, 30, 0])
        anchor.add_updater(lambda m, dt: None)     # makes Manim redraw every mobject every frame
        self.add(anchor)
        for r in self.roots:
            self.add(*r.mobjects())

        times = os.environ.get("SHORT_TIMES")
        rng = os.environ.get("SHORT_RANGE")
        if times:
            self.frame_times = [float(x) for x in times.split(",")]
            self.t_offset = 0.0
            n = len(self.frame_times)
        else:
            self.frame_times = None
            t0, t1 = (float(x) for x in rng.split(",")) if rng else (0.0, DURATION)
            self.t_offset = t0
            n = round((t1 - t0) * FPS)
        self.evaluate(0.0)
        self.wait(n / FPS - 1e-4, frozen_frame=False)

    # ---- clock ---------------------------------------------------------------
    def clock(self):
        k = int(round(self.renderer.time * FPS))
        if self.frame_times is not None:
            return self.frame_times[min(k, len(self.frame_times) - 1)]
        return self.t_offset + k / FPS

    def update_to_time(self, t):
        super().update_to_time(t)
        self.evaluate(self.clock())

    def evaluate(self, T):
        for r in self.roots:
            r.evaluate(T)

    # ---- camera roots -------------------------------------------------------
    @staticmethod
    def world_fn(T):
        z, c, sh = float(ZOOM(T)), CENTER(T), shake(T)
        return {"s": z, "x": -z * c[0] + sh[0], "y": -z * c[1] + sh[1]}

    @staticmethod
    def stage_fn(T):
        z, sh = float(ZOOM(T)), shake(T)
        return {"s": 1 + 0.18 * (z - 1), "x": 0.4 * sh[0], "y": 0.4 * sh[1]}

    # ---- stage: gradient, light pools, drifting grid, floating glyphs -------
    def build_stage(self):
        st = self.stage
        bg = Rectangle(width=16, height=26, stroke_width=0).set_fill([STAGE_TOP, STAGE_BOT], 1)
        bg.set_sheen_direction(DOWN)
        st.add(Node(bg, z=-100))
        for center, col, peak, ph in [((-3.4, 5.8), "#1B5A64", 0.30, 0.0), ((3.6, -5.2), "#3E2F6E", 0.24, 1.7)]:
            g = glow_disc(center, 5.5, col, peak=peak)
            st.add(Node(g, z=-95, fn=lambda T, ph=ph: {"x": 0.5 * np.sin(0.21 * T + ph), "y": 0.4 * np.sin(0.17 * T + ph * 2)}))

        sp = 0.62
        grid = VMobject(stroke_width=0, fill_color=GRID, fill_opacity=0.15)
        for i in range(-9, 10):
            for j in range(-14, 15):
                grid.append_vectorized_mobject(Square(0.042).move_to([i * sp, j * sp, 0]))
        big_hits = [0.0, T_BREAKS, T_HIT, T_STAMP, T_NOTOTHER, T_CTA]

        def grid_fn(T):
            c = CENTER(T)
            off = -0.18 * np.asarray(c) + np.array([-0.06 * T, -0.035 * T])
            off = (off + sp / 2) % sp - sp / 2
            return {"x": off[0], "y": off[1], "op": 1.0 + 1.6 * hits(T, big_hits, 0.02, 0.3)}
        st.add(Node(grid, z=-90, fn=grid_fn, pivot=(0, 0)))

        rng = np.random.default_rng(4)
        glyphs = ["π", "sin", "cos", "57.3", "°", "rad", "d/dx", "θ", "180", "x", "1", "π/180", "∫", "Δ"]
        for k, s in enumerate(glyphs):
            m = Text(s, font=SANS, font_size=int(rng.uniform(34, 70)), color=GLYPH, weight=LIGHT)
            x0, y0 = rng.uniform(-4.6, 4.6), rng.uniform(-8.2, 8.2)
            m.move_to([x0, y0, 0])
            vy, vx = rng.uniform(0.06, 0.16), rng.uniform(-0.03, 0.03)
            op = rng.uniform(0.07, 0.12)
            rot = rng.uniform(-0.25, 0.25)
            m.rotate(rot)

            def gf(T, x0=x0, y0=y0, vx=vx, vy=vy, op=op):
                c = CENTER(T)
                x = (x0 + vx * T - 0.3 * c[0] + 5.2) % 10.4 - 5.2
                y = (y0 + vy * T - 0.3 * c[1] + 8.7) % 17.4 - 8.7
                return {"x": x - x0, "y": y - y0, "op": op}
            st.add(Node(m, z=-85, fn=gf))
        # extra darkening that tightens during the guess
        vig = Circle(radius=9.2, stroke_width=0, fill_color="#000000", fill_opacity=1)
        vig.radial = [(0.0, 0.0, 0), (0.42, 0.0, 0), (0.7, 0.55, 0), (1.0, 0.95, 0)]
        self.screen.add(Node(vig, z=140, fn=lambda T: {"op": 0.75 * ease(T, T_BEFORE, T_HIT - 0.05, inout_sine) * (1 - ease(T, T_HIT, T_HIT + 0.3))}))

    # ---- calculator ---------------------------------------------------------
    def build_calculator(self):
        presses = RAD_KEYS + [(T_YOUGET, "=")] + DEG_KEYS + [(T_HIT, "=")]
        seq = [s for _, s in [(0, "sin"), (0, "sin("), (0, "sin(0"), (0, "sin(0."), (0, "sin(0.0"),
                              (0, "sin(0.01"), (0, "sin(0.01)")]]
        inputs = [(T_GRAB, RAD_KEYS[0][0], "")]
        for k, (t, _) in enumerate(RAD_KEYS):
            inputs.append((t, RAD_KEYS[k + 1][0] if k + 1 < 7 else T_DEGREES, seq[k]))
        inputs.append((T_DEGREES, DEG_KEYS[0][0], ""))
        for k, (t, _) in enumerate(DEG_KEYS):
            inputs.append((t, DEG_KEYS[k + 1][0] if k + 1 < 7 else 22.6, seq[k]))
        results = [(T_YOUGET, T_NOW, "0.0099998", RAD_HI, 0.30), (T_HIT, 22.6, "0.0001745", DEG_HI, 0.28)]

        def calc_fn(T):
            if T > T_PAN1 + 0.1:
                return {"op": 0.0}
            st = {}
            g = prog(T, T_GRAB, T_GRAB + 0.9)
            if 0 < g < 1:
                e = np.exp(-4 * g) * np.sin(TAU * 1.4 * g)
                st.update({"s": 1 + 0.12 * e, "rot": -0.05 * np.exp(-4 * g) * np.sin(TAU * 1.4 * g + 0.6),
                           "y": 0.1 * e})
            r = pulse(T, T_HIT, 0.02, 0.15)
            if r > 1e-3:
                st["s"] = st.get("s", 1.0) * (1 - 0.035 * r)
            return st

        def keys_op(T):
            h = ease(T, T_ONE, T_ONE + 0.25) * (1 - ease(T, T_QUIET + 0.1, T_QUIET + 0.4))
            d = ease(T, T_STAMP - 0.08, T_STAMP + 0.12)
            return {"op": (1 - 0.55 * h) * (1 - 0.86 * d)}

        def q_fn(T):
            if T < T_GUESS or T >= T_HIT:
                return {"op": 0.0}
            b = hits(T, TICKS, 0.02, 0.18)
            return {"op": prog(T, T_GUESS, T_GUESS + 0.12) * (0.5 + 0.5 * b), "s": 1 + 0.14 * b}

        def eq_glow(T):
            if T < T_PRESS or T > T_HIT + 0.3:
                return {"op": 0.0}
            a = prog(T, T_PRESS, T_PRESS + 0.4)
            base = 0.30 + 0.12 * np.sin(TAU * 1.6 * T) + 0.4 * hits(T, TICKS, 0.02, 0.2)
            return {"op": min(1.0, a * base + 1.2 * pulse(T, T_HIT, 0.01, 0.1)) * (1 - prog(T, T_HIT + 0.08, T_HIT + 0.3))}

        def countdown(T):
            if T < TICKS[0] or T >= T_HIT:
                return None
            return sum(out_cubic(prog(T, t, t + 0.1)) for t in TICKS) / len(TICKS)

        root = CALC.build(MODE, presses, inputs, results, idle_end=T_SINE - 0.02, root_fn=calc_fn,
                          keys_op=keys_op, question=q_fn, check_t=T_EXACT, check_end=T_NOW, eq_glow=eq_glow,
                          countdown=countdown)
        self.world.add(root)

        # one ripple per key press, coloured by the mode at that moment
        for t, lab in presses:
            if lab == "=" and t == T_HIT:
                continue
            col = RAD if MODE(t) < 0.5 else DEG
            self.world.add(Ring(t, CALC.key_world(lab), r0=0.22, r1=0.85, dur=0.32, color=col, width=5, z=12))
        # switch flips
        for t, m, col in [(T_RADIAN, 0.0, RAD_HI), (T_DEGREES, 1.0, DEG_HI)]:
            p = CALC.knob_at(m)
            self.world.add(Ring(t, p, r0=0.15, r1=1.3, dur=0.45, color=col, width=8, z=12),
                           Sparks(t, p, n=14, speed=2.6, dur=0.55, colors=(col, WHITE_HI), size=0.03, seed=int(t * 10)))
        # the answer key
        eq = CALC.key_world("=")
        self.world.add(Ring(T_HIT, eq, r0=0.3, r1=3.2, dur=0.6, color=DEG_HI, width=14, z=12),
                       Ring(T_HIT + 0.05, eq, r0=0.2, r1=2.0, dur=0.45, color=WHITE_HI, width=8, z=12),
                       Burst(T_HIT, eq, n=16, r0=0.45, r1=2.4, dur=0.42, color=WHITE_HI, width=7, seed=8),
                       Sparks(T_HIT, eq, n=30, speed=4.5, dur=0.9, colors=(DEG_HI, GOLD, WHITE_HI), size=0.04, seed=9))
        # "You get": small pop at the result
        self.world.add(Ring(T_YOUGET, CALC.result_anchor + np.array([-1.1, 0]), r0=0.3, r1=1.6, dur=0.4,
                            color=RAD_HI, width=6, z=12))

    # ---- hook: switch flip, rule card, the break -----------------------------
    def build_hook(self):
        W, S = self.world, self.screen
        p = CALC.knob_at(1.0)
        t0 = 1 / FPS                       # frame 0 stays clean: the switch, big and readable
        W.add(Node(glow_disc(p, 2.4, DEG, peak=1.0, core_white=0.7), z=55,
                   fn=lambda T: {"op": 0.95 * pulse(T, t0, 0.03, 0.2)}),
              Ring(t0, p, r0=0.12, r1=2.2, dur=0.6, color=DEG_HI, width=14),
              Ring(t0 + 0.05, p, r0=0.1, r1=1.4, dur=0.45, color=WHITE_HI, width=8),
              Burst(t0, p, n=14, r0=0.28, r1=1.55, dur=0.42, color=WHITE_HI, width=7, seed=1),
              Sparks(t0, p, n=30, speed=3.0, dur=0.85, colors=(DEG_HI, WHITE_HI, GOLD), size=0.032, seed=2))

        # focus ring on the switch ("one setting")
        sw = CALC.switch_center
        box = RoundedRectangle(width=2.55 * CALC.S, height=0.66 * CALC.S, corner_radius=0.33 * CALC.S,
                               stroke_color=GOLD, stroke_width=5, fill_opacity=0).move_to([*sw, 0])
        halo = box.copy().set_stroke(GOLD, width=16, opacity=0.25)
        W.add(Trim(halo, T_ONE, 0.32, T_QUIET + 0.05, 0.25, z=20), Trim(box, T_ONE, 0.32, T_QUIET + 0.05, 0.25, z=21))
        W.add(Sweep(T_ONE + 0.05, ((sw[0] - 1.6, sw[1] - 0.45), (sw[0] + 1.6, sw[1] + 0.45)), dur=0.5, width=0.4, peak=0.3, z=19))

        # the rule card
        def card_fn(T):
            # fades in as the camera pulls back, so its lower edge never peeks into frame 0
            u = ease(T, T_GRAB - 0.16, T_GRAB + 0.1, in_cubic)
            if u >= 1 or T < 0.1:
                return {"op": 0.0}
            return {"y": 0.8 * u, "op": (1 - u) * ease(T, 0.1, 0.35, out_cubic)}
        card = Node(fn=card_fn, pivot=RULE_C)
        W.add(card)
        glass = RoundedRectangle(width=5.2, height=1.42, corner_radius=0.22, stroke_width=0,
                                 fill_color="#0C2026", fill_opacity=0.92).move_to([*RULE_C, 0])
        border = RoundedRectangle(width=5.2, height=1.42, corner_radius=0.22, stroke_color="#3F6F79",
                                  stroke_width=2.5, fill_opacity=0).move_to([*RULE_C, 0])
        rule = tex(r"\frac{d}{dx}", r"\sin x", r"=", r"\cos x", size=58).move_to([*RULE_C, 0])
        eq = rule[2]
        card.add(Node(glass, z=30),
                 Node(border, z=31, fn=lambda T: {"tint": (rgb(ALERT), min(1.0, 0.9 * pulse(T, T_BREAKS, 0.02, 0.3) + 0.55 * prog(T, T_BREAKS, T_BREAKS + 0.3)))}),
                 Node(VGroup(rule[0], rule[1], rule[3]), z=32))
        card.add(Node(eq, z=32, fn=lambda T: {"op": 1.0 if T < T_BREAKS - 0.02 else 0.0}))
        neq = tex(r"\neq", size=58, color=ALERT).move_to(eq.get_center())
        neq.set_stroke("#1A0508", width=6, background=True)
        ec = eq.get_center()[:2]
        card.add(Node(glow_disc(ec, 1.5, ALERT, peak=0.9, core_white=0.3), z=31,
                      fn=lambda T: {"op": 0.0 if T < T_BREAKS else 0.85 * pulse(T, T_BREAKS, 0.02, 0.3) + 0.3 * prog(T, T_BREAKS, T_BREAKS + 0.4)}))
        card.add(stamp(neq, T_BREAKS, z=33, s0=2.0, d=0.18))
        W.add(Shards(T_BREAKS - 0.02, eq, pieces=4, speed=3.2, dur=0.75, color=WHITE_HI, seed=3),
              Ring(T_BREAKS, ec, r0=0.2, r1=2.6, dur=0.5, color=ALERT, width=10, z=34),
              Sparks(T_BREAKS, ec, n=22, speed=3.8, dur=0.7, colors=(ALERT, WHITE_HI), size=0.035, seed=4, gravity=-4))
        # "memorises": a glint across the card and a stamp slapped over its lower right corner, under
        # "cos x" (the top corner sits under the Shorts header and its search / menu icons)
        card.add(Sweep(T_MEM, ((RULE_C[0] - 2.6, RULE_C[1] - 0.71), (RULE_C[0] + 2.6, RULE_C[1] + 0.71)),
                       dur=0.6, width=0.7, peak=0.22, z=35))
        sc = RULE_C + np.array([2.25, -0.68])
        tag_t = Text("MEMORISED", font=HEAD, font_size=24, weight=BOLD, color=GOLD)
        tag_b = RoundedRectangle(width=tag_t.width + 0.3, height=tag_t.height + 0.2, corner_radius=0.08,
                                 stroke_color=GOLD, stroke_width=3.5, fill_color="#1A1408", fill_opacity=0.9)
        tag = VGroup(tag_b, tag_t).move_to([*sc, 0]).rotate(-0.17)
        card.add(stamp(tag, T_MEM, z=36, s0=1.9, d=0.2))
        W.add(Sparks(T_MEM + 0.12, sc, n=12, speed=1.6, dur=0.5, colors=(GOLD,), size=0.025, seed=6, gravity=-1))

        # hook keywords, bottom zone
        y = -2.9
        for args in [("ONE SETTING", [T_ONE, T_SETTING], T_QUIET - 0.02, {}, GOLD, 92),
                     ("BREAKS A RULE", [T_BREAKS, T_A, T_RULE], T_EVERY - 0.1, {0: ALERT}, None, 92),
                     ("EVERY CALCULUS STUDENT", [T_EVERY, T_CALCULUS, T_STUDENT], T_GRAB - 0.2, {}, None, 80)]:
            s, ts, tout, cols, ul, size = args
            nodes, _ = kinetic(s, (-0.35, y), ts, tout, size=size, colors=cols, underline=ul)
            S.add(*nodes)

    # ---- demo overlays: keywords in the top zone, the results board ----------
    def build_demo_overlays(self):
        S = self.screen
        y = 5.3
        for s, ts, tout, cols, ul in [("RADIAN MODE", [T_RADIAN, T_MODE], T_YOUGET - 0.1, {0: RAD}, RAD),
                                      ("≈ WHAT YOU TYPED", [T_EXACT, T_WHAT, T_YOU2, T_TYPED], T_NOW - 0.05, {0: RAD}, None),
                                      ("DEGREES", [T_DEGREES], T_BEFORE - 0.1, {0: DEG}, DEG),
                                      ("GUESS: SAME ANSWER?", [T_GUESS, T_SAME, T_ANSWER], T_HIT - 0.06, {0: GOLD}, None)]:
            nodes, _ = kinetic(s, (-0.35, y), ts, tout, size=84, colors=cols, underline=ul)
            S.add(*nodes)

        # results board
        self.rows = {"RAD": -2.42, "DEG": -3.08}
        X_NUM = -2.25
        self.X_NUM = X_NUM

        def board_fn(T):
            v = ease(T, T_PAN0 - 0.1, T_PAN0 + 0.08, in_cubic)
            return {"y": -0.5 * v, "op": 1 - v}
        board = Node(fn=board_fn, pivot=(0, -2.7))
        self.board = board
        S.add(board)
        for name, col, deep, t_in in [("RAD", RAD, RAD_DEEP, T_NOW), ("DEG", DEG, DEG_DEEP, T_GUESS)]:
            yy = self.rows[name]
            chip_b = RoundedRectangle(width=0.98, height=0.44, corner_radius=0.22, stroke_width=0,
                                      fill_color=deep, fill_opacity=1).move_to([-2.95, yy, 0])
            chip_t = Text(name, font=HEAD, font_size=28, weight=BOLD, color=WHITE_HI).move_to(chip_b)
            board.add(stamp(VGroup(chip_b, chip_t), t_in, z=170, s0=1.8, d=0.2))

        # the radian result flies from the display to the board
        def num_text(s, col):
            t = Text(s, font=MONO, font_size=40, color=col, weight=MEDIUM)
            return t
        fly = num_text("0.0099998", RAD_HI)
        y_rad = self.rows["RAD"] + 0.07
        fly.move_to([X_NUM + fly.width / 2, y_rad, 0])
        end = fly.get_center()[:2]
        start = to_screen(CALC.result_anchor + np.array([-fly.width / 2 * 32 / 40 * CALC.S, 0]), T_NOW)
        s_start = 32 * CALC.S * float(ZOOM(T_NOW)) / 40

        def fly_fn(T):
            if T < T_NOW:
                return {"op": 0.0}
            u = inout_cubic(prog(T, T_NOW, T_NOW + 0.5))
            p = start + (end - start) * u + np.array([0.0, 0.6 * np.sin(np.pi * u)])
            return {"x": p[0] - end[0], "y": p[1] - end[1], "s": s_start + (1 - s_start) * u}
        board.add(Node(fly, z=171, fn=fly_fn))

        # degree row: "?" until the answer, then the decoder
        y_deg = self.rows["DEG"] + 0.07
        q = Text("?", font=MONO, font_size=40, color=DEG_HI, weight=BOLD).move_to([X_NUM + 0.13, y_deg, 0])

        def qb(T):
            if T < T_GUESS + 0.1 or T >= T_HIT:
                return {"op": 0.0}
            b = hits(T, TICKS, 0.02, 0.18)
            return {"op": 0.5 + 0.5 * b, "s": 1 + 0.2 * b}
        board.add(Node(q, z=171, fn=qb))

        def mk(s, col):
            t = num_text(s, col)
            return t.move_to([X_NUM + t.width / 2, y_deg, 0])
        for node in decoder_nodes("0.0001745", DEG_HI, T_HIT, 99, 0.28, mk, z=171, seed=21):
            board.add(node)

        # bars under the numbers: radian length 4.9, degree length 4.9 / 57.3
        L = 4.9
        self.bar_tip = {}
        for name, col, length in [("RAD", RAD, L), ("DEG", DEG, L * np.pi / 180)]:
            yy = self.rows[name] - 0.27
            bar = Rectangle(width=length, height=0.1, stroke_width=0, fill_color=col, fill_opacity=1)
            bar.move_to([X_NUM + length / 2, yy, 0])
            self.bar_tip[name] = np.array([X_NUM + length, yy])
            t_b = T_STAMP + 0.18 + (0.1 if name == "DEG" else 0.0)
            board.add(Node(bar, z=170, pivot=(X_NUM, yy),
                           fn=lambda T, t_b=t_b: {"sx": max(1e-3, out_expo(prog(T, t_b, t_b + 0.55))),
                                                  "op": 1.0 if T >= t_b else 0.0}))
        board.add(Sweep(T_SMALLER_END + 0.05, ((X_NUM, self.rows["RAD"] - 0.32), (X_NUM + L, self.rows["RAD"] - 0.22)),
                        dur=0.7, width=0.5, angle=PI / 2.6, peak=0.6, z=172))
        # point out the tiny degree bar
        tip = self.bar_tip["DEG"]
        ring = Circle(radius=0.2, stroke_color=GOLD, stroke_width=4, fill_opacity=0).move_to([tip[0] - 0.04, tip[1], 0])

        def ring_fn(T):
            if T < T_SMALLER:
                return {"op": 0.0}
            u = prog(T, T_SMALLER, T_SMALLER + 0.25)
            return {"s": (2.2 - 1.2 * out_back(u, 2.0)) * (1 + 0.08 * np.sin(TAU * 1.8 * (T - T_SMALLER))),
                    "op": min(1.0, 3 * u)}
        board.add(Node(ring, z=173, fn=ring_fn))

    # ---- reveal: 57x stamp over the keypad ------------------------------------
    def build_reveal(self):
        S = self.screen
        pos = np.array([-0.35, 0.38])
        big = Text("57×", font=HEAD, font_size=260, weight=BOLD, color=ALERT).move_to([*pos, 0])
        big.set_stroke("#12060A", width=16, background=True)
        self.big57 = big
        small = Text("SMALLER", font=HEAD, font_size=96, weight=BOLD, color=WHITE_HI).move_to([-0.35, -0.98, 0])
        small.set_stroke("#061015", width=12, background=True)
        S.add(Node(glow_disc(pos, 2.6, ALERT, peak=0.55, core_white=0.1), z=158,
                   fn=lambda T: {"op": 0.0 if T < T_STAMP or T > T_PAN0 + 0.2 else
                                 (0.5 + 0.5 * pulse(T, T_STAMP, 0.02, 0.3) + 0.08 * np.sin(TAU * 1.5 * T)) * (1 - prog(T, T_PAN0, T_PAN0 + 0.15))}))

        chip_c = np.array([-0.35, 5.3])
        self.chip_c = chip_c

        def big_fn(T):
            if T < T_STAMP:
                return {"op": 0.0}
            u = prog(T, T_STAMP, T_STAMP + 0.2)
            s = 2.4 + (1 - 2.4) * out_back(u, 1.6)
            s *= 1 + 0.025 * np.sin(TAU * 1.5 * (T - T_STAMP)) * prog(T, T_STAMP + 0.3, T_STAMP + 0.6)
            v = inout_cubic(prog(T, T_PAN0 - 0.04, T_PAN1))          # flies up into the chip
            if v > 0:
                p = pos + (chip_c - pos) * v
                s = s * (1 - v) + 0.3 * v
                return {"x": p[0] - pos[0], "y": p[1] - pos[1], "s": s, "op": 1 - prog(v, 0.75, 1.0)}
            return {"s": s, "op": min(1.0, 3 * u)}
        S.add(Node(big, z=160, fn=big_fn))
        S.add(stamp(small, T_SMALLER, t_out=T_PAN0 - 0.05, z=161, s0=1.7, d=0.18))
        S.add(Ring(T_STAMP, pos, r0=0.4, r1=4.2, dur=0.55, color=ALERT, width=12, z=159),
              Burst(T_STAMP, pos, n=18, r0=1.1, r1=3.4, dur=0.42, color=WHITE_HI, width=6, seed=12, rot=0.1),
              Sparks(T_STAMP, pos, n=26, speed=5.0, dur=0.9, colors=(ALERT, WHITE_HI, GOLD), size=0.04, seed=13),
              Ring(T_SMALLER, (-0.35, -0.98), r0=0.3, r1=2.6, dur=0.4, color=WHITE_HI, width=6, z=159))

        # the 57 chip that carries the number into the next two scenes
        chip_b = RoundedRectangle(width=1.7, height=0.82, corner_radius=0.41, stroke_color=GOLD,
                                  stroke_width=4, fill_color="#191306", fill_opacity=0.9).move_to([*chip_c, 0])
        chip_t = Text("57×", font=HEAD, font_size=62, weight=BOLD, color=GOLD).move_to(chip_b)
        self.chip_t = chip_t

        def chip_fn(T):
            a = prog(T, T_PAN1 - 0.08, T_PAN1 + 0.08)
            if a <= 0:
                return {"op": 0.0}
            b = hits(T, [T_57B, T_NOTOTHER + 0.55], 0.03, 0.3)
            v = prog(T, T_57C - 0.24, T_57C)                     # merges into the question
            st = {"op": a * (1 - v), "s": (0.85 + 0.15 * out_back(a, 2.0)) * (1 + 0.18 * b)}
            if v > 0:
                tgt = self.q57_center
                st.update({"x": (tgt[0] - chip_c[0]) * inout_cubic(v), "y": (tgt[1] - chip_c[1]) * inout_cubic(v)})
            return st
        S.add(Node(VGroup(chip_b, chip_t), z=175, fn=chip_fn))
        S.add(Node(glow_disc(chip_c, 1.4, GOLD, peak=0.6), z=174,
                   fn=lambda T: {"op": 0.0 if T < T_PAN1 or T > T_57C else 0.25 + 0.75 * hits(T, [T_57B, T_NOTOTHER + 0.55], 0.03, 0.35)}))

    # ---- why: the sine graph and its slope ------------------------------------
    def build_graph(self):
        W = self.world
        T_IN, T_OUT = T_PAN1 - 0.05, T_CUT

        def section_fn(T):
            if T < T_IN - 0.4 or T > T_OUT + 0.02:
                return {"op": 0.0}
            return {"op": 1 - prog(T, T_CUT - 0.2, T_CUT)}
        sec = Node(fn=section_fn, pivot=GO)
        W.add(sec)

        def gp(x, y):
            return np.array([GO[0] + XS * x, GO[1] + YS * y])

        LN57 = np.log(180 / np.pi)

        def k_of(T):
            return float(np.exp(LN57 * ease(T, T_NOTOTHER, T_NOTOTHER + 0.6, inout_cubic)))

        # axes
        xa = Arrow([*gp(-0.05, 0), 0], [*gp(XMAX + 0.15, 0), 0], buff=0, stroke_width=3, color=MUTED,
                   max_tip_length_to_length_ratio=0.03)
        ya = Line([*gp(0, -1.3), 0], [*gp(0, 1.3), 0], stroke_width=3, color=MUTED)
        sec.add(Trim(VGroup(xa, ya), T_IN + 0.02, 0.35, z=40))
        ticks = VGroup()
        for i in range(1, 7):
            ticks.add(Line([*gp(i, 0), 0], [*gp(i, 0) + np.array([0, -0.12]), 0], stroke_width=2.5, color=MUTED))
            ticks.add(Text(str(i), font=SANS, font_size=22, color=MUTED).move_to([*gp(i, 0) + np.array([0, -0.32]), 0]))
        for v in (1, -1):
            ticks.add(Line([*gp(0, v), 0], [*gp(0, v) + np.array([-0.12, 0]), 0], stroke_width=2.5, color=MUTED))
            ticks.add(Text(str(v).replace("-", "−"), font=SANS, font_size=22, color=MUTED).move_to([*gp(0, v) + np.array([-0.36, 0]), 0]))
        sec.add(Node(ticks, z=40, fn=lambda T: {"op": prog(T, T_IN + 0.2, T_IN + 0.4)}))
        for s, col, f in (("x in radians", RAD, lambda T: 1 - prog(T, T_NOTOTHER, T_NOTOTHER + 0.15)),
                          ("x in degrees", DEG, lambda T: prog(T, T_NOTOTHER + 0.05, T_NOTOTHER + 0.2))):
            t = Text(s, font=SANS, font_size=26, color=col, weight=MEDIUM)
            t.move_to([gp(XMAX, 0)[0] - t.width / 2 + 0.1, gp(0, -1.3)[1] - 0.05, 0])
            sec.add(Node(t, z=41, fn=lambda T, f=f: {"op": f(T) * prog(T, T_IN + 0.25, T_IN + 0.45)}))

        xs = np.linspace(0, XMAX, 140)
        sec.add(Curve(lambda T: (np.sin(xs / k_of(T)), prog(T, T_IN + 0.12, T_IN + 0.62)), gp, xs, SINE, 7, z=43))
        sec.add(Curve(lambda T: (np.cos(xs / k_of(T)), prog(T, T_SLOPE - 0.5, T_SLOPE - 0.1)), gp, xs, GOLD, 5, z=42,
                      dashed=True, alpha=0.85))

        def x_r(T):
            return 2 * np.pi * ease(T, T_SLOPE + 0.3, T_COSINE + 0.7, inout_sine)

        def slope_trail(T):
            k = k_of(T)
            xr = x_r(T)
            if T < T_SLOPE + 0.3:
                return None
            return (np.cos(xs / k) / k, xr / XMAX)
        sec.add(Curve(slope_trail, gp, xs, GOLD, 7, z=44))
        sec.add(Tangent(T_SLOPE, x_r, k_of, gp))
        # labels that ride their curves
        lab_sin = tex(r"\sin x", size=46, color=SINE)
        p0 = gp(np.pi / 2, 1.0) + np.array([0.15, 0.42])
        lab_sin.move_to([*p0, 0])
        sec.add(Node(lab_sin, z=45, fn=lambda T: {"op": prog(T, T_IN + 0.5, T_IN + 0.7),
                                                   "y": YS * (np.sin(np.pi / 2 / k_of(T)) - 1.0)}))
        lab_cos = tex(r"\cos x", size=46, color=GOLD)
        lab_cos.move_to([*(gp(5.75, np.cos(5.75)) + np.array([0.15, 0.48])), 0])
        sec.add(Node(lab_cos, z=45, fn=lambda T: {"op": prog(T, T_COSINE, T_COSINE + 0.2),
                                                   "y": YS * (np.cos(5.75 / k_of(T)) - np.cos(5.75)),
                                                   "s": 1 + 0.2 * pulse(T, T_COSINE, 0.03, 0.25)}))
        # legend under the graph
        ly = gp(0, -1.3)[1] - 1.05
        for i, (label, dashed, t_in) in enumerate((("slope of sin x", False, T_SLOPE), ("cos x", True, T_COSINE))):
            yy = ly - 0.55 * i
            sw = VMobject(stroke_color=GOLD, stroke_width=6 if not dashed else 5)
            if dashed:
                set_dashed(sw, np.array([[-3.15, yy], [-2.45, yy]]) + np.array([GX, 0]), 0.14, 0.1)
            else:
                set_path(sw, np.array([[-3.15, yy], [-2.45, yy]]) + np.array([GX, 0]))
            t = Text(label, font=SANS, font_size=30, color=WHITE_HI).move_to([GX - 2.25, yy, 0])
            t.align_to([GX - 2.25, 0, 0], LEFT)
            sec.add(Node(VGroup(sw, t), z=45, fn=lambda T, t_in=t_in: {"op": prog(T, t_in, t_in + 0.2),
                                                                       "x": -0.3 * (1 - out_cubic(prog(T, t_in, t_in + 0.3)))}))

        # the rule, with the mode it holds in
        rc = np.array([GX - 0.95, 3.85])
        rule = tex(r"\frac{d}{dx}", r"\sin x", r"=", r"\cos x", size=62).move_to([*rc, 0])
        sec.add(Node(VGroup(rule[0], rule[1], rule[3]), z=46,
                     fn=lambda T: {"op": prog(T, T_IN + 0.15, T_IN + 0.4), "y": 0.3 * (1 - out_cubic(prog(T, T_IN + 0.15, T_IN + 0.5)))}))
        sec.add(Node(rule[2], z=46, fn=lambda T: {"op": prog(T, T_IN + 0.15, T_IN + 0.4) * (1.0 if T < T_NOTOTHER + 0.08 else 0.0),
                                                  "y": 0.3 * (1 - out_cubic(prog(T, T_IN + 0.15, T_IN + 0.5)))}))
        neq = tex(r"\neq", size=62, color=ALERT).move_to(rule[2].get_center())
        sec.add(stamp(neq, T_NOTOTHER + 0.08, z=47, s0=2.0, d=0.18))
        sec.add(Ring(T_NOTOTHER + 0.08, rule[2].get_center()[:2], r0=0.15, r1=1.6, dur=0.4, color=ALERT, width=7, z=47))
        chip_x = rule.get_right()[0] + 0.95
        for name, deep, mark, t_in, t_out in (("RAD", RAD_DEEP, "tick", T_ONEMODE, T_NOTOTHER),
                                              ("DEG", DEG_DEEP, "cross", T_NOTOTHER, None)):
            b = RoundedRectangle(width=1.5, height=0.62, corner_radius=0.31, stroke_width=0, fill_color=deep,
                                 fill_opacity=1).move_to([chip_x, rc[1], 0])
            t = Text(name, font=HEAD, font_size=34, weight=BOLD, color=WHITE_HI).move_to([chip_x - 0.22, rc[1], 0])
            mk = VMobject(stroke_color=OK if mark == "tick" else ALERT, stroke_width=6)
            c = np.array([chip_x + 0.42, rc[1]])
            if mark == "tick":
                set_path(mk, c + np.array([[-0.12, 0.0], [-0.03, -0.1], [0.13, 0.1]]))
            else:
                mk.set_points_as_corners([[*(c + (-0.1, -0.1)), 0], [*(c + (0.1, 0.1)), 0]])
                mk.start_new_path([*(c + (-0.1, 0.1)), 0])
                mk.add_points_as_corners([[*(c + (0.1, -0.1)), 0]])
            sec.add(stamp(VGroup(b, t, mk), t_in, t_out=t_out, z=48, s0=1.6, d=0.18, d_out=0.08))
        sec.add(Ring(T_ONEMODE, (chip_x, rc[1]), r0=0.3, r1=1.4, dur=0.4, color=RAD_HI, width=6, z=48))

        # the gap between the slope and cos x in degrees: 57 times
        xg = 4.9
        a = gp(xg, np.cos(xg * np.pi / 180) * np.pi / 180 + 0.06)
        b = gp(xg, np.cos(xg * np.pi / 180) - 0.06)
        arr = DoubleArrow([*a, 0], [*b, 0], buff=0, stroke_width=5, color=GOLD, tip_length=0.18)
        lab = Text("57×", font=HEAD, font_size=52, weight=BOLD, color=GOLD).next_to(arr, LEFT, 0.15)
        t_g = T_NOTOTHER + 0.55
        sec.add(Node(VGroup(arr, lab), z=49, pivot=(a + b) / 2,
                     fn=lambda T: {"op": min(1.0, 3 * prog(T, t_g, t_g + 0.3)), "sy": max(1e-3, out_back(prog(T, t_g, t_g + 0.3), 1.5))}))

    # ---- question: the radius wrapped onto the rim -----------------------------
    def build_circle(self):
        W, S = self.world, self.screen
        T_IN = T_CUT

        def section_fn(T):
            return {"op": 0.0 if T < T_IN - 0.01 else 1.0}
        sec = Node(fn=section_fn, pivot=CIRC_C)
        W.add(sec)
        circ = Circle(radius=RC, stroke_color=WHITE_HI, stroke_width=5).move_to([*CIRC_C, 0])
        sec.add(Trim(circ, T_IN + 0.02, 0.55, z=40, f=out_cubic))
        sec.add(Node(Dot([*CIRC_C, 0], radius=0.06, color=WHITE_HI), z=41, fn=lambda T: {"op": prog(T, T_IN + 0.15, T_IN + 0.3)}))
        A = CIRC_C + np.array([RC, 0])
        rad = Line([*CIRC_C, 0], [*A, 0], stroke_color=WHITE_HI, stroke_width=5)
        sec.add(Trim(rad, T_IN + 0.3, 0.3, z=41))
        sec.add(BentRadius(A, RC, z=44))
        tip = CIRC_C + RC * np.array([np.cos(1.0), np.sin(1.0)])
        edge = Line([*CIRC_C, 0], [*tip, 0], stroke_color=WHITE_HI, stroke_width=3, stroke_opacity=0.7)
        sec.add(Trim(edge, T_FROM_END, 0.25, z=41))
        arc = Arc(radius=0.62, start_angle=0, angle=1.0, arc_center=[*CIRC_C, 0], stroke_color=GOLD, stroke_width=6)
        sec.add(Trim(arc, T_FROM_END + 0.05, 0.25, z=42))
        q = Text("?", font=HEAD, font_size=120, weight=BOLD, color=GOLD)
        q.move_to([*(CIRC_C + 1.18 * np.array([np.cos(0.5), np.sin(0.5)])), 0])
        q.set_stroke("#191306", width=10, background=True)
        qc = q.get_center()[:2]

        def q_fn(T):
            u = prog(T, T_FROM_END, T_FROM_END + 0.22)
            if u <= 0:
                return {"op": 0.0}
            return {"s": (2.0 - out_back(u, 2.0)) * (1 + 0.07 * np.sin(TAU * 1.3 * (T - T_FROM_END))), "op": min(1.0, 3 * u)}
        sec.add(Node(q, z=46, fn=q_fn))
        sec.add(Ring(T_FROM_END, qc, r0=0.2, r1=1.6, dur=0.45, color=GOLD, width=7, z=45),
                Sparks(T_FROM_END, qc, n=14, speed=2.2, dur=0.6, colors=(GOLD, WHITE_HI), size=0.03, seed=31, gravity=-1.5))
        sec.add(Node(glow_disc(tip, 0.7, RAD, peak=0.8, core_white=0.4), z=43,
                     fn=lambda T: {"op": 0.0 if T < T_FROM_END - 0.1 else 0.55 + 0.35 * np.sin(TAU * 1.1 * T)}))

        # the question, top zone: the 57 chip becomes the 57 in it
        line1 = "WHERE DOES 57"
        t1 = Text(line1, font=HEAD, font_size=86, weight=BOLD, color=WHITE_HI).move_to([-0.35, 5.5, 0])
        g57 = VGroup(*t1.submobjects[-2:])
        self.q57_center = g57.get_center()[:2]

        def f57(T):
            return {"op": prog(T, T_57C - 0.06, T_57C + 0.06)}
        nodes, _ = kinetic(line1, (-0.35, 5.5), [T_WHERE, T_DOES, T_57C], None, size=86,
                           colors={2: GOLD}, custom={2: f57})
        S.add(*nodes)
        nodes, _ = kinetic("COME FROM?", (-0.35, 4.5), [T_COMES, T_FROM], None, size=86)
        S.add(*nodes)
        # "you'll never need to memorise the rule again"
        nodes, _ = kinetic("NEVER MEMORISE IT AGAIN", (-0.35, -2.85), [T_NEVER, T_MEMORISE, T_THE2, T_AGAIN],
                           T_CTA - 0.04, size=74, colors={0: GOLD})
        S.add(*nodes)

    # ---- call to action -------------------------------------------------------
    def build_cta(self):
        S = self.screen
        c = np.array([-0.35, -0.45])
        t0 = T_CTA

        def card_fn(T):
            u = prog(T, t0, t0 + 0.4)
            if u <= 0:
                return {"op": 0.0}
            e = out_back(u, 1.4)
            return {"y": -1.6 * (1 - e), "s": 0.85 + 0.15 * e, "op": min(1.0, 2.5 * u)}
        card = Node(fn=card_fn, pivot=c)
        S.add(card)
        card.add(Node(glow_disc(c, 3.6, RAD, peak=0.55), z=190,
                      fn=lambda T: {"op": 0.7 + 0.3 * np.sin(TAU * 1.2 * T)}))
        img = ImageMobject(str(THUMB))
        img.width = 5.2
        img.move_to([*c, 0])
        frame = Rectangle(width=img.width + 0.06, height=img.height + 0.06, stroke_color=WHITE_HI, stroke_width=4,
                          fill_opacity=0).move_to([*c, 0])
        shadow = Rectangle(width=img.width, height=img.height, stroke_width=0, fill_color="#000000",
                           fill_opacity=0.5).move_to([c[0] + 0.12, c[1] - 0.16, 0])
        card.add(Node(shadow, z=191), Node(img, z=192), Node(frame, z=193))
        play_c = c + np.array([-0.42, -0.05])
        disc = Circle(radius=0.34, stroke_color=WHITE_HI, stroke_width=3, fill_color=STAGE_BOT,
                      fill_opacity=0.82).move_to([*play_c, 0])
        tri = Triangle(stroke_width=0, fill_color=WHITE_HI, fill_opacity=1).scale(0.15).rotate(-PI / 2)
        tri.move_to([play_c[0] + 0.03, play_c[1], 0])
        card.add(Node(VGroup(disc, tri), z=194,
                      fn=lambda T: {"s": 1 + 0.08 * np.sin(TAU * 1.6 * (T - t0)) * prog(T, t0 + 0.4, t0 + 0.6)}))
        tag_t = Text("FULL VIDEO", font=HEAD, font_size=30, weight=BOLD, color=STAGE_BOT)
        tag_b = RoundedRectangle(width=tag_t.width + 0.34, height=0.5, corner_radius=0.25, stroke_width=0,
                                 fill_color=GOLD, fill_opacity=1)
        tag = VGroup(tag_b, tag_t)
        tag.move_to([c[0] - img.width / 2 + tag_b.width / 2 + 0.12, c[1] + img.height / 2 + 0.05, 0])
        card.add(stamp(tag, t0 + 0.25, z=195, s0=1.8, d=0.2))
        S.add(Ring(t0, c, r0=0.5, r1=4.5, dur=0.55, color=RAD_HI, width=10, z=189))

        nodes, _ = kinetic("THE ANSWER IS HERE", (-0.1, -2.62), [t0 + 0.3, t0 + 0.38, t0 + 0.46, t0 + 0.54],
                           None, size=70, colors={1: GOLD})
        S.add(*nodes)
        # arrow toward YouTube's Related-video link (bottom left, above the title)
        a0, a1 = np.array([-2.45, -2.98]), np.array([-3.1, -3.95])
        d = (a1 - a0) / np.linalg.norm(a1 - a0)
        arrow = Arrow([*a0, 0], [*a1, 0], buff=0, stroke_width=14, color=GOLD, tip_length=0.38,
                      max_stroke_width_to_length_ratio=30, max_tip_length_to_length_ratio=0.5)
        arrow.set_stroke("#191306", width=24, background=True)
        ta = t0 + 0.7

        def arrow_fn(T):
            u = prog(T, ta, ta + 0.3)
            if u <= 0:
                return {"op": 0.0}
            bob = 0.13 * abs(np.sin(TAU * 1.1 * (T - ta)))
            return {"x": d[0] * bob, "y": d[1] * bob, "op": min(1.0, 3 * u), "s": 0.6 + 0.4 * out_back(u, 2.0)}
        S.add(Node(arrow, z=196, fn=arrow_fn, pivot=a0))
        S.add(Node(glow_disc(a1, 0.9, GOLD, peak=0.6), z=195,
                   fn=lambda T: {"op": 0.0 if T < ta else (0.4 + 0.4 * abs(np.sin(TAU * 1.1 * (T - ta)))) * prog(T, ta, ta + 0.3)}))


# ------------------------------------------------------------------ dynamic layers used above
class Curve(DynNode):
    """y-values over fixed x samples, drawn up to a fraction: fn(T) -> (ys, fraction) or None."""

    def __init__(self, fn, gp, xs, color, width, z=43, dashed=False, alpha=1.0):
        self.yfn, self.gp, self.xs, self.dashed, self.alpha = fn, gp, xs, dashed, alpha
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        set_path(m, np.array([[0, 0], [0.01, 0]]))
        super().__init__(m, z=z)

    def build(self, T):
        r = self.yfn(T)
        if r is None:
            return False
        ys, frac = r
        n = int(np.ceil(len(self.xs) * frac))
        if frac <= 0.002 or n < 2:
            return False
        xs, ys = self.xs[:n].copy(), ys[:n].copy()
        if frac < 1:      # end exactly at the fraction
            xe = self.xs[-1] * frac
            ye = np.interp(xe, self.xs, r[0])
            xs[-1], ys[-1] = xe, ye
        pts = np.array([self.gp(x, y) for x, y in zip(xs, ys)])
        if self.dashed:
            if not set_dashed(self.mob, pts, 0.15, 0.1):
                return False
        else:
            set_path(self.mob, pts)
        self.parts[0]["alpha"] = self.alpha


class Tangent(DynNode):
    """The tangent line riding the sine curve and its point of contact."""

    def __init__(self, t_in, x_r, k_of, gp, z=46):
        self.t_in, self.x_r, self.k_of, self.gp = t_in, x_r, k_of, gp
        line = Line(ORIGIN, RIGHT, stroke_color=WHITE_HI, stroke_width=5)
        dot = Circle(radius=0.085, stroke_color=STAGE_BOT, stroke_width=3, fill_color=GOLD, fill_opacity=1)
        self.dot_unit = dot.points[:, :2].copy() - dot.get_center()[:2]
        sdot = Circle(radius=0.07, stroke_width=0, fill_color=GOLD, fill_opacity=1)
        self.sdot_unit = sdot.points[:, :2].copy() - sdot.get_center()[:2]
        super().__init__(VGroup(line, dot, sdot), z=z)

    def build(self, T):
        u = prog(T, self.t_in, self.t_in + 0.25)
        if u <= 0 or T > T_CUT:
            return False
        k = self.k_of(T)
        x = self.x_r(T)
        y = np.sin(x / k)
        slope = np.cos(x / k) / k
        p = self.gp(x, y)
        d = np.array([XS, YS * slope])
        d /= np.linalg.norm(d)
        half = 0.8 * out_back(u, 1.5)
        line, dot, sdot = self.mob.submobjects
        line.put_start_and_end_on([*(p - d * half), 0], [*(p + d * half), 0])
        dot.points[:, :2] = self.dot_unit + p
        sdot.points[:, :2] = self.sdot_unit + self.gp(x, slope)
        self.parts[2]["alpha"] = prog(T, T_SLOPE + 0.3, T_SLOPE + 0.45)


class BentRadius(DynNode):
    """A copy of the radius that stands up at A and bends onto the rim (arc length = radius)."""

    def __init__(self, A, R, z=44):
        self.A, self.R = np.asarray(A, float), R
        m = VMobject(stroke_color=RAD, stroke_width=10, fill_opacity=0)
        set_path(m, np.array([A, A + [0, 0.01]]))
        super().__init__(m, z=z)

    def build(self, T):
        t_lift0, t_lift1 = T_57C + 0.1, T_COMES - 0.05
        if T < t_lift0:
            return False
        s = np.linspace(0, self.R, 70)
        if T < T_COMES:           # rotate about A from pointing at the centre to pointing up
            phi = PI + (PI / 2 - PI) * inout_cubic(prog(T, t_lift0, t_lift1))
            pts = self.A + np.stack([np.cos(phi) * s, np.sin(phi) * s], 1)
        else:
            kap = out_cubic(prog(T, T_COMES, T_FROM_END))
            if kap < 1e-4:
                pts = self.A + np.stack([0 * s, s], 1)
            else:
                r = self.R / kap
                ang = s / r
                pts = self.A + np.stack([r * (np.cos(ang) - 1), r * np.sin(ang)], 1)
        set_path(self.mob, pts)
