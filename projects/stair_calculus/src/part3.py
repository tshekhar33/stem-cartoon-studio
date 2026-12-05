"""Chapters 8-13: 64 - 4, the three hook sums paid off, the golden family, finish minus start."""
from manim import *
import numpy as np

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, COPPER, Nu, POSES, pose_mix, tracked
from film import (Film, H, pw, line, fitw, StrokePulse, pulse, badge, sum_row, dock_panel, SUMS, TOPS, ANSWERS,
                  SUM_COLORS, FX_NOTE, FX_TICK, FX_MOVE)
from stairs import (CYAN, CYAN_EDGE, AMBER, AMBER_EDGE, CORAL, VIOLET, GHOST, NU_K, fmt, ease, block, cyan, amber,
                    tint, outline, Stairs, floor, chip, stamp, tick, cross, strike, hop_arc)
from actors import Actor
from part2 import lift, drop, star_badge, ex


def rule_seq(k, n):
    """Copy k stairs back: a(n) = a(n-1) + a(n-1-k), starting from k+1 ones."""
    a = [1] * (k + 1)
    while len(a) < n:
        a.append(a[-1] + a[-1 - k])
    return a[:n]


BASES = {0: "2", 1: "1.618", 2: "1.4656", 3: "1.38", 4: "1.3247", 5: "1.285", 6: "1.255", 100: "1.034"}
BASEV = {0: 2.0, 1: 1.618034, 2: 1.465571, 3: 1.380278, 4: 1.324718, 5: 1.285199, 6: 1.255423, 100: 1.034301}
NAMES_ = {1: "golden", 2: "supergolden", 4: "plastic"}
ROWS = [0, 1, 2, 3, 4, 5, 6, 100]


def table_row(k, show_value=True, y=None):
    """One row of the rule table: copy k back -> base (with the base's name under it)."""
    left = H(f"copy {k} back", 32, CHALK)
    arr = H("→", 32, DIM)
    val = H(BASES[k] if show_value else "?", 38, VIOLET)
    g = VGroup(left, arr, val).arrange(RIGHT, buff=0.2)
    left.align_to(np.array([-6.55, 0, 0]), LEFT)
    arr.next_to(left, RIGHT, buff=0.2)
    val.next_to(arr, RIGHT, buff=0.2)
    if k in NAMES_ and show_value:
        nm = tracked(NAMES_[k], 11, VIOLET).next_to(val, DOWN, buff=0.05, aligned_edge=LEFT)
        g.add(nm)
    g.shift(UP * ((1.75 - 0.72 * ROWS.index(k)) if y is None else y))
    return g


def vsub(top, bot, ans=None, size=46, at=ORIGIN):
    """A vertical subtraction: top (green) minus bottom (coral), a rule, and the answer (green)."""
    t = H(top, size, GREEN)
    b = H("− " + bot, size, CORAL)
    b.next_to(t, DOWN, buff=0.12).align_to(t, RIGHT)
    rl = Line(ORIGIN, RIGHT * (max(t.width, b.width) + 0.2), stroke_color=CHALK, stroke_width=3)
    rl.next_to(b, DOWN, buff=0.12).align_to(t, RIGHT).shift(RIGHT * 0.1)
    a = H(ans or "", size, GREEN).next_to(rl, DOWN, buff=0.12).align_to(t, RIGHT)
    g = VGroup(t, b, rl, a).move_to(at)
    return g


def big_sum(i, solved=False, size=42):
    g = VGroup(badge(i, 0.28, 34), H(SUMS[i], size, CHALK),
               H("= " + (ANSWERS[i] if solved else "?"), size, GREEN if solved else SUM_COLORS[i])).arrange(RIGHT, buff=0.22)
    return g


