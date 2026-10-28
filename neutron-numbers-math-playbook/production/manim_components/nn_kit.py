"""Neutron & Numbers Shorts kit (Manim CE 0.21). This is shared, tested code from the 2026-10 Shorts
(sin_to_cos_short v2, omega_sum_short).

Import from a pilot scene:
    import sys; from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'production' / 'manim_components'))
    from nn_kit import *

What it gives you:
- **Frame and safe zone.** 9 x 16 units; nothing goes in the right 14%, the bottom 25%, the top 10% or the left 5%.
- **Semantic colours** (the style guide, 04_VISUAL_AND_AUDIO_STYLE_GUIDE.md §3).
- **Type.** T() sets Lexend, with Greek symbols falling back to Commissioner. row() sets one line on a shared baseline;
  head() is a kicker over a big headline, kept inside the safe zone.
- **Strokes.** glow(), gdot(), arrow() and right_angle(): neon strokes, dots, arrows, angle marks.
- **ShortScene.** A base scene with a vignette background, a frame clock (renderer time, not a dt sum), at() for
  word-synced cues, cue() for the curated sound cue sheet, and a drift log.
- **Helpers.** sched() for piecewise motion schedules; nil() as the placeholder for a hidden always_redraw rig.

Known traps (each one cost a render):
- An always_redraw group that returns an empty VGroup leaves a white dot at the origin. Return nil() instead.
- play(run_time=..., rate_func=...) overrides the rate_func of every animation in the call. Set rate funcs per
  animation, or use separate plays.
- Scene.remove() removes only the exact object. Groups built from its parts stay on screen.
- A clock that sums dt in an updater loses one frame per play(). Use the renderer time (ShortScene does).
"""
from manim import *  # noqa: F401,F403
from manim import (VGroup, VMobject, Text, Dot, Line, Triangle, ImageMobject, Mobject, ValueTracker, Scene,
                   FadeIn, FadeOut, Succession, BOLD, UP, DOWN, LEFT, RIGHT, ORIGIN, PI, TAU, config, smooth)
import json
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parent
REPO = KIT.parents[2]                                  # stem-cartoon-studio/

# ---------------- frame and safe zone ----------------
FRAME_W, FRAME_H = 9., 16.
SAFE_L, SAFE_R = -FRAME_W/2 + .05*FRAME_W, FRAME_W/2 - .14*FRAME_W      # -4.05, 3.24
SAFE_T, SAFE_B = FRAME_H/2 - .10*FRAME_H, -FRAME_H/2 + .25*FRAME_H      # 6.4, -4.0
SAFE_W = SAFE_R - SAFE_L
CX = (SAFE_L + SAFE_R)/2                                                # -0.405
KICK_Y, BIG_Y, CAP_Y = 6.1, 4.98, -2.75                                # headline kicker, headline, caption band
BG_IMG = REPO/'assets'/'backgrounds'/'midnight_vignette_1080x1920.png'


def vertical():
    config.frame_height = FRAME_H; config.frame_width = FRAME_W


vertical()                                             # at import: the camera is built before Scene.setup() runs


# ---------------- semantic colours (style guide §3) ----------------
BG, INK, MUTE = '#14161B', '#ECEFF4', '#8B93A1'
BLUE, YELLOW, RED, TEAL = '#58C4DD', '#F9D65C', '#FC6255', '#5CD0B3'
ROLE = dict(object=BLUE,          # the hero object / given quantities
            answer=YELLOW,        # the claim, the result, the invariant that stays
            moving=RED,           # the part that moves, the change being made, the attack
            relation=TEAL,        # a derived relation: a rate, a perpendicular, a matching length
            text=INK, aside=MUTE)

# ---------------- type ----------------
GREEK = 'αβγδθλμπσφωΔΣΩ'


def T(s, size=72, color=INK, weight=BOLD, fit=True):
    t = Text(s, font='Lexend', weight=weight, font_size=size, color=color, t2f={g: 'Commissioner' for g in GREEK if g in s})
    return fit_safe(t) if fit else t


def fit_safe(m, w=None, margin=.15):
    """Scale down (never up) to the safe width and keep it inside the safe box horizontally."""
    w = SAFE_W - 2*margin if w is None else w
    if m.width > w: m.scale_to_fit_width(w)
    l, r = m.get_left()[0], m.get_right()[0]
    if l < SAFE_L + margin: m.shift(RIGHT*(SAFE_L + margin - l))
    if r > SAFE_R - margin: m.shift(LEFT*(r - SAFE_R + margin))
    return m


DESC, FLOAT, SUPER = set('gjpqy,;()'), set('=+-−×÷<>≤≥'), set('²³')


def _metrics(t, s):
    ch = [c for c in s if not c.isspace()]
    if len(ch) != len(t.submobjects): return t.get_bottom()[1], None
    base = [g.get_bottom()[1] for c, g in zip(ch, t) if c not in DESC | FLOAT | SUPER]
    xh = [g.height for c, g in zip(ch, t) if c in 'acemnorsuvwxzω']
    return (float(np.median(base)) if base else None), (float(np.median(xh)) if xh else None)


