"""Shared pieces of the absolute-value film: emphasis animations, sound levels, the formula lane,
the standing objects each chapter rebuilds at its first frame, and Delta's steps."""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter, MOVES
from components import delta_at, hop_point


# --------------------------------------------------------------------------
# emphasis
# --------------------------------------------------------------------------
class StrokePulse(Animation):
    """Thicken a line and tint it toward `color`, then return to the original stroke."""

    def __init__(self, m, color=None, factor=1.9, max_add=8.0, **kw):
        super().__init__(m, rate_func=there_and_back, **kw)
        self.color = None if color is None else ManimColor(color)
        self.factor, self.max_add = factor, max_add

    def begin(self):
        self.fam = self.mobject.family_members_with_points()
        self.w0 = [sm.get_stroke_width() for sm in self.fam]
        self.c0 = [sm.get_stroke_color() for sm in self.fam]
        super().begin()

    def interpolate_mobject(self, alpha):
        a = self.rate_func(alpha)
        for sm, w0, c0 in zip(self.fam, self.w0, self.c0):
            sm.set_stroke(width=w0 + min(max(w0, 1.0) * (self.factor - 1), self.max_add) * a, family=False)
            if self.color is not None:
                sm.set_stroke(color=interpolate_color(c0, self.color, a), family=False)


def pulse(m, s=1.1):
    """Scale pulse that keeps every part's own colour."""
    return ScaleInPlace(m, s, rate_func=there_and_back)


def paint(m, color, *idx):
    """Colour glyphs of a MathTex: idx are (part, glyph) pairs, or (part, None) for a whole part."""
    for part, g in idx:
        (m[part] if g is None else m[part][g]).set_color(color)
    return m


# --------------------------------------------------------------------------
# sound levels (dB on top of tools/sfx.py's base levels; the 1/x master's calibration)
# --------------------------------------------------------------------------
FX_KEY = -6      # a result lands: bells and chimes
FX_NOTE = -8     # a row or a value appears: marimba plucks
FX_TICK = -8     # small marks and steps: wood and glass ticks
FX_MOVE = -6     # something moves: swish and whoosh
FX_BREAK = -9    # something cannot happen: a soft low thud


# --------------------------------------------------------------------------
# the lane: one anchor formula at the top, at most three rows below it
# --------------------------------------------------------------------------
ANCHOR_SIZE = 52
ROW_SIZE = 44


def anchor(*parts, size=ANCHOR_SIZE, color=INK):
    m = tex(*parts, size=size, color=color).move_to(ANCHOR)
    assert m.width <= LANE_W, f"anchor {parts} is {m.width:.2f} wide"
    return m


def row(*parts, n=1, size=ROW_SIZE, color=INK):
    m = tex(*parts, size=size, color=color).move_to(row_pos(n))
    assert m.width <= LANE_W, f"row {parts} is {m.width:.2f} wide"
    return m


def text_row(s, n=1, size=32, color=TEAL):
    m = txt(s, size=size, color=color).move_to(row_pos(n))
    assert m.width <= LANE_W, f"row {s!r} is {m.width:.2f} wide"
    return m


def bars(*parts, size=64, color=INK):
    """A formula with absolute-value bars as their own parts ('|' entries), centred at TOP."""
    return tex(*parts, size=size, color=color).move_to(TOP)


def check_mark(size=40, color=ACTIVE):
    return tex(r"\checkmark", size=size, color=color)


def move(i):
    """(start, run time, from frame, to frame) of the i-th frame change (chapter.MOVES)."""
    return MOVES[i]


# --------------------------------------------------------------------------
# chapter base: Delta's steps
# --------------------------------------------------------------------------
class Film(Chapter):
    """self.guide is Delta (or None); self.feet is where Delta stands."""

    def setup(self):
        super().setup()
        self.guide = None
        self.feet = None

    def stand(self, pt, **kw):
        if self.guide is not None:
            self.remove(self.guide)
        self.feet = np.array(pt)
        self.guide = delta_at(self.feet, **kw)
        self.add(self.guide)
        return self.guide

    def steps(self, t, pts, each, h=0.32, trail_color=None, trail=None, gain=FX_TICK, slide=False):
        """Delta hops from where it stands through pts, `each` seconds a hop, starting at t. A wood
        tick sounds as each hop lands. With trail_color, a dashed arc (or straight leg when
        trail='line') is left behind each hop. slide=True glides instead of hopping, silently.
        Returns the trail pieces."""
        from components import hop_arc
        path = [self.feet] + [np.array(p) for p in pts]
        n = len(pts)
        tr = ValueTracker(0.0)
        clock = [0.0]
        rt = each * n

        def advance(m, dt):
            clock[0] += dt
            m.set_value(min(float(n), clock[0] / each))

        def where():
            v = tr.get_value()
            k = min(int(v), n - 1)
            s = v - k
            if slide:
                return path[k] + (path[k + 1] - path[k]) * smooth(s)
            return hop_point(path[k], path[k + 1], smooth(s), 0 if trail == "line" else h * 0.8)

        walker = always_redraw(lambda: delta_at(where(), phase=tr.get_value() * PI * 2))
        self.snap(t, tr, walker, remove=[self.guide])
        tr.add_updater(advance)
        pieces = VGroup()
        for k in range(n):
            land = t + each * (k + 1)
            if not slide:
                self.sfx(land - 0.05, f"k{min(5, k + 1)}", gain)
            if trail_color is not None:
                piece = (Line(path[k], path[k + 1], color=trail_color, stroke_width=6) if trail == "line"
                         else hop_arc(path[k], path[k + 1], h, trail_color))
                piece.set_z_index(3)
                self.go(t + each * k + 0.02, Create(piece), rt=each * 0.9, rate_func=linear)
                pieces.add(piece)
        self.at(t + rt)
        tr.clear_updaters()
        self.feet = path[-1]
        self.guide = delta_at(self.feet)
        self.snap(self.now, self.guide, remove=[tr, walker])
        return pieces

    def wave(self, t, rt, cycles=None):
        """Delta waves for rt seconds, ending with the hand still raised."""
        ph = ValueTracker(0.0)
        n = cycles or max(1, round(rt * 1.2))
        feet = self.feet
        waver = always_redraw(lambda: delta_at(feet, wave=ph.get_value() * n * TAU))
        self.add(ph)
        self.snap(t, waver, remove=[self.guide])
        self.go(t, ph.animate.set_value(1.0), rt=rt, rate_func=linear)
        self.guide = delta_at(feet, wave=0.0)
        self.snap(self.now, self.guide, remove=[waver])
        self.remove(ph)

    def flash(self, t, pt, *anims, color=TEAL, rt=0.7, sfx=None, gain=0.0):
        """A ring widens and fades at pt, starting at t (with other animations alongside)."""
        from components import ring
        c = ring(pt, color, 0.12, 4)
        self.snap(t, c)
        self.go(t, c.animate(rate_func=rush_from).scale(2.6).set_stroke(opacity=0), *anims, rt=rt, sfx=sfx,
                gain=gain)
        self.remove(c)

    def retire(self, t, *mobs, rt=0.3):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.go(t, *[FadeOut(m) for m in mobs], rt=rt)