# ===================================================================== S08 4 + 8 + 16 + 32 = 64 - 4
class S08Climb(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        dock = self.dock()
        self.go(w("Here's"), LaggedStart(*[Indicate(r, color=SUM_COLORS[i], scale_factor=1.08)
                                          for i, r in enumerate(dock)], lag_ratio=0.2), rt=0.6, sfx="shimmer", gain=-6)
        self.go(w("giant"), *[StrokePulse(r[0], color=SUM_COLORS[i], factor=2.5) for i, r in enumerate(dock)], rt=0.4)
        u, base = 0.062, -3.2
        fl = floor(base)
        vals = [4, 8, 16, 32]
        bx = [-6.1, -5.15, -4.2, -3.25]
        bars = [cyan(x, base, 0.62, v * u) for x, v in zip(bx, vals)]
        blabs = [H(str(v), 32, CHALK).next_to(b, UP, buff=0.1) for v, b in zip(vals, bars)]
        sub = VGroup(pw("2", "x", 40, CYAN), H("stairs", 32, CYAN)).arrange(RIGHT, buff=0.15).move_to([-4.65, 1.5, 0])
        self.go(w("Take"), FadeIn(fl), rt=0.3)
        self.go(w("two", after=171.0), FadeIn(sub, shift=DOWN * 0.2), rt=0.3, sfx="pop", gain=-8)
        eqp = [H("4", 40), H("+", 40, DIM), H("8", 40), H("+", 40, DIM), H("16", 40), H("+", 40, DIM), H("32", 40),
               H("=", 40), H("?", 44, GOLD)]
        eq_ = VGroup(*eqp).arrange(RIGHT, buff=0.14).move_to([-4.65, 0.7, 0])
        for k, word in enumerate(["four,", "eight,", "sixteen,", "thirty-two."]):
            extra = [FadeIn(eqp[2 * k])] + ([FadeIn(eqp[2 * k - 1])] if k else [])
            if k == 3:
                extra += [FadeIn(eqp[7]), FadeIn(eqp[8])]
            self.go(w(word, after=172.5), GrowFromEdge(bars[k], DOWN), FadeIn(blabs[k], shift=DOWN * 0.1), *extra,
                    rt=0.25, sfx="n%d" % (k + 1), gain=FX_NOTE)
        # each stair equals its own step: the bars are steps
        steps = [amber(b.get_center()[0], base, 0.62, v * u) for b, v in zip(bars, vals)]
        sub2 = VGroup(H("stair", 32, CYAN), H("=", 32), H("step", 32, AMBER)).arrange(RIGHT, buff=0.15).move_to(sub)
        self.go(w("Since"), FadeTransform(sub, sub2), rt=0.3)
        for k in range(4):
            self.go(w("equals", after=176.5) + 0.18 * k, Transform(bars[k], steps[k]), rt=0.18, sfx="k%d" % (k + 2),
                    gain=FX_TICK)
        self.go(w("adding", after=178.0), StrokePulse(eq_, color=WHITE, factor=1.6), rt=0.4)
        self.go(w("four", after=178.9), LaggedStart(*[Indicate(b, color=WHITE, scale_factor=1.12) for b in bars],
                lag_ratio=0.2), rt=0.7, sfx="k3", gain=FX_TICK)
        self.go(w("same", after=180.0), Indicate(sub2, color=WHITE, scale_factor=1.2), rt=0.5)
        S = Stairs([4, 8, 16, 32, 64], -1.6, base, 1.2, u)
        ghosts = VGroup(*[outline(S.x(i), base, S.w, S.h(i), GHOST, 2, dash=True) for i in range(5)])
        self.go(w("climbing"), LaggedStart(*[Create(g_) for g_ in ghosts], lag_ratio=0.12), rt=0.6, sfx="riffle", gain=-8)
        nu = Actor(self, "stand", [-2.3, base, 0], facing=1, scale=NU_K + 0.04, add=False)
        nu.appear(self.now + 0.05, rt=0.25)
        st0 = S.stair(0)
        self.go(w("Start", after=182.5), GrowFromEdge(st0, DOWN), FadeOut(ghosts[0]), rt=0.25, sfx="pop", gain=-6)
        nu.jump(w("four,", after=183.3), S.nu(0), rt=0.28)
        built = [st0]
        labs = [S.label(0, size=30)]
        self.add(labs[0])
        for k, word in enumerate(["eight,", "sixteen,", "thirty-two,", "sixty-four."]):
            i = k + 1
            tgt = amber(S.x(i), base + S.h(i - 1), S.w, vals[k] * u)
            bse = cyan(S.x(i), base, S.w, S.h(i - 1))
            t0 = w(word, after=184.0) - 0.42
            self.go(t0, Transform(bars[k], tgt), GrowFromEdge(bse, DOWN), FadeOut(blabs[k]), FadeOut(ghosts[i]),
                    rt=0.22, sfx="drop", gain=-7, path_arc=-0.5)
            self.remove(bars[k], bse)
            stn = S.stair(i)
            self.add(stn)
            built.append(stn)
            nu.jump(self.now, S.nu(i), rt=0.2, sfx=None, h=0.35)
            labs.append(S.label(i, size=30))
            self.add(labs[i])
            self.sfx(self.now - 0.05, "n%d" % (i + 1), FX_NOTE)
        # you added four numbers without adding
        for k in range(4):
            self.go(w("You", after=188.0) + 0.3 * k, StrokePulse(built[k + 1][1], color=WHITE, factor=2.4),
                    Indicate(eqp[2 * k], color=AMBER, scale_factor=1.3), rt=0.28, sfx="k%d" % (k + 3), gain=FX_TICK)
        nu.to(w("without"), "shrug", rt=0.3)
        nu.to(w("thing.", after=190.0), "cheer", rt=0.3)
        # where you landed minus where you started
        topf = tint(S.x(4), base, S.w, S.h(4), GREEN)
        botf = tint(S.x(0), base, S.w, S.h(0), CORAL)
        vs = vsub("64", "4", "60", 52, at=[5.75, -0.4, 0])
        self.go(w("landed,"), FadeIn(topf), rt=0.3, sfx="bell3", gain=-6)
        self.go(w("sixty-four,", after=193.8), FadeIn(vs[0], shift=LEFT * 0.2), FadeOut(topf), rt=0.3)
        self.add(built[4])
        self.go(w("started,"), FadeIn(botf), rt=0.3, sfx="bell1", gain=-6)
        self.go(w("four.", after=196.0), FadeIn(vs[1], shift=LEFT * 0.2), FadeOut(botf), rt=0.3)
        ans = H("60", 44, GREEN).next_to(eqp[7], RIGHT, buff=0.14)
        ok = tick(ORIGIN, 1.0).next_to(vs[3], RIGHT, buff=0.2)
        self.go(w("Sixty."), Create(vs[2]), FadeIn(vs[3], scale=1.5), FadeIn(ok), Transform(eqp[8], ans), rt=0.35,
                sfx="chime", gain=-3)
        # any sum of steps = top - bottom
        card = VGroup(H("sum of steps", 38, AMBER), H("=", 38), H("top", 40, GREEN), H("−", 38),
                      H("bottom", 40, CORAL)).arrange(RIGHT, buff=0.18)
        box = SurroundingRectangle(card, buff=0.2, corner_radius=0.12, stroke_color=CHALK, stroke_width=2.5,
                                   fill_color="#12171C", fill_opacity=1)
        rule = VGroup(box, card).move_to([-1.1, 2.3, 0])
        self.go(w("Any"), FadeIn(rule, shift=DOWN * 0.2), rt=0.35, sfx="pop", gain=-4)
        self.go(w("top"), Indicate(card[2], color=GREEN, scale_factor=1.3), StrokePulse(built[4], color=GREEN, factor=2.0),
                rt=0.4)
        self.go(w("bottom."), Indicate(card[4], color=CORAL, scale_factor=1.3), StrokePulse(built[0], color=CORAL,
                factor=2.4), rt=0.4)
        self.end_chapter(rt=0.25)


# ===================================================================== S09 the first giant sum
class S09SumOne(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        dock = self.dock()
        chip_ = big_sum(0).move_to([0.7, 2.25, 0])
        self.go(w("Now"), FadeTransform(dock[0].copy(), chip_), Indicate(dock[0], color=SUM_COLORS[0]), rt=0.5,
                sfx="whoosh", gain=-6)
        base, XR, W, H0 = -3.2, 1.6, 0.9, 3.6
        fl = floor(base)
        z = ValueTracker(0.0)
        t1, t2 = w("the", after=204.5), w("million.", after=206.5) + 0.25
        t3, t4 = w("next"), w("over", after=210.5)

        def zf(tt):
            if tt < t2:
                return 19 * ease(tt, t1, t2, rate_functions.ease_in_out_sine)
            return 19 + ease(tt, t3, t4)
        z.add_updater(lambda m: m.set_value(zf(T.get_value())))

        def tread():
            zz = z.get_value()
            top = int(np.floor(zz + 1e-9))
            g = VGroup()
            for k in range(max(0, top - 9), top + 2):
                if k > 20:
                    continue
                x = XR - (zz - k) * W
                if x > XR + W * 0.999:
                    continue
                grow = 1.0 if k <= zz else (zz - (k - 1))
                hk = H0 * 2.0 ** (k - zz) * grow
                hp = H0 * 2.0 ** (k - 1 - zz) if k > 0 else hk
                hp = min(hp, hk)
                sw = 1.5
                col = GREEN if k == 20 and zz > 19.5 else None
                if col:
                    g.add(tint(x, base, W, hk, GREEN, sw))
                else:
                    g.add(cyan(x, base, W, hp, sw))
                    if hk - hp > 0.004:
                        g.add(amber(x, base + hp, W, hk - hp, sw))
            return g
        tr = always_redraw(tread)

        def counter():
            k = int(np.floor(z.get_value() + 1e-9))
            v = 2 ** k
            c = GREEN if k == 20 else CHALK
            return VGroup(pw("2", str(k), 48, DIM), H(fmt(v), 60, c)).arrange(DOWN, buff=0.08).move_to([4.5, 0.75, 0])
        ctr = always_redraw(counter)
        self.snap(w("the", after=204.5), z, fl, tr, ctr)
        nu = Actor(self, "point", [6.65, base, 0], facing=-1, scale=0.5, add=False)
        nu.appear(w("powers", after=204.5), rt=0.25)
        for k in range(1, 20):
            self.sfx(t1 + (t2 - t1) * np.arccos(1 - 2 * k / 19) / PI, "t%d" % (1 + k % 5), -12)
        def tag_at(y):
            g = VGroup(tracked("last term", 13, SUM_COLORS[0]),
                       Arrow(LEFT * 0.35, ORIGIN, buff=0, stroke_color=SUM_COLORS[0], stroke_width=3,
                             max_tip_length_to_length_ratio=0.4)).arrange(RIGHT, buff=0.06)
            return g.next_to([XR - W / 2 - 0.04, y, 0], LEFT, buff=0)
        last = tag_at(base + H0 - 0.25).set_z_index(6)
        self.go(w("million.", after=206.5) + 0.3, FadeIn(last, shift=RIGHT * 0.1), rt=0.25, sfx="pop", gain=-8)
        self.go(w("Its"), Indicate(ctr, color=SUM_COLORS[0], scale_factor=1.1), rt=0.4)
        self.go(w("land"), last.animate.move_to(tag_at(base + H0 / 2 - 0.25).shift(LEFT * W)), rt=t4 - w("land") - 0.02,
                rate_func=linear)
        self.sfx(t4 - 0.1, "chime", -6)
        # subtract the starting stair of one (a magnifier on the tiny first stair)
        mag_c = [-4.7, -0.9, 0]
        lens = Circle(radius=0.85, stroke_color=CORAL, stroke_width=3, fill_color=BG, fill_opacity=1).move_to(mag_c)
        tiny = tint(mag_c[0], mag_c[1] - 0.55, 0.7, 0.55, CORAL)
        one = H("1", 40, CORAL).next_to(tiny, UP, buff=0.08)
        x0 = XR - 20 * W
        wire = Line(lens.get_bottom() + RIGHT * 0.2, [-6.3, base + 0.02, 0], stroke_color=CORAL, stroke_width=2)
        self.go(w("Subtract"), Create(wire), FadeIn(lens, scale=0.4), FadeIn(tiny), rt=0.35, sfx="click", gain=-6)
        self.go(w("one,", after=213.0), FadeIn(one, scale=1.6), rt=0.25, sfx="bell1", gain=-6)
        vs = vsub("1,048,576", "1", "1,048,575", 46, at=[4.35, -1.2, 0])
        self.remove(ctr)
        ctr_s = counter()
        self.add(ctr_s)
        self.go(w("and", after=214.0), FadeTransform(ctr_s[1], vs[0]), FadeOut(ctr_s[0]),
                FadeTransform(one.copy(), vs[1]), rt=0.4)
        terms = tracked("20 terms", 14, SUM_COLORS[0]).next_to(vs, DOWN, buff=0.3)
        self.go(w("twenty-term"), FadeIn(terms, shift=UP * 0.1), Create(vs[2]), rt=0.3)
        ok = tick(ORIGIN).next_to(vs[3], RIGHT, buff=0.15)
        solved = big_sum(0, True).move_to(chip_)
        nu.to(w("subtraction.", after=216.5), "cheer", FadeIn(vs[3], scale=1.5), FadeIn(ok),
              FadeTransform(chip_, solved), rt=0.35, sfx="chime", gain=-2)
        new = dock_panel((True, False, False))
        self.go(self.END - 0.75, FadeTransform(solved, new[0]), FadeOut(dock[0]), rt=0.35, sfx="swish", gain=-8)
        self.remove(dock)
        self.anchor = new
        self.add(new)
        self.clear_out(self.END - 0.36, keep=[new], rt=0.3)
        self.finish()


# ===================================================================== S10 the second giant sum
class S10SumTwo(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        dock = self.dock((True, False, False))
        chip_ = big_sum(1).move_to([0.7, 2.25, 0])
        self.go(w("What"), FadeTransform(dock[1].copy(), chip_), Indicate(dock[1], color=SUM_COLORS[1]), rt=0.5,
                sfx="whoosh", gain=-6)
        base = -3.2
        fl = floor(base)
        F = Stairs([1, 1, 2, 3, 5, 8], -6.5, base, 0.7, 0.34)
        self.go(self.now, FadeIn(fl), rt=0.25)
        fs = []
        for i, word in enumerate(["One,", "one,", "two,", "three,", "five,", "eight—it"]):
            tk = w(word.split("—")[0], after=220.0 + (0.6 if i == 1 else 0))
            st = F.stair(i)
            lb = F.label(i, size=30, dx=0)
            self.go(tk, GrowFromEdge(st, DOWN), FadeIn(lb, shift=DOWN * 0.1), rt=0.2, sfx="n%d" % (i + 1), gain=FX_NOTE)
            fs.append((st, lb))
        nm = H("Fibonacci", 46, GOLD).move_to([-4.4, 0.35, 0])
        self.go(w("was"), FadeIn(nm, scale=0.5), Indicate(chip_[1], color=GOLD, scale_factor=1.05), rt=0.4,
                sfx="sparkle", gain=-4)
        # its steps are shifted one stair back
        # each amber step slides back and lands exactly on an earlier stair: same heights
        self.go(w("steps", after=226.0), *[StrokePulse(fs[i][0][1], color=WHITE, factor=2.2) for i in range(2, 6)],
                rt=0.4, sfx="shimmer", gain=-8)
        cps = [fs[k][0][1].copy().set_z_index(4) for k in range(2, 6)]
        arrs = VGroup(*[amber(F.x(k - 2), base, F.w, F.h(k - 2)).set_z_index(4) for k in range(2, 6)])
        for o in arrs:
            o[0].set_fill(opacity=0.55)
            o[1].set_fill(opacity=0.55)
            o[2].set_stroke(WHITE, 3)
        self.go(w("shifted", after=226.5), LaggedStart(*[Transform(c, o, path_arc=0.9) for c, o in zip(cps, arrs)],
                lag_ratio=0.18), rt=0.8, sfx="swish", gain=-8)
        self.go(w("back,", after=227.8), *[StrokePulse(c, color=WHITE, factor=2.0) for c in cps],
                rt=0.35, sfx="bell2", gain=-8)
        arrs = VGroup(*cps)
        # climbing all 29 numbers lands two stairs past the end
        vals = ["1", "…", "", "514,229", "", "1,346,269"]
        hs = [0.3, 0.75, 1.3, 1.95, 2.75, 3.7]
        X = [-0.95 + 1.3 * k for k in range(6)]
        sch = VGroup()
        for k in range(6):
            hp = hs[k - 1] if k else hs[k]
            g = VGroup(cyan(X[k], base, 1.2, hp))
            if hs[k] > hp:
                g.add(amber(X[k], base + hp, 1.2, hs[k] - hp))
            sch.add(g)
        sl = VGroup(*[H(v or ".", 26, CHALK).move_to([X[k], base - 0.33, 0]) for k, v in enumerate(vals)])
        for k, v in enumerate(vals):
            if not v:
                sl[k].set_opacity(0)
        self.go(w("climbing"), FadeOut(nm), FadeOut(arrs), LaggedStart(*[GrowFromEdge(s_, DOWN) for s_ in sch],
                lag_ratio=0.1), FadeIn(sl), rt=0.55, sfx="riffle", gain=-6)
        nu = Actor(self, "stand", [X[0] - 1.05, base, 0], facing=1, scale=0.46, add=False)
        nu.appear(self.now, rt=0.15)
        hop_t = [w("twenty-nine") - 0.1, w("numbers", after=229.5) - 0.1, w("numbers", after=229.5) + 0.2,
                 w("lands") - 0.05]
        for k, tk in enumerate(hop_t):
            nu.jump(tk, [X[k] + 0.25, base + hs[k], 0], rt=0.22, sfx="k%d" % (k + 1), gain=FX_TICK, h=0.35)
        nu.jump(w("two", after=230.6) - 0.1, [X[4] + 0.25, base + hs[4], 0], rt=0.22, sfx="k5", gain=FX_TICK, h=0.35)
        nu.jump(w("stairs", after=231.0) - 0.1, [X[5] + 0.25, base + hs[5], 0], rt=0.22, sfx="k6", gain=FX_TICK, h=0.35)
        land = tint(X[5], base, 1.2, hs[5], GREEN)
        plus2 = ArcBetweenPoints([X[3] + 0.1, base + hs[3] + 0.2, 0], [X[5] - 0.35, base + hs[5] + 0.25, 0],
                                 angle=-PI / 3, stroke_color=GREEN, stroke_width=3)
        p2 = H("+2 stairs", 30, GREEN).next_to(plus2, UP, buff=0.02).shift(LEFT * 0.2)
        self.go(w("past"), FadeIn(land), Create(plus2), FadeIn(p2), rt=0.35, sfx="bell3", gain=-6)
        end_t = VGroup(tracked("end of the sum", 12, SUM_COLORS[1]), Arrow(LEFT * 0.4, ORIGIN, buff=0,
                       stroke_color=SUM_COLORS[1], stroke_width=3, max_tip_length_to_length_ratio=0.35)).arrange(RIGHT, buff=0.06)
        end_t.next_to([X[3] - 0.62, base + hs[3] - 0.2, 0], LEFT, buff=0)
        self.go(w("end."), FadeIn(end_t, shift=DOWN * 0.15), rt=0.3, sfx="pop", gain=-8)
        # subtract the one you started on
        start_f = tint(X[0], base, 1.2, hs[0], CORAL)
        vs = vsub("1,346,269", "1", "1,346,268", 42, at=[-4.55, 0.95, 0])
        self.go(w("Subtract"), FadeIn(start_f), FadeTransform(sl[5].copy(), vs[0]), rt=0.35, sfx="bell1", gain=-6)
        self.go(w("on,", after=233.5), FadeTransform(sl[0].copy(), vs[1]), rt=0.3)
        ok = tick(ORIGIN).next_to(vs[3], RIGHT, buff=0.15)
        solved = big_sum(1, True).move_to(chip_)
        self.go(w("collapses", after=234.5), Create(vs[2]), FadeIn(vs[3], scale=1.5), FadeIn(ok), rt=0.35,
                sfx="chime", gain=-2)
        nu.to(w("step", after=235.8), "cheer", FadeTransform(chip_, solved), rt=0.3)
        new = dock_panel((True, True, False))
        self.go(self.END - 0.75, FadeTransform(solved, new[1]), FadeOut(dock[1]), rt=0.35, sfx="swish", gain=-8)
        self.remove(dock)
        self.anchor = new
        self.add(new)
        self.clear_out(self.END - 0.36, keep=[new], rt=0.3)
        self.finish()


# ===================================================================== S11 the golden ratio
class S11Golden(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock((True, True, False))
        base = -3.2
        fl = floor(base)
        A = Stairs([1, 2, 4, 8, 16, 32], -6.6, base, 0.62, 0.095)
        B = Stairs([1, 1, 2, 3, 5, 8, 13, 21, 34], 0.55, base, 0.62, 0.089)
        sa, sb = A.all(), B.all()
        ta = H("powers of two", 32, CYAN).move_to([-4.75, 0.55, 0])
        tb = H("Fibonacci", 32, GOLD).move_to([3.35, 0.55, 0])
        self.go(w("Put"), FadeIn(fl), LaggedStart(*[GrowFromEdge(s_, DOWN) for s_ in sa], lag_ratio=0.12), rt=0.6,
                sfx="riffle", gain=-6)
        self.go(w("side"), LaggedStart(*[GrowFromEdge(s_, DOWN) for s_ in sb], lag_ratio=0.1), FadeIn(ta), FadeIn(tb),
                rt=0.6, sfx="riffle", gain=-6)
        # powers of two multiply by two at every step
        arcs = VGroup(*[hop_arc(A.top(i) + UP * 0.12, A.top(i + 1) + UP * 0.12 + LEFT * 0.12, VIOLET, tip=True, w=2.5)
                        for i in range(5)])
        x2 = H("× 2 every step", 32, VIOLET).move_to([-4.75, 1.25, 0])
        for i in range(5):
            self.go(w("multiply") + 0.3 * i, Create(arcs[i]), *([FadeIn(x2, shift=DOWN * 0.1)] if i == 0 else []),
                    rt=0.25, sfx="n%d" % (i + 1), gain=FX_NOTE)
        # Fibonacci ratios settle on 1.618
        V = B.v
        jv = ValueTracker(0)

        def ratio_ro():
            j = int(np.clip(jv.get_value(), 0, 7))
            a_, b_ = V[j + 1], V[j]
            return VGroup(H(f"{a_} ÷ {b_} =", 34, CHALK), H(f"{a_ / b_:.3f}", 44, VIOLET)).arrange(RIGHT, buff=0.2) \
                .move_to([3.35, 1.3, 0])
        ro = always_redraw(ratio_ro)
        barcs = VGroup(*[hop_arc(B.top(i) + UP * 0.12, B.top(i + 1) + UP * 0.12 + LEFT * 0.1, VIOLET, tip=True, w=2.5)
                         for i in range(8)])
        self.snap(w("Divide"), ro)
        for j in range(8):
            tk = w("Divide") + 0.32 * j
            self.go(tk, jv.animate.set_value(j), Create(barcs[j]), rt=0.22, sfx="k%d" % (1 + j % 6), gain=FX_TICK)
        ro.clear_updaters()
        gold = VGroup(H("ratio →", 34, CHALK), H("1.618…", 48, GOLD)).arrange(RIGHT, buff=0.2).move_to([3.35, 1.3, 0])
        self.go(w("settles"), FadeOut(ro), FadeIn(gold), rt=0.35)
        self.go(w("1.618"), Circumscribe(gold[1], color=GOLD, buff=0.08), rt=0.6, sfx="sparkle", gain=-3)
        gname = H("the golden ratio", 38, GOLD).move_to([3.35, 2.15, 0])
        self.go(w("golden"), FadeIn(gname, shift=DOWN * 0.15), rt=0.35, sfx="shimmer", gain=-4)
        # the golden ratio is to Fibonacci what 2 is to powers of two
        b2 = chip("base 2", VIOLET, 36).move_to([-4.75, 2.15, 0])
        bg = chip("base 1.618", GOLD, 36).move_to([3.35, -0.35, 0])
        self.go(w("The", after=250.5), FadeOut(barcs), Indicate(gold, color=GOLD), rt=0.4)
        self.go(w("Fibonacci", after=251.5), FadeIn(bg, scale=0.5), StrokePulse(sb, color=GOLD, factor=1.6), rt=0.4,
                sfx="pop", gain=-6)
        self.go(w("two", after=252.8), FadeIn(b2, scale=0.5), FadeOut(arcs), rt=0.35, sfx="pop", gain=-6)
        self.go(w("powers", after=253.5), StrokePulse(sa, color=VIOLET, factor=1.6), pulse(b2, 1.1), pulse(bg, 1.1),
                rt=0.45)
        self.end_chapter(rt=0.25)


# ===================================================================== S12 copy two back: the third sum
class S12Narayana(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        dock = self.dock((True, True, False))
        base = -3.2
        fl = floor(base, -2.4, 8)
        S = Stairs(rule_seq(2, 8), -1.75, base, 0.82, 0.34)
        self.go(self.START + 0.02, FadeIn(fl), rt=0.25)
        nu = Actor(self, "point", [6.35, base, 0], facing=-1, scale=0.5, add=False)
        rows = {}
        # copy the stair you stand on: every new stair is the last one plus a copy of itself -> x2
        D0 = Stairs([1, 2, 4, 8, 16], -1.0, base, 0.95, 0.19)
        r = table_row(0)
        self.go(w("Copy", after=255.0), FadeIn(r[0], shift=RIGHT * 0.3), FadeIn(r[1], shift=RIGHT * 0.3),
                GrowFromEdge(d0 := D0.stair(0), DOWN), rt=0.3, sfx="click", gain=-6)
        nu.appear(self.now, rt=0.2)
        d0s = [d0]
        for i in range(1, 5):
            g = lift(self, D0, i - 1, self.now + 0.02, dst=i, rt=0.2, up=0.15, sfx=None)
            d0s.append(drop(self, D0, i - 1, i, self.now, g=g, rt=0.18, sfx="n%d" % i, gain=FX_NOTE - 2))
        self.go(w("two.", after=255.0), FadeIn(r[2], scale=1.5), Indicate(r[0], color=VIOLET, scale_factor=1.08),
                rt=0.3, sfx="n2", gain=FX_NOTE)
        rows[0] = r
        # copy one stair back: the copy comes from the stair behind you -> golden ratio
        D1 = Stairs([1, 1, 2, 3, 5, 8], -1.0, base, 0.8, 0.36)
        r = table_row(1)
        d1s = [D1.stair(0), D1.stair(1)]
        self.go(w("Copy", after=258.2), FadeIn(r[0], shift=RIGHT * 0.3), FadeIn(r[1], shift=RIGHT * 0.3),
                *[FadeOut(m) for m in d0s], *[GrowFromEdge(m, DOWN) for m in d1s], rt=0.25, sfx="click", gain=-6)
        for i in range(2, 6):
            arc = hop_arc(D1.top(i - 2) + UP * 0.2, D1.top(i - 1) + UP * 0.45, VIOLET, tip=False, w=2.5)
            self.go(self.now + 0.02, Create(arc), rt=0.08)
            g = lift(self, D1, i - 2, self.now, dst=i, rt=0.16, up=0.15, sfx=None)
            d1s.append(drop(self, D1, i - 2, i, self.now, g=g, rt=0.14, sfx="n%d" % (i + 1), gain=FX_NOTE - 2,
                            extra=[FadeOut(arc)]))
        self.go(w("golden", after=258.2), *[FadeIn(m, scale=1.5) for m in r[2:]],
                Indicate(r[0], color=VIOLET, scale_factor=1.08), rt=0.3, sfx="n3", gain=FX_NOTE)
        rows[1] = r
        # what if you copy two stairs back? the blueprint of a staircase nobody has built yet
        r2q = table_row(2, show_value=False)
        ghosts = VGroup(*[outline(S.x(i), base, S.w, S.h(i), GHOST, 2, dash=True) for i in range(8)])
        self.go(w("What"), FadeIn(r2q[0], shift=RIGHT * 0.3), FadeIn(r2q[1], shift=RIGHT * 0.3),
                *[FadeOut(m) for m in d1s], rt=0.3, sfx="click", gain=-6)
        qm = H("?", 72, GOLD).move_to([S.x(6), base + S.h(7) + 0.6, 0])
        self.go(w("back?", after=262.5), FadeIn(r2q[2], scale=1.6), LaggedStart(*[Create(g_) for g_ in ghosts],
                lag_ratio=0.1), FadeIn(qm, scale=0.4), rt=0.5, sfx="q", gain=-6)
        nu.to(w("build", after=263.5), "present", FadeOut(qm), rt=0.35)
        labs = []
        ones = [w("one", after=265.0), w("one,", after=266.4), w("one,", after=267.0)]
        for i in range(3):
            st = S.stair(i)
            lb = S.label(i, size=30, dx=0)
            self.go(ones[i], GrowFromEdge(st, DOWN), FadeIn(lb), FadeOut(ghosts[i]), rt=0.2, sfx="n%d" % (i + 1),
                    gain=FX_NOTE)
            labs.append(lb)
        for i, word in zip(range(3, 8), ["two,", "three,", "four,", "six,", "nine"]):
            arc = hop_arc(S.top(i - 3) + UP * 0.35, S.top(i - 1) + UP * 0.55, VIOLET, tip=False, w=2.5)
            self.go(w(word, after=267.5) - 0.32, Create(arc), rt=0.12)
            drop(self, S, i - 3, i, self.now, rt=0.2, sfx="drop", gain=-8, extra=[FadeOut(arc), FadeOut(ghosts[i])])
            lb = S.label(i, size=30, dx=0)
            self.add(lb)
            self.sfx(self.now - 0.05, "n%d" % (i + 1), FX_NOTE)
            labs.append(lb)
        # our third giant sum, solved in a single subtraction
        chip_ = fitw(big_sum(2, size=38), 7.2).move_to([0.95, 2.3, 0])
        self.go(w("that's", after=270.5), FadeTransform(dock[2].copy(), chip_), Indicate(dock[2], color=SUM_COLORS[2]),
                rt=0.5, sfx="whoosh", gain=-6)
        eqn = line(H("1,243,524", 40, GREEN), H("−", 40), H("1", 40, CORAL), H("=", 40), H("1,243,523", 40, GREEN),
                   buff=0.16).move_to([1.6, 1.2, 0])
        note = tracked("lands three stairs past the end", 12, DIM).next_to(eqn, DOWN, buff=0.15)
        self.go(w("solved"), FadeIn(VGroup(*eqn[:3]), shift=DOWN * 0.15), FadeIn(note), rt=0.35, sfx="pop", gain=-6)
        ok = tick(ORIGIN).next_to(eqn, RIGHT, buff=0.15)
        solved = fitw(big_sum(2, True, size=38), 7.6)
        solved.move_to(chip_, aligned_edge=LEFT)
        self.go(w("subtraction.", after=274.0), FadeIn(VGroup(*eqn[3:]), scale=1.3), FadeIn(ok),
                FadeTransform(chip_, solved), rt=0.35, sfx="chime", gain=-2)
        nu.to(self.now, "cheer", rt=0.3)
        new = dock_panel((True, True, True))
        self.go(w("Its", after=275.0), FadeTransform(solved, new[2]), FadeOut(dock[2]), rt=0.45, sfx="swish", gain=-8)
        self.remove(dock)
        self.anchor = new
        self.add(new)
        # its own base is the supergolden ratio
        r2 = table_row(2)
        self.go(w("supergolden"), FadeIn(r2[3], shift=UP * 0.1), Indicate(S.all(), color=VIOLET, scale_factor=1.0),
                rt=0.4, sfx="shimmer", gain=-6)
        self.go(w("1.4656."), FadeTransform(r2q[2], r2[2]), rt=0.35, sfx="sparkle", gain=-3)
        self.remove(r2q[0], r2q[1])
        self.add(r2[0], r2[1])
        table = VGroup(rows[0], rows[1], r2)
        self.end_chapter(rt=0.25, keep=[table])


# ===================================================================== S13 the whole family, finish minus start
class S13Family(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        self.dock((True, True, True))
        table = {k: table_row(k) for k in (0, 1, 2)}
        self.add(*table.values())
        # a vertical gauge of bases from 1.0 to 2.1
        gx, y0, y1 = -1.5, -3.3, 1.95

        def gy(v):
            return y0 + (v - 1.0) / 1.1 * (y1 - y0)
        gauge = VGroup(Line([gx, y0, 0], [gx, y1, 0], stroke_color=DIM, stroke_width=3),
                       H("1", 26, DIM).next_to([gx, y0, 0], DOWN, buff=0.1),
                       Line([gx - 0.1, y0, 0], [gx + 0.1, y0, 0], stroke_color=DIM, stroke_width=2))
        def mark(k):
            v = BASEV[k]
            d = Dot([gx, gy(v), 0], radius=0.07, color=VIOLET)
            if k:
                return VGroup(d)
            return VGroup(d, H(BASES[k], 26, VIOLET).next_to(d, RIGHT, buff=0.12))
        self.go(self.START + 0.02, FadeIn(gauge), *[FadeIn(mark(k)) for k in (0, 1, 2)], rt=0.25)
        base = -3.2
        fl = floor(base, -1.3, 8)
        self.add(fl)

        def build_rule(k, t, n=12, rt=1.0):
            vals = rule_seq(k, n)
            unit = 3.6 / vals[-1]
            S = Stairs(vals, -0.7, base, 0.6, unit)
            g = S.all()
            self.go(t, LaggedStart(*[GrowFromEdge(s_, DOWN) for s_ in g], lag_ratio=0.15), rt=rt, sfx="riffle", gain=-8)
            return S, g
        # copy three back -> 1.38 ; four back -> 1.3247 the plastic number
        rows3 = table_row(3)
        self.go(w("Copy"), FadeIn(VGroup(rows3[0], rows3[1]), shift=RIGHT * 0.3), rt=0.25, sfx="click", gain=-6)
        S3, g3 = build_rule(3, self.now, rt=0.8)
        self.go(w("1.38."), FadeIn(rows3[2], scale=1.5), FadeIn(mark(3)), rt=0.3, sfx="n4", gain=FX_NOTE)
        rows4 = table_row(4)
        self.go(w("Four"), FadeIn(VGroup(rows4[0], rows4[1]), shift=RIGHT * 0.3), FadeOut(g3), rt=0.25, sfx="click",
                gain=-6)
        S4, g4 = build_rule(4, self.now, rt=0.8)
        self.go(w("plastic"), FadeIn(rows4[3], shift=UP * 0.1), rt=0.3, sfx="shimmer", gain=-6)
        self.go(w("1.3247."), FadeIn(rows4[2], scale=1.5), FadeIn(mark(4)), rt=0.3, sfx="n5", gain=FX_NOTE)
        nu = Actor(self, "stand", S4.nu(11), facing=-1, scale=0.46, add=False)
        nu.appear(self.now + 0.2, rt=0.3)
        nu.hop(self.now + 0.3, h=0.3, rt=0.35)
        nu.to(self.now + 0.3, "cheer", rt=0.3)
        # and it never stops: 5, 6, 100 back
        arrow1 = Arrow([gx + 0.4, gy(1.25), 0], [gx + 0.4, gy(1.02), 0], buff=0, stroke_color=VIOLET, stroke_width=4,
                       max_tip_length_to_length_ratio=0.3)
        self.go(w("never"), GrowArrow(arrow1), StrokePulse(g4, color=WHITE, factor=1.5), rt=0.4, sfx="rise", gain=-8)
        for k, word in [(5, "Five"), (6, "six"), (100, "hundred")]:
            r = table_row(k)
            self.go(w(word, after=290.0), FadeIn(r, shift=RIGHT * 0.3), FadeIn(mark(k)), rt=0.3,
                    sfx="n%d" % {5: 6, 6: 7, 100: 8}[k], gain=FX_NOTE)
            table[k] = r
        table[3], table[4] = rows3, rows4
        # every rule builds a new staircase, every staircase hides its own golden ratio
        minis, tags = VGroup(), VGroup()
        cells = [(-4.4, 1.0), (0.0, 1.0), (4.4, 1.0), (-4.4, -2.0), (0.0, -2.0), (4.4, -2.0)]
        for j, (cx, cy) in enumerate(cells):
            vals = rule_seq(j, 10)
            unit = 1.9 / vals[-1]
            S = Stairs(vals, cx - 1.6, cy - 1.0, 0.32, unit)
            m = S.all()
            minis.add(m)
            tags.add(VGroup(H(f"copy {j} back", 24, CHALK).move_to([cx, cy + 1.35, 0])))
        badges_ = VGroup(*[chip(BASES[j], VIOLET, 30).move_to([cells[j][0] - 0.95, cells[j][1] + 0.5, 0])
                           for j in range(6)])
        allold = [m for m in self.mobjects if m is not self.anchor and not isinstance(m, ValueTracker)]
        for m in allold:
            for sm in m.get_family():
                sm.clear_updaters()
        self.go(w("Every"), *[FadeOut(m) for m in allold], rt=0.3)
        self.go(self.now, LaggedStart(*[LaggedStart(*[GrowFromEdge(s_, DOWN) for s_ in m], lag_ratio=0.1)
                                        for m in minis], lag_ratio=0.12), FadeIn(tags), rt=1.0, sfx="riffle", gain=-4)
        for j in range(6):
            self.go(w("hides") - 0.35 + 0.27 * j, FadeIn(badges_[j], scale=0.4), rt=0.2, sfx="n%d" % (j + 1),
                    gain=FX_NOTE)
        # every giant sum collapses into one simple subtraction
        rows = VGroup()
        for i in range(3):
            g = VGroup(badge(i, 0.28, 34), H(SUMS[i], 40, CHALK)).arrange(RIGHT, buff=0.22)
            rows.add(g)
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0.0, 0.3, 0])
        self.go(w("and", after=299.5), FadeOut(minis), FadeOut(tags), FadeOut(badges_), FadeIn(rows), rt=0.35)
        subs = []
        for i, word in enumerate(["giant", "sum", "collapses"]):
            g = rows[i]
            tb = VGroup(H(TOPS[i], 40, GREEN), H("−", 40, GOLD), H("1", 40, CORAL)).arrange(RIGHT, buff=0.18)
            tb.move_to(g[1], aligned_edge=LEFT)
            subs.append(tb)
            self.go(w(word, after=300.0), g[1].animate.stretch(0.05, 0, about_edge=LEFT).set_opacity(0),
                    FadeIn(tb, scale=0.4), rt=0.22, sfx="pop", gain=-4 - i)
            self.remove(g[1])
        self.go(w("simple"), *[s_[1].animate.scale(1.5) for s_ in subs], rt=0.3, sfx="sparkle", gain=-4)
        # where you finish, minus where you start
        F = Stairs([1, 2, 4, 8, 16, 32], -6.3, base, 0.78, 0.105)
        fin = F.all()
        fl2 = floor(base)
        allold = [m for m in self.mobjects if m is not self.anchor and not isinstance(m, ValueTracker)]
        self.go(w("subtraction:", after=302.0), *[FadeOut(m) for m in allold], FadeIn(fl2),
                LaggedStart(*[GrowFromEdge(s_, DOWN) for s_ in fin], lag_ratio=0.08), rt=0.35, sfx="whoosh", gain=-6)
        nu = Actor(self, "stand", F.nu(0), facing=1, scale=0.5, add=False)
        nu.appear(self.now, rt=0.15)
        topf = tint(F.x(5), base, F.w, F.h(5), GREEN)
        botf = tint(F.x(0), base, F.w, F.h(0), CORAL)
        big = VGroup(H("finish", 64, GREEN), H("−", 64), H("start", 64, CORAL)).arrange(RIGHT, buff=0.25)
        big.move_to([-3.2, 1.6, 0])
        for i in range(1, 6):
            nu.jump(self.now + 0.02, F.nu(i), rt=0.12, sfx="k%d" % i, gain=FX_TICK - 2, h=0.25)
        self.go(self.now, FadeIn(topf), FadeIn(big[0], shift=DOWN * 0.2), rt=0.3, sfx="bell3", gain=-4)
        self.go(w("minus", after=304.5), FadeIn(big[1], scale=1.5), rt=0.25)
        stag = VGroup(tracked("start", 14, CORAL), Arrow(UP * 0.35, ORIGIN, buff=0, stroke_color=CORAL, stroke_width=3,
                      max_tip_length_to_length_ratio=0.35)).arrange(DOWN, buff=0.05)
        stag.next_to(F.top(0), UP, buff=0.08)
        self.go(w("start.", after=305.0), FadeIn(botf), FadeIn(big[2], shift=DOWN * 0.2), FadeIn(stag, shift=DOWN * 0.15),
                rt=0.3, sfx="bell1", gain=-4)
        nu.to(self.now + 0.05, "cheer", rt=0.3)
        # silent end-screen tail: keep the last picture alive, right half free for end-screen elements
        t = self.now + 0.6
        k = 0
        while t < self.END - 1.0:
            pose = ["present", "cheer", "point", "cheer"][k % 4]
            nu.to(t, pose, StrokePulse(VGroup(topf, botf), color=WHITE, factor=1.6), rt=0.45)
            t += 1.5
            k += 1
        self.finish()
