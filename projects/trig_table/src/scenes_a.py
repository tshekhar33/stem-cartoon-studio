"""Chapters 1-6: the cut line and the guess, the three angles, the promise, Thales, the sides are
the ratios, and why sine thirty is exactly one half (0:00-1:34)."""
from manim import *
import numpy as np

from theme import *
from film import TT, StrokePulse, FillPulse, pulse
from components import (Rig, TrigTable, static, frac, row, check_mark, strike, result_box, chip,
                        brace_between, hex_token, ALL_CELLS)

CUTS = (0.25, 0.5, 0.75)
CUT_DEG = (60, 45, 30)          # the angle at A that each cut makes


def chord_arc(rig, deg, r=0.85, color=TEAL, width=5):
    return Arc(radius=r, start_angle=0, angle=deg * DEGREES, arc_center=rig.A(), color=color,
               stroke_width=width).set_z_index(3)


def arc_label(rig, s, deg, r=1.32, size=40, color=TEAL):
    h = deg * DEGREES / 2
    return tex(s, size=size, color=color).move_to(rig.A() + r * np.array([np.cos(h), np.sin(h), 0])).set_z_index(6)


def chords(rig, hot=0):
    """The three joins back to A; `hot` is the one the voice is on (None: all plain)."""
    g = VGroup()
    for i, f in enumerate(CUTS):
        on = i == hot
        g.add(Line(rig.circle_point(f), rig.A(), color=TEAL if on else INK, stroke_width=6 if on else 4,
                   stroke_opacity=1 if on or hot is None else 0.3).set_z_index(2 if on else 1))
    return g


def s01_end(rig):
    risers = VGroup(*[static(rig.riser(f)) for f in CUTS])
    tops = VGroup(*[Dot(rig.circle_point(f), radius=0.075, color=INK).set_z_index(5) for f in CUTS])
    return risers, tops


