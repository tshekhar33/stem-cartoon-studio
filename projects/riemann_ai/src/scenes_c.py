"""Chapters 10-13: the waves rebuild the steps, a zero's real part sets the growth, the strip and
1896, the papers (2:20-3:39)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, pulse, tint_pulse
from components import (axes2, polyline, Strip, Plane, prime_pi, li, PRIMES, ZEROS, DATA, hatch,
                        page_grid, quote_card, card_panel, check_mark, cross_mark)
from scenes_a import WX, SMOOTH, WAVES, wave_sum
from scenes_b import STRIP, strip_world

# ---------------------------------------------------------------- S10: the waves rebuild the steps
WPL = Plane([-6.3, -2.25, 0], 8.4 / 12.5, 4.6 / 6.0)
MINI = dict(cx=4.85, y0=-1.75, unit=1.15, height=4.3)


KEEP = WX >= 1.7     # the explicit formula rings near x = 1.5; the plot starts at 1.7


def wave_curve(K, color=TEAL, width=4.5):
    return polyline([WPL.p(x, y) for x, y in zip(WX[KEEP], wave_sum(K)[KEEP])], color, width, z=5)


def true_steps(width=2.5, color=INK, opacity=0.55):
    pts, k = [WPL.p(0, 0)], 0
    for p in PRIMES[:5]:
        pts += [WPL.p(p, k), WPL.p(p, k + 1)]
        k += 1
    pts.append(WPL.p(12.5, k))
    m = polyline(pts, color, width, z=4)
    m.set_stroke(opacity=opacity)
    return m


class S10Waves(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        ax = axes2(WPL.p(0, 0), 8.75, 4.85)
        xl = txt("x", 26, CONTEXT).next_to(ax.h.get_end(), DOWN, 0.12)
        yl = txt("primes up to x", 24, CONTEXT).next_to(ax.v.get_end(), RIGHT, 0.15)
        K = ValueTracker(0.0)
        cv = always_redraw(lambda: wave_curve(K.get_value()))
        lab = txt("smooth guess", 26, TEAL).move_to(WPL.p(3.2, 3.3))
        T = ValueTracker(60.0)
        S = Strip(T=60, **MINI)

        def mini():
            S.T = T.get_value()
            g = S.build()
            g.labs.scale(0.75)
            return g

        def mini_dots():
            S.T = T.get_value()
            k = K.get_value()
            r = 0.06 if S.T < 70 else 0.04
            g = VGroup()
            for i, z in enumerate(ZEROS):
                if z <= S.T:
                    g.add(Dot(S.p(0.5, z), radius=r, color=TEAL if i < k - 1e-6 else INK).set_z_index(6))
            return g
        ms = always_redraw(mini)
        md = always_redraw(mini_dots)
        kc = DecimalNumber(0, num_decimal_places=0, font_size=36, color=TEAL)
        kl = txt("waves", 26, TEAL)
        krow = VGroup(kc, kl).arrange(RIGHT, buff=0.15).move_to([MINI["cx"], 3.0, 0])

        def upd_k(m):
            kc.set_value(int(np.floor(K.get_value() + 1e-6)))
            kc.next_to(kl, LEFT, 0.15)
        krow.add_updater(upd_k)
        self.add(K, T)
        self.go(w("Here's why"), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(cv), FadeIn(ms), FadeIn(md), rt=0.5)
        self.go(w("matters."), FadeIn(lab), self.pose_anim(point=WPL.p(6, 2.3)), rt=0.4)
        one = polyline([WPL.p(x, 0.9 + y) for x, y in zip(WX[KEEP], WAVES[0][KEEP])], TEAL_LT, 3.5, z=5)
        self.go(w("Each zero"), FadeIn(krow), FadeIn(one, shift=UP * 0.1), self.pose_anim(point=S.p(0.5, ZEROS[0])), rt=0.4)
        self.go(w("one wave"), StrokePulse(one, factor=1.6), rt=0.4)
        self.go(w("curve.", after=143.9), K.animate.set_value(1.0), FadeOut(one), FadeOut(lab), rt=0.5)
        self.go(w("Add ten"), K.animate.set_value(10.0), self.pose_anim(point=WPL.p(8, 3.2)), rt=1.0, rate_func=linear)
        self.go(w("wobble."), pulse(krow, 1.12), rt=0.4)
        self.go(w("Add a hundred,"), K.animate.set_value(100.0), T.animate.set_value(240.0), rt=1.0,
                rate_func=lambda a: a ** 1.5)
        steps = true_steps()
        self.go(w("snaps"), FadeIn(steps), rt=0.5)
        marks = {}
        for p, word in ((2, "two,"), (3, "three,"), (5, "five,"), (7, "seven,"), (11, "eleven.")):
            k = int(prime_pi(p))
            m = VGroup(DashedLine(WPL.p(p, 0), WPL.p(p, k), color=PURPLE, stroke_width=2.5, dash_length=0.06),
                       tex(str(p), size=34, color=PURPLE).next_to(WPL.p(p, 0), DOWN, 0.15),
                       Dot(WPL.p(p, k - 0.5), radius=0.07, color=PURPLE)).set_z_index(7)
            marks[p] = m
            self.go(w(word, after=150.0), FadeIn(m, shift=UP * 0.08), rt=0.25)
        self.go(w("The zeros know"), *[pulse(m[2], 1.6) for m in marks.values()], StrokePulse(steps, factor=1.6),
                self.pose_anim(point=S.p(0.5, 120)), rt=0.6)
        self.go(w("every prime is."), StrokePulse(steps, factor=1.6), rt=0.5)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S11: real part sets the growth
GO = np.array([-6.3, -2.25, 0])
GW, GH = 8.0, 4.7
XS = np.linspace(2.0, 1.0e6, 700)
ERR = li(XS) - prime_pi(XS)


def g_pt(x, y, ymax):
    return GO + np.array([x / 1.0e6 * GW, y / ymax * GH, 0])


def g_curve(f_vals, ymax, color, width=4.5, clip=1.04):
    pts = [g_pt(x, y, ymax) for x, y in zip(XS, f_vals) if y <= ymax * clip]
    return polyline(pts, color, width, z=5) if len(pts) > 1 else VGroup()


def mini_strip_zero():
    S = Strip(cx=5.3, y0=0.15, unit=1.25, height=2.6, T=40)
    g = S.build()
    g.labs.scale(0.75)
    return S, g


class S11Growth(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        Y = ValueTracker(1500.0)
        ax = axes2(GO, GW + 0.35, GH + 0.25)
        xl = VGroup(txt("x", 26, CONTEXT).next_to(ax.h.get_end(), DOWN, 0.12),
                    tex(r"10^6", size=32, color=CONTEXT).next_to(g_pt(1e6, 0, 1), DOWN, 0.15),
                    Line(g_pt(1e6, 0, 1) + DOWN * 0.08, g_pt(1e6, 0, 1) + UP * 0.08, color=CONTEXT, stroke_width=2.5))
        yl = txt("how far off", 24, CONTEXT).next_to(ax.v.get_end(), RIGHT, 0.15)
        S, sg = mini_strip_zero()
        z0 = S.zero_dot(14.13, r=0.08)
        bar = VGroup(DoubleArrow(S.p(0, 8), S.p(0.5, 8), buff=0, color=INK, stroke_width=3, tip_length=0.12,
                                 max_tip_length_to_length_ratio=0.3),
                     txt("real part", 20, INK).next_to(S.p(0, 8), LEFT, 0.15)).set_z_index(7)
        self.go(w("And a zero's"), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(sg), FadeIn(z0), rt=0.5)
        self.go(w("real part", after=156.0), GrowFromCenter(bar), self.pose_anim(point=z0.get_center()), rt=0.4)
        self.go(w("grow."), pulse(z0, 1.8), rt=0.4)

        sq = always_redraw(lambda: g_curve(np.sqrt(XS), Y.get_value(), TEAL, 5))
        sq_l = tex(r"\sqrt{x}", size=40, color=TEAL).next_to(g_pt(5e5, np.sqrt(5e5), 1500), UP, 0.2)
        self.go(w("On the one-half"), Create(sq), FadeIn(sq_l), self.pose_anim(point=g_pt(6e5, 780, 1500)), rt=0.9)
        self.go(w("square root"), pulse(sq_l, 1.25), rt=0.35)
        k_dot = Dot(g_pt(1e6, 1000, 1500), radius=0.08, color=TEAL).set_z_index(7)
        k_lab = tex(r"1{,}000", size=36, color=TEAL).next_to(k_dot, LEFT, 0.15).shift(UP * 0.2)
        self.go(w("At a million,"), FadeIn(k_dot, scale=1.6), rt=0.3)
        self.go(w("a thousand,"), FadeIn(k_lab), rt=0.35)
        er = always_redraw(lambda: g_curve(ERR, Y.get_value(), INK, 3))
        e_dot = Dot(g_pt(1e6, ERR[-1], 1500), radius=0.08, color=INK).set_z_index(7)
        e_lab = tex(r"130", size=36).next_to(e_dot, LEFT, 0.15).shift(UP * 0.15)
        self.go(w("real error"), Create(er), rt=0.8)
        self.go(w("hundred and thirty", after=165.0), FadeIn(e_dot, scale=1.6), FadeIn(e_lab), rt=0.35)
        self.go(w("fits under"), Indicate(e_lab, color=INK, scale_factor=1.2), rt=0.5)

        # one zero at 0.9
        mz = S.maybe_zero(0.9, 24, r=0.11)
        self.go(w("But a single"), FadeIn(mz, scale=1.5), self.pose_anim(point=S.p(0.9, 24)), rt=0.4)
        bar9 = VGroup(DoubleArrow(S.p(0, 31), S.p(0.9, 31), buff=0, color=PURPLE, stroke_width=3, tip_length=0.12,
                                  max_tip_length_to_length_ratio=0.3),
                      tex("0.9", size=30, color=PURPLE).next_to(S.p(0, 31), LEFT, 0.15)).set_z_index(7)
        self.go(w("zero point nine", after=169.0), GrowFromCenter(bar9), rt=0.4)
        n9 = always_redraw(lambda: g_curve(XS ** 0.9, Y.get_value(), PURPLE, 5))
        self.go(w("x to the"), Create(n9), rt=0.6)
        self.add(Y)
        lbl_fade = ValueTracker(1.0)
        k_lab.add_updater(lambda m: m.set_opacity(lbl_fade.get_value()))
        e_lab.add_updater(lambda m: m.set_opacity(lbl_fade.get_value()))
        k_dot.add_updater(lambda m: m.move_to(g_pt(1e6, 1000, Y.get_value())))
        e_dot.add_updater(lambda m: m.move_to(g_pt(1e6, ERR[-1], Y.get_value())))
        sq_l.add_updater(lambda m: m.set_opacity(lbl_fade.get_value()))
        self.go(w("At a million,", after=173.0), Y.animate.set_value(290000.0), lbl_fade.animate.set_value(0.0),
                rt=1.1, rate_func=smooth)
        for m in (k_lab, e_lab, k_dot, e_dot, sq_l):
            m.clear_updaters()
        n_dot = Dot(g_pt(1e6, 10 ** 5.4, 290000.0), radius=0.08, color=PURPLE).set_z_index(7)
        n_lab = tex(r"251{,}189", size=40, color=PURPLE).next_to(n_dot, LEFT, 0.15).shift(UP * 0.25)
        floor = txt("1,000 and 130 are down here", 22, CONTEXT).next_to(g_pt(6.5e5, 0, 1), UP, 0.22)
        self.go(w("two hundred and fifty"), FadeIn(n_dot, scale=1.6), FadeIn(n_lab), self.pose_anim(point=n_dot.get_center()), rt=0.4)
        self.go(w("thousand.", after=175.5), FadeIn(floor), rt=0.3)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S12: the strip, 1896, no straight wall
BIG = Strip(cx=-3.3, y0=-2.45, unit=2.7, height=5.2, T=60)


def big_world(S=BIG):
    g = S.build()
    t_ax = VGroup(Line(S.p(-0.32, 0), S.p(-0.32, S.T), color=CONTEXT, stroke_width=2),
                  tex("t", size=34, color=CONTEXT).next_to(S.p(-0.32, S.T), UP, 0.1))
    return g, t_ax, S.zeros()


def outside_hatch(S=BIG):
    return VGroup(S.ruled_out(-0.3, 0.0, opacity=0.08), S.ruled_out(1.0, 1.3, opacity=0.08))


def sliver_points(S, side, n=60):
    """De la Vallee Poussin-style zero-free region: width ~ c / log t, narrowing as t grows."""
    ts = np.linspace(0, S.T, n)
    wd = 0.16 / np.log(ts + 2.8)
    if side > 0:
        return [S.p(1, 0)] + [S.p(1 - d, t) for d, t in zip(wd, ts)] + [S.p(1, S.T)]
    return [S.p(0, 0)] + [S.p(d, t) for d, t in zip(wd, ts)] + [S.p(0, S.T)]


def slivers(S=BIG):
    g = VGroup()
    for side in (1, -1):
        m = VMobject(fill_color=RED, fill_opacity=0.35, stroke_color=RED, stroke_width=2)
        pts = sliver_points(S, side)
        m.set_points_as_corners(pts + [pts[0]])
        m.set_z_index(3)
        g.add(m)
    return g


def red_edges(S=BIG):
    return VGroup(S.edge(0, RED, 7, z=4), S.edge(1, RED, 7, z=4))


class S12Strip(Film):
    def construct(self):
        w = self.w
        g, t_ax, dz = big_world()
        self.guide_at(GUIDE_LANE)
        self.go(w("So how far"), FadeIn(g), FadeIn(t_ax), FadeIn(dz), rt=0.4)
        mz = BIG.maybe_zero(0.5, 40, r=0.13)
        q = tex("?", size=60, color=PURPLE).next_to(BIG.p(0.82, 40), RIGHT, 0.2)
        self.go(w("off the line"), FadeIn(mz), self.pose_anim(point=BIG.p(0.8, 40)), rt=0.3)
        self.go(w("could"), mz.animate.move_to(BIG.p(0.97, 40)), rt=0.5)
        self.go(w("be?"), mz.animate.move_to(BIG.p(0.82, 40)), FadeIn(q), rt=0.4)

        oh = outside_hatch()
        rl = txt("Riemann: every zero is in the strip", 24, CONTEXT).move_to([LANE_X - 0.15, 2.4, 0])
        self.go(w("Riemann proved"), FadeOut(mz), FadeOut(q), FadeIn(oh), FadeIn(rl), self.pose_anim(point=BIG.p(1.15, 30)), rt=0.5)
        self.go(w("strip,"), StrokePulse(VGroup(g.e0, g.e1), factor=1.8), rt=0.5)
        self.go(w("zero", after=183.9), pulse(g.labs.zero, 1.6), rt=0.4)
        self.go(w("one.", after=184.9), pulse(g.labs.one, 1.6), rt=0.4)

        re = red_edges()
        yr = txt("1896", 30, RED_TXT).move_to([LANE_X - 0.6, 1.5, 0])
        who = txt("Hadamard and de la Vallée Poussin", 20, CONTEXT).next_to(yr, DOWN, 0.1)
        self.go(w("eighteen"), FadeIn(yr), rt=0.3)
        self.go(w("ruled out"), Create(re), FadeIn(who), self.pose_anim(point=BIG.p(1.0, 45)), rt=0.6)
        pnt = txt("→ the prime number theorem", 26, INK).move_to([LANE_X - 0.15, 0.45, 0])
        self.go(w("gave us"), FadeIn(pnt, shift=RIGHT * 0.1), rt=0.4)

        yc = Integer(1896, font_size=60, color=INK, group_with_commas=False).move_to([LANE_X - 0.6, -0.85, 0])
        yl = txt("still no straight wall", 24, PURPLE).next_to(yc, DOWN, 0.15)
        self.go(w("For a hundred"), FadeIn(yc), rt=0.3)
        self.go(self.now, ChangeDecimalToValue(yc, 2026), rt=1.5, rate_func=linear)
        sl = slivers()
        self.go(w("nobody could"), FadeIn(sl), FadeIn(yl), self.pose_anim(point=BIG.p(0.9, 55)), rt=0.5)
        try_l = DashedLine(BIG.p(0.86, 0), BIG.p(0.86, BIG.T), color=PURPLE, stroke_width=4, dash_length=0.12).set_z_index(5)
        try_r = DashedLine(BIG.p(0.14, 0), BIG.p(0.14, BIG.T), color=PURPLE, stroke_width=4, dash_length=0.12).set_z_index(5)
        tq = tex("?", size=54, color=PURPLE).next_to(BIG.p(0.86, BIG.T), UP, 0.05)
        self.go(w("straight wall"), Create(try_l), Create(try_r), FadeIn(tq), rt=0.45)
        self.go(w("either edge."), StrokePulse(sl, factor=1.6), rt=0.4)
        self.go(w("edge.", after=196.9) + 0.25, FadeOut(VGroup(try_l, try_r, tq)), rt=0.2)
        self.finish()


def s12_end():
    g, t_ax, dz = big_world()
    return g, t_ax, dz, outside_hatch(), red_edges(), slivers()


# ---------------------------------------------------------------- S13: 722 papers, a narrower prison
class S13Papers(Film):
    def construct(self):
        w = self.w
        g, t_ax, dz, oh, re, sl = s12_end()
        rl = txt("Riemann: every zero is in the strip", 24, CONTEXT).move_to([LANE_X - 0.15, 2.4, 0])
        yr = txt("1896", 30, RED_TXT).move_to([LANE_X - 0.6, 1.5, 0])
        who = txt("Hadamard and de la Vallée Poussin", 20, CONTEXT).next_to(yr, DOWN, 0.1)
        pnt = txt("→ the prime number theorem", 26, INK).move_to([LANE_X - 0.15, 0.45, 0])
        yc = Integer(1896, font_size=60, color=INK, group_with_commas=False).move_to([LANE_X - 0.6, -0.85, 0])
        yl = txt("still no straight wall", 24, PURPLE).next_to(yc, DOWN, 0.15)
        yc.set_value(2026)    # S12 counts up from 1896; set_value keeps the same alignment
        self.add(g, t_ax, dz, oh, re, sl, rl, yr, who, pnt, yc, yl)
        self.guide_at(GUIDE_LANE, point=BIG.p(0.9, 55))

        self.go(w("Then,"), FadeOut(VGroup(rl, yr, who, pnt, yc, yl)), rt=0.35)
        grid = page_grid(722, cols=30, w=0.12, h=0.15, gx=0.045, gy=0.045, center=[LANE_X - 0.3, 0.3, 0])
        top = VGroup(Integer(722, font_size=54, color=INK), txt("machine-written papers", 26, INK)).arrange(RIGHT, buff=0.25)
        top.next_to(grid, UP, 0.25)
        src = txt("OpenAI, October 2026", 20, CONTEXT).next_to(grid, DOWN, 0.18)
        R = ValueTracker(0)
        shown = always_redraw(lambda: VGroup(*grid[:int(R.get_value())]))
        self.add(R, shown)
        self.go(w("OpenAI"), FadeIn(top[1]), rt=0.3)
        self.go(w("seven hundred", after=199.0), R.animate.set_value(722), FadeIn(top[0]), FadeIn(src),
                self.pose_anim(point=grid.get_left()), rt=1.6, rate_func=linear)
        self.remove(shown)
        self.add(grid)
        two = [grid[333], grid[512]]
        self.go(w("Two of them"), *[m.animate.set_stroke(RED, 3.5).set_fill(RED, 0.35).scale(1.8) for m in two],
                grid[:333].animate.set_opacity(0.3), grid[334:512].animate.set_opacity(0.3), grid[513:].animate.set_opacity(0.3),
                rt=0.5)
        self.go(w("exactly that."), *[pulse(m, 1.3) for m in two], rt=0.4)
        self.go(w("They don't"), FadeOut(grid), FadeOut(top), FadeOut(src), rt=0.25)
        no = VGroup(txt("not a proof of the", 30, INK), txt("Riemann hypothesis", 30, INK)).arrange(DOWN, buff=0.12)
        no.move_to([LANE_X, 1.9, 0])
        x_no = cross_mark(no.get_left() + LEFT * 0.45, size=0.36, color=PURPLE, width=6)
        self.go(w("solve"), FadeIn(no), Create(x_no), StrokePulse(g.half, factor=1.8), rt=0.4)

        wl, wr = ValueTracker(0.0), ValueTracker(1.0)
        walls = always_redraw(lambda: VGroup(BIG.wall(wl.get_value(), dashed=True), BIG.wall(wr.get_value(), dashed=True)))
        zones = always_redraw(lambda: VGroup(BIG.ruled_out(0, wl.get_value()), BIG.ruled_out(wr.get_value(), 1)))
        self.add(wl, wr, zones, walls)
        self.go(w("build", after=208.0), wl.animate.set_value(1 / 12), wr.animate.set_value(11 / 12),
                self.pose_anim(point=BIG.p(11 / 12, 50)), rt=0.9)
        nw = VGroup(tex(r"\tfrac{1}{12}", size=34, color=RED_TXT).next_to(BIG.p(1 / 12, BIG.T), UP, 0.08),
                    tex(r"\tfrac{11}{12}", size=34, color=RED_TXT).next_to(BIG.p(11 / 12, BIG.T), UP, 0.08))
        self.go(w("prison."), FadeIn(nw), rt=0.35)

        q = quote_card("“a surprising synthesis\nof well-known ideas”",
                       "Alexander Dunn, Georgia Tech, in Quanta", width=5.9, size=32)
        q.move_to([LANE_X, -0.15, 0])
        self.go(w("And it isn't"), FadeOut(no), FadeOut(x_no), rt=0.35)
        self.go(w("One expert"), FadeIn(q, shift=UP * 0.15), self.pose_anim(point=q.get_bottom()), rt=0.45)
        self.go(w("surprising"), pulse(q.quote, 1.04), rt=0.4)
        chip = VGroup(txt("2021 formula", 28, INK), txt("Radziwiłł and Dunn", 20, CONTEXT)).arrange(DOWN, buff=0.08)
        chip_p = RoundedRectangle(width=chip.width + 0.5, height=chip.height + 0.35, corner_radius=0.14,
                                  stroke_color=TEAL, stroke_width=3, fill_color=BG, fill_opacity=1)
        chip_g = VGroup(chip_p, chip).move_to([LANE_X, -2.25, 0])
        chip.move_to(chip_p)
        link = Arrow(chip_g.get_left(), BIG.p(11 / 12, 8) + RIGHT * 0.12, buff=0.1, color=TEAL, stroke_width=3,
                     tip_length=0.16).set_z_index(8)
        self.go(w("One key piece"), FadeIn(chip_g, shift=UP * 0.1), self.pose_anim(point=chip_g.get_bottom()), rt=0.4)
        self.go(w("twenty twenty-one."), GrowArrow(link), rt=0.4)
        self.finish()
