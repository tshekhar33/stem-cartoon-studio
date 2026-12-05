"""Chapters 4-7: e overshoots on stairs, the doubling staircase, (1 + 1/n)^n -> e, the fake ending and Fibonacci."""
from manim import *
import numpy as np

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, COPPER, Nu, POSES, pose_mix, tracked, serif
from film import (Film, H, pw, line, fitw, StrokePulse, pulse, tear, FX_KEY, FX_NOTE, FX_TICK, FX_MOVE, FX_BREAK)
from stairs import (CYAN, CYAN_EDGE, AMBER, AMBER_EDGE, CORAL, VIOLET, GHOST, NU_K, fmt, ease, block, cyan, amber,
                    tint, outline, Stairs, floor, chip, stamp, tick, cross, strike, hop_arc)
from actors import Actor

E = float(np.e)


def star_badge(label, color=GOLD, r=0.72, size=48, dim=False):
    st = Star(n=5, outer_radius=r, inner_radius=r * 0.5, stroke_color=color, stroke_width=4,
              fill_color="#1C170C", fill_opacity=1).rotate(0)
    glow = VGroup(*[Star(n=5, outer_radius=r * (1.1 + 0.12 * k), inner_radius=r * 0.55 * (1.1 + 0.12 * k),
                         stroke_width=0, fill_color=color, fill_opacity=0.1 - 0.025 * k) for k in range(3)])
    lab = label if isinstance(label, Mobject) else H(label, size, color)
    lab.move_to(st.get_center() + DOWN * 0.06)
    g = VGroup(glow, st, lab)
    if dim:
        g.set_opacity(0.35)
    return g


def ex(size=48, color=GOLD, base="e"):
    return pw(base, "x", size, color)


def lift(scene, S, src, t, dst=None, rt=0.4, up=0.35, sfx="swish", gain=-8):
    """A copy of stair src peels off it (amber) and flies to hover over column dst (default: the next free one)."""
    g = amber(S.x(src), S.base, S.w, S.h(src))
    scene.snap(t, g)
    dst = src + 1 if dst is None else dst
    land = S.base + S.h(dst - 1) + up + S.h(src) / 2
    scene.go(t, g.animate.move_to([S.x(dst), land, 0]), rt=rt, sfx=sfx, gain=gain, path_arc=-0.6)
    return g


def drop(scene, S, src, dst, t, g=None, rt=0.35, sfx="drop", gain=-7, extra=()):
    """The copy of stair src lands on a new stair dst whose base is the stair before it: dst = dst-1 + src."""
    if g is None:
        g = amber(S.x(src), S.base, S.w, S.h(src))
        scene.snap(t, g)
    base = cyan(S.x(dst), S.base, S.w, S.h(dst - 1))
    target = amber(S.x(dst), S.base + S.h(dst - 1), S.w, S.h(src))
    scene.go(t, GrowFromEdge(base, DOWN), Transform(g, target), *extra, rt=rt, sfx=sfx, gain=gain)
    final = S.stair(dst)
    scene.remove(g, base)
    scene.add(final)
    return final