class S01Cuts(TT):
    def construct(self):
        w = self.w
        rig = Rig(30)
        dia, dots = rig.diameter(), rig.end_dots()
        one = brace_between(rig.A() + DOWN * 0.1, rig.B() + DOWN * 0.1, "1", size=44)
        self.add(dia, dots, one)
        semi = rig.semicircle()
        ticks = rig.ticks()

        # "The whole Class 10 trig table": the empty table draws itself
        T = TrigTable()
        self.go(w("trig table"), FadeIn(T.panel, scale=0.96), Create(T.grid, lag_ratio=0.2), rt=0.7, sfx="whoosh",
                gain=-2)
        self.go(self.now, LaggedStart(FadeIn(T.corner), *[FadeIn(h, shift=DOWN * 0.1) for h in T.heads],
                                      *[FadeIn(r, shift=RIGHT * 0.1) for r in T.rlabels], lag_ratio=0.08), rt=0.6)
        self.notes(self.now - 0.55, 3, 0.16, base=1, gain=-6, kind="t")
        # "...hiding in one line."
        self.go(w("one line"), StrokePulse(dia, TEAL, factor=1.8), rt=0.7, sfx="shimmer", gain=-3)

        # "Cut it into four equal parts."
        self.go(w("Cut"), FadeOut(one), LaggedStart(*[GrowFromCenter(t) for t in ticks], lag_ratio=0.35), rt=0.7)
        self.notes(w("Cut") + 0.05, 3, 0.2, base=1, kind="k")
        pieces = [static(rig.piece(k, TEAL if k % 2 == 0 else COS, 11)) for k in range(4)]
        quarters = VGroup(*[tex(r"\tfrac14", size=36, color=CONTEXT).move_to(
            (rig.X(k / 4) + rig.X((k + 1) / 4)) / 2 + DOWN * 0.5) for k in range(4)])
        t = w("equal")
        self.go(t, LaggedStart(*[FadeIn(p) for p in pieces], lag_ratio=0.5),
                LaggedStart(*[FadeIn(q, shift=UP * 0.12) for q in quarters], lag_ratio=0.5), rt=0.9)
        self.notes(t, 4, 0.22, base=3)

        # "At each cut, stand a line straight up to this half circle"
        self.go(w("At each cut"), *[FadeOut(p) for p in pieces], FadeOut(quarters),
                *[pulse(tk, 1.6) for tk in ticks], rt=0.5, sfx="tick", gain=-3)
        risers, tops = s01_end(rig)
        self.go(w("stand"), LaggedStart(*[Create(r) for r in risers], lag_ratio=0.25), rt=1.2, sfx="rise", gain=-4)
        t = w("half circle")
        # the arc is drawn from B: it passes the 3/4 cut at 60 deg, the half at 90, the 1/4 cut at 120,
        # and each riser's top dot pops as the arc reaches it
        pops = [Succession(Wait(0.9 * ang / 180), FadeIn(d, scale=0.3, run_time=0.12))
                for d, ang in zip(tops[::-1], (60, 90, 120))]
        self.go(t, AnimationGroup(Create(semi, rate_func=linear), *pops), rt=0.9, rate_func=linear, sfx="whoosh",
                gain=-3)
        for ang in (60, 90, 120):
            self.sfx(t + 0.9 * ang / 180, "pop", -2)

        # "and join it back to this end."
        cs = chords(rig, hot=None)
        self.go(w("join"), LaggedStart(*[Create(c) for c in cs], lag_ratio=0.3), rt=0.9)
        for i in range(3):
            self.sfx(w("join") + i * 0.27, "swish", -4)
        self.go(w("end."), pulse(dots[0], 1.8), rt=0.4, sfx="pop", gain=-3)

        # "Guess the angle at the first one."  (the voice leaves 1.4 s for the guess)
        t = w("Guess")
        hot = chords(rig, hot=0)
        arc = chord_arc(rig, 60)
        q = arc_label(rig, "?", 60, size=48)
        ask = tex(r"\theta = \,?", size=72, color=TEAL).move_to([LANE_X, -0.4, 0])
        self.go(t, *[Transform(a, b) for a, b in zip(cs, hot)], rt=0.35, sfx="tick", gain=-2)
        self.go(w("angle", after=t), Create(arc), FadeIn(q, scale=0.5), self.pose_anim(point=rig.A() + RIGHT),
                rt=0.4, sfx="pop")
        self.go(w("first"), FadeIn(ask, shift=UP * 0.2), rt=0.45, sfx="click", gain=-2)
        self.go(12.75, pulse(q, 1.35), pulse(ask, 1.08), rt=0.6)
        self.finish()


