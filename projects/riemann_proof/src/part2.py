"""Chapters 4-6: what a zero is (the arrow chain lands on 0), a zero off the line, the ceiling."""
from manim import *
import numpy as np

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, tracked, serif
from film import Film, H, StrokePulse, pulse, FX_KEY, FX_NOTE, FX_TICK, FX_MOVE, FX_BREAK
from stairs import CYAN, CORAL, VIOLET, fmt, ease, chip, stamp, tick, cross
from actors import Actor
from timeline import o
from rh import (TEAL, ZEROS, PRIMES, DATA, Plot, glow_dot, crit_line, on_line, chain_points, chain_mob, card)
from part1 import drift_dots, ambient, heavy, roll, curve_k, XS, BASE, WAVES

TGRID = np.linspace(0, 26, 2600)
TIPS = np.array([chain_points(t)[-1] for t in TGRID])


# ===================================================================== S04 the arrow chain
class S04Zero(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        q = H("what is a zero?", 60, CHALK).move_to([0, 2.9, 0])
        self.go(w("So") + 0.05, FadeIn(q, shift=UP * 0.3), rt=0.35, sfx="q", gain=-6)
        nu = Actor(self, "think", [6.0, -3.65, 0], facing=-1, scale=0.55, add=False)
        self.go(self.now, FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.25)
        # the question hangs in the pause after it: the word "zero" lights up and Nu tilts
        self.go(w("zero?"), Indicate(q, color=GOLD, scale_factor=1.06), rt=0.7)
        nu.to(self.now + 0.1, "shrug", rt=0.3)

        # "Picture a chain of arrows, each one shorter than the last, flipping direction each time."
        n_row = 9
        lens = [1.6 * (k + 1) ** -0.5 for k in range(n_row)]
        row = VGroup()
        x = -6.0
        for k, L in enumerate(lens):
            a = Arrow([x, 0.6, 0], [x + L, 0.6, 0], buff=0, stroke_width=6 * (k + 1) ** -0.3, color=CHALK,
                      max_tip_length_to_length_ratio=0.25)
            row.add(a)
            x += L + 0.25
        row.move_to([0.7, 0.6, 0])
        self.go(w("chain"), LaggedStart(*[GrowArrow(a) for a in row], lag_ratio=0.25), rt=1.2, sfx="swish", gain=-7)
        lens_lab = VGroup(*[H(lab, 26, DIM).next_to(row[k], DOWN, buff=0.2) for k, lab in
                            enumerate(["1", "1/√2", "1/√3", "1/√4", "1/√5"])])
        self.go(w("shorter"), LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lens_lab], lag_ratio=0.2), rt=0.8,
                sfx="n2", gain=FX_NOTE)
        self.go(w("flipping"), *[Rotate(row[k], PI) for k in range(1, n_row, 2)], rt=0.7, sfx="k3", gain=FX_TICK)

        # "Pick a height on our line"  -> the critical line on the left with a height marker
        cl = crit_line([-5.4, -3.4, 0], 6.4, tmax=27, strip=True)
        Hh = ValueTracker(0.0)
        marker = always_redraw(lambda: VGroup(
            Triangle(fill_color=GOLD, fill_opacity=1, stroke_width=0).scale(0.11).rotate(-PI / 2)
            .move_to(on_line(cl, Hh.get_value()) + LEFT * 0.3),
            H(f"{Hh.get_value():.2f}", 26, GOLD).next_to(on_line(cl, Hh.get_value()) + LEFT * 0.45, LEFT, buff=0.08)))
        self.go(w("Pick"), FadeOut(VGroup(lens_lab, q), shift=UP * 0.3), FadeIn(cl), rt=0.35)
        self.add(marker)
        self.sfx(self.now, "pop", -8)
        # tip-to-tail: the row assembles into the chain at height 0
        O = np.array([-0.2, -0.3, 0])
        S = 1.55
        chain0 = chain_mob(0.0, O, S)
        origin = VGroup(Circle(radius=0.16, stroke_color=GREEN, stroke_width=3).move_to(O),
                        H("start", 24, GREEN).next_to(O, DOWN + LEFT, buff=0.12))
        self.go(w("line", after=o(98.5)), ReplacementTransform(row, chain0), FadeIn(origin, scale=0.6), rt=0.55,
                sfx="whoosh", gain=-8, hard=True)

        # "let every arrow spin at its own speed." -> climb to 14.13, the tip lands back on the start
        chain = always_redraw(lambda: chain_mob(Hh.get_value(), O, S))
        trace = always_redraw(lambda: VMobject(stroke_color=CYAN, stroke_width=3, stroke_opacity=0.75)
                              .set_points_as_corners([O + S * np.array([z.real, z.imag, 0]) for z in
                                                      TIPS[: max(2, int(Hh.get_value() / 26 * 2599) + 1)]]))
        self.remove(chain0)
        self.add(trace, chain)
        readout = always_redraw(lambda: VGroup(H("height", 28, DIM), H(f"{Hh.get_value():.2f}", 44, GOLD))
                                .arrange(RIGHT, buff=0.2).move_to([4.2, 3.2, 0]))
        self.go(w("let"), FadeIn(readout), rt=0.2)
        t_land = w("lands")
        self.go(self.now, Hh.animate.set_value(ZEROS[0]), rt=t_land - self.now,
                rate_func=rate_functions.ease_in_out_sine, sfx="rise", gain=-6)
        flash = Circle(radius=0.16, stroke_color=CYAN, stroke_width=6).move_to(O)
        self.go(self.now, flash.animate.scale(4).set_stroke(opacity=0), StrokePulse(origin[0], CYAN, 2.5), rt=0.6,
                sfx="chime", gain=-4)
        self.remove(flash)
        self.go(w("back"), Indicate(origin[1], color=CYAN), rt=0.5)
        # "That is a zero."
        d1 = glow_dot(on_line(cl, ZEROS[0]), CYAN, 0.09)
        zero_lab = H("ZERO", 40, CYAN).next_to(O, UR, buff=0.3)
        self.go(w("That"), FadeIn(d1, scale=3), FadeIn(zero_lab, scale=0.5), rt=0.35, sfx="bell2", gain=-4)
        nu.to(self.now, "cheer", rt=0.3)

        # "Climb higher and it happens again, at 21 and at 25."
        self.go(w("Climb"), FadeOut(zero_lab), Hh.animate.set_value(ZEROS[1]), rt=w("21") + 0.25 - w("Climb"),
                rate_func=rate_functions.ease_in_out_sine)
        nu.to(self.now, "point", rt=0.2)
        d2 = glow_dot(on_line(cl, ZEROS[1]), CYAN, 0.09)
        self.go(self.now, FadeIn(d2, scale=3), Flash(O, color=CYAN, line_length=0.3), rt=0.3, sfx="bell1", gain=-5)
        self.go(self.now, Hh.animate.set_value(ZEROS[2]), rt=max(0.4, w("25.") + 0.2 - self.now),
                rate_func=rate_functions.ease_in_out_sine)
        d3 = glow_dot(on_line(cl, ZEROS[2]), CYAN, 0.09)
        self.go(self.now, FadeIn(d3, scale=3), Flash(O, color=CYAN, line_length=0.3), rt=0.3, sfx="bell3", gain=-5)

        # "By 2021, computers had checked more than 12 trillion of these landings,"
        for m in (chain, trace, readout, marker):
            m.clear_updaters()
        big = crit_line([-1.0, -3.6, 0], 6.6, tmax=200, strip=True)
        many = VGroup(*[glow_dot(on_line(big, z), CYAN, 0.05) for z in DATA["zeros"]])
        self.go(w("By"), FadeOut(VGroup(chain, trace, origin, readout, marker), shift=RIGHT * 0.3),
                ReplacementTransform(cl, big), ReplacementTransform(VGroup(d1, d2, d3), many[:3]), rt=0.5,
                sfx="whoosh", gain=-6)
        yr = chip("2021", GOLD, 34).move_to([-4.6, 2.6, 0])
        self.go(self.now, FadeIn(yr, shift=DOWN * 0.3), LaggedStart(*[FadeIn(d, scale=0.4) for d in many[3:]],
                                                                    lag_ratio=0.05), rt=1.0, sfx="sparkle", gain=-7)
        cnt = roll(T, w("checked"), w("landings,", end=True), 0, 12_000_000_000_000, 52, CYAN, [3.6, 0.9, 0])
        cap = tracked("zeros checked by computer", 15, DIM).move_to([3.6, 0.2, 0])
        self.snap(w("checked"), cnt)
        self.go(w("checked"), FadeIn(cap), rt=0.25, sfx="count", gain=-6)
        # the dots stream down the line as the count climbs (a scrolling ladder of landings)
        y0 = many.get_y()
        many.add_updater(lambda m: m.set_y(y0 - 1.6 * ease(T.get_value(), w("checked"), w("landings,", end=True) + 1.6,
                                                             linear)))
        mask = Rectangle(width=2.0, height=1.2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([-1.0, -4.2, 0])
        self.add(mask)
        # "and every single one was on the line."
        ok = VGroup(tick(ORIGIN, 1.6), H("all on the line", 40, GREEN)).arrange(RIGHT, buff=0.25).move_to([3.6, -0.9, 0])
        self.go(w("every", after=o(118.0)), FadeIn(ok, shift=UP * 0.3), StrokePulse(big[1], GREEN, 3.0), rt=0.6,
                sfx="ok", gain=-4)
        nu.to(self.now, "cheer", rt=0.3)
        cnt.clear_updaters()
        many.clear_updaters()
        self.end_chapter(keep_anchor=False, rt=0.3)


# ===================================================================== S05 a zero off the line
class Strip:
    """The critical strip 0 <= Re(s) <= 1 drawn wide, heights going up."""

    def __init__(self, left=-6.6, bottom=-3.2, width=3.2, height=6.0, tmax=40):
        self.L, self.B, self.W, self.Hh, self.tmax = left, bottom, width, height, tmax

    def p(self, sigma, t):
        return np.array([self.L + sigma * self.W, self.B + t / self.tmax * self.Hh, 0])

    def mob(self):
        g = VGroup(Rectangle(width=self.W, height=self.Hh, stroke_color="#2A323B", stroke_width=2, fill_color=CYAN,
                             fill_opacity=0.05).move_to(self.p(0.5, self.tmax / 2)),
                   DashedLine(self.p(0.5, 0), self.p(0.5, self.tmax), stroke_color=CHALK, stroke_width=3,
                              dash_length=0.12),
                   H("0", 24, DIM).next_to(self.p(0, 0), DOWN, buff=0.12),
                   H("½", 28, CHALK).next_to(self.p(0.5, 0), DOWN, buff=0.12),
                   H("1", 24, DIM).next_to(self.p(1, 0), DOWN, buff=0.12))
        return g


class S05OffLine(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        st = Strip()
        strip = st.mob()
        dots = VGroup(*[glow_dot(st.p(0.5, z), CYAN, 0.07) for z in ZEROS[:6]])
        checked = Rectangle(width=st.W, height=st.Hh * 0.7, stroke_width=0, fill_color=GREEN,
                            fill_opacity=0.08).move_to(st.p(0.5, st.tmax * 0.35))
        clab = tracked("checked", 12, GREEN).next_to(checked, RIGHT, buff=0.1).align_to(checked, DOWN).shift(UP * 0.1)
        fog = VGroup(*[Rectangle(width=st.W, height=0.3, stroke_width=0, fill_color=CHALK,
                                 fill_opacity=0.03 * (k + 1)).move_to(st.p(0.5, st.tmax * (0.72 + 0.03 * k)))
                       for k in range(8)])
        qm = H("?", 72, CHALK).move_to(st.p(0.5, st.tmax * 0.9))
        self.go(self.START + 0.05, FadeIn(strip), LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.15),
                rt=0.6)
        # "But 12 trillion is not all of them."
        self.go(w("trillion"), FadeIn(checked), FadeIn(clab), rt=0.3)
        self.go(w("not"), FadeIn(fog, lag_ratio=0.1), FadeIn(qm, shift=UP * 0.3), rt=0.5, sfx="q", gain=-6)
        nu = Actor(self, "think", [6.2, -3.65, 0], facing=-1, scale=0.55, add=False)
        self.go(self.now, FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.2)
        # "And if one zero sat somewhere else, what would break?"
        Sg = ValueTracker(0.5)
        rogue_t = 34.0
        rogue = always_redraw(lambda: glow_dot(st.p(Sg.get_value(), rogue_t), PINK if abs(Sg.get_value() - 0.5) > 0.02
                                               else CYAN, 0.09))
        self.go(w("one", after=o(123.2)), FadeOut(qm), FadeIn(rogue, scale=2), rt=0.25, sfx="pop", gain=-6)
        self.go(w("sat"), Sg.animate.set_value(0.8), rt=0.7, sfx="glitch", gain=-8)
        nu.to(w("break?") - 0.1, "shock", rt=0.25, sfx="err", gain=-6)

        # "Each zero's position sets how loud its wave gets."  -> wave strip with its envelope x^sigma (right)
        Pw = Plot(1.6, 60, -1.6, 1.6, -2.2, 1.5, 8.4, 2.1)

        def env(x, s):
            return 0.4 * x ** s / 60 ** 0.5
        wave = always_redraw(lambda: Pw.curve(XS, [env(x, Sg.get_value()) * np.cos(ZEROS[0] * np.log(x)) for x in XS],
                                              PINK if abs(Sg.get_value() - 0.5) > 0.02 else CYAN, 3, clip=False))
        envl = always_redraw(lambda: VGroup(
            Pw.curve(XS, [env(x, Sg.get_value()) for x in XS], DIM, 2, clip=False),
            Pw.curve(XS, [-env(x, Sg.get_value()) for x in XS], DIM, 2, clip=False)))
        wlab = tracked("its wave", 14, DIM).next_to(Pw.p(1.6, 1.6), UR, buff=0.05)
        link = always_redraw(lambda: DashedLine(st.p(Sg.get_value(), rogue_t), Pw.p(1.6, 0), stroke_color=DIM,
                                                stroke_width=2))
        self.go(w("Each"), FadeIn(wlab), Create(link), rt=0.3)
        self.add(envl, wave)
        self.sfx(self.now, "swish", -8)
        # sweep the dot: back to the line, out to 0.9 and home again, the wave swelling and shrinking with it
        self.go(w("position"), Sg.animate.set_value(0.85), rt=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.go(w("loud"), Sg.animate.set_value(0.5), rt=w("On", after=o(129.0)) - w("loud") + 0.3,
                rate_func=rate_functions.ease_in_out_sine, sfx="min6", gain=-6)
        nu.to(self.now, "point", rt=0.25)
        # "On the line, at exactly one half, a wave grows only like the square root of the numbers you're counting,"
        half = H("½", 56, CYAN).next_to(st.p(0.5, rogue_t), RIGHT, buff=0.3)
        self.go(w("half,"), FadeIn(half, scale=1.6), rt=0.3, sfx="n3", gain=FX_NOTE)
        sq = H("size ∝ √x", 40, CYAN).move_to(Pw.p(12, 1.35))
        self.go(w("square"), FadeIn(sq, shift=UP * 0.2), StrokePulse(envl, CYAN, 2.0), rt=0.5, sfx="n5", gain=FX_NOTE)
        # "slow enough for the smooth curve to stay in control."  -> small staircase panel under the wave
        Pc = Plot(1.6, 60, 0, 18, -2.2, -3.3, 8.4, 4.0)
        stc = Pc.stairs(60, GOLD, 4)
        good = curve_k(Pc, 100, VIOLET, 4)
        self.go(w("slow"), FadeIn(stc), Create(good), rt=0.9)
        ctl = VGroup(tick(ORIGIN, 1.2), H("in control", 34, GREEN)).arrange(RIGHT, buff=0.15).move_to(Pc.p(14, 15))
        self.go(w("control."), FadeIn(ctl, scale=0.6), rt=0.3, sfx="ok", gain=-6)

        # "Zeros come in mirror pairs."
        mirror_t = 22.0
        A = ValueTracker(0.0)    # how far the pair is pulled off the line
        pair = always_redraw(lambda: VGroup(
            glow_dot(st.p(0.5 - A.get_value(), mirror_t), PINK if A.get_value() > 0.02 else CYAN, 0.09),
            glow_dot(st.p(0.5 + A.get_value(), mirror_t), PINK if A.get_value() > 0.02 else CYAN, 0.09)))
        self.go(w("Zeros"), FadeOut(half), FadeOut(ctl), FadeIn(pair), rt=0.3)
        self.go(w("mirror"), A.animate.set_value(0.12), rt=0.4, rate_func=there_and_back, sfx="swish", gain=-8)
        arc = DoubleArrow(st.p(0.32, mirror_t + 2.5), st.p(0.68, mirror_t + 2.5), buff=0, color=DIM, stroke_width=3,
                          tip_length=0.15)
        self.go(w("pairs."), FadeIn(arc), rt=0.3)
        # "Pull a pair off the line, and one of them gets louder than all the rest."
        Sg2 = ValueTracker(0.5)
        self.go(w("Pull"), A.animate.set_value(0.3), Sg.animate.set_value(0.8), rt=0.8, sfx="glitch", gain=-7)
        nu.to(self.now, "shock", rt=0.25)
        # the louder wave is added to the curve: it swings off the steps, more and more as x grows
        G = ValueTracker(0.0)
        bad = always_redraw(lambda: Pc.curve(
            XS, BASE - WAVES[:100].sum(0) + G.get_value() * 0.35 * XS ** 0.3 * np.cos(ZEROS[0] * np.log(XS)),
            PINK, 4))
        self.go(w("louder"), FadeOut(good), FadeIn(bad), G.animate.set_value(1.0), rt=0.8, sfx="max5", gain=-6)
        loud = H("louder", 40, PINK).move_to(Pw.p(40, -1.45))
        self.go(w("rest."), FadeOut(sq), FadeIn(loud, scale=1.4), rt=0.3)
        # "Far enough out, it drowns the pattern."
        self.go(w("Far"), G.animate.set_value(3.0), rt=w("pattern.") - w("Far"),
                rate_func=rate_functions.ease_in_quad, sfx="rise", gain=-5)
        self.go(self.now, Wiggle(stc, scale_value=1.03, rotation_angle=0.01 * TAU), rt=0.35, sfx="err", gain=-6)
        for m in (rogue, wave, envl, link, pair, bad):
            m.clear_updaters()
        self.end_chapter(keep_anchor=False, rt=0.3)


# ===================================================================== S06 the ceiling
class S06Ceiling(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        st = Strip(left=-6.6, bottom=-3.0, width=2.0, height=5.6, tmax=40)
        strip = st.mob()
        A = ValueTracker(0.3)
        pair = always_redraw(lambda: VGroup(
            glow_dot(st.p(0.5 - A.get_value(), 22), PINK if A.get_value() > 0.02 else CYAN, 0.09),
            glow_dot(st.p(0.5 + A.get_value(), 22), PINK if A.get_value() > 0.02 else CYAN, 0.09)))
        others = VGroup(*[glow_dot(st.p(0.5, z), CYAN, 0.07) for z in ZEROS[:6] if abs(z - 22) > 2])
        self.go(self.START, FadeIn(strip), FadeIn(others), FadeIn(pair), rt=0.12)
        # "Keep every zero on the line,"
        self.go(w("Keep"), A.animate.set_value(0.0), rt=0.6, rate_func=rate_functions.ease_out_back, sfx="min6", gain=-6)
        self.go(w("line,", after=o(148.0)), StrokePulse(strip[1], CYAN, 2.5), rt=0.4)
        # "and from a few thousand on, Gauss's curve can never miss by more than this ceiling."
        P = Plot(0, 1_000_000, 0, 640, -3.5, -2.9, 9.4, 5.6)
        ax = P.axes(DIM, xt=[(250_000, "250k"), (500_000, "500k"), (750_000, "750k"), (1_000_000, "1M")],
                    yt=[(200, "200"), (400, "400"), (600, "600")])
        ylab = H("how far Gauss's curve misses", 26, CORAL).next_to(P.p(0, 640), UR, buff=0.1)
        self.go(w("and", after=o(148.6)), FadeIn(ax), FadeIn(ylab), rt=0.35)
        ex, err, cl = np.array(DATA["ex"]), np.array(DATA["err"]), np.array(DATA["ceil"])
        order = np.argsort(ex)
        ex, err, cl = ex[order], err[order], cl[order]
        miss = P.curve(ex, err, CORAL, 3)
        start = VGroup(Line(P.p(2657, 0), P.p(2657, 60), stroke_color=GREEN, stroke_width=2),
                       H("2,657", 22, GREEN).next_to(P.p(2657, 60), UP, buff=0.08))
        self.go(w("few"), FadeIn(start), rt=0.3, sfx="tick", gain=-6)
        self.go(w("curve", after=o(150.5)), Create(miss), rt=1.0, rate_func=linear)
        ceil_ = P.curve(ex, cl, GREEN, 6)
        glow = P.curve(ex, cl, GREEN, 16).set_stroke(opacity=0.18)
        self.go(w("ceiling."), Create(ceil_), Create(glow), rt=0.8, sfx="rise", gain=-6)
        form = VGroup(H("ceiling =", 32, GREEN), H("√x · ln x / 8π", 36, GREEN)).arrange(RIGHT, buff=0.15)
        form.move_to(P.p(330_000, 520))
        self.go(self.now, FadeIn(form, shift=UP * 0.2), rt=0.3)
        # "At 1 million, that ceiling is about 550, and the real miss of 130 sits well inside."
        m550 = glow_dot(P.p(1_000_000, cl[-1]), GREEN, 0.09)
        l550 = H("550", 44, GREEN).next_to(P.p(1_000_000, cl[-1]), RIGHT, buff=0.15)
        self.go(w("550,"), FadeIn(m550, scale=2), FadeIn(l550, shift=LEFT * 0.2), rt=0.35, sfx="n4", gain=FX_NOTE)
        m130 = glow_dot(P.p(1_000_000, err[-1]), CORAL, 0.09)
        l130 = H("130", 44, CORAL).next_to(P.p(1_000_000, err[-1]), RIGHT, buff=0.15)
        self.go(w("130"), FadeIn(m130, scale=2), FadeIn(l130, shift=LEFT * 0.2), rt=0.35, sfx="n2", gain=FX_NOTE)
        gapline = DoubleArrow(P.p(1_000_000, err[-1] + 12), P.p(1_000_000, cl[-1] - 12), buff=0, color=CHALK,
                              stroke_width=3, tip_length=0.15).shift(LEFT * 0.25)
        self.go(w("inside."), GrowFromCenter(gapline), rt=0.4)
        nu = Actor(self, "point", [6.3, -3.65, 0], facing=-1, scale=0.5, add=False)
        self.go(self.now, FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.2)
        # "Now that the hypothesis is proved, the ceiling holds for every number there is."
        prf = stamp("PROVED", GREEN, 44, angle=-0.08).move_to(P.p(560_000, 300))
        self.go(w("proved,"), FadeIn(prf, scale=2.0), rt=0.25, sfx="thud", gain=-6)
        arrow = Arrow(P.p(1_000_000, cl[-1]) + RIGHT * 0.05, P.p(1_000_000, cl[-1]) + RIGHT * 0.75 + UP * 0.25,
                      buff=0, color=GREEN, stroke_width=6)
        inf = H("forever", 34, GREEN).next_to(arrow.get_end(), UP, buff=0.1).shift(LEFT * 0.3)
        self.go(w("holds"), FadeOut(l550), GrowArrow(arrow), FadeIn(inf, shift=RIGHT * 0.2), rt=0.45, sfx="shimmer",
                gain=-6)
        nu.to(w("every", after=o(163.5)), "cheer", rt=0.3)
        pair.clear_updaters()
        self.end_chapter(keep_anchor=False, rt=0.3)
