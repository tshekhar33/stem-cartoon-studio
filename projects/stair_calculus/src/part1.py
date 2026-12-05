"""Chapters 1-3: the three giant sums, the area shortcut, the graphics-settings sliders."""
from manim import *
import numpy as np

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, COPPER, Nu, POSES, pose_mix, tracked
from film import (Film, H, line, fitw, StrokePulse, pulse, calculator, badge, sum_row, dock_panel, SUMS,
                  SUM_COLORS, FX_KEY, FX_NOTE, FX_TICK, FX_MOVE, FX_BREAK)
from stairs import (CYAN, CYAN_EDGE, AMBER, AMBER_EDGE, CORAL, VIOLET, GHOST, NU_K, fmt, ease, block, cyan, amber,
                    outline, Stairs, floor, chip, stamp, tick, cross, strike, hop_arc, countdown, ticker, paper,
                    scribble_rows, Panel)
from actors import Actor

POW2 = [2 ** k for k in range(20)]
FIB = [1, 1]
while len(FIB) < 31:
    FIB.append(FIB[-1] + FIB[-2])
NAR = [1, 1, 1]
while len(NAR) < 40:
    NAR.append(NAR[-1] + NAR[-3])
LISTS = [POW2, FIB[:29], NAR[:36]]


def walker(T, t0, t1, path, scale, steps=10, facing=1, end_pose="stand"):
    """Nu walking along path(s), s in 0..1, between film times t0 and t1 (rebuilt every frame)."""
    def build():
        s = ease(T.get_value(), t0, t1, linear)
        if 0 < s < 1:
            pose = pose_mix("walk_a", "walk_b", (np.sin(s * steps * PI) + 1) / 2)
        else:
            pose = POSES[end_pose]
        return Nu(pose, at=path(s), facing=facing, scale=scale)
    return always_redraw(build)