class S02Angles(TT):
    """Sixty, forty-five, thirty; every row comes from the four pieces; the zero-to-four trick."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, _ = self.table()
        risers, tops = s01_end(rig)
        cs = chords(rig, hot=0)
        arc = chord_arc(rig, 60)
        q = arc_label(rig, "?", 60, size=48)
        ask = tex(r"\theta = \,?", size=72, color=TEAL).move_to([LANE_X, -0.4, 0])
        self.add(risers, tops, cs, arc, q, ask)
        self.guide_pose(point=rig.A() + RIGHT)

        nums = VGroup(*[tex(f"{d}^\\circ", size=60, color=TEAL) for d in CUT_DEG]).arrange(RIGHT, buff=0.7)
        nums.move_to([LANE_X, -0.4, 0])
        times = (w("Sixty"), w("forty-five"), w("thirty"))
        for i, (d, t) in enumerate(zip(CUT_DEG, times)):
            lab = arc_label(rig, f"{d}^\\circ", d)
            anims = [Transform(arc, chord_arc(rig, d)), Transform(q, lab)]
            if i:
                anims.append(Transform(cs, chords(rig, hot=i)))
                anims.append(TransformFromCopy(lab, nums[i]))
            else:
                anims.append(ReplacementTransform(ask, nums[0]))
            self.go(t, *anims, rt=0.55, sfx=f"bell{i + 1}", gain=-3)

        # "Exactly."
        checks = VGroup(*[check_mark(n.get_bottom() + DOWN * 0.45, 0.4) for n in nums])
        self.go(w("Exactly"), LaggedStart(*[Create(c) for c in checks], lag_ratio=0.3), rt=0.6, sfx="sparkle",
                gain=-4)

        # "Every sine, cos and tan in the table comes from these four pieces."
        self.go(w("Every"), *[FadeOut(m) for m in (risers, tops, cs, arc, q, nums, checks)],
                self.pose_anim(GUIDE_LANE), rt=0.3)
        for r, word in enumerate(("sine,", "cos", "tan")):
            self.go(w(word, after=w("Every")), pulse(T.rlabels[r], 1.3), rt=0.45, sfx=f"t{r + 1}", gain=-4)
        pieces = [static(rig.piece(k, TEAL if k % 2 == 0 else COS, 11)) for k in range(4)]
        t = w("four pieces")
        self.go(t, LaggedStart(*[FadeIn(p, rate_func=there_and_back_with_pause) for p in pieces], lag_ratio=0.35),
                rt=1.1)
        self.remove(*pieces)
        self.notes(t, 4, 0.25, base=1)

        # "Even the zero-to-four finger trick is hiding in this line."
        digits = VGroup(*[tex(str(k), size=40, color=CONTEXT).move_to(rig.X(k / 4) + DOWN * 0.55) for k in range(5)])
        trick = txt("the finger trick", 26, GHOST, weight=MEDIUM).move_to([LANE_X, -0.4, 0])
        self.go(w("zero-to-four"), LaggedStart(*[FadeIn(d, shift=UP * 0.15, scale=0.6) for d in digits],
                                                lag_ratio=0.25), rt=0.6)
        self.notes(w("zero-to-four"), 5, 0.12, base=1, gain=-3)
        self.go(w("finger"), FadeIn(trick, shift=UP * 0.1), rt=0.5)
        self.go(w("hiding", after=w("Even")), StrokePulse(inst.dia, TEAL), pulse(digits, 1.1), rt=0.6, sfx="shimmer",
                gain=-5)
        self.retire_all(keep=[inst, T])
        self.finish()


class S03Memorised(TT):
    """The memorised table turns to question marks; the promise: rebuild it, why sin 30 = 1/2, trap pi."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, _ = self.table()

        ghost = VGroup(*[T.value(r, c, color=GHOST) for r, c in ALL_CELLS])
        for m in ghost:
            if isinstance(m, Text):
                m.set_color(GHOST)
        t = w("memorised")
        self.go(t, LaggedStart(*[FadeIn(m, scale=0.8) for m in ghost], lag_ratio=0.06), rt=1.0)
        for i in range(8):
            self.sfx(t + i * 0.11, "riffle", -9)

        # "Did anyone show you where it comes from?"
        qs = VGroup(*[tex("?", size=36, color=GHOST).move_to(T.cell(r, c)).set_z_index(5) for r, c in ALL_CELLS])
        self.go(w("show you"), LaggedStart(*[Transform(a, b) for a, b in zip(ghost, qs)], lag_ratio=0.04),
                self.pose_anim(point=T.get_bottom()), rt=0.9, sfx="pop", gain=-4)
        self.go(w("from?") + 0.2, pulse(ghost, 1.04), rt=0.4)

        # "In a few minutes you'll rebuild it from this one line"
        self.go(w("rebuild"), LaggedStart(*[FadeOut(m, scale=0.6) for m in ghost], lag_ratio=0.03), rt=0.6)
        beam = CurvedArrow(rig.X(0.62) + UP * 0.15, T.get_bottom() + LEFT * 1.2 + DOWN * 0.1, angle=-PI / 3,
                           color=TEAL, stroke_width=5, tip_length=0.22)
        self.go(w("this one line"), StrokePulse(inst.dia, TEAL, factor=2.0), Create(beam), self.pose_anim(GUIDE_LANE),
                rt=0.8, sfx="whoosh", gain=-3)

        # "see why sine thirty is exactly one half"
        box = T.cell_box(0, 1, opacity=0.25)
        half = T.value(0, 1)
        why = chip("why?", SIN, 24).next_to(T.cell(0, 1), DOWN, buff=1.95)
        self.go(w("see why"), FadeOut(beam), FadeIn(box), FadeIn(why, shift=UP * 0.15), rt=0.5, sfx="click", gain=-3)
        self.go(w("thirty", after=w("see why")), FadeIn(half, scale=0.5), rt=0.45, sfx="pop")
        self.go(w("one half"), pulse(half, 1.35), rt=0.5)

        # "and watch that same half trap pi."
        c0 = np.array([LANE_X - 0.6, -1.15, 0])
        r0 = 0.95
        circ = Circle(radius=r0, color=INK, stroke_width=4).move_to(c0)
        hexa = Polygon(*[c0 + r0 * np.array([np.cos(TAU * i / 6), np.sin(TAU * i / 6), 0]) for i in range(6)],
                       color=TEAL, stroke_width=5)
        side = Line(hexa.get_vertices()[0], hexa.get_vertices()[1])
        half2 = tex(r"\tfrac12", size=34, color=SIN).move_to(
            side.get_center() + 0.32 * np.array([np.cos(PI / 6), np.sin(PI / 6), 0]))
        pi = tex(r"\pi", size=56, color=TEAL).move_to(c0)
        t = w("watch")
        self.go(t, FadeOut(why), LaggedStart(Create(circ), Create(hexa, rate_func=linear), lag_ratio=0.45), rt=0.8,
                sfx="whoosh", gain=-4)
        self.notes(t + 0.4, 6, 0.07, base=1, gain=-5, kind="k")
        self.fly(w("half", after=t), half, half2, rt=0.4, arc=-PI / 2.5)
        self.go(w("trap"), FadeIn(pi, scale=1.6), StrokePulse(hexa, TEAL), rt=0.5, sfx="chime", gain=-4)
        self.retire_all(keep=[inst, T])
        self.finish()


