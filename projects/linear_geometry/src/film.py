"""Shared chapter helpers: Delta's poses, emphasis pulses and chapter retirement."""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter
from components import delta, delta_tracked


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


class FillPulse(Animation):
    """Raise a region's fill opacity and return (keeps its colour)."""

    def __init__(self, m, add=0.25, **kw):
        super().__init__(m, rate_func=there_and_back, **kw)
        self.add_ = add

    def begin(self):
        self.fam = self.mobject.family_members_with_points()
        self.o0 = [sm.get_fill_opacity() for sm in self.fam]
        super().begin()

    def interpolate_mobject(self, alpha):
        a = self.rate_func(alpha)
        for sm, o0 in zip(self.fam, self.o0):
            if o0 > 0:
                sm.set_fill(opacity=min(1.0, o0 + self.add_ * a), family=False)


def pulse(m, s=1.08):
    """Scale pulse that keeps every part's own colour."""
    return ScaleInPlace(m, s, rate_func=there_and_back)


def tint_pulse(m, color, s=1.1):
    return Indicate(m, scale_factor=s, color=color)


class Film(Chapter):
    GUIDE_SCALE = 0.55

    def guide_at(self, pos, scale=None, **kw):
        self.guide_pos = np.array(pos, dtype=float)
        self.guide_scale = scale or self.GUIDE_SCALE
        self.guide = delta(self.guide_pos, scale=self.guide_scale, **kw)
        self.add(self.guide)
        return self.guide

    def guide_in(self, t, pos, *anims, scale=None, rt=0.4, **kw):
        """Delta fades in at pos at time t (with any other animations)."""
        self.guide_pos = np.array(pos, dtype=float)
        self.guide_scale = scale or self.GUIDE_SCALE
        self.guide = delta(self.guide_pos, scale=self.guide_scale, **kw)
        self.go(t, FadeIn(self.guide), *anims, rt=rt)

    def begin_walk(self, t, path, s, steps):
        """Swap the static Delta for one that walks along path(s) as tracker s runs 0 -> 1."""
        self._walker = delta_tracked(lambda: path(s.get_value()), scale=self.guide_scale,
                                     walk_fn=lambda: s.get_value() * steps * TAU)
        self.add(s)
        self.snap(t, self._walker, remove=[self.guide])

    def end_walk(self, path):
        """Stand still at path(1); a whole number of steps ends on the neutral stance."""
        self.guide_pos = np.array(path(1.0), dtype=float)
        self.guide = delta(self.guide_pos, scale=self.guide_scale, walk=0.0)
        self.snap(self.now, self.guide, remove=[self._walker])

    def walk(self, t, path, rt, steps=None):
        s = ValueTracker(0.0)
        steps = steps or max(1, round(rt * 2))
        self.begin_walk(t, path, s, steps)
        self.go(t, s.animate.set_value(1.0), rt=rt, rate_func=linear)
        self.end_walk(path)

    def wave(self, t, rt, cycles=None):
        """Delta waves for rt seconds, ending with the hand still raised."""
        ph = ValueTracker(0.0)
        n = cycles or max(1, round(rt * 1.2))
        pos = self.guide_pos.copy()
        waver = delta_tracked(lambda: pos, scale=self.guide_scale, wave_fn=lambda: ph.get_value() * n * TAU)
        self.add(ph)
        self.snap(t, waver, remove=[self.guide])
        self.go(t, ph.animate.set_value(1.0), rt=rt, rate_func=linear)
        self.guide = delta(pos, scale=self.guide_scale, wave=0.0)
        self.snap(self.now, self.guide, remove=[waver])

    def pose(self, t, pos=None, rt=0.3, **kw):
        """Animate Delta to a new pose (point=..., wave=..., or rest) at time t."""
        if pos is not None:
            self.guide_pos = np.array(pos, dtype=float)
        new = delta(self.guide_pos, scale=self.guide_scale, **kw)
        self.go(t, Transform(self.guide, new), rt=rt)

    def pose_anim(self, pos=None, **kw):
        if pos is not None:
            self.guide_pos = np.array(pos, dtype=float)
        return Transform(self.guide, delta(self.guide_pos, scale=self.guide_scale, **kw))

    def retire(self, t, *mobs, rt=0.3):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.go(t, *[FadeOut(m) for m in mobs], rt=rt)

    def retire_all(self, rt=0.3, keep=(), guide_pos=GUIDE_LANE, extra=(), **guide_kw):
        """Fade every foreground object so the next chapter owns an empty frame.

        Delta stays: it settles at guide_pos in the pose the next chapter opens with (neutral unless
        guide_kw says otherwise), so it never blinks out across a cut."""
        # a kept group keeps every part, including parts that were added to the scene one by one;
        # a group an animation wrapped round kept parts is opened up so only its other parts fade
        keep = set(id(x) for k in keep for x in k.get_family()) | {id(x) for x in self.guide.get_family()}

        def gone(m):
            if id(m) in keep:
                return []
            if any(id(x) in keep for x in m.get_family()[1:]):
                return [y for sm in m.submobjects for y in gone(sm)]
            return [m]
        mobs = [y for m in self.mobjects if m is not self.bg and m is not self.paper and not isinstance(m, ValueTracker)
                for y in gone(m)]
        t = self.END - rt - 2 / FPS
        self.go(t, *[FadeOut(m) for m in mobs], *extra, self.pose_anim(guide_pos, **guide_kw), rt=rt)

    def settle(self, rt=0.3, guide_pos=GUIDE_LANE, **guide_kw):
        """Bring Delta to the pose the next chapter opens with, leaving everything else on screen
        (for chapters whose last frame is the next chapter's first)."""
        self.go(self.END - rt - 2 / FPS, self.pose_anim(guide_pos, **guide_kw), rt=rt)
