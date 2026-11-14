"""Shared chapter helpers: Delta's poses, emphasis pulses and chapter retirement."""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter
from components import delta, delta_tracked, TrigTable, Rig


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

    def read_along(self, stmt, t0, t1, opacity=0.3, pad=0.08):
        """A highlighter band grows under a question, left to right, while the voice reads it.
        Returns the band so the caller can fade it when the working starts."""
        band = Rectangle(width=stmt.width + 2 * pad, height=stmt.height + 2 * pad, stroke_width=0,
                         fill_color=AREA, fill_opacity=opacity).move_to(stmt)
        self.go(t0, GrowFromEdge(band, LEFT), rt=max(0.3, t1 - t0), rate_func=linear)
        return band

    def ask(self, card, stmt, t_in, t0, t1, t_next, hero_y=0.55, hero_w=12.4, beats=()):
        """A question arrives large in the middle of the frame, is read with a highlighter, then
        docks into its card slot before the working starts at t_next (card is built at its
        docked size and place; stmt is the part of it that the voice reads)."""
        k = next(i for i, m in enumerate(card.get_family()) if m is stmt)
        hero = card.copy()
        hero.scale(min(hero_w / card.width, 1.8)).move_to([0, hero_y, 0])
        self.go(t_in, FadeIn(hero, shift=UP * 0.25, scale=0.94), rt=0.5)
        fam = card.get_family()
        for t, part, scale in beats:   # part: a submobject of card; its twin in the hero pulses
            j = next(i for i, m in enumerate(fam) if m is part)
            self.go(t, pulse(hero.get_family()[j], scale), rt=0.45)
        band = self.read_along(hero.get_family()[k], t0, min(t1, t_next - 0.65))
        self.go(self.now, FadeOut(band), ReplacementTransform(hero, card), rt=0.55)
        return card


class TT(Film):
    """A chapter of this film: Delta opens in the lane; helpers for the instrument and the table."""

    def setup(self):
        super().setup()
        self.guide_at(GUIDE_LANE)

    def instrument(self, rig, ticks=True):
        """Diameter, half circle, end dots and the three cuts: on screen from the opening to the end."""
        g = VGroup(rig.semicircle(), rig.diameter(), rig.end_dots())
        if ticks:
            g.add(rig.ticks())
        g.semi, g.dia, g.dots = g[0], g[1], g[2]
        g.ticks = g[3] if ticks else VGroup()
        self.add(*rig.trackers(), g)
        return g

    def table(self, cells=(), mode="v"):
        T = TrigTable(mode=mode)
        vals = T.values(cells, mode)
        self.add(T, *vals.values())
        return T, vals

    def fly(self, t, src, dst, rt=0.8, arc=-PI / 3, land="pop", gain=0.0, copy=True):
        """A copy of src travels along an arc and becomes dst; a soft sound when it lands."""
        m = src.copy() if copy else src
        m.clear_updaters()
        self.go(t, ReplacementTransform(m, dst, path_arc=arc), rt=rt)
        if land:
            self.sfx(t + rt - 0.03, land, gain)
        return dst

    def flash_cell(self, t, T, r, c, color=None, rt=0.7):
        box = T.cell_box(r, c, color)
        self.go(t, FadeIn(box, rate_func=there_and_back), rt=rt)
        self.remove(box)

    def notes(self, t0, n, step, base=1, gain=0.0, kind="n"):
        """n rising pentatonic plucks, `step` seconds apart."""
        for i in range(n):
            self.sfx(t0 + i * step, f"{kind}{base + i}", gain)

    def guide_pose(self, **kw):
        """Open the chapter with Delta already in a pose (the previous chapter's last frame)."""
        from components import delta as _delta
        self.remove(self.guide)
        self.guide = _delta(self.guide_pos, scale=self.guide_scale, **kw)
        self.add(self.guide)

    def read_along(self, stmt, t0, t1, opacity=0.3, pad=0.08):
        """Film.read_along, with the band drawn between the card's panel and its text."""
        band = Rectangle(width=stmt.width + 2 * pad, height=stmt.height + 2 * pad, stroke_width=0,
                         fill_color=AREA, fill_opacity=opacity).move_to(stmt).set_z_index(8.5)
        self.go(t0, GrowFromEdge(band, LEFT), rt=max(0.3, t1 - t0), rate_func=linear)
        return band

    def ask_terms(self, card, t_in, reads, t_dock, hero_y=0.3, hero_w=10.5, tag_beats=()):
        """A question arrives large in mid-frame; each term gets a highlighter box as the voice reads
        it (reads: [(time, part of card)]); then it docks into its card slot at t_dock."""
        fam = card.get_family()
        hero = card.copy()
        hero.scale(min(hero_w / card.width, 1.8)).move_to([0, hero_y, 0])
        hfam = hero.get_family()

        def twin(part):
            return hfam[next(i for i, m in enumerate(fam) if m is part)]
        self.go(t_in, FadeIn(hero, shift=UP * 0.25, scale=0.94), rt=0.5)
        for t in tag_beats:
            self.go(t, pulse(twin(card.tag), 1.08), rt=0.45)
        boxes = []
        for t, part in reads:
            h = twin(part)
            b = Rectangle(width=h.width + 0.16, height=h.height + 0.14, stroke_width=0, fill_color=AREA,
                          fill_opacity=0.32).move_to(h).set_z_index(8.5)
            self.go(t, GrowFromEdge(b, LEFT), pulse(h, 1.06), rt=0.35, sfx="riffle", gain=-4)
            boxes.append(b)
        self.go(t_dock, FadeOut(VGroup(*boxes)), ReplacementTransform(hero, card), rt=0.55)
        return card
