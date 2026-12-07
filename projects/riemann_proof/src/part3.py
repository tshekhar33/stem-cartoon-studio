"""Chapters 7-10: the prime race (the bigger version), how Lean checks it, the order of things, the prize."""
from manim import *
import numpy as np

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, Nu, tracked, serif, quote
from film import Film, H, StrokePulse, pulse, FX_KEY, FX_NOTE, FX_TICK, FX_MOVE, FX_BREAK
from stairs import CYAN, CORAL, VIOLET, AMBER, fmt, ease, chip, stamp, tick, cross, strike
from actors import Actor
from timeline import o
from rh import TEAL, DATA, PRIMES, Plot, glow_dot, card, note_page, code_wall, MONO
from part1 import drift_dots, ambient, heavy, roll

LANE_COL = {1: "#7FD8EA", 3: "#F6C96B", 7: "#C3A6FF", 9: "#FF8A9E"}
RX = np.array(DATA["rx"])
RACE = {int(k): np.array(v) for k, v in DATA["race"].items()}


# ===================================================================== S07 the prime race by last digit
class S07Lanes(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        # "And it isn't the only one. The same proof covers a bigger version too."
        small = VGroup(card(5.2, 1.2, GREEN, "#0F1714"), H("Riemann hypothesis", 38, CHALK))
        small[1].move_to(small[0]).shift(LEFT * 0.35)
        tk = tick(small[0].get_right() + LEFT * 0.45, 1.1)
        small.add(tk)
        small.move_to([0, 0.3, 0])
        self.go(w("And") + 0.05, FadeIn(small, scale=0.8), rt=0.3, sfx="pop", gain=-6)
        nu = Actor(self, "think", [6.0, -3.65, 0], facing=-1, scale=0.55, add=False)
        self.go(w("only"), FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.25)
        big = card(9.4, 4.0, CYAN, "#0E1418").move_to([0, 0.0, 0]).set_z_index(-1)
        bl = VGroup(H("the generalized version", 36, CYAN), tracked("Dirichlet L-functions · same proof", 14, DIM))
        bl.arrange(DOWN, buff=0.12).move_to([0, 1.45, 0])
        self.go(w("bigger"), small.animate.move_to([0, -0.55, 0]), GrowFromCenter(big), FadeIn(bl, shift=DOWN * 0.2),
                rt=0.5, sfx="max5", gain=-6)
        nu.to(self.now, "lean_in", rt=0.25)

        # "Sort primes by their last digit."
        lanes_y = {1: 1.5, 3: 0.5, 7: -0.5, 9: -1.5}
        heads = VGroup(*[H(f"ends in {d}", 30, LANE_COL[d]).move_to([-5.2, lanes_y[d], 0]) for d in (1, 3, 7, 9)])
        rails = VGroup(*[Line([-4.2, lanes_y[d] - 0.45, 0], [5.4, lanes_y[d] - 0.45, 0], stroke_color="#2A323B",
                              stroke_width=2) for d in (1, 3, 7, 9)])
        self.go(w("Sort"), FadeOut(VGroup(small, big, bl), shift=UP * 0.5), FadeIn(heads, lag_ratio=0.15),
                FadeIn(rails), rt=0.33, sfx="swish", gain=-7, hard=True)
        # primes drop into their lanes
        flyers = VGroup()
        stream = [p for p in PRIMES if 7 < p < 100]
        for i, p in enumerate(stream):
            d = p % 10
            flyers.add(H(str(p), 26, LANE_COL[d]).move_to([-3.8 + 0.42 * (i // 1) % 9.2 + 0.0, lanes_y[d], 0]))
        lane_pos = {1: 0, 3: 0, 7: 0, 9: 0}
        for f, p in zip(flyers, stream):
            d = p % 10
            f.move_to([-3.6 + 0.62 * lane_pos[d], lanes_y[d], 0])
            lane_pos[d] += 1
        out = VGroup(H("2", 26, DIM), H("5", 26, DIM)).arrange(RIGHT, buff=0.3).move_to([-5.2, -2.6, 0])
        self.go(w("primes", after=o(170.3)), LaggedStart(*[FadeIn(f, shift=DOWN * 1.2) for f in flyers], lag_ratio=0.12),
                FadeIn(out, shift=DOWN * 0.3), rt=w("Below") - w("primes", after=o(170.3)) - 0.05)
        for k in range(8):
            self.sfx(w("primes", after=o(170.3)) + 0.2 * k, f"t{k % 5 + 1}", -9)

        # "Below a million, 19,617 end in 1, 19,665 in 3, 19,621 in 7 and 19,593 in 9."
        X = ValueTracker(0)
        scale = 8.8 / 20000

        def bars():
            k = int(np.clip(X.get_value(), 0, len(RX) - 1))
            g = VGroup()
            for d in (1, 3, 7, 9):
                L = max(0.02, RACE[d][k] * scale)
                g.add(Rectangle(width=L, height=0.5, stroke_width=0, fill_color=LANE_COL[d], fill_opacity=0.85)
                      .move_to([-4.0 + L / 2, lanes_y[d], 0]))
            return g
        bar = always_redraw(bars)
        xlab = always_redraw(lambda: H(f"primes below {fmt(int(RX[int(np.clip(X.get_value(), 0, len(RX) - 1))]))}",
                                       30, DIM).move_to([0.6, 2.6, 0]))
        self.go(w("Below"), FadeOut(flyers, scale=0.5), FadeOut(out), FadeIn(bar), FadeIn(xlab), rt=0.3, sfx="whoosh", gain=-7)
        self.go(self.now, X.animate.set_value(len(RX) - 1), rt=w("19,617") + 0.6 - self.now,
                rate_func=rate_functions.ease_out_cubic, sfx="rise", gain=-6)
        nums = {d: H(fmt(int(RACE[d][-1])), 34, LANE_COL[d]).move_to([5.9, lanes_y[d], 0]) for d in (1, 3, 7, 9)}
        for d, word in ((1, "1,"), (3, "3,"), (7, "7"), (9, "9.")):
            spoken = w({1: "19,617", 3: "19,665", 7: "19,621", 9: "19,593"}[d])
            self.go(max(self.now, spoken), FadeIn(nums[d], shift=LEFT * 0.3), rt=0.3, sfx={1: "n1", 3: "n2", 7: "n3", 9: "n4"}[d],
                    gain=FX_NOTE)
            self.go(max(self.now, w(word, after=spoken)), Indicate(heads[[1, 3, 7, 9].index(d)], color=LANE_COL[d]),
                    rt=0.4)
        # "Four lanes, almost dead even,"
        bar.clear_updaters()
        xlab.clear_updaters()
        nu.to(w("Four"), "point", rt=0.25)
        even = H("almost dead even", 40, CHALK).move_to([0.6, -2.6, 0])
        self.go(w("almost"), FadeIn(even, shift=UP * 0.2), rt=0.3, sfx="chime", gain=-7)
        # "and now there is a proved ceiling on how far any lane can drift."  -> drift plot with green rails
        P = Plot(0, 1_000_000, -130, 130, -3.6, -3.5, 9.0, 3.0)
        tot = sum(RACE[d] for d in (1, 3, 7, 9)) / 4
        dev = {d: RACE[d] - tot for d in (1, 3, 7, 9)}
        xs = RX[1:]
        band = 0.008 * np.sqrt(xs) * np.log(xs)
        # start the shrink as "even" ends so it can glide (0.55 s) instead of snapping into the next phrase
        self.go(w("even,", after=w("almost"), end=True) - 0.05, FadeOut(even),
                VGroup(bar, xlab, heads, rails, *nums.values()).animate.scale(0.62).move_to([0.2, 1.5, 0]),
                rt=0.55, hard=True)
        zero = DashedLine(P.p(0, 0), P.p(1_000_000, 0), stroke_color=DIM, stroke_width=1.5, dash_length=0.08)
        lines = VGroup(*[P.curve(xs, dev[d][1:], LANE_COL[d], 2.5) for d in (1, 3, 7, 9)])
        self.go(self.now, FadeIn(zero), Create(lines, lag_ratio=0.1), rt=0.8)
        top = P.curve(xs, band, GREEN, 5)
        bot = P.curve(xs, -band, GREEN, 5)
        clab = H("proved ceiling", 30, GREEN).next_to(P.p(1_000_000, band[-1]), UP, buff=0.1).shift(LEFT * 1.0)
        self.go(w("ceiling", after=o(189.5)), Create(top), Create(bot), FadeIn(clab, shift=DOWN * 0.2), rt=0.6, sfx="ok",
                gain=-6)
        self.go(w("drift."), StrokePulse(VGroup(top, bot), GREEN, 2.0), rt=0.3)
        self.end_chapter(keep_anchor=False, rt=0.3)


# ===================================================================== S08 how Lean checks it
class S08Lean(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        # "So, how do you check a proof this big?"  -> a tower of pages growing up out of frame
        nu = Actor(self, "think", [-4.6, -3.65, 0], facing=1, scale=0.55, add=False)
        rng = np.random.default_rng(4)
        pages = VGroup(*[Rectangle(width=2.4 + rng.uniform(-0.1, 0.1), height=0.16, stroke_color="#BDB3A0", stroke_width=1,
                                   fill_color="#E9DFC8", fill_opacity=1).move_to([-2.2 + rng.uniform(-0.06, 0.06),
                                                                                  -3.6 + 0.18 * k, 0]) for k in range(46)])
        self.go(w("So,"), FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.2)
        self.go(self.now, LaggedStart(*[FadeIn(p, shift=DOWN * 0.6) for p in pages], lag_ratio=0.08),
                rt=w("big?", end=True) - 0.3 - self.now, sfx="riffle", gain=-4)
        nu.to(self.now, "shock", rt=0.25)
        # "The proof is not an essay."
        essay = note_page([3.4, 0.4, 0], 2.6, 3.4, lines=12, title="An essay")
        self.go(w("The"), FadeIn(essay, shift=LEFT * 0.4), rt=0.3)
        x_ = cross(essay.get_center(), 5.0, PINK, 12)
        self.go(w("essay."), Create(x_), rt=0.3, sfx="err", gain=-6)
        # "It is a program in a language called Lean."
        win = card(6.6, 3.9, "#3A434C", "#0B0F12").move_to([2.9, 0.3, 0])
        code = VGroup(*[Text(s, font=MONO, font_size=20, color=c) for s, c in [
            ("theorem riemann_hypothesis :", CYAN), ("    RiemannHypothesis := by", CYAN), ("  intro s hs htriv", "#9FB3BC"),
            ("  have h := zero_free_region s", "#9FB3BC"), ("  exact critical_line h hs", "#9FB3BC")]])
        code.arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(win).align_to(win, LEFT).shift(RIGHT * 0.35)
        lean = chip("LEAN", GREEN, 34).next_to(win, UP, buff=0.15).align_to(win, LEFT)
        self.go(w("program"), FadeOut(VGroup(essay, x_), shift=RIGHT * 0.4), FadeIn(win), rt=0.3, sfx="key", gain=-4)
        self.go(self.now, LaggedStart(*[AddTextLetterByLetter(c) for c in code], lag_ratio=0.4), rt=1.2)
        self.go(max(self.now, w("Lean.")), FadeIn(lean, shift=DOWN * 0.2), rt=0.25, sfx="pop", gain=-6)
        nu.to(self.now, "point", rt=0.2)
        # "Lean accepts a step only if it follows, mechanically, from the steps before it."
        pg_all = VGroup(pages)
        self.go(w("accepts") - 0.1, FadeOut(VGroup(win, code), shift=UP * 0.4), FadeOut(pg_all, shift=LEFT * 0.5),
                lean.animate.move_to([0, 3.3, 0]), rt=0.4)
        xs = [-4.2, -1.6, 1.0, 3.6]
        blocks = VGroup(*[VGroup(card(2.0, 1.0, "#5B6670", "#12171C"), H(f"step {k + 1}", 30, CHALK)) for k in range(4)])
        for b, x in zip(blocks, xs):
            b[1].move_to(b[0])
            b.move_to([x, 0.6, 0])
        arrows = VGroup(*[Arrow([xs[k] + 1.0, 0.6, 0], [xs[k + 1] - 1.0, 0.6, 0], buff=0.05, color=DIM, stroke_width=3,
                                tip_length=0.15) for k in range(3)])
        checks = VGroup(*[tick(b.get_top() + UP * 0.3, 1.0) for b in blocks])
        self.go(w("step", after=o(200.8)), FadeIn(blocks[0], shift=UP * 0.3), rt=0.25)
        self.go(self.now, FadeIn(checks[0], scale=0.5), rt=0.2, sfx="t1", gain=-6)
        gear = VGroup(*[Line(ORIGIN, UP * 0.3).rotate(k * TAU / 8, about_point=ORIGIN) for k in range(8)],
                      Circle(radius=0.2)).set_stroke(GOLD, 4).move_to([0, -0.9, 0])
        gear.add_updater(lambda m, dt: m.rotate(3 * dt))
        for k in (1, 2):
            t = w("follows,") if k == 1 else w("mechanically,")
            self.go(max(self.now, t), GrowArrow(arrows[k - 1]), FadeIn(blocks[k], shift=LEFT * 0.4),
                    *([FadeIn(gear)] if k == 1 else []), rt=0.3)
            self.go(self.now, FadeIn(checks[k], scale=0.5), rt=0.2, sfx=f"t{k + 1}", gain=-6)
        # a step that does not follow is thrown out
        bad = VGroup(card(2.0, 1.0, PINK, "#1A1013"), H("trust me", 30, PINK))
        bad[1].move_to(bad[0])
        bad.move_to([xs[3], 0.6, 0])
        self.go(w("before"), GrowArrow(arrows[2]), FadeIn(bad, shift=LEFT * 0.4), rt=0.3)
        bx = cross(bad.get_top() + UP * 0.3, 0.9, PINK, 6)
        self.go(self.now, Create(bx), Wiggle(bad), rt=0.4, sfx="err", gain=-7)
        # "Apart from a few basic rules of logic, nothing is taken on trust."
        base = VGroup(*[VGroup(card(2.6, 0.6, DIM, "#161B20"), H(s, 26, DIM)) for s in ("logic rule", "logic rule", "logic rule")])
        for b in base:
            b[1].move_to(b[0])
        base.arrange(RIGHT, buff=0.15).move_to([-0.3, -2.4, 0])
        self.go(w("Apart"), FadeIn(base, shift=UP * 0.3), rt=0.35, sfx="thud", gain=-8)
        self.go(w("nothing"), FadeOut(VGroup(bad, bx), shift=DOWN * 2.5, rate_func=rate_functions.ease_in_quad),
                FadeOut(arrows[2]), rt=0.5, sfx="drop", gain=-6)
        self.go(w("trust."), LaggedStart(*[StrokePulse(c, GREEN, 2.5) for c in checks[:3]], lag_ratio=0.2), rt=0.5)
        nu.to(self.now, "think", rt=0.2)

        # "A day later, the teams behind Lean and its maths library said they had full confidence the proof is correct."
        gear.clear_updaters()
        day = chip("21 NOV", GOLD, 32).move_to([-4.6, 2.5, 0])
        self.go(w("A", after=o(209.0)), FadeOut(VGroup(blocks[:3], checks[:3], arrows[:2], base, gear, lean), shift=UP * 0.4),
                FadeIn(day, shift=DOWN * 0.3), rt=0.4, sfx="pop", gain=-6)
        qt = quote(["“We have full confidence that", "Alpöge's proof of the Riemann", "Hypothesis is correct.”"],
                   "Lean FRO + Mathlib Initiative, 21 Nov", at=[1.0, 0.4, 0], size=40)
        self.go(w("teams"), FadeIn(qt, shift=UP * 0.3), rt=0.5, sfx="riffle", gain=-6)
        hl = Line(qt[1][0][0].get_corner(DL) + DOWN * 0.08, qt[1][0][0].get_corner(DR) + DOWN * 0.08,
                  stroke_color=GREEN, stroke_width=5)
        self.go(w("full"), Create(hl), rt=0.35, sfx="ok", gain=-6)
        # "...the proof is correct."  -> the last line is underlined and stamped (a beat for the pause after it)
        last = qt[1][0][2]
        hl2 = Line(last.get_corner(DL) + DOWN * 0.08, last.get_corner(DR) + DOWN * 0.08, stroke_color=GREEN, stroke_width=5)
        okmark = tick(last.get_right() + RIGHT * 0.45, 1.6)
        self.go(w("correct."), Create(hl2), Create(okmark), rt=0.45, sfx="k3", gain=FX_TICK, hard=True)
        self.go(w("correct.", end=True) + 0.05, pulse(okmark, 1.35), rt=0.42, hard=True)

        # "Alpöge says Claude often outpaced him and left him in awe."
        self.go(w("Alpöge", after=o(215.0)) - 0.1, FadeOut(VGroup(qt, hl, hl2, okmark, day), shift=UP * 0.4), rt=0.3)
        track = Line([-6.4, -1.2, 0], [6.4, -1.2, 0], stroke_color="#2A323B", stroke_width=3)
        self.go(self.now, FadeIn(track), nu.fig.animate.move_to([-4.4, -1.2 + nu.fig.height / 2, 0]), rt=0.25)
        nu.kw["at"] = np.array([-4.4, -1.2, 0])
        # the spark (Claude) streaks ahead; the runner chases
        S0 = self.now
        spark = always_redraw(lambda: VGroup(
            *[Dot([-3.6 + 9.0 * ease(T.get_value(), S0, S0 + 2.2, rate_functions.ease_in_out_sine) - 0.18 * k, -0.4, 0],
                  radius=0.12 - 0.012 * k, color=GOLD).set_opacity(1 - 0.11 * k) for k in range(8)]))
        slab = always_redraw(lambda: H("Claude", 30, GOLD).next_to(spark[0], UP, buff=0.2))
        self.add(spark, slab)
        self.sfx(S0, "whoosh", -4)
        nu.walk(S0 + 0.05, [-1.2, -1.2, 0], rt=1.6, end_pose="shock")
        aw = quote(["“Claude far outpaced me", "near the finish line.”"], "Alpöge's note", at=[0.8, 2.0, 0], size=36)
        self.go(w("awe."), FadeIn(aw, shift=UP * 0.2), rt=0.3, sfx="sparkle", gain=-6)

        # "On November 25th, a rewrite cut it to about 76,000 lines."
        spark.clear_updaters()
        slab.clear_updaters()
        d25 = chip("25 NOV", GOLD, 32).move_to([-4.6, 2.5, 0])
        self.go(w("On", after=o(219.5)), FadeOut(VGroup(spark, slab, track, aw)), FadeIn(d25, shift=DOWN * 0.3), rt=0.35)
        nu.to(self.now, "point", rt=0.2, at=[-4.6, -3.65, 0])
        tall = Rectangle(width=1.6, height=6.2, stroke_width=0, fill_color=CYAN, fill_opacity=0.75).move_to([2.2, -0.5, 0])
        tall.align_to([0, -3.6, 0], DOWN)
        cnt_t0 = w("cut")
        cnt = always_redraw(lambda: H(fmt(int(round(17_000_000 + (76_000 - 17_000_000) *
                                                    ease(T.get_value(), cnt_t0, cnt_t0 + 1.4, rate_functions.ease_in_out_cubic))))
                                      + " lines", 44, CYAN).move_to([-0.8, 1.2, 0]))
        self.go(w("rewrite"), FadeIn(tall, shift=UP * 0.6), FadeIn(cnt), rt=0.4, sfx="rise", gain=-6)
        self.go(max(self.now, cnt_t0), tall.animate.stretch_to_fit_height(0.08).align_to([0, -3.6, 0], DOWN),
                rt=1.4, rate_func=rate_functions.ease_in_out_cubic, sfx="min6", gain=-4)
        ghost = DashedVMobject(Rectangle(width=1.6, height=6.2).set_stroke(DIM, 2), num_dashes=40).move_to([2.2, -0.5, 0])
        ghost.align_to([0, -3.6, 0], DOWN)
        self.go(self.now, FadeIn(ghost), rt=0.3)
        # "Every step checks."
        cnt.clear_updaters()
        ok = VGroup(tick(ORIGIN, 3.0, GREEN, 10), heavy("EVERY STEP CHECKS", 40, GREEN)).arrange(RIGHT, buff=0.4).move_to([0.6, 2.6, 0])
        self.go(w("Every", after=o(224.0)), FadeOut(d25), FadeIn(ok, scale=1.4), rt=0.3, sfx="ok", gain=-3)
        nu.to(self.now, "cheer", rt=0.25)
        self.end_chapter(keep_anchor=False, rt=0.3)


# ===================================================================== S09 the order of things
class S09Order(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        # "So does anyone understand it?"
        wall = code_wall([0, 0.3, 0], rows=16, width=8.4, size=17, seed=5, color="#4E6670")
        qm = H("?", 200, GOLD).move_to([0, 0.3, 0])
        self.go(self.START + 0.1, FadeIn(wall), rt=0.3)
        self.go(w("understand"), FadeIn(qm, scale=0.3), rt=0.35, sfx="q", gain=-5)
        nu = Actor(self, "think", [5.9, -3.65, 0], facing=-1, scale=0.55, add=False)
        self.go(self.now, FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.2)
        # "Here's what I find strange."
        nu.to(w("Here's"), "lean_in", rt=0.3)
        # "Almost every mathematician already believed the hypothesis."
        crowd = VGroup()
        rng = np.random.default_rng(8)
        for i in range(24):
            r, c = divmod(i, 8)
            crowd.add(Nu("stand", at=[-5.2 + 1.3 * c + rng.uniform(-0.15, 0.15), -3.5 + 1.55 * r, 0],
                         facing=1 if c < 4 else -1, scale=0.3))
        bubbles = VGroup(*[tick(m.get_top() + UP * 0.2 + RIGHT * 0.25, 0.55) for m in crowd])
        self.go(w("Almost"), FadeOut(VGroup(wall, qm), shift=UP * 0.4), LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in crowd],
                                                                                    lag_ratio=0.04), rt=0.8)
        self.go(w("believed"), LaggedStart(*[FadeIn(b, scale=0.4) for b in bubbles], lag_ratio=0.04), rt=0.8,
                sfx="sparkle", gain=-7)
        blab = H("already believed it", 38, GREEN).move_to([0, 3.2, 0])
        self.go(self.now, FadeIn(blab, shift=DOWN * 0.2), rt=0.3)
        # "What changed on November 20th isn't what we believe about primes."
        same = VGroup(H("belief before", 30, DIM), H("=", 34, CHALK), H("belief after", 30, DIM)).arrange(RIGHT, buff=0.3)
        same.move_to([0, 3.2, 0])
        self.go(w("What", after=o(234.0)), ReplacementTransform(blab, same), rt=0.4)
        self.go(w("isn't"), Indicate(same[1], color=GOLD, scale_factor=1.5), rt=0.5, sfx="n2", gain=FX_NOTE)
        # "It's the order of things."
        self.go(w("It's", after=o(238.0)), FadeOut(VGroup(crowd, bubbles, same), shift=DOWN * 0.4), rt=0.35)
        heading = heavy("THE ORDER OF THINGS", 44, CHALK).move_to([0, 3.2, 0])
        self.go(w("order"), FadeIn(heading, shift=DOWN * 0.2), rt=0.3, sfx="whoosh", gain=-7)
        nu.to(self.now, "present", rt=0.2)

        def slot(txt, color, w_=3.6):
            c = card(w_, 1.1, color, "#11161B")
            t = H(txt, 32, color).move_to(c)
            return VGroup(c, t)
        # "Proof used to arrive with understanding."
        row1_lab = tracked("before", 14, DIM).move_to([-5.6, 1.4, 0])
        u1 = slot("understanding", TEAL).move_to([-2.0, 1.4, 0])
        p1 = slot("proof", CHALK, 2.4).move_to([1.6, 1.4, 0])
        plus = H("+", 44, DIM).move_to([-0.05, 1.4, 0])
        self.go(w("Proof", after=o(239.5)), FadeIn(row1_lab), FadeIn(p1, shift=LEFT * 1.0), rt=0.35)
        self.go(w("with"), FadeIn(u1, shift=RIGHT * 1.0), FadeIn(plus), rt=0.35, sfx="n3", gain=FX_NOTE)
        # "This time, the certificate came first."
        row2_lab = tracked("this time", 14, GOLD).move_to([-5.6, -0.9, 0])
        cert = slot("certificate ✓", GREEN).move_to([-2.0, -0.9, 0])
        later = VGroup(DashedVMobject(card(3.6, 1.1, DIM, BG), num_dashes=36), H("understanding?", 32, DIM))
        later[1].move_to(later[0])
        later.move_to([3.4, -0.9, 0])
        arr = Arrow([-0.1, -0.9, 0], [1.5, -0.9, 0], buff=0, color=DIM, stroke_width=3, tip_length=0.18)
        self.go(w("This"), FadeIn(row2_lab), rt=0.25)
        self.go(w("certificate"), FadeIn(cert, shift=RIGHT * 1.6), rt=0.35, sfx="ok", gain=-5)
        self.go(w("first."), GrowArrow(arr), FadeIn(later, shift=LEFT * 0.4), rt=0.5)
        self.go(self.now + 0.5, StrokePulse(cert[0], GREEN, 2.2), rt=0.6, sfx="t3", gain=-8)
        self.go(self.now + 0.2, Wiggle(later, scale_value=1.05), rt=0.7)
        # "No human-written account has been peer-reviewed yet."
        pend = stamp("PEER REVIEW: PENDING", AMBER, 30, angle=-0.06).move_to([1.8, -2.5, 0])
        self.go(w("peer-reviewed"), FadeIn(pend, scale=1.8), rt=0.25, sfx="thud", gain=-7)
        nu.to(self.now, "shrug", rt=0.25)
        # As The Atlantic put it, "No human, not even Alpöge, understands the proof today."
        self.go(w("As", after=o(248.5)), FadeOut(VGroup(heading, row1_lab, u1, p1, plus, row2_lab, cert, later, arr, pend),
                                                shift=UP * 0.4), rt=0.35)
        qt = quote(["“No human, not even Alpöge,", "understands the proof today.”"], "The Atlantic", at=[-0.4, 0.4, 0],
                   size=48)
        self.go(self.now, FadeIn(qt[0]), FadeIn(qt[1][1]), rt=0.3, sfx="riffle", gain=-6)
        self.go(w('"No', after=o(249.5)), FadeIn(qt[1][0][0], shift=UP * 0.15), rt=0.3)
        self.go(w("understands", after=o(251.5)), FadeIn(qt[1][0][1], shift=UP * 0.15), rt=0.3)
        self.end_chapter(keep_anchor=False, rt=0.3)


# ===================================================================== S10 the prize, then the end screen
class S10Prize(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        # "The Clay Institute offers a million dollars for this problem,"
        clay = tracked("Clay Mathematics Institute", 16, DIM).move_to([-2.4, 3.2, 0])
        money = heavy("$1,000,000", 84, GOLD).move_to([-2.4, 2.0, 0])
        self.go(w("Clay") , FadeIn(clay, shift=DOWN * 0.2), rt=0.3)
        self.go(w("million"), FadeIn(money, scale=1.5), rt=0.35, sfx="sparkle", gain=-5)
        coins = VGroup(*[Circle(radius=0.16, stroke_color="#FFE6AE", stroke_width=2, fill_color=GOLD, fill_opacity=1)
                         .move_to([-5.6 + 0.55 * k, 4.6 + 0.4 * (k % 3), 0]) for k in range(14)])
        self.go(w("dollars"), LaggedStart(*[c.animate.shift(DOWN * (5.4 + 0.2 * (k % 4))) for k, c in enumerate(coins)],
                                          lag_ratio=0.06), rt=1.0, rate_func=rate_functions.ease_in_quad)
        for k in range(5):
            self.sfx(w("dollars") + 0.45 + 0.12 * k, "drop", -10)
        # "but only after publication, two years, and general acceptance."
        rows = VGroup()
        for s in ("published in a journal", "two years pass", "general acceptance"):
            box = Square(0.42, stroke_color=CHALK, stroke_width=3)
            rows.add(VGroup(box, H(s, 36, CHALK)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([-2.0, -1.4, 0])
        self.go(w("but"), FadeOut(coins), rt=0.2)
        for k, word in enumerate(("publication,", "two", "general")):
            self.go(max(self.now, w(word, after=o(257.5))), FadeIn(rows[k], shift=RIGHT * 0.4), rt=0.3,
                    sfx=f"k{k + 2}", gain=FX_TICK)
        clock = VGroup(Circle(radius=0.3, stroke_color=GOLD, stroke_width=3))
        hand = Line(ORIGIN, UP * 0.24, stroke_color=GOLD, stroke_width=3)
        clock.next_to(rows[1], RIGHT, buff=0.3)
        hand.shift(clock.get_center())
        hand.add_updater(lambda m, dt: m.rotate(-4 * dt, about_point=clock.get_center()))
        self.add(clock, hand)
        # "So can a proof nobody understands win a million dollars?"
        nu = Actor(self, "shrug", [5.0, -3.65, 0], facing=-1, scale=0.6, add=False)
        self.go(w("So", after=o(261.0)), FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.25)
        qm = H("?", 140, GOLD).next_to(money, RIGHT, buff=0.3)
        self.go(w("win"), FadeIn(qm, scale=0.3), rt=0.3, sfx="q", gain=-4)
        self.go(self.now, Wiggle(qm), rt=0.5)
        # "I took that question apart in my earlier video. Watch that one next. It's right here."
        hand.clear_updaters()
        slot = RoundedRectangle(width=6.4, height=3.6, corner_radius=0.12, stroke_color=CHALK, stroke_width=4)
        slot.move_to([2.6, 0.5, 0])
        glow = VGroup(*[RoundedRectangle(width=6.4 + 0.18 * k, height=3.6 + 0.18 * k, corner_radius=0.16,
                                         stroke_color=GOLD, stroke_width=3, stroke_opacity=0.25 - 0.05 * k)
                        .move_to(slot) for k in range(4)])
        lab = tracked("watch this next", 18, GOLD).next_to(slot, UP, buff=0.2)
        self.go(w("took"), FadeOut(VGroup(clay, money, rows, clock, hand, qm), shift=LEFT * 0.6), rt=0.4)
        self.go(w("earlier"), Create(slot), FadeIn(lab, shift=DOWN * 0.2), rt=0.5, sfx="whoosh", gain=-6)
        nu.to(w("Watch"), "point", rt=0.3, at=[-3.4, -3.0, 0], facing=1)
        glow.add_updater(lambda m: [g.set_stroke(opacity=(0.25 - 0.05 * k) * (1.4 + 0.9 * np.sin(4 * T.get_value())))
                                    for k, g in enumerate(m)])
        self.go(w("here."), FadeIn(glow), rt=0.4, sfx="chime", gain=-5)
        # end-screen tail: the slot breathes, Nu points and waves
        t = self.now + 1.2
        while t < self.END - 1.8:
            nu.to(t, "cheer", rt=0.35)
            nu.to(t + 0.9, "point", rt=0.35)
            t += 2.4
        self.at(self.END - 0.6)
        glow.clear_updaters()
        self.go(self.END - 0.55, FadeOut(Group(*self.mobjects)), rt=0.5)
        self.finish()