# ===================================================================== S04 e on the stairs
class S04SuperE(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock()
        ax = Axes(x_range=[-1.2, 2.2, 1], y_range=[0, 9, 1], x_length=5.4, y_length=4.6, tips=False,
                  axis_config=dict(stroke_color=DIM, stroke_width=2, include_ticks=False)).move_to([-2.6, -0.9, 0])
        crv = ax.plot(np.exp, x_range=[-1.2, 2.2], color=GOLD, stroke_width=5)
        self.go(w("In"), Create(ax), Create(crv), rt=0.75, sfx="rise", gain=-8)
        badge_ = star_badge(ex(54), GOLD, 0.95).move_to([3.7, 1.35, 0])
        cap = tracked("the superstar", 15, GOLD).next_to(badge_, DOWN, buff=0.15)
        self.go(w("superstar"), FadeIn(badge_, scale=0.3), FadeIn(cap), rt=0.35, sfx="sparkle", gain=-3)
        self.go(w("e", after=63.5), Rotate(badge_[1], TAU / 5), pulse(badge_[2], 1.25), rt=0.45)

        # it is its own derivative: height and slope read the same everywhere
        xs = ValueTracker(-0.9)
        t_a, t_b = w("because") + 0.1, w("Differentiate") - 0.05
        xs.add_updater(lambda m: m.set_value(-0.9 + 2.85 * ease(T.get_value(), t_a, t_b)))
        dot = always_redraw(lambda: Dot(ax.c2p(xs.get_value(), np.exp(xs.get_value())), radius=0.09, color=CHALK))
        tan = always_redraw(lambda: Line(
            ax.c2p(xs.get_value() - 0.45, np.exp(xs.get_value()) * (1 - 0.45)),
            ax.c2p(xs.get_value() + 0.45, np.exp(xs.get_value()) * (1 + 0.45)), stroke_color=AMBER, stroke_width=4))

        def readout():
            v = np.exp(xs.get_value())
            r1 = VGroup(tracked("height", 13, CHALK), H(f"{v:.2f}", 40, CHALK)).arrange(RIGHT, buff=0.25)
            r2 = VGroup(tracked("slope", 13, AMBER), H(f"{v:.2f}", 40, AMBER)).arrange(RIGHT, buff=0.25)
            r2.align_to(r1, RIGHT)
            return VGroup(r1, r2).arrange(DOWN, aligned_edge=RIGHT, buff=0.12).move_to([3.7, -0.75, 0])
        ro = always_redraw(readout)
        self.snap(w("because"), xs, dot, tan, ro)
        self.go(w("because"), FadeIn(ro), rt=0.2)
        eq_ = line(H("d/dx", 38), ex(44, GOLD), H("=", 38), ex(44, GOLD), buff=0.15).move_to([3.7, -2.0, 0])
        self.go(w("derivative.", after=65.5), FadeIn(eq_, shift=UP * 0.2), rt=0.3, sfx="chime", gain=-8)

        # differentiate it a thousand times: it never changes
        n_pressed = always_redraw(lambda: H(
            "× " + str(int(1 + 999 * ease(T.get_value(), w("thousand"), w("times,", end=True),
                                          rate_functions.ease_in_quad)) if T.get_value() >= w("once") else 0),
            34, CHALK).next_to(eq_, DOWN, buff=0.28))
        self.snap(w("Differentiate"), n_pressed)
        xs.clear_updaters()
        self.go(w("Differentiate"), xs.animate.set_value(0.6), Indicate(eq_[0], color=AMBER), rt=0.4,
                sfx="click", gain=-6)
        for k, tk in enumerate(np.linspace(w("once"), w("times,", end=True) - 0.15, 6)):
            self.go(tk, StrokePulse(crv, color=WHITE, factor=1.8), rt=0.14, sfx="click", gain=-10)
        okm = VGroup(tick(ORIGIN, 1.0), H("never changes", 30, GREEN)).arrange(RIGHT, buff=0.15)
        okm.next_to(n_pressed, DOWN, buff=0.2)
        self.go(w("never"), FadeIn(okm, shift=LEFT * 0.2), rt=0.3, sfx="ok", gain=-6)

        # does e^x survive on the stairs?
        S = Stairs([1, E, E ** 2, E ** 3], -5.4, -3.2, 1.3, 1.0)
        for m in (dot, tan, ro, n_pressed):
            m.clear_updaters()
        fl = floor(-3.2)
        s0, s1 = S.stair(0), S.stair(1)
        ghost = crv
        self.go(w("Does"), FadeOut(ax), FadeOut(dot), FadeOut(tan), FadeOut(ro), FadeOut(eq_), FadeOut(n_pressed),
                FadeOut(okm), FadeOut(cap), badge_.animate.scale(0.8).move_to([3.9, 2.0, 0]),
                Transform(ghost, VGroup(s0, s1)), FadeIn(fl), rt=0.6, sfx="whoosh", gain=-6)
        self.remove(ghost)
        self.add(s0, s1)
        nu = Actor(self, "think", [1.6, -3.2, 0], facing=-1, scale=0.62, add=False)
        nu.appear(w("survive"), rt=0.25)
        lab0 = H("1", 36, CHALK).next_to(S.top(0), UP, buff=0.12)
        lab1 = H("e", 40, GOLD).next_to(S.top(1), UP, buff=0.12)
        self.go(w("stairs?"), FadeIn(lab0), FadeIn(lab1), rt=0.3, sfx="pop", gain=-8)

        # the first step is e - 1 = 1.72
        step = s1[1]
        self.go(w("Look"), StrokePulse(step, color=WHITE, factor=2.5), rt=0.5)
        br = Brace(step, RIGHT, buff=0.08, color=AMBER)
        bt1 = H("e − 1", 38, AMBER).next_to(br, RIGHT, buff=0.12)
        self.go(w("e", after=74.5), GrowFromCenter(br), FadeIn(bt1, shift=LEFT * 0.2), rt=0.3, sfx="pop", gain=-6)
        bt2 = H("≈ 1.72", 38, AMBER).next_to(bt1, DOWN, aligned_edge=LEFT, buff=0.1)
        self.go(w("about"), FadeIn(bt2, shift=UP * 0.15), rt=0.3, sfx="n4", gain=FX_NOTE)

        # taller than the first stair of height one
        cmp_x = S.x(0) - S.w / 2 - 0.85
        cpy = step.copy()
        nu.to(w("That's", after=77.0), "point",
              cpy.animate.move_to([cmp_x, S.base + (E - 1) / 2 * S.unit, 0]).stretch(0.6, 0), rt=0.5,
              sfx="swish", gain=-8)
        guide = DashedLine([cmp_x - 0.6, S.base + 1.0, 0], [S.x(0) + S.w / 2, S.base + 1.0, 0], stroke_color=CHALK,
                           stroke_width=2.5, dash_length=0.08)
        over = tint(cmp_x, S.base + 1.0, S.w * 0.6, (E - 2) * S.unit, PINK)
        self.go(w("taller"), Create(guide), FadeIn(over), rt=0.35, sfx="err", gain=-8)
        self.go(w("one.", after=79.5), Indicate(lab0, color=WHITE, scale_factor=1.4), rt=0.35)

        # every step overshoots: e grows too fast
        s2 = S.stair(2)
        s3 = S.stair(3)
        over2 = tint(S.x(2), S.base + 2 * E * S.unit, S.w, (E * E - 2 * E) * S.unit, PINK)
        self.go(w("Every"), GrowFromEdge(s2, DOWN), rt=0.4, sfx="rise", gain=-6)
        self.go(self.now, FadeIn(over2), GrowFromEdge(s3, DOWN), rt=0.4, sfx="err", gain=-8)
        arr = Arrow([S.x(3), 0.6, 0], [S.x(3), 3.6, 0], buff=0, stroke_color=PINK, stroke_width=6)
        self.go(w("overshoots."), GrowArrow(arr), rt=0.35)
        nu.to(w("staircase,", after=82.5), "shock", rt=0.3, sfx="glitch", gain=-8)
        crack = tear(badge_.get_center(), 0.5)
        self.go(w("e", after=83.5), Create(crack), badge_.animate.set_opacity(0.45), rt=0.3, sfx="err", gain=-6)
        sp = stamp("TOO FAST", PINK, 44).move_to([3.9, -0.1, 0])
        self.go(w("too"), FadeIn(sp, scale=1.6), VGroup(badge_, crack).animate.rotate(-0.5).shift(DOWN * 0.6 + RIGHT * 0.3),
                rt=0.35, sfx="thud", gain=-4)
        nu.to(self.now + 0.05, "slump", rt=0.25)
        self.end_chapter(rt=0.25)


# ===================================================================== S05 the doubling staircase
class S05Doubling(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock()
        S = Stairs([1, 2, 4, 8, 16], -4.4, -3.1, 1.12, 0.205)
        fl = floor(-3.1)
        nu = Actor(self, "walk_a", [-7.5, -3.1, 0], facing=1, scale=NU_K + 0.06, add=False)
        self.go(w("So"), FadeIn(fl), rt=0.25)
        self.add(nu.fig)
        nu.walk(self.now, [-5.6, -3.1, 0], rt=1.0, end_pose="present")
        blue = VGroup(*[outline(S.x(i), S.base, S.w, S.h(i), GHOST, 2, dash=True) for i in range(5)])
        self.go(w("actually"), LaggedStart(*[Create(b) for b in blue], lag_ratio=0.15), rt=0.6, sfx="riffle", gain=-6)

        # start with a stair of height one
        st0 = S.stair(0)
        self.go(w("Start"), GrowFromEdge(st0, DOWN), FadeOut(blue[0]), rt=0.35, sfx="pop", gain=-4)
        labs = [S.label(0, size=34)]
        self.go(w("one.", after=89.0), FadeIn(labs[0], shift=DOWN * 0.15), rt=0.2, sfx="n1", gain=FX_NOTE)
        rule = chip("step = stair", AMBER, 34).move_to([4.6, 2.05, 0])
        g = lift(self, S, 0, w("Its"), rt=0.4)
        self.go(w("match"), FadeIn(rule, shift=DOWN * 0.2), rt=0.3, sfx="click", gain=-6)
        stairs = [st0]
        stairs.append(drop(self, S, 0, 1, w("climb"), g=g, rt=0.35, extra=[FadeOut(blue[1])]))
        nu.jump(w("reach"), S.nu(1), rt=0.3)
        labs.append(S.label(1, size=34))
        self.go(w("two.", after=93.0), FadeIn(labs[1], shift=DOWN * 0.15), rt=0.2, sfx="n2", gain=FX_NOTE)
        # that step has to be two, so we climb to four
        g = lift(self, S, 1, w("That", after=94.0), rt=0.45)
        self.go(w("two,", after=95.0), pulse(rule, 1.12), rt=0.3)
        stairs.append(drop(self, S, 1, 2, w("so", after=95.5), g=g, rt=0.35, extra=[FadeOut(blue[2])]))
        nu.jump(self.now, S.nu(2), rt=0.28)
        labs.append(S.label(2, size=34))
        self.go(self.now, FadeIn(labs[2], shift=DOWN * 0.15), rt=0.18, sfx="n3", gain=FX_NOTE)
        # then eight, then sixteen
        for i, word in ((3, "eight."), (4, "sixteen.")):
            stairs.append(drop(self, S, i - 1, i, w("Then", after=96.9 if i == 3 else 97.9), rt=0.3,
                               extra=[FadeOut(blue[i])]))
            labs.append(S.label(i, size=34))
            nu.jump(self.now, S.nu(i), rt=0.25, sfx=None)
            self.go(self.now, FadeIn(labs[i], shift=DOWN * 0.15), rt=0.15, sfx="n%d" % (i + 1), gain=FX_NOTE)
        nu.to(self.now + 0.05, "cheer", rt=0.3)

        # the powers of two
        exps = VGroup(*[pw("2", str(i), 34, CYAN).move_to([S.x(i), -3.55, 0]) for i in range(5)])
        for i in range(5):
            self.go(w("powers") + 0.16 * i, FadeIn(exps[i], shift=UP * 0.2), rt=0.15, sfx="k%d" % (i + 1), gain=FX_TICK)
        # every stair is a copy of itself stacked on top
        arcs = VGroup(*[hop_arc(S.top(i) + UP * 0.5, S.top(i + 1) + UP * 0.5 + LEFT * 0.15, VIOLET, tip=True)
                        for i in range(4)])
        x2s = VGroup(*[H("×2", 28, VIOLET).next_to(arcs[i], UP, buff=0.0).shift(LEFT * 0.15) for i in range(4)])
        nu.to(w("Every"), "point", rt=0.25)
        for i in range(1, 5):
            tk = w("stacking") + 0.42 * (i - 1)
            self.go(tk, StrokePulse(stairs[i][1], color=WHITE, factor=2.4), Create(arcs[i - 1]),
                    FadeIn(x2s[i - 1], shift=UP * 0.1), *[FadeOut(labs[i])], rt=0.3, sfx="n%d" % (i + 1), gain=FX_NOTE)
        # so the steps are identical to the stairs
        nxt = outline(S.x(4) + S.w + 0.0, S.base + S.h(4), S.w, S.h(4), AMBER, 2.5, dash=True)
        rows_x = 4.4
        r_st = VGroup(tracked("stairs", 14, CYAN), *[H(fmt(v), 42, CYAN) for v in S.v]).arrange(RIGHT, buff=0.32)
        r_sp = VGroup(tracked("steps", 14, AMBER), *[H(fmt(v), 42, AMBER) for v in S.v]).arrange(RIGHT, buff=0.32)
        for a_, b_ in zip(r_st[1:], r_sp[1:]):
            b_.set_x(a_.get_x())
        r_sp[0].align_to(r_st[0], RIGHT)
        tbl = VGroup(r_st, r_sp).arrange(DOWN, buff=0.3).move_to([rows_x, 0.6, 0])
        for a_, b_ in zip(r_st[1:], r_sp[1:]):
            b_.set_x(a_.get_x())
        r_sp[0].align_to(r_st[0], RIGHT)
        self.go(w("so", after=104.0), FadeOut(arcs), FadeOut(x2s), FadeIn(r_st, shift=LEFT * 0.3), Create(nxt),
                rt=0.3, sfx="swish", gain=-8)
        srcs = [stairs[i][1] for i in range(1, 5)] + [nxt]
        for k in range(5):
            self.go(w("so", after=104.0) + 0.34 + 0.2 * k, FadeTransform(srcs[k].copy(), r_sp[k + 1]),
                    *([FadeIn(r_sp[0])] if k == 0 else []), rt=0.2, sfx="k%d" % (k + 1), gain=FX_TICK)
        eqs = VGroup(*[H("=", 30, GREEN).rotate(PI / 2).move_to((a_.get_center() + b_.get_center()) / 2)
                       for a_, b_ in zip(r_st[1:], r_sp[1:])])
        self.go(w("stairs.", after=105.5), LaggedStart(*[FadeIn(e_, scale=0.3) for e_ in eqs], lag_ratio=0.12),
                rt=0.45, sfx="ok", gain=-6)

        # on a staircase, two plays the role of e
        eb = star_badge(ex(44, GOLD), GOLD, 0.78).move_to([3.0, -1.55, 0])
        tb = star_badge(ex(44, CYAN, "2"), CYAN, 0.78).move_to([6.0, -1.55, 0])
        swap = DoubleArrow([3.9, -1.55, 0], [5.1, -1.55, 0], buff=0, stroke_color=CHALK, stroke_width=3,
                           tip_length=0.18)
        cap_e = tracked("smooth", 12, GOLD).next_to(eb, DOWN, buff=0.1)
        cap_2 = tracked("stairs", 12, CYAN).next_to(tb, DOWN, buff=0.1)
        self.go(w("On", after=106.8), FadeIn(eb, scale=0.4), FadeIn(cap_e), rt=0.3, sfx="pop", gain=-6)
        self.go(w("two", after=107.8), FadeIn(tb, scale=0.4), FadeIn(cap_2), rt=0.3, sfx="sparkle", gain=-4)
        self.go(w("exact"), GrowFromCenter(swap), rt=0.3)
        nu.to(w("role"), "cheer", Rotate(tb[1], TAU / 5), rt=0.35, sfx="chime", gain=-6)
        self.go(w("e.", after=109.5), pulse(eb, 1.12), pulse(tb, 1.12), rt=0.25)
        self.end_chapter(rt=0.25)


# ===================================================================== S06 (1 + 1/n)^n -> e
def growth(n, X0=-5.7, X1=-1.2, base=-3.1, unit=1.3):
    """One whole stair from x = 0 to 1 split into n slices; each slice adds 1/n of the height so far."""
    g = VGroup()
    wd = (X1 - X0) / n
    sw = 2.0 if n <= 10 else (1.0 if n <= 40 else 0.0)
    for j in range(n):
        h0, h1 = (1 + 1 / n) ** j, (1 + 1 / n) ** (j + 1)
        cx = X0 + wd * (j + 0.5)
        g.add(VGroup(cyan(cx, base, wd, h0 * unit, sw), amber(cx, base + h0 * unit, wd, (h1 - h0) * unit, sw)))
    return g


def formula(n=None, size=60):
    if n is None:
        tex = r"\left(1+\frac{1}{n}\right)^{n}"
    else:
        tex = r"\left(1+\frac{1}{%s}\right)^{%s}" % (n, n)
    m = MathTex(tex, font_size=size, color=CHALK)
    return m


class S06Limit(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock()
        base, unit, X0, X1 = -3.1, 1.3, -5.7, -1.2
        fl = floor(base)
        cone = VGroup(*[Polygon([1.0 - 0.15 * k, 4.2, 0], [1.0 + 0.15 * k, 4.2, 0], [1.0 + 1.6 + 0.4 * k, -4, 0],
                                [1.0 - 1.6 - 0.4 * k, -4, 0], stroke_width=0, fill_color="#FFE7B0",
                                fill_opacity=0.03) for k in range(4)])
        fm = formula().move_to([1.6, 2.25, 0])
        self.go(w("And"), FadeIn(cone), FadeIn(fl), rt=0.35, sfx="shimmer", gain=-6)
        self.go(w("coincidence."), FadeIn(fm, scale=1.3), rt=0.4, sfx="pop", gain=-5)
        self.go(w("Take"), Circumscribe(fm, color=GOLD, buff=0.12), rt=0.6)
        self.go(w("raised"), Indicate(fm, color=VIOLET, scale_factor=1.12), rt=0.45)

        # vertical gauge from 2.0 to 2.8
        gy0, gy1 = -2.8, 1.2

        def gy(v):
            return gy0 + (v - 2.0) / 0.8 * (gy1 - gy0)
        gx = 5.6
        gauge = VGroup(Line([gx, gy0, 0], [gx, gy1, 0], stroke_color=DIM, stroke_width=3))
        for v in (2.0, 2.25, 2.5, 2.75):
            gauge.add(Line([gx - 0.1, gy(v), 0], [gx + 0.1, gy(v), 0], stroke_color=DIM, stroke_width=2))
            gauge.add(H(f"{v:g}", 24, DIM).next_to([gx - 0.1, gy(v), 0], LEFT, buff=0.1))
        e_mark = VGroup(Line([gx - 0.18, gy(E), 0], [gx + 0.18, gy(E), 0], stroke_color=GOLD, stroke_width=4),
                        H("e", 34, GOLD).next_to([gx + 0.18, gy(E), 0], RIGHT, buff=0.42))
        val = ValueTracker(2.0)
        mk = always_redraw(lambda: Triangle(fill_color=VIOLET, fill_opacity=1, stroke_width=0).scale(0.13)
                           .rotate(PI / 2).move_to([gx + 0.3, gy(val.get_value()), 0]))

        # whole stairs: n = 1 gives 2
        start_line = DashedLine([X0 - 0.3, base + unit, 0], [X1 + 0.3, base + unit, 0], stroke_color=DIM,
                                stroke_width=2, dash_length=0.08)
        one = H("1", 30, DIM).next_to(start_line, LEFT, buff=0.1)
        g1 = growth(1)
        nu = Actor(self, "stand", [X1 + 0.55, base, 0], facing=-1, scale=0.5, add=False)
        f1 = formula(1).move_to(fm)
        self.go(w("With"), FadeIn(gauge), Create(start_line), FadeIn(one), GrowFromEdge(g1, DOWN), rt=0.4,
                sfx="pop", gain=-6)
        self.add(mk)
        self.go(w("n", after=116.0), TransformMatchingTex(fm, f1), rt=0.35, sfx="click", gain=-6)

        r = H("= 2", 60, VIOLET).next_to(f1, RIGHT, buff=0.3)
        nu.appear(self.now + 0.05, rt=0.2)
        nu.jump(self.now, [X1 - 0.35, base + 2 * unit, 0], rt=0.3)
        self.go(w("two.", after=117.5), FadeIn(r, shift=LEFT * 0.2), rt=0.25, sfx="n2", gain=FX_NOTE)

        # split every stair into thinner slices
        cuts = VGroup(*[DashedLine([X0 + (X1 - X0) * k / 2, base, 0], [X0 + (X1 - X0) * k / 2, base + 2 * unit, 0],
                                   stroke_color=CHALK, stroke_width=2.5, dash_length=0.08) for k in (1,)])
        self.go(w("Split"), Create(cuts), rt=0.35, sfx="click", gain=-6)
        cur = g1
        prev_f = f1
        prev_r = r
        cur_top = 2.0
        for n, word, s, after in [(2, "slices,", "2.25", 119.5), (4, "then", "2.44", 122.5),
                                  (10, "then", "2.59", 124.0)]:
            gn = growth(n)
            fn = formula(n).move_to(fm)
            top = (1 + 1 / n) ** n
            rn = H("= " + s, 60, VIOLET).next_to(fn, RIGHT, buff=0.3)
            now_r = [] if n == 2 else [FadeIn(rn, shift=LEFT * 0.2), val.animate.set_value(top)]
            self.go(w(word, after=after), FadeOut(cur), FadeIn(gn), *([FadeOut(cuts)] if n == 2 else []),
                    TransformMatchingTex(prev_f, fn), FadeOut(prev_r), *now_r,
                    nu.fig.animate.move_to(nu.fig.get_center() + UP * (top - cur_top) * unit),
                    rt=0.3, sfx="k%d" % {2: 2, 4: 4, 10: 6}[n], gain=FX_TICK)
            if n != 2:
                self.sfx(self.now - 0.15, "n%d" % {4: 4, 10: 5}[n], FX_NOTE)
            nu.kw["at"] = np.array([X1 - 0.35, base + top * unit, 0])
            nu.fig = Nu(nu.pose, **nu.kw)
            self.remove(*[m for m in self.mobjects if isinstance(m, Nu)])
            self.add(nu.fig)
            cur_top = top
            if n == 2:
                self.go(w("2.25,", after=after), FadeIn(rn, shift=LEFT * 0.2), val.animate.set_value(top), rt=0.3,
                        sfx="n3", gain=FX_NOTE)
            cur, prev_f, prev_r = gn, fn, rn

        # smooth calculus turns it into e
        g40 = growth(40)
        finf = MathTex(r"\left(1+\frac{1}{n}\right)^{n}", r"\to", font_size=60, color=CHALK).move_to(fm)
        self.go(w("smooth"), FadeOut(cur), FadeIn(g40), TransformMatchingTex(prev_f, finf), FadeOut(prev_r),
                nu.fig.animate.shift(UP * (E - cur_top) * unit), val.animate.set_value(2.70), rt=0.5, sfx="rise", gain=-6)
        nu.kw["at"] = np.array([X1 - 0.35, base + E * unit, 0])
        nu.fig = Nu(nu.pose, **nu.kw)
        self.remove(*[m for m in self.mobjects if isinstance(m, Nu)])
        self.add(nu.fig)
        ax_c = ParametricFunction(lambda s: np.array([X0 + (X1 - X0) * s, base + np.exp(s) * unit, 0]), t_range=[0, 1],
                                  color=GOLD, stroke_width=6)
        self.go(w("turns"), Create(ax_c), FadeIn(e_mark), rt=0.5, sfx="shimmer", gain=-6)
        re_ = H("e", 64, GOLD).next_to(finf, RIGHT, buff=0.3)
        self.go(w("e,", after=128.0), FadeIn(re_, scale=1.6), val.animate.set_value(E), rt=0.3, sfx="sparkle", gain=-3)
        r_e = H("= 2.718…", 52, GOLD).next_to(re_, RIGHT, buff=0.2)
        if r_e.get_right()[0] > 6.9:
            VGroup(finf, re_, r_e).shift(LEFT * (r_e.get_right()[0] - 6.8))
        nu.to(w("2.718."), "cheer", FadeIn(r_e, shift=LEFT * 0.2), rt=0.35, sfx="chime", gain=-4)
        self.go(self.now + 0.2, StrokePulse(ax_c, color=WHITE, factor=1.8), rt=0.5)
        self.end_chapter(rt=0.25)


# ===================================================================== S07 fake ending, a new rule, Fibonacci
class S07Fibonacci(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock()
        S2 = Stairs([1, 2, 4, 8, 16], -4.2, -3.1, 1.0, 0.2)
        fl = floor(-3.1)
        st2 = S2.all()
        nu = Actor(self, "cheer", S2.top(4), facing=1, scale=NU_K, add=False)
        # the fake ending
        bars = VGroup(Rectangle(width=16, height=1.2, fill_color=BLACK, fill_opacity=1, stroke_width=0).move_to([0, 4.6, 0]),
                      Rectangle(width=16, height=1.2, fill_color=BLACK, fill_opacity=1, stroke_width=0).move_to([0, -4.6, 0]))
        end = Text("THE END", font="Cormorant Garamond", font_size=64, color=CHALK).move_to([2.6, 1.5, 0])
        prog_bg = Line([-6.8, -3.72, 0], [6.8, -3.72, 0], stroke_color="#3A434C", stroke_width=5)
        prog = Line([-6.8, -3.72, 0], [-6.79, -3.72, 0], stroke_color=PINK, stroke_width=5)
        self.go(w("Most"), FadeIn(fl), FadeIn(st2), FadeIn(nu.fig), rt=0.3)
        self.go(w("videos"), bars[0].animate.shift(DOWN * 0.9), bars[1].animate.shift(UP * 0.9), FadeIn(end, scale=0.9),
                rt=0.6, sfx="bell1", gain=-8)
        self.add(prog_bg, prog)
        self.go(w("stop"), prog.animate.put_start_and_end_on([-6.8, -3.72, 0], [6.8, -3.72, 0]), rt=1.3,
                rate_func=linear)
        credits = VGroup(*[Text(s, font="Cormorant Garamond", font_size=26, color=DIM) for s in
                           ["smooth calculus ........ e", "stair calculus ........ 2", "stairs ........ 1, 2, 4, 8, 16"]]
                         ).arrange(DOWN, buff=0.18).move_to([2.6, -0.4, 0])
        self.go(self.now, FadeIn(credits, shift=UP * 0.5), rt=0.55)
        nu.to(self.now + 0.02, "stand", rt=0.25)

        # ...but does any other staircase rebuild itself?
        t = w("But")
        self.go(t, bars[0].animate.shift(UP * 1.2), bars[1].animate.shift(DOWN * 1.2),
                end.animate.rotate(-0.35).shift(DOWN * 4.5), FadeOut(credits, shift=DOWN), FadeOut(prog), FadeOut(prog_bg),
                rt=0.45, sfx="glitch", gain=-2)
        self.remove(bars, end)
        nu.to(self.now, "shock", rt=0.25)
        q = H("?", 120, VIOLET).move_to([3.2, 0.9, 0])
        self.go(w("rebuild"), FadeIn(q, scale=0.4), rt=0.3, sfx="q", gain=-4)
        nu.to(w("itself?") + 0.1, "think", rt=0.3)

        # change just one rule: copy the stair one step behind you
        rule_a = H("copy the stair you're on", 34, AMBER)
        rule_b = H("copy the stair one behind you", 34, AMBER)
        rule_box = RoundedRectangle(width=rule_b.width + 0.5, height=0.8, corner_radius=0.12, stroke_color=AMBER,
                                    stroke_width=2.5, fill_color="#14110A", fill_opacity=1)
        rule = VGroup(rule_box, rule_a).move_to([4.0, 2.25, 0])
        rule_a.move_to(rule_box)
        self.go(w("Change"), FadeOut(q), FadeIn(rule, shift=DOWN * 0.2), rt=0.3, sfx="click", gain=-6)
        self.go(w("rule."), Circumscribe(rule_box, color=WHITE, buff=0.05), rt=0.5)
        loop = CurvedArrow(S2.top(4) + LEFT * 0.35 + UP * 1.3, S2.top(4) + RIGHT * 0.3 + UP * 1.3, angle=-PI * 1.3,
                           color=AMBER, stroke_width=4)
        self.go(w("copying"), Create(loop), rt=0.35, sfx="swish", gain=-8)
        stk = strike(rule_a, PINK, 4)
        self.go(w("standing"), Create(stk), rt=0.25, sfx="err", gain=-10)
        rule_b.move_to(rule_box)
        back = CurvedArrow(S2.top(3) + UP * 0.15, S2.top(4) + UP * 1.2 + LEFT * 0.2, angle=-PI / 2.5, color=VIOLET,
                           stroke_width=5)
        self.go(w("copy", after=140.5), FadeOut(rule_a), FadeOut(stk), FadeIn(rule_b), FadeOut(loop), rt=0.3,
                sfx="click", gain=-6)
        self.go(w("behind", after=141.5), Create(back), StrokePulse(st2[3], color=VIOLET, factor=2.5), rt=0.4,
                sfx="swish", gain=-6)
        rule = VGroup(rule_box, rule_b)
        nu.to(self.now, "point", rt=0.2, facing=-1)

        # start with two stairs of height one
        S = Stairs([1, 1, 2, 3, 5, 8, 13, 21], -6.1, -3.1, 0.8, 0.2)
        a0, a1 = S.stair(0), S.stair(1)
        self.go(w("Start", after=142.5), FadeOut(st2, shift=DOWN * 0.6), FadeOut(back), FadeOut(nu.fig),
                rt=0.3, sfx="whoosh", gain=-8)
        self.go(w("two", after=143.0), GrowFromEdge(a0, DOWN), GrowFromEdge(a1, DOWN), rt=0.3, sfx="pop", gain=-5)
        labs = [S.label(0, size=30), S.label(1, size=30)]
        self.go(w("one.", after=144.5), FadeIn(labs[0]), FadeIn(labs[1]), rt=0.2, sfx="n1", gain=FX_NOTE)
        nu = Actor(self, "stand", [S.x(0) - 0.95, S.base, 0], facing=1, scale=NU_K, add=False)
        nu.appear(w("Stand"), rt=0.2)
        nu.jump(self.now, S.nu(1), rt=0.35, h=0.6)
        stairs = [a0, a1]
        g = lift(self, S, 0, w("copy", after=146.5), dst=2, rt=0.4)
        stairs.append(drop(self, S, 0, 2, w("behind", after=147.0), g=g, rt=0.3))
        nu.jump(w("climb", after=148.0), S.nu(2), rt=0.28)
        labs.append(S.label(2, size=30))
        self.go(w("two.", after=148.5), FadeIn(labs[2], shift=DOWN * 0.1), rt=0.15, sfx="n2", gain=FX_NOTE)
        g = lift(self, S, 1, w("Copy", after=149.0), dst=3, rt=0.4)
        stairs.append(drop(self, S, 1, 3, w("behind", after=149.9), g=g, rt=0.3))
        nu.jump(w("climb", after=150.8), S.nu(3), rt=0.28)
        labs.append(S.label(3, size=30))
        self.go(w("three.", after=151.0), FadeIn(labs[3], shift=DOWN * 0.1), rt=0.15, sfx="n3", gain=FX_NOTE)
        for i, word in ((4, "five,"), (5, "eight,"), (6, "thirteen,"), (7, "twenty-one.")):
            stairs.append(drop(self, S, i - 2, i, w(word, after=152.0) - 0.12, rt=0.24, sfx="drop", gain=-8))
            labs.append(S.label(i, size=30))
            nu.jump(self.now, S.nu(i), rt=0.2, sfx=None, h=0.4)
            self.add(labs[i])
            self.sfx(self.now - 0.1, "n%d" % i, FX_NOTE)

        # it's the Fibonacci sequence
        name = H("Fibonacci", 56, GOLD).move_to([4.0, 1.05, 0])
        nu.to(w("It's", after=155.5), "cheer", FadeIn(name, scale=0.5), rt=0.35, sfx="sparkle", gain=-4)
        seq = VGroup(*[H(str(v), 42, CYAN) for v in S.v]).arrange(RIGHT, buff=0.34).move_to([4.0, 0.05, 0])
        self.go(w("sequence."), LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in seq], lag_ratio=0.08), rt=0.5)
        adds = VGroup(*[ArcBetweenPoints(seq[k].get_bottom() + DOWN * 0.08, seq[k + 2].get_bottom() + DOWN * 0.08,
                                         angle=PI / 2.4, stroke_color=DIM, stroke_width=2.5) for k in range(6)])
        for k in range(6):
            self.go(w("add") + 0.2 * k, Create(adds[k]), Indicate(seq[k + 2], color=WHITE, scale_factor=1.25), rt=0.18,
                    sfx="k%d" % (k + 1), gain=FX_TICK - 2)
        nu.to(w("but", after=158.9), "point", rt=0.25, facing=-1)
        self.go(w("steps:"), FadeOut(adds), *[StrokePulse(stairs[i][1], color=WHITE, factor=2.4) for i in range(2, 8)],
                rt=0.45, sfx="shimmer", gain=-8)
        # the steps are Fibonacci again, shifted one stair back
        steps = [0, 1, 1, 2, 3, 5, 8, 13]
        srow = VGroup(*[H(str(v), 42, AMBER) for v in steps])
        for k, m in enumerate(srow):
            m.move_to(seq[k].get_center() + DOWN * 0.95)
        tags = VGroup(tracked("stairs", 13, CYAN).next_to(seq, LEFT, buff=0.3),
                      tracked("steps", 13, AMBER).next_to(srow, LEFT, buff=0.3))
        srcs = [stairs[k + 1][1] if k + 1 < 8 and len(stairs[k + 1]) > 1 else None for k in range(8)]
        anims = []
        for k in range(8):
            if srcs[k] is not None:
                anims.append(FadeTransform(srcs[k].copy(), srow[k]))
            else:
                anims.append(FadeIn(srow[k], shift=UP * 0.2))
        self.go(w("the", after=160.5), FadeIn(tags), LaggedStart(*anims, lag_ratio=0.1), rt=0.6, sfx="riffle", gain=-6)
        self.go(w("Fibonacci", after=162.0), StrokePulse(srow, color=WHITE, factor=1.6), Indicate(srow, color=GOLD,
                scale_factor=1.06), rt=0.5, sfx="sparkle", gain=-6)
        cps = [seq[k].copy() for k in range(7)]
        self.go(w("Fibonacci", after=163.0), LaggedStart(*[c.animate.move_to(srow[k + 1]).set_color(AMBER)
                                                         for k, c in enumerate(cps)], lag_ratio=0.12), rt=1.1,
                sfx="riffle", gain=-8)
        self.go(w("again,", after=164.5), *[FadeOut(c, scale=1.3) for c in cps],
                *[Indicate(srow[k], color=GOLD, scale_factor=1.25) for k in range(1, 8)], rt=0.4, sfx="bell2", gain=-8)
        diag = VGroup(*[Arrow(seq[k].get_bottom() + DOWN * 0.02, srow[k + 1].get_top() + UP * 0.02, buff=0.04,
                              stroke_color=VIOLET, stroke_width=3, max_tip_length_to_length_ratio=0.25)
                        for k in range(7)])
        self.go(w("shifted"), LaggedStart(*[GrowArrow(d) for d in diag], lag_ratio=0.1), rt=0.6, sfx="swish", gain=-6)
        one_back = H("one stair back", 30, VIOLET).next_to(srow, DOWN, buff=0.25)
        self.go(w("back.", after=165.0), FadeIn(one_back, shift=UP * 0.15), rt=0.3, sfx="chime", gain=-8)
        self.end_chapter(rt=0.25)