def row(*parts, y):
    """One line of type on a shared baseline. parts: (text, size, colour). A word space between parts, a thin space
    around operators; a lone operator sits at the middle of the x-height."""
    ts = [T(s, sz, c) for s, sz, c in parts]
    g = VGroup(*ts)
    for k in range(1, len(ts)):
        a, b = parts[k-1], parts[k]
        gap = .28 if FLOAT & {a[0].strip(), b[0].strip()} else .005*min(a[1], b[1])
        ts[k].next_to(ts[k-1], RIGHT, buff=gap)
    m = [_metrics(t, s) for t, (s, _, _) in zip(ts, parts)]
    xh = max([x for _, x in m if x] or [.5])
    for t, (b, _), (s, _, _) in zip(ts, m, parts):
        if s.strip() in FLOAT: t.move_to([t.get_x(), xh*.5, 0])
        elif b is not None: t.shift(DOWN*b)
    return fit_safe(g).move_to([CX, y, 0])


def head(kick, *big):
    """A kicker (small, muted) over a big headline line. The kicker's top stays 0.18 under the top safe edge (room for
    a swap's upward exit); the big line sits at least 0.12 under the kicker."""
    k = row((kick, 54, MUTE), y=KICK_Y); g = row(*big, y=BIG_Y)
    if k.get_top()[1] > SAFE_T - .18: k.shift(DOWN*(k.get_top()[1] - SAFE_T + .18))
    if g.get_top()[1] > k.get_bottom()[1] - .12: g.shift(DOWN*(g.get_top()[1] - k.get_bottom()[1] + .12))
    return VGroup(k, g)


def swap(old, new):
    return Succession(FadeOut(old, shift=UP*.1, run_time=.16), FadeIn(new, shift=UP*.18, run_time=.26))


# ---------------- strokes ----------------
def unit(v): return v/np.linalg.norm(v)
def ang(a): return np.array([np.cos(a), np.sin(a), 0])
def rot(v, a): return np.array([v[0]*np.cos(a) - v[1]*np.sin(a), v[0]*np.sin(a) + v[1]*np.cos(a), 0])


def glow(m, color, w, op=1.):
    """Neon stroke: three soft halos under a crisp core. op scales every layer (never call set_opacity on the result)."""
    return VGroup(*[m.copy().set_stroke(color, w*k, a*op) for k, a in ((6., .05), (3.6, .10), (2.1, .22), (1., 1.))])


def gdot(p, color, r=.13, op=1.):
    return VGroup(*[Dot(p, radius=r*s, color=color, fill_opacity=o*op) for s, o in ((3.6, .05), (2.4, .10), (1.6, .24), (1., 1.))])


def arrow(p, q, color, op=1., w=7, tip=.24):
    d = unit(q - p); t = Triangle(fill_color=color, fill_opacity=op, stroke_width=0).scale(tip).rotate(np.arctan2(d[1], d[0]) - PI/2)
    t.move_to(q - d*tip)                                # circumradius = tip: the tip vertex lands on q
    return VGroup(glow(Line(p, q - d*tip*1.2), color, w, op), t)


def right_angle(p, a_dir, b_dir, s=.34, color=INK, op=1., w=5):
    u1, u2 = unit(a_dir)*s, unit(b_dir)*s
    return VMobject(stroke_color=color, stroke_width=w, stroke_opacity=op).set_points_as_corners([p+u1, p+u1+u2, p+u2])


def nil(at=ORIGIN + DOWN*20):
    """Invisible placeholder for a hidden always_redraw rig (an empty VGroup leaves a dot at the origin)."""
    return VGroup(Dot(at, radius=.001, fill_opacity=0, stroke_opacity=0))


def sched(keys):
    """Piecewise schedule [(t, value, ease)], ease in (None, 'io', 'out'); repeat a time to jump."""
    E = {None: lambda u: u, 'io': smooth, 'out': lambda u: 1 - (1 - u)**2}
    def f(t):
        if t <= keys[0][0]: return keys[0][1]
        for (t0, a0, _), (t1, a1, e) in zip(keys, keys[1:]):
            if t <= t1: return a1 if t1 <= t0 else a0 + (a1 - a0)*E[e]((t - t0)/(t1 - t0))
        return keys[-1][1]
    return f


# ---------------- base scene ----------------
class ShortScene(Scene):
    """Vertical Short with a vignette, a frame clock and word-synced timing.

    self.clk: ValueTracker holding the timestamp of the frame being drawn.
    self.at(t): wait until narration time t (a late call is logged in self.drift).
    self.cue(kind, gain=1., t=None): add to the curated sound cue sheet (tools/shorts_sound.py kinds: swish, tock,
    tick, chime, reveal). Use it sparingly: about one per 4 s or fewer (SHORTS_PLAYBOOK_V2.md §7).
    """
    def setup(self):
        if BG_IMG.exists():
            bg = ImageMobject(str(BG_IMG)).scale_to_fit_height(FRAME_H).move_to(ORIGIN); bg.set_z_index(-100); self.add(bg)
        self.clk = ValueTracker(0.)
        drv = Mobject(); drv.add_updater(lambda m, dt: self.clk.set_value(self.renderer.time)); self.add(drv)
        self.cues, self.drift = [], []

    @property
    def t(self): return self.renderer.time

    def at(self, t):
        dt = t - self.t
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))

    def cue(self, kind, gain=1., t=None): self.cues.append([round(self.t if t is None else t, 3), kind, gain])

    def write_cues(self, path):
        Path(path).write_text(json.dumps({'cues': self.cues, 'drift': self.drift, 'end': self.t}, indent=1))