class S04Thales(TT):
    """Diameter one, radius a half, any point sees the diameter at ninety degrees."""

    def construct(self):
        w = self.w
        rig = Rig(40)
        inst = self.instrument(rig)
        T, _ = self.table()

        self.go(w("Start"), StrokePulse(inst.semi, TEAL, factor=1.8), rt=0.6, sfx="tick", gain=-3)
        one = brace_between(rig.A() + DOWN * 0.18, rig.B() + DOWN * 0.18, "1", size=44)
        self.go(w("diameter"), GrowFromCenter(one.brace), FadeIn(one.label, shift=UP * 0.1),
                StrokePulse(inst.dia, TEAL), rt=0.6, sfx="pop")
        ctr = rig.centre()
        rad_end = rig.m(O + R * np.array([np.cos(125 * DEGREES), np.sin(125 * DEGREES), 0]))
        rad = Line(rig.O(), rad_end, color=TEAL, stroke_width=6).set_z_index(2)
        rlab = tex(r"\tfrac12", size=40, color=TEAL).move_to((rig.O() + rad_end) / 2 + np.array([0.32, 0.22, 0]))
        self.go(w("radius"), FadeIn(ctr, scale=0.4), Create(rad), rt=0.6, sfx="swish", gain=-3)
        self.go(w("one half"), FadeIn(rlab, scale=0.6), rt=0.4, sfx="pop", gain=-2)

        # "Pick any point on it and join it to both ends."
        pd = rig.pdot()
        self.go(w("Pick"), FadeOut(rad), FadeOut(rlab), FadeOut(ctr), FadeIn(pd, scale=0.3), rt=0.45, sfx="pop")
        ap, pb = rig.ap(INK, 6), rig.pb(INK, 6)
        self.go(w("join"), Create(ap), Create(pb), self.pose_anim(point=rig.P()), rt=0.6)
        self.sfx(w("join"), "swish", -3)
        self.sfx(w("join") + 0.2, "swish", -5)

        # "The angle at that point is always ninety degrees."
        rm = rig.right_mark()
        ang = DecimalNumber(90.0, num_decimal_places=1, font_size=56, color=INK, unit=r"^\circ")

        def at_p():
            a, b = rig.A() - rig.P(), rig.B() - rig.P()
            return np.degrees(np.arccos(np.clip(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))
        lab = tex(r"\text{angle at } P =", size=40).set_color(INK)
        read = VGroup(lab, ang).arrange(RIGHT, buff=0.2).move_to([LANE_X, -0.6, 0])
        ang.add_updater(lambda d: d.set_value(at_p()))
        self.go(w("The angle"), Create(rm), FadeIn(read, shift=UP * 0.15), rt=0.5, sfx="tick")
        self.go(w("always"), rig.th.animate.set_value(72), pulse(read, 1.08), rt=0.7, rate_func=smooth, sfx="whoosh",
                gain=-8)
        self.go(self.now, rig.th.animate.set_value(16), rt=0.8, rate_func=smooth)
        self.sfx(self.now - 0.8, "whoosh", -9)
        self.go(self.now, rig.th.animate.set_value(40), rt=0.45, rate_func=smooth)

        # "That's Thales' theorem, from my Short."
        th_chip = chip("Thales' theorem", TEAL, 26).move_to([LANE_X - 0.9, 0.35, 0])
        sh_chip = chip("▶  my Short", RED, 24).next_to(th_chip, RIGHT, buff=0.25)
        self.go(w("Thales'"), FadeIn(th_chip, shift=UP * 0.15), self.pose_anim(GUIDE_LANE), rt=0.4, sfx="click")
        self.go(w("from my"), FadeIn(sh_chip, shift=UP * 0.15), rt=0.35, sfx="click", gain=-2)
        self.retire_all(keep=[inst, T, ap, pb, pd, rm])
        self.finish()


class S05Ratios(TT):
    """Hypotenuse = diameter = 1, so the sides are cos theta and sin theta themselves."""

    def construct(self):
        w = self.w
        rig = Rig(40)
        inst = self.instrument(rig)
        T, _ = self.table()
        ap, pb, pd, rm = rig.ap(INK, 6), rig.pb(INK, 6), rig.pdot(), rig.right_mark()
        self.add(ap, pb, pd, rm)

        fill = rig.poly(lambda: [rig.A(), rig.P(), rig.B()], PANEL, 0.85, z=-2)
        self.go(w("So this"), FadeIn(fill), rt=0.5)
        self.go(w("right triangle"), FillPulse(fill, 0.15), pulse(rm, 1.6), rt=0.5, sfx="pop", gain=-3)

        hyp = txt("hypotenuse", 26, CONTEXT, weight=MEDIUM).move_to(rig.O() + DOWN * 0.5)
        self.go(w("hypotenuse"), StrokePulse(inst.dia, TEAL, factor=2.0), FadeIn(hyp, shift=UP * 0.1), rt=0.6,
                sfx="tick", gain=-3)
        one = tex("= 1", size=40, color=TEAL)
        hyp_one = VGroup(hyp.copy(), one).arrange(RIGHT, buff=0.15).move_to(rig.O() + DOWN * 0.5)
        self.go(w("length one"), hyp.animate.move_to(hyp_one[0]), FadeIn(one, shift=LEFT * 0.1), rt=0.45,
                sfx="pop")

        # "Call the angle at this end theta."
        arc, th = rig.theta_arc(), rig.theta_label()
        self.go(w("Call"), Create(arc), self.pose_anim(point=rig.A() + RIGHT * 0.6), rt=0.5)
        self.go(w("theta."), FadeIn(th, scale=0.5), rt=0.4, sfx="pop")

        # "Cos is adjacent over hypotenuse, and the hypotenuse is one"
        num = txt("adjacent", 28, COS, weight=MEDIUM)
        den = txt("hypotenuse", 28, INK, weight=MEDIUM)
        bar_w = max(num.width, den.width) + 0.2
        bar = Line(LEFT * bar_w / 2, RIGHT * bar_w / 2, stroke_width=3, color=INK)
        num.next_to(bar, UP, buff=0.12)
        den.next_to(bar, DOWN, buff=0.12)
        lhs = tex(r"\cos\theta =", size=46, color=INK)
        eq = VGroup(lhs, VGroup(num, bar, den)).arrange(RIGHT, buff=0.25).move_to([LANE_X, -0.35, 0])
        self.go(w("Cos is"), FadeIn(lhs, shift=UP * 0.15), self.pose_anim(GUIDE_LANE), rt=0.4, sfx="click", gain=-3)
        self.go(w("adjacent"), FadeIn(num, shift=DOWN * 0.1), Create(bar), StrokePulse(ap, COS, factor=2.2), rt=0.5)
        self.go(w("over", after=w("adjacent")) + 0.2, FadeIn(den, shift=UP * 0.1), StrokePulse(inst.dia, TEAL),
                rt=0.5)
        one_d = tex("1", size=46, color=TEAL).move_to(den)
        bar2 = Line(LEFT * (num.width + 0.2) / 2, RIGHT * (num.width + 0.2) / 2, stroke_width=3, color=INK).move_to(bar)
        self.go(w("is one,"), ReplacementTransform(den, one_d), Transform(bar, bar2), pulse(one, 1.3), rt=0.5,
                sfx="tick")

        # "so this side is cos theta itself."
        ap2 = rig.ap(COS, 7)
        cos_l = rig.side_label(r"\cos\theta", "ap", size=40)
        self.go(w("so this side"), Create(ap2), rt=0.6, sfx="swish", gain=-2)
        self.remove(ap)
        self.fly(w("cos theta itself"), lhs[0][0:4], cos_l, rt=0.6, arc=PI / 3)
        self.go(w("itself"), pulse(cos_l, 1.25), FadeOut(VGroup(lhs, num, bar, one_d), shift=RIGHT * 0.2), rt=0.45)

        # "This side is sine theta."
        pb2 = rig.pb(SIN, 7)
        sin_l = rig.side_label(r"\sin\theta", "pb", size=40)
        self.go(w("This side", after=w("itself")), Create(pb2), self.pose_anim(point=rig.P()), rt=0.55, sfx="swish", gain=-2)
        self.remove(pb)
        self.go(w("sine theta."), FadeIn(sin_l, scale=0.6), rt=0.4, sfx="pop")

        # "In this circle, the sides are the ratios."
        res = VGroup(tex(r"AP = \cos\theta", size=42, color=COS), tex(r"PB = \sin\theta", size=42, color=SIN)).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT).move_to([LANE_X, -0.5, 0])
        self.go(w("In this circle"), FadeIn(res, shift=UP * 0.15), self.pose_anim(GUIDE_LANE),
                rig.th.animate(rate_func=smooth).set_value(62), rt=0.65, sfx="whoosh", gain=-9)
        self.go(self.now, rig.th.animate.set_value(24), rt=0.65, rate_func=smooth)
        self.go(self.now, rig.th.animate.set_value(40), Create(result_box(res)), rt=0.4, rate_func=smooth,
                sfx="chime", gain=-6)
        self.retire_all(keep=[inst, T, ap2, pb2, pd, rm, arc, th, cos_l, sin_l])
        self.finish()