# ===================================================================== S01 the three giant sums
class S01Hook(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        Y = [2.75, 1.6, 0.45]
        rows, masks, badges = [], [], []
        stops = [6.2, 6.8, 7.4]
        for i in range(3):
            items = []
            for k, v in enumerate(LISTS[i]):
                if k:
                    items.append(H("+", 44, "#8A949A"))
                items.append(H(fmt(v), 44, CHALK))
            items += [H("=", 44, CHALK), H("?", 50, SUM_COLORS[i])]
            r = VGroup(*items).arrange(RIGHT, buff=0.16)
            for m in items:
                m.set_y(0)
            r.set_y(0)
            x_start = -5.7 + r.width / 2
            x_stop = 6.75 - r.width / 2
            r.move_to([x_start, Y[i], 0])
            t0 = 0.0 + 0.25 * i

            def upd(m, x_start=x_start, x_stop=x_stop, t0=t0, t1=stops[i]):
                m.set_x(x_start + (x_stop - x_start) * ease(T.get_value(), t0, t1, rate_functions.ease_in_out_sine))
            r.add_updater(upd)
            rows.append(r)
            masks.append(Rectangle(width=1.35, height=0.95, stroke_width=0, fill_color=BG, fill_opacity=1)
                         .move_to([-6.45, Y[i], 0]))
            badges.append(badge(i, 0.3, 36).move_to([-6.5, Y[i], 0]))
        # frame 0: row 1 is already streaming, rows 2 and 3 slide in right behind it
        self.add(rows[0], masks[0], badges[0])
        self.sfx(0.0, "whoosh", -4)
        for i in (1, 2):
            self.go(0.25 * i, FadeIn(rows[i], shift=LEFT * 0.6), FadeIn(masks[i]), FadeIn(badges[i], scale=0.4),
                    rt=0.22, sfx="swish", gain=-6)
        self.go(w("three"), *[pulse(b, 1.35) for b in badges], rt=0.3, sfx="n3", gain=FX_NOTE)
        self.go(w("giant"), *[StrokePulse(b[0], color=SUM_COLORS[k], factor=2.4) for k, b in enumerate(badges)],
                rt=0.5)

        # the five-second challenge
        ring = countdown(T, w("seconds?") + 0.3, [0.55, -1.75, 0], r=0.66)
        cap = tracked("five seconds", 15, DIM).next_to([0.55, -1.75, 0], DOWN, buff=0.9)
        self.go(w("five"), FadeIn(ring, scale=0.5), FadeIn(cap), rt=0.3, sfx="pop", gain=-4)
        t_ring = w("seconds?") + 0.3
        for k in range(1, 5):
            self.sfx(t_ring + k, "tick", -2)
        self.sfx(t_ring + 5, "err", -2)

        # on paper: ten minutes of column addition
        sheet = paper([-3.2, -2.2, 0], 2.9, 2.95)
        nu = Actor(self, "think", [-5.75, -3.85, 0], facing=1, scale=0.64, add=False)
        self.go(w("paper,"), FadeIn(sheet, shift=UP * 1.2), rt=0.35, sfx="riffle", gain=-2)
        scr = scribble_rows(T, w("paper,") + 0.4, w("arithmetic.", end=True), [-3.15, -2.25, 0], rows=9)
        self.add(scr)
        nu.appear(w("this"), rt=0.3)
        clock_face = Circle(radius=0.2, stroke_color=CHALK, stroke_width=2.5)
        hand_ = always_redraw(lambda: Line(ORIGIN, UP * 0.15, stroke_color=GOLD, stroke_width=3).rotate(
            -TAU * 3 * ease(T.get_value(), 5.8, 8.0, linear), about_point=ORIGIN).shift(clock_face.get_center()))
        mins = H("10 min", 30, GOLD)
        timer = VGroup(clock_face, mins).arrange(RIGHT, buff=0.15).move_to([-3.2, -0.35, 0])
        self.go(w("ten"), FadeIn(timer, shift=DOWN * 0.2), rt=0.3, sfx="k3", gain=FX_TICK)
        self.add(hand_)
        nu.to(w("minutes"), "point", rt=0.25)
        nu.to(w("of", after=6.4), "think", rt=0.25)
        nu.to(w("brutal") + 0.15, "point", rt=0.25)
        nu.to(w("arithmetic."), "slump", rt=0.4, sfx="thud", gain=-8)

        # on a calculator: 85 numbers to type
        calc = calculator([4.45, -2.1, 0], 1.25)
        self.go(w("Even"), FadeIn(calc, shift=LEFT * 1.4), rt=0.35, sfx="whoosh", gain=-6)
        keys = calc[2]
        flash = always_redraw(lambda: keys[int(T.get_value() * 30 * 0.5) % 12].copy().set_fill(
            GOLD, 0.9 if 8.75 <= T.get_value() <= 10.95 else 0.0).set_stroke(width=0))
        self.add(flash)
        typed = always_redraw(lambda: H(f"{int(round(85 * ease(T.get_value(), 9.0, 10.95, linear)))} / 85 numbers",
                                        28, CHALK).move_to([4.45, -3.72, 0]))
        self.snap(w("calculator,"), typed)
        for k in range(14):
            self.sfx(9.0 + k * 0.14, "key", -6)
        split = line(H("20", 30, SUM_COLORS[0]), H("+", 30), H("29", 30, SUM_COLORS[1]), H("+", 30),
                     H("36", 30, SUM_COLORS[2]), H("=", 30), H("85", 30, GOLD), buff=0.12).move_to([4.45, -0.4, 0])
        self.go(w("eighty-five"), FadeIn(split, shift=DOWN * 0.2), rt=0.3, sfx="pop", gain=-6)
        self.go(w("numbers", after=10.0), pulse(split[-1], 1.4), rt=0.4)
        self.go(w("type."), Wiggle(calc, scale_value=1.04, rotation_angle=0.03 * TAU), rt=0.5)

        # the hidden trick
        compact = []
        for i in range(3):
            g = VGroup(badge(i, 0.3, 36), H(SUMS[i], 44, CHALK), H("= ?", 44, SUM_COLORS[i])).arrange(RIGHT, buff=0.25)
            g.move_to([0, Y[i], 0])
            compact.append(g)
        t = w("Yet")
        for m in (scr, flash, typed, ring, hand_):
            for sm in m.get_family():
                sm.clear_updaters()
        self.go(t, *[FadeOut(m) for m in (sheet, scr, timer, hand_, calc, flash, typed, split, ring, cap)],
                *[FadeOut(r) for r in rows], *[FadeOut(m) for m in masks], *[FadeOut(b) for b in badges],
                *[FadeIn(g) for g in compact], rt=0.4, sfx="whoosh", gain=-5)
        nu.to(w("borrow"), "lean_in", rt=0.35, at=[-2.3, -3.85, 0])
        card = RoundedRectangle(width=2.0, height=2.5, corner_radius=0.14, stroke_color=GOLD, stroke_width=4,
                                fill_color="#1A1710", fill_opacity=1)
        q = H("?", 120, GOLD).move_to(card)
        glow = VGroup(*[RoundedRectangle(width=2.0 + 0.2 * k, height=2.5 + 0.2 * k, corner_radius=0.18,
                                         stroke_width=0, fill_color=GOLD, fill_opacity=0.09 - 0.02 * k) for k in range(4)])
        trick = VGroup(glow, card, q).move_to([0.6, -2.0, 0])
        self.go(w("hidden"), FadeIn(trick, shift=DOWN * 0.8, scale=0.6), rt=0.4, sfx="shimmer", gain=-4)
        mini = Stairs([1, 2, 4, 8], 0.6 - 0.72, -3.0, 0.36, 0.17)
        icon = VGroup(mini.all(), H("calculus", 28, GOLD).move_to([0.6, -1.08, 0]))
        front = VGroup(card.copy(), icon)
        front.stretch(0.02, 0, about_point=card.get_center())
        self.go(w("trick"), VGroup(card, q).animate.stretch(0.02, 0), rt=0.2, sfx="click", gain=-6)
        self.remove(card, q)
        self.add(front)
        self.go(self.now, front.animate.stretch(50, 0, about_point=card.get_center()), rt=0.2)
        nu.to(w("calculus,"), "present", rt=0.3)

        # all three collapse into a single subtraction
        subs = []
        for i, k in enumerate(["all", "three", "collapse"]):
            g = compact[i]
            top = RoundedRectangle(width=0.95, height=0.62, corner_radius=0.08, stroke_color=GREEN, stroke_width=3)
            bot = RoundedRectangle(width=0.95, height=0.62, corner_radius=0.08, stroke_color=CORAL, stroke_width=3)
            sub = VGroup(top, H("−", 46, GOLD), bot).arrange(RIGHT, buff=0.2)
            for box, c in ((top, GREEN), (bot, CORAL)):
                box.add(H("?", 32, c).move_to(box))
            sub.move_to(g[1])
            subs.append(sub)
            tk = w(k, after=14.3)
            self.go(tk, g[1].animate.stretch(0.04, 0).set_opacity(0), FadeIn(sub, scale=0.35),
                    g[2].animate.next_to(sub, RIGHT, buff=0.3), g[0].animate.next_to(sub, LEFT, buff=0.35),
                    rt=0.22, sfx="pop", gain=-3 - i)
            self.remove(g[1])
        self.go(w("single"), *[s[1].animate.scale(1.5).set_color(GOLD) for s in subs], rt=0.3, sfx="sparkle", gain=-4)
        nu.to(w("subtraction."), "cheer", *[s[1].animate.scale(1 / 1.5) for s in subs],
              *[StrokePulse(VGroup(s[0][0], s[2][0]), factor=2.2) for s in subs], rt=0.32)
        # dock the three sums for the rest of the film
        dock = dock_panel()
        rowsnow = [VGroup(compact[i][0], subs[i], compact[i][2]) for i in range(3)]
        self.go(self.END - 0.5, *[FadeOut(rowsnow[i], shift=UL * 0.8, scale=0.5) for i in range(3)],
                FadeIn(dock, shift=UL * 0.3, scale=1.4), FadeOut(glow), FadeOut(front), FadeOut(nu.fig), rt=0.4,
                sfx="swish", gain=-8)
        self.anchor = dock
        self.finish()


# ===================================================================== S02 the area shortcut
def f2(x):
    return 0.45 + 0.1 * x * x


def F2(x):
    return 0.45 * x + 0.1 * x ** 3 / 3


class S02Area(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock()
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 4.5, 1], x_length=5.2, y_length=3.7, tips=False,
                  axis_config=dict(stroke_color=DIM, stroke_width=2, include_ticks=False)).move_to([-3.6, -0.75, 0])
        bx = Axes(x_range=[0, 6, 1], y_range=[0, 8.5, 1], x_length=5.2, y_length=3.7, tips=False,
                  axis_config=dict(stroke_color=DIM, stroke_width=2, include_ticks=False)).move_to([2.9, -0.75, 0])
        a, b = 1.0, 5.0
        crv = ax.plot(f2, x_range=[0, 5.9], color=CHALK, stroke_width=4)
        fl = H("f", 34, CHALK).next_to(ax.c2p(5.9, f2(5.9)), UR, buff=0.08)
        self.go(w("In"), Create(ax), rt=0.3)
        self.go(self.now, Create(crv), FadeIn(fl), rt=0.6, sfx="swish", gain=-8)

        # the area sweeps in
        xr = ValueTracker(a + 0.001)
        area = always_redraw(lambda: ax.get_area(crv, x_range=[a, xr.get_value()], color=CYAN, opacity=0.8,
                                                 stroke_width=0))
        al = H("area", 34, CYAN).move_to(ax.c2p(3.0, 0.75))
        self.snap(w("finding"), area)
        self.go(w("finding"), xr.animate.set_value(b), rt=1.1, rate_func=smooth, sfx="rise", gain=-6)
        self.go(self.now, FadeIn(al, shift=UP * 0.15), rt=0.25)
        self.remove(area)
        solid = ax.get_area(crv, x_range=[a, b], color=CYAN, opacity=0.8, stroke_width=0)
        self.add(solid, al)

        # infinitely many thin slices
        def slices(n):
            dx = (b - a) / n
            g = VGroup()
            for k in range(n):
                x = a + k * dx
                p0, p1 = ax.c2p(x, 0), ax.c2p(x + dx, f2(x + dx / 2))
                g.add(Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], fill_color=CYAN, fill_opacity=0.85,
                                stroke_color=CYAN_EDGE, stroke_width=max(0.6, 2.2 - n / 30)).move_to((p0 + p1) / 2))
            return g
        cnt_lab = tracked("slices", 13, DIM)
        prev = None
        for n, word in [(5, "adding"), (10, "infinitely"), (20, "many"), (40, "thin"), (80, "slices.")]:
            sl = slices(n)
            num = H(str(n), 40, CHALK)
            readout = VGroup(num, cnt_lab.copy()).arrange(RIGHT, buff=0.15).move_to([-3.6, 1.75, 0])
            anims = [FadeIn(sl)]
            if prev is None:
                anims += [FadeOut(solid), FadeOut(al), FadeIn(readout)]
            else:
                anims += [FadeOut(prev[0]), FadeOut(prev[1]), FadeIn(readout)]
            self.go(w(word, after=20.5), *anims, rt=0.2, sfx="k%d" % (1 + [5, 10, 20, 40, 80].index(n)), gain=FX_TICK)
            prev = (sl, readout)
        inf = H("→ ∞", 40, GOLD).next_to(prev[1], RIGHT, buff=0.2)
        self.go(self.now + 0.1, FadeIn(inf, shift=LEFT * 0.2), rt=0.25)
        plus = H("+ + + + + + + + …", 34, CHALK).move_to([-3.6, 1.2, 0])
        self.go(w("You"), FadeIn(plus, shift=DOWN * 0.15), rt=0.25)
        stk = strike(plus)
        self.go(w("add", after=24.0), Create(stk), rt=0.25, sfx="err", gain=-8)
        solid2 = ax.get_area(crv, x_range=[a, b], color=CYAN, opacity=0.8, stroke_width=0)
        self.go(w("though."), FadeOut(prev[0]), FadeIn(solid2), FadeOut(plus), FadeOut(stk), FadeOut(prev[1]),
                FadeOut(inf), rt=0.4)

        # run a derivative backwards: F, whose slope is f
        Fc = bx.plot(F2, x_range=[0, 5.6], color=GOLD, stroke_width=4)
        Fl = H("F", 34, GOLD).next_to(bx.c2p(5.6, F2(5.6)), RIGHT, buff=0.1)
        self.go(w("You", after=25.3), Create(bx), Create(Fc), FadeIn(Fl), rt=0.45, sfx="swish", gain=-8)
        arr = Arrow([0.25, 1.3, 0], [-1.05, 1.3, 0], buff=0, stroke_color=CHALK, stroke_width=4,
                    max_tip_length_to_length_ratio=0.18)
        arr_l = H("derivative", 26, CHALK).next_to(arr, UP, buff=0.08)
        self.go(self.now, GrowArrow(arr), FadeIn(arr_l), rt=0.25)
        back = H("◀◀ backwards", 26, GOLD).next_to(arr, UP, buff=0.08)
        self.go(w("backwards,"), Rotate(arr, PI), FadeTransform(arr_l, back), rt=0.35, sfx="whoosh", gain=-7)

        # the whole area collapses into one subtraction on F
        pa, pb = bx.c2p(a, F2(a)), bx.c2p(b, F2(b))
        bar = Rectangle(width=0.2, height=pb[1] - pa[1], fill_color=CYAN, fill_opacity=0.9, stroke_color=CYAN_EDGE,
                        stroke_width=2).move_to([pb[0] + 0.22, (pa[1] + pb[1]) / 2, 0])
        dash_a = DashedLine(pa, [pb[0] + 0.42, pa[1], 0], stroke_color=CORAL, stroke_width=2.5, dash_length=0.08)
        dash_b = DashedLine(pb, [pb[0] + 0.42, pb[1], 0], stroke_color=GREEN, stroke_width=2.5, dash_length=0.08)
        nu_path = lambda s: bx.c2p(a + (b - a) * s, F2(a + (b - a) * s))
        nu = walker(T, w("entire") + 0.1, w("finish,") + 0.25, nu_path, 0.36, steps=12)
        self.snap(w("and", after=27.0), nu)
        self.go(w("and", after=27.0), Create(dash_a), rt=0.18)
        self.go(w("entire"), ReplacementTransform(solid2.copy(), bar), rt=0.8, sfx="whoosh", gain=-5)
        self.go(w("collapses"), Create(dash_b), pulse(bar, 1.08), rt=0.35, sfx="pop", gain=-6)
        lab = line(H("F(b)", 32, GREEN), H("−", 32, CHALK), H("F(a)", 32, CORAL), buff=0.12)
        lab.next_to(bar, RIGHT, buff=0.15).shift(DOWN * 0.15)
        fitw(lab, 1.6)
        self.go(w("subtraction:"), FadeIn(lab, shift=LEFT * 0.2), rt=0.3, sfx="chime", gain=-6)
        fin = Dot(pb, radius=0.1, color=GREEN)
        st = Dot(pa, radius=0.1, color=CORAL)
        lab2 = VGroup(H("finish", 30, GREEN), H("− start", 30, CORAL)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        lab2.move_to(lab, aligned_edge=LEFT)
        self.go(w("finish,"), FadeIn(fin, scale=2), FadeTransform(lab, lab2[0]), rt=0.3, sfx="bell3", gain=-8)
        self.go(w("start."), FadeIn(st, scale=2), FadeIn(lab2[1], shift=UP * 0.15), rt=0.3, sfx="bell1", gain=-8)
        self.end_chapter(rt=0.25)


# ===================================================================== S03 the graphics settings
def f3(x):
    return 0.35 + 0.085 * x * x


class S03Graphics(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock()
        # the question: the same shortcut on whole numbers?
        fs = VGroup(H("finish", 40, GREEN), H("−", 40), H("start", 40, CORAL)).arrange(RIGHT, buff=0.18)
        fs.move_to([0, 1.1, 0])
        self.go(w("So"), FadeIn(fs, shift=DOWN * 0.3), rt=0.3, sfx="swish", gain=-8)
        nl = NumberLine(x_range=[0, 8, 1], length=8, stroke_color=DIM, include_numbers=False).move_to([0, -0.9, 0])
        q = H("?", 80, GOLD).next_to(fs, RIGHT, buff=0.4)
        self.go(w("question:"), FadeIn(q, scale=0.4), rt=0.3, sfx="q", gain=-6)
        dots = VGroup()
        for k in range(1, 8):
            d = VGroup(Dot(nl.n2p(k), radius=0.11, color=CYAN), H(str(k), 30, CHALK).next_to(nl.n2p(k), DOWN, buff=0.2))
            dots.add(d)
        wl = tracked("whole numbers", 14, CYAN).next_to(nl, UP, buff=0.55)
        nu = Actor(self, "think", [5.6, -3.7, 0], facing=-1, scale=0.5, add=False)
        nu.appear(w("question:") + 0.35, rt=0.25)
        self.go(w("can"), Create(nl), rt=0.35)
        for k, d in enumerate(dots):
            self.go(w("can") + 0.4 + 0.19 * k, FadeIn(d, scale=0.3), rt=0.16, sfx="k%d" % (k + 1), gain=FX_TICK)
        self.go(w("whole"), FadeIn(wl), Wiggle(q), rt=0.45)

        # open the graphics settings
        pnl = Panel([4.35, 0.25, 0], 4.0)
        self.go(w("To"), FadeOut(fs), FadeOut(q), FadeOut(nl), FadeOut(dots), FadeOut(wl), FadeOut(nu.fig), rt=0.3)
        self.go(w("open"), FadeIn(pnl, shift=LEFT * 1.5), rt=0.3, sfx="max5", gain=-2)
        self.go(w("graphics"), Rotate(pnl.gear, PI / 2), rt=0.4, sfx="click", gain=-6)
        for k in range(2):
            pnl.live_fill(k)

        ax = Axes(x_range=[0, 7, 1], y_range=[0, 5, 1], x_length=6.2, y_length=4.2, tips=False,
                  axis_config=dict(stroke_color=DIM, stroke_width=2, include_ticks=False)).move_to([-2.75, -0.95, 0])
        crv = ax.plot(f3, x_range=[0, 7], color=CHALK, stroke_width=4)
        self.go(w("On", after=40.0), Create(ax), Indicate(pnl.values[0], color=WHITE, scale_factor=1.25), rt=0.4,
                sfx="sparkle", gain=-8)
        self.go(w("integral"), Create(crv), rt=0.4)
        xr = ValueTracker(0.001)
        area = always_redraw(lambda: ax.get_area(crv, x_range=[0, xr.get_value()], color=CYAN, opacity=0.85,
                                                 stroke_width=0))
        self.snap(w("fills"), area)
        self.go(w("fills"), xr.animate.set_value(7), rt=1.1, sfx="rise", gain=-6)
        self.remove(area)
        smooth_area = ax.get_area(crv, x_range=[0, 7], color=CYAN, opacity=0.85, stroke_width=0)
        self.add(smooth_area)
        ul = tracked("ultra", 14, CYAN).next_to(ax.c2p(1.0, 4.6), RIGHT, buff=0)
        self.go(w("curve.", after=43.0), FadeIn(ul), rt=0.25)

        def bars(dx, gap=0.0, steps=False):
            g = VGroup()
            n = int(round(7 / dx))
            for k in range(n):
                x = k * dx
                p0, p1 = ax.c2p(x, 0), ax.c2p(x + dx, f3(x + dx))
                wdt = (p1[0] - p0[0]) * (1 - gap)
                cx = (p0[0] + p1[0]) / 2
                hv = p1[1] - p0[1]
                if steps and k > 0:
                    hp = ax.c2p(x, f3(x))[1] - p0[1]
                    g.add(VGroup(cyan(cx, p0[1], wdt, hp, 1.5), amber(cx, p0[1] + hp, wdt, hv - hp, 1.5)))
                else:
                    g.add(VGroup(cyan(cx, p0[1], wdt, hv, 1.5 if dx >= 0.5 else 0.8)))
            return g

        # slide the integral down to LOW: the area pixelates into bars
        cur = smooth_area
        for lvl, dx, word in [(1, 0.25, "Slide"), (2, 0.5, "quality"), (3, 1.0, "low,")]:
            nb = bars(dx)
            self.go(w(word, after=44.0), pnl.knobs[0].animate.move_to(pnl.knob_at(0, lvl)),
                    Transform(pnl.values[0], pnl.value_text(0, lvl)), FadeOut(cur), FadeIn(nb),
                    *([FadeOut(ul)] if lvl == 1 else []), rt=0.3, sfx="k%d" % (5 - lvl), gain=FX_TICK)
            cur = nb
        lowbars = cur
        # the curve breaks apart into a row of bars
        gapped = bars(1.0, gap=0.16)
        ghost = DashedVMobject(crv.copy().set_stroke(DIM, 2.5), num_dashes=60)
        self.go(w("breaks"), Transform(lowbars, gapped), FadeOut(crv), FadeIn(ghost), rt=0.5, sfx="glitch", gain=-6)
        pl = VGroup()
        for k in range(6):
            xa = ax.c2p(k + 1, 0)[0]
            pl.add(H("+", 34, CHALK).move_to([xa, ax.c2p(0, f3(k + 2))[1] + 0.3, 0]))
        for k in range(6):
            self.go(w("which") + 0.15 * k, FadeIn(pl[k], scale=0.3), rt=0.14, sfx="n%d" % (k + 1), gain=FX_NOTE - 2)
        summ = chip("bars added up = a sum", CHALK, 30).move_to([-2.75, 1.85, 0])
        self.go(w("sum.", after=49.0), FadeIn(summ, shift=DOWN * 0.2), rt=0.3, sfx="pop", gain=-6)

        # the derivative slider: the slope becomes a step
        x3 = 3.5
        xs = ValueTracker(2.0)
        tang = always_redraw(lambda: Line(ax.c2p(xs.get_value() - 0.8, f3(xs.get_value()) - 0.8 * 0.17 * xs.get_value()),
                                          ax.c2p(xs.get_value() + 0.8, f3(xs.get_value()) + 0.8 * 0.17 * xs.get_value()),
                                          stroke_color=AMBER, stroke_width=5))
        tdot = always_redraw(lambda: Dot(ax.c2p(xs.get_value(), f3(xs.get_value())), radius=0.08, color=AMBER))
        self.go(w("Push"), FadeOut(pl), FadeOut(summ), Indicate(pnl.names[1], color=AMBER), rt=0.3)
        self.add(tang, tdot)
        self.go(w("derivative's"), xs.animate.set_value(x3), rt=0.5)
        for lvl in (1, 2, 3):
            self.go(w("slider") + 0.22 * (lvl - 1), pnl.knobs[1].animate.move_to(pnl.knob_at(1, lvl)),
                    Transform(pnl.values[1], pnl.value_text(1, lvl)), rt=0.2, sfx="k%d" % (5 - lvl), gain=FX_TICK)
        stepped = bars(1.0, gap=0.16, steps=True)
        riser = stepped[3][1].copy()
        self.remove(tang, tdot)
        tang_now = Line(ax.c2p(x3 - 0.8, f3(x3) - 0.8 * 0.17 * x3), ax.c2p(x3 + 0.8, f3(x3) + 0.8 * 0.17 * x3),
                        stroke_color=AMBER, stroke_width=5)
        self.add(tang_now)
        self.go(w("becomes"), Transform(tang_now, riser), rt=0.5, sfx="drop", gain=-6)
        stl_t = H("step", 34, AMBER).move_to(riser.get_center() + LEFT * 1.9 + UP * 1.3)
        stl_a = Arrow(stl_t.get_bottom() + DOWN * 0.05, riser.get_left() + LEFT * 0.04, buff=0.05, stroke_color=AMBER,
                      stroke_width=3, max_tip_length_to_length_ratio=0.2)
        stl = VGroup(stl_t, stl_a)
        self.go(w("step:"), FadeIn(stl_t, shift=DOWN * 0.15), GrowArrow(stl_a), rt=0.25, sfx="pop", gain=-6)
        # every bar's step: how much it grows from the one before it
        guides = VGroup()
        for k in range(1, 7):
            yk = ax.c2p(0, f3(k))[1]
            guides.add(DashedLine([ax.c2p(k - 0.08, 0)[0], yk, 0], [ax.c2p(k + 0.92, 0)[0], yk, 0], stroke_color=DIM,
                                  stroke_width=2, dash_length=0.06))
        order = [1, 2, 4, 5, 6]
        self.go(w("how"), FadeIn(guides), rt=0.25)
        for j, k in enumerate(order):
            self.go(w("each") + 0.36 * j, FadeIn(stepped[k][1], shift=UP * 0.15), rt=0.22, sfx="k%d" % (j + 1),
                    gain=FX_TICK)
        self.remove(lowbars, tang_now)
        self.add(stepped)

        # side by side, the bars build a staircase
        S = Stairs([f3(k + 1) * 4.2 / 5 / 0.6 for k in range(7)], -5.3, -3.05, 1.05, 0.6)
        stairs = S.all()
        self.go(w("Side"), FadeOut(pnl, shift=RIGHT * 2), FadeOut(guides), FadeOut(ghost), FadeOut(stl), FadeOut(ax),
                Transform(stepped, stairs), rt=0.7, sfx="whoosh", gain=-5)
        st = H("a staircase", 40, CYAN).move_to([2.6, 1.6, 0])
        fl_ = floor(-3.05)
        self.go(self.now, FadeIn(fl_), rt=0.2)
        nu = Actor(self, "stand", [-6.35, -3.05, 0], facing=1, scale=NU_K, add=False)
        nu.appear(w("those"), rt=0.2)
        nu.jump(w("bars", after=59.0), S.top(0), rt=0.28)
        nu.jump(w("build"), S.top(1), rt=0.28)
        self.go(w("staircase."), FadeIn(st, shift=UP * 0.2), rt=0.3, sfx="chime", gain=-6)
        nu.jump(self.now, S.top(2), rt=0.28)
        self.end_chapter(rt=0.25)