def s06_keep(rig):
    """What carries from S06 into S07 (theta = 30)."""
    ap, pb, pd, rm = rig.ap(COS, 7), rig.pb(SIN, 7), rig.pdot(), rig.right_mark()
    arc, th = rig.theta_arc(), rig.theta_label(r"30^\circ", size=32)
    ctr, op = rig.centre(), rig.op()
    tri = rig.poly(lambda: [rig.O(), rig.P(), rig.B()], TEAL, 0.16, z=-2)
    sin_eq = rig.side_label(r"\tfrac12", "pb", size=48)
    res = tex(r"\sin 30^\circ = \frac{1}{2}", size=56, color=SIN).move_to([LANE_X, -0.45, 0])
    box = result_box(res)
    return dict(ap=ap, pb=pb, pd=pd, rm=rm, arc=arc, th=th, ctr=ctr, op=op, tri=tri, sin_eq=sin_eq, res=res,
                box=box)


class S06Half(TT):
    """Set theta to thirty: the centre angle is sixty, two radii, an equilateral triangle, PB = 1/2."""

    def construct(self):
        w = self.w
        rig = Rig(40)
        inst = self.instrument(rig)
        T, _ = self.table()
        ap, pb, pd, rm = rig.ap(COS, 7), rig.pb(SIN, 7), rig.pdot(), rig.right_mark()
        arc, th = rig.theta_arc(), rig.theta_label()
        cos_l, sin_l = rig.side_label(r"\cos\theta", "ap", size=40), rig.side_label(r"\sin\theta", "pb", size=40)
        self.add(ap, pb, pd, rm, arc, th, cos_l, sin_l)

        # "Now set theta to thirty."
        read = rig.deg_readout(size=46).move_to([LANE_X, -0.3, 0])
        self.go(w("Now set"), FadeIn(read, shift=UP * 0.15), rt=0.35)
        self.go(w("theta to"), rig.th.animate.set_value(30), rt=0.9, rate_func=smooth)
        self.sfx(self.now - 0.05, "tick", -2)
        th30 = rig.theta_label(r"30^\circ", size=32)
        self.go(self.now + 0.05, FadeOut(th), FadeIn(th30), rt=0.3)

        # "Why is this side exactly a half?"
        sin_q = rig.side_label("?", "pb", size=48)
        ask = tex(r"\sin 30^\circ = \,?", size=50, color=SIN).move_to([LANE_X, 0.25, 0])
        self.go(w("Why is"), FadeOut(sin_l), FadeIn(sin_q), FadeIn(ask, shift=UP * 0.15), StrokePulse(pb, SIN, factor=2.0),
                self.pose_anim(point=rig.P() + RIGHT * 0.6), rt=0.5, sfx="click", gain=-3)
        self.go(w("a half?"), pulse(sin_q, 1.3), rt=0.45)

        # "Join the point to the centre."
        ctr, op = rig.centre(), rig.op()
        self.go(w("Join"), FadeOut(read), FadeOut(cos_l), FadeIn(ctr, scale=0.3), rt=0.35, sfx="pop", gain=-3)
        self.go(w("centre."), Create(op), rt=0.5, sfx="swish", gain=-3)

        # "The angle at the centre is double the angle at the edge, so it's sixty."
        o_arc = Arc(radius=0.55, start_angle=0, angle=60 * DEGREES, arc_center=rig.O(), color=TEAL,
                    stroke_width=4.5).set_z_index(3)
        o_lab = tex(r"60^\circ", size=32, color=TEAL).move_to(rig.O() + 0.92 * np.array(
            [np.cos(30 * DEGREES), np.sin(30 * DEGREES), 0]))
        eq2 = tex(r"\text{centre}", r"= 2 \times 30^\circ", r"= 60^\circ", size=42, color=INK).move_to(
            [LANE_X, -0.55, 0])
        eq2[0].set_color(TEAL)
        eq2[2].set_color(TEAL)
        eq1 = eq2[:2]
        self.go(w("The angle at the centre"), Create(o_arc), self.pose_anim(GUIDE_LANE), rt=0.6, sfx="tick", gain=-3)
        self.go(w("double"), FadeIn(eq1, shift=UP * 0.15), rt=0.45)
        self.go(w("at the edge"), StrokePulse(arc, TEAL, factor=2.2), pulse(th30, 1.3), rt=0.55)
        self.go(w("sixty."), FadeIn(eq2[2], shift=LEFT * 0.15), FadeIn(o_lab, scale=0.6), rt=0.5, sfx="bell2",
                gain=-4)

        # "Both of these sides are radii, so both are one half."
        ob = rig.ob()
        half_op = tex(r"\tfrac12", size=38, color=TEAL).move_to((rig.O() + rig.P()) / 2 + np.array([-0.32, 0.12, 0]))
        half_ob = tex(r"\tfrac12", size=38, color=TEAL).move_to((rig.O() + rig.B()) / 2 + DOWN * 0.48)
        self.go(w("Both"), StrokePulse(op, TEAL, factor=1.8), Create(ob), rt=0.6, sfx="swish", gain=-4)
        self.go(w("radii,"), pulse(VGroup(op, ob), 1.04), rt=0.4)
        self.go(w("both are"), FadeIn(half_op, scale=0.6), rt=0.35, sfx="pop", gain=-3)
        self.go(w("one half.", after=w("both are")), FadeIn(half_ob, scale=0.6), rt=0.35, sfx="pop", gain=-1)

        # "Two equal sides with sixty degrees between them make an equilateral triangle."
        def hash_on(a, b, n=1):
            mid, d = (a + b) / 2, (b - a) / np.linalg.norm(b - a)
            nrm = np.array([-d[1], d[0], 0])
            return VGroup(*[Line(mid + d * 0.07 * (i - (n - 1) / 2) - nrm * 0.14,
                                 mid + d * 0.07 * (i - (n - 1) / 2) + nrm * 0.14, color=INK, stroke_width=4)
                            for i in range(n)]).set_z_index(4)
        h_op, h_ob, h_pb = hash_on(rig.O(), rig.P()), hash_on(rig.O(), rig.B()), hash_on(rig.P(), rig.B())
        self.go(w("Two equal"), Create(h_op), Create(h_ob), rt=0.5, sfx="tick", gain=-4)
        self.go(w("sixty degrees", after=w("Two equal")), pulse(o_lab, 1.35), StrokePulse(o_arc, TEAL), rt=0.5)
        tri = rig.poly(lambda: [rig.O(), rig.P(), rig.B()], TEAL, 0.16, z=-2)
        equi = chip("equilateral", TEAL, 26).move_to([LANE_X, -1.35, 0])
        self.go(w("equilateral"), FadeIn(tri), FadeIn(equi, shift=UP * 0.15), rt=0.6, sfx="chime", gain=-5)

        # "All three sides are one half. And the third side is sine thirty."
        self.go(w("All three"), Create(h_pb), rt=0.4, sfx="tick", gain=-3)
        self.go(w("one half.", after=w("All three")), pulse(VGroup(h_op, h_ob, h_pb), 1.4),
                pulse(VGroup(half_op, half_ob), 1.2), rt=0.5)
        k = s06_keep(rig)
        self.go(w("And the third"), StrokePulse(pb, SIN, factor=2.2), FadeOut(eq2), FadeOut(equi), rt=0.5)
        self.go(w("sine thirty.", after=w("And the third")), ReplacementTransform(sin_q, k["sin_eq"]),
                ReplacementTransform(ask, k["res"]), Create(k["box"]), rt=0.5, sfx="bell3", gain=-3)
        self.remove(tri)
        self.add(k["tri"])
        self.remove(th30)
        self.add(k["th"])
        self.retire_all(keep=[inst, T, ap, pb, pd, rm, arc, k["th"], ctr, op, k["tri"], k["sin_eq"], k["res"],
                              k["box"]])
        self.finish()
