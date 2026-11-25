"""The is-10-even film, seven narration-locked chapters. Nu (chalk) is us; Tri (copper) counts with three digits."""
from manim import *
import numpy as np

from film import *
from actors import Actor, Machine, ball, grid_spots, pair_spots, pair_ring

FY = FLOOR_Y   # -2.2


def stage(scene, cone_x=0.0, spread=4.6, strength=0.08, seed=4):
    floor = stage_floor(FY)
    cone = light_cone(top=np.array([cone_x, 4.3, 0]), floor_y=FY, spread=spread, strength=strength)
    motes = dust(40, seed=seed, box=(-7, 7, -2, 3.6))
    return floor, cone, motes


def drop_ball(scene, t, at, color=GOLD, h=1.2, rt=0.3, sfx="t2", gain=FX_TICK):
    b = ball(at, color)
    scene.go(t, FadeIn(b, shift=DOWN * h), rt=rt, rate_func=rate_functions.ease_in_quad, sfx=sfx, gain=gain)
    return b


def roll(old, new):
    """A digit window rolls: the old digit leaves upward, the new one arrives from below."""
    anims = [FadeIn(new, shift=UP * 0.35)]
    if old is not None:
        anims.append(FadeOut(old, shift=UP * 0.35))
    return anims


# =====================================================================================
class S01Hook(Film):
    def construct(self):
        floor, cone, motes = stage(self, cone_x=0.6)
        self.add(floor, cone, motes)
        ten = VGroup(H("1", 230), H("0", 230)).arrange(RIGHT, buff=0.05).move_to([0.6, 1.0, 0])
        nu = Actor(self, "stand", [-5.0, FY, 0], facing=1)
        self.remove(nu.fig)
        self.go(0.0, FadeIn(ten, scale=0.92), FadeIn(nu.fig), rt=0.5)
        even_q = H("even?", 56, GOLD).next_to(ten, DOWN, buff=0.35)
        self.go(self.w("an even number"), FadeIn(even_q, shift=UP * 0.15), rt=0.4, sfx="n2", gain=FX_NOTE)

        # Of course it is ... every whole number ending in zero is even.
        nu.to(self.w("Of course it is"), "present", rt=0.4)
        yes = H("even", 56, GREEN).move_to(even_q)
        self.go(self.now, ReplacementTransform(even_q, yes), rt=0.35, sfx="bell2", gain=FX_KEY - 2)
        tens = VGroup(*[H(s, 40, CHALK) for s in ("20", "30", "40", "50", "60", "70")]).arrange(RIGHT, buff=0.75)
        tens.move_to([0.9, -1.35, 0])
        ticks = VGroup(*[H("even", 24, GREEN).next_to(m, DOWN, buff=0.08) for m in tens])
        self.go(self.w("every whole number ending in zero"), LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in tens],
                                                                     lag_ratio=0.25), rt=1.4, sfx="riffle", gain=FX_TICK)
        self.go(self.w("is even", after=self.w("ending in zero")), FadeIn(ticks), rt=0.4)

        # But what if I told you that I could write ten, divide it into two groups, and still have one left over?
        t = self.w("But what if I told you")
        self.go(t, FadeOut(tens), FadeOut(ticks), FadeOut(yes), rt=0.4)
        nu.walk(self.w("I could write ten"), [-3.4, FY, 0], end_pose="point")
        bins = VGroup()
        for x in (0.0, 1.7):
            cup = VMobject(stroke_color=CHALK, stroke_width=4).set_points_as_corners(
                [[x - 0.55, FY + 0.95, 0], [x - 0.45, FY + 0.02, 0], [x + 0.45, FY + 0.02, 0], [x + 0.55, FY + 0.95, 0]])
            bins.add(cup)
        self.go(self.w("divide it into two groups"), Create(bins), rt=0.6, sfx="swish", gain=FX_MOVE)
        b1 = drop_ball(self, self.w("two groups") + 0.4, [0.0, FY + 0.2, 0])
        b2 = drop_ball(self, self.now + 0.05, [1.7, FY + 0.2, 0])
        left = ball([3.4, FY + 0.17, 0], PINK)
        self.go(self.w("one left over"), FadeIn(left, shift=DOWN * 1.2), rt=0.35, rate_func=rate_functions.ease_in_quad,
                sfx="thud", gain=FX_BREAK)
        tag = H("left over", 30, PINK).next_to(left, UP, buff=0.3)
        nu.to(self.now, "shock", FadeIn(tag), rt=0.35)

        # And I wouldn't be breaking a single rule of mathematics.
        rule = H("no rules broken", 40, GREEN).move_to([0.9, -0.55, 0])
        nu.to(self.w("And I wouldn't be breaking"), "shrug", rt=0.4)
        self.go(self.w("a single rule"), FadeIn(rule), rt=0.4, sfx="t3", gain=FX_TICK)

        # The problem lies in something we've been taking for granted since we learned how to count.
        t = self.w("The problem lies")
        self.go(t, FadeOut(VGroup(bins, b1, b2, left, tag, rule)), rt=0.45)
        a = H("10", 60, CHALK)
        cap = tracked("EVEN?", 10, DIM).next_to(a, DOWN, buff=0.1, aligned_edge=LEFT)
        VGroup(a, cap).move_to(ANCHOR_AT)
        count = H("1,  2,  3,  4,  5, …", 44, DIM).move_to([0.9, -0.3, 0])
        nu.to(self.w("taking for granted"), "think", Transform(ten, a), FadeIn(cap), rt=0.8, sfx="whoosh", gain=FX_MOVE)
        self.go(self.w("since we learned"), FadeIn(count, lag_ratio=0.3), rt=0.4)
        self.clear_out(self.END - 0.7, keep=[ten, cap, floor], rt=0.45)
        self.finish()


# =====================================================================================
class S02Pairs(Film):
    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=0.3)
        self.add(floor)
        t = self.w("Why do we believe ten is even")
        title = H("why is 10 even?", 44, CHALK).move_to([0.9, 3.15, 0])
        self.go(t, FadeIn(cone), FadeIn(motes), Write(title), rt=0.7)
        nu = Actor(self, "stand", [-5.6, FY, 0], facing=1)
        self.remove(nu.fig)
        self.go(self.now, FadeIn(nu.fig), rt=0.3)

        # Imagine you have ten balls.
        spots = grid_spots(10, [0.6, FY + 0.75, 0], cols=5, dx=0.55, dy=0.5)
        balls = []
        t = self.w("Imagine you have ten balls")
        for k, p in enumerate(spots):
            b = ball(p)
            balls.append(b)
            self.go(t + 0.12 * k, FadeIn(b, shift=DOWN * 1.0), rt=0.12, rate_func=rate_functions.ease_in_quad,
                    sfx="t1" if k % 2 == 0 else None, gain=FX_TICK - 3)
        B = VGroup(*balls)
        # You arrange them into pairs.
        nu.walk(self.w("You arrange them"), [-2.6, FY, 0], end_pose="lean_in", speed=3.0)
        ps = pair_spots(10, [0.6, FY + 0.75, 0], dx=0.75, dy=0.5)
        self.go(self.w("into pairs"), *[b.animate.move_to(p) for b, p in zip(balls, ps)], rt=0.8, sfx="swish", gain=FX_MOVE)
        rings = VGroup(*[pair_ring(ps[2 * j], ps[2 * j + 1]) for j in range(5)])
        self.go(self.now, LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3), rt=0.9, sfx="n1", gain=FX_NOTE)
        # Nothing is left over. That's why ten is even.
        nothing = H("nothing left over", 34, DIM).move_to([0.6, FY - 0.45, 0])
        nu.to(self.w("Nothing is left over"), "present", FadeIn(nothing), rt=0.35)
        even = H("even", 64, GREEN).move_to([0.6, 0.35, 0])
        five = H("5 pairs", 34, GREEN).next_to(even, DOWN, buff=0.12)
        self.go(self.w("That's why ten is even"), FadeIn(five), rt=0.3)
        nu.to(self.w("is even", after=self.w("That's why")), "cheer", FadeIn(even, scale=0.85), rt=0.35, sfx="bell1",
              gain=FX_KEY)

        # But look carefully at the symbol we use to represent this quantity: a one followed by a zero.
        t = self.w("But look carefully")
        self.go(t, FadeOut(even), FadeOut(five), FadeOut(nothing), B.animate.set_opacity(0.3), rings.animate.set_opacity(0.25),
                rt=0.5)
        one, zero = H("1", 170), H("0", 170)
        sym = VGroup(one, zero).arrange(RIGHT, buff=0.05).move_to([0.6, 0.95, 0])
        nu.to(self.w("at the symbol"), "point", FadeIn(sym, scale=0.9), rt=0.5, sfx="chime", gain=FX_KEY - 3)
        self.go(self.w("a one followed"), one.animate.set_color(TEAL), pulse(one, 1.15), rt=0.5, sfx="n3", gain=FX_NOTE)
        self.go(self.w("by a zero"), zero.animate.set_color(GOLD), pulse(zero, 1.15), rt=0.5, sfx="n5", gain=FX_NOTE)

        # Why do we write a one followed by a zero? Why don't we have a separate digit for ten?
        nu.to(self.w("Why do we write"), "think", rt=0.4)
        self.go(self.w("a one followed", after=self.w("Why do we write")), pulse(sym, 1.08), rt=0.5)
        slot = DashedVMobject(RoundedRectangle(width=1.1, height=1.5, corner_radius=0.12, stroke_color=GOLD,
                                               stroke_width=3), num_dashes=30).next_to(sym, RIGHT, buff=0.9)
        q = H("?", 96, GOLD).move_to(slot)
        one_sym = H("one digit for ten?", 30, GOLD).next_to(slot, DOWN, buff=0.15)
        nu.to(self.w("a separate digit"), "shrug", Create(slot), FadeIn(q), rt=0.45, sfx="t3", gain=FX_TICK)
        self.go(self.w("for ten", after=self.w("a separate digit")), FadeIn(one_sym), rt=0.3)
        self.end_chapter(keep=[floor])


# =====================================================================================
class S03Count(Film):
    """Our counting machine: Nu presses, the ones window counts 0..9, a ball drops each time; at nine the
    window resets and a new place opens: 10."""

    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=-0.6, spread=4.0)
        self.add(floor)
        m = Machine([-0.6, FY + 0.7 + 0.75 + 0.08, 0], places=2, button_side=LEFT)
        nu = Actor(self, "stand", [m.btn.get_x() - 0.75, FY, 0], facing=1)
        self.remove(nu.fig)
        strip = VGroup(*[H(str(d), 52, DIM) for d in range(10)]).arrange(RIGHT, buff=0.42).move_to([0.6, 2.95, 0])
        t = self.w("We have only ten digits")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(m, shift=UP * 0.2), FadeIn(nu.fig), rt=0.6, sfx="swish",
                gain=FX_MOVE)
        self.go(self.w("ten digits"), FadeIn(strip, lag_ratio=0.1), rt=0.6)
        tens_win = m.wins[0]
        self.go(self.now, tens_win.animate.set_opacity(0.15), rt=0.3)

        tray = [np.array([2.3, FY + 0.2, 0]) + RIGHT * 0.44 * (k % 5) + UP * 0.42 * (k // 5) for k in range(10)]
        chute = m.body.get_bottom() + RIGHT * 0.55
        words = ["Zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
        cur = None
        balls = []
        after = self.w("number system")
        for d, wd in enumerate(words):
            tk = self.w(wd, after=after)
            after = tk + 0.05
            new = m.digit(1, str(d), GOLD if d == 9 else CHALK)
            anims = roll(cur, new) + [strip[d].animate.set_color(GOLD)]
            if d > 0:
                anims.append(strip[d - 1].animate.set_color(CHALK))
            nu.to(tk - 0.08, "point", *anims, rt=0.15, sfx=f"k{1 + d % 5}", gain=FX_TICK)
            cur = new
            if d > 0:
                b = ball(tray[d - 1])
                balls.append(b)
                self.go(self.now, FadeIn(b, shift=DOWN * 0.6), rt=0.1, rate_func=rate_functions.ease_in_quad)
            nu.to(self.now, "stand", rt=0.1)

        # We run out of single digits and create another place.
        t = self.w("We run out of single digits")
        self.go(self.w("run out", after=t - 0.1), StrokePulse(m.wins[1], PINK, factor=3), pulse(cur, 1.15), rt=0.6,
                sfx="thud", gain=FX_BREAK)
        nu.to(self.now, "shrug", rt=0.35)
        self.go(self.w("create another place"), tens_win.animate.set_opacity(1).set_stroke(TEAL, 4), rt=0.6,
                sfx="shimmer", gain=FX_MOVE - 2)
        place = H("new place", 26, TEAL).next_to(tens_win, UP, buff=0.75)
        self.go(self.now, FadeIn(place), rt=0.3)

        # When we reach nine, we run out ... reset the first position to zero, put a one in the next position.
        self.go(self.w("When we reach nine"), pulse(cur, 1.2), rt=0.5)
        nu.to(self.w("So we reset"), "point", rt=0.3)
        z = m.digit(1, "0", CHALK)
        self.go(self.w("to zero", after=self.w("So we reset")), *roll(cur, z), rt=0.35, sfx="swish", gain=FX_MOVE)
        cur = z
        one = m.digit(0, "1", TEAL)
        self.go(self.w("put a one"), *roll(None, one), rt=0.35, sfx="n4", gain=FX_NOTE)
        b = ball(tray[9])
        balls.append(b)
        self.go(self.now, FadeIn(b, shift=DOWN * 0.6), rt=0.18, sfx="t2", gain=FX_TICK)
        nu.to(self.now, "stand", rt=0.2)
        # That's how we get one zero.
        n10 = H("10 balls", 30, GOLD).next_to(VGroup(*balls), UP, buff=0.2)
        nu.to(self.w("That's how we get"), "cheer", rt=0.35)
        self.go(self.w("one zero", after=self.w("That's how")), pulse(VGroup(one, cur), 1.15), FadeIn(n10), rt=0.6,
                sfx="bell2", gain=FX_KEY)
        self.end_chapter(keep=[floor])


# =====================================================================================
class S04Three(Film):
    """Tri's civilisation has only 0, 1, 2: Tri's counter rolls over after two, so three balls read 10."""

    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=1.6, spread=4.0, seed=8)
        self.add(floor)
        nu = Actor(self, "stand", [-5.6, FY, 0], facing=1)
        self.remove(nu.fig)
        strip = VGroup(*[H(str(d), 52, CHALK) for d in range(10)]).arrange(RIGHT, buff=0.42).move_to([0.6, 2.95, 0])
        t = self.w("But nobody in mathematics")
        self.go(t, FadeIn(nu.fig), FadeIn(strip), rt=0.5)
        nu.to(self.w("exactly ten digits"), "shrug", pulse(strip, 1.06), rt=0.45)
        # What if we had only three?
        three = VGroup(*[strip[d].copy().set_color(COPPER) for d in range(3)])
        target = VGroup(*[H(str(d), 64, COPPER) for d in range(3)]).arrange(RIGHT, buff=0.6).move_to([0.6, 2.95, 0])
        self.go(self.w("only three"), FadeOut(strip[3:]), *[Transform(strip[d], target[d]) for d in range(3)], rt=0.7,
                sfx="whoosh", gain=FX_MOVE)
        nu.to(self.now, "think", rt=0.35)

        # Imagine a civilization that uses only these three digits: zero, one, and two.
        m = Machine([1.6, FY + 0.7 + 0.75 + 0.08, 0], places=2, button_side=RIGHT, color=COPPER)
        tri = Actor(self, "walk_a", [6.8, FY, 0], facing=-1, color=COPPER, add=False)
        t = self.w("Imagine a civilization")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(m, shift=UP * 0.2), rt=0.6)
        self.add(tri.fig)
        tri.walk(self.now, [m.btn.get_x() + 0.75, FY, 0], end_pose="stand", speed=2.6)
        tri.to(self.now, "stand", rt=0.1, facing=-1)
        civ = H("a civilisation with 3 digits", 28, COPPER).next_to(target, DOWN, buff=0.25)
        self.go(self.w("uses only these three"), FadeIn(civ), rt=0.4)
        for d, wd in enumerate(["zero", "one", "and two"]):
            self.go(self.w(wd, after=self.w("three digits")), pulse(strip[d], 1.3), rt=0.35, sfx=f"n{d + 1}", gain=FX_NOTE)
        m.wins[0].set_opacity(0.15)

        tray = [np.array([-2.2, FY + 0.2, 0]) + RIGHT * 0.5 * k for k in range(3)]
        cur = None
        balls = []
        # Watch what happens when they start counting.
        nu.to(self.w("Watch what happens"), "lean_in", rt=0.4)
        for d, (wd, aft) in enumerate([("happens", None), ("counting", None), ("two", "When they reach")]):
            tk = self.w(wd, after=self.w(aft) if aft else self.w("Watch what happens"))
            new = m.digit(1, str(d), COPPER if d == 2 else CHALK)
            tri.to(tk - 0.05, "point", *roll(cur, new), rt=0.2, sfx=f"k{d + 2}", gain=FX_TICK)
            cur = new
            if d > 0:
                b = ball(tray[d - 1])
                balls.append(b)
                self.go(self.now, FadeIn(b, shift=DOWN * 0.6), rt=0.16, rate_func=rate_functions.ease_in_quad)
            tri.to(self.now, "stand", rt=0.12, facing=-1)
        # they have already run out of single digits.
        self.go(self.w("already run out"), StrokePulse(m.wins[1], PINK, factor=3), pulse(cur, 1.15), rt=0.6, sfx="thud",
                gain=FX_BREAK)
        tri.to(self.now, "shrug", rt=0.35)
        # So they do exactly what we do after nine.
        nu.to(self.w("So they do exactly"), "point", rt=0.4)
        self.go(self.w("after nine"), m.wins[0].animate.set_opacity(1).set_stroke(COPPER, 4), rt=0.5, sfx="shimmer",
                gain=FX_MOVE - 2)
        # They reset the first position to zero and put a one in the next position.
        tri.to(self.w("They reset"), "point", rt=0.3)
        z = m.digit(1, "0", CHALK)
        self.go(self.w("to zero", after=self.w("They reset")), *roll(cur, z), rt=0.35, sfx="swish", gain=FX_MOVE)
        cur = z
        one = m.digit(0, "1", COPPER)
        self.go(self.w("put a one", after=self.w("They reset")), *roll(None, one), rt=0.35, sfx="n4", gain=FX_NOTE)
        b = ball(tray[2])
        balls.append(b)
        self.go(self.now, FadeIn(b, shift=DOWN * 0.6), rt=0.18, sfx="t2", gain=FX_TICK)
        tri.to(self.now, "stand", rt=0.2, facing=-1)
        # And suddenly, three objects are represented by the symbol one zero.
        n3 = H("3 balls", 32, GOLD).next_to(VGroup(*balls), UP, buff=0.25)
        self.go(self.w("three objects"), pulse(VGroup(*balls), 1.2), FadeIn(n3), rt=0.6, sfx="n2", gain=FX_NOTE)
        self.go(self.w("one zero", after=self.w("three objects")), pulse(VGroup(one, cur), 1.2), rt=0.6, sfx="bell3",
                gain=FX_KEY)
        nu.to(self.now, "shock", rt=0.35)
        # This number system is called ternary, or base three.
        name = H("ternary  ·  base 3", 40, COPPER).next_to(m, DOWN, buff=0.15)
        name.set_y(FY - 0.5)
        tri.to(self.w("This number system"), "present", rt=0.4)
        self.go(self.w("ternary"), Write(name), rt=0.8, sfx="chime", gain=FX_KEY - 3)
        self.end_chapter(keep=[floor])


# =====================================================================================
class S05Reveal(Film):
    """The same symbol 10 on both sides: ten balls pair up, three balls leave one over."""

    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=0.0, spread=6.0, seed=2)
        self.add(floor)
        div = DashedLine([0, 2.7, 0], [0, FY, 0], color=DIM, stroke_width=2, dash_length=0.12)
        L, R = -3.3, 3.3
        symL = H("10", 120, CHALK).move_to([L, 1.75, 0])
        symR = H("10", 120, COPPER).move_to([R, 1.75, 0])
        tagL = H("our way", 28, DIM).next_to(symL, UP, buff=0.1)
        tagR = H("their way", 28, DIM).next_to(symR, UP, buff=0.1)
        nu = Actor(self, "stand", [-6.4, FY, 0], facing=1, scale=0.62)
        tri = Actor(self, "stand", [6.4, FY, 0], facing=-1, scale=0.62, color=COPPER)
        self.remove(nu.fig, tri.fig)
        t = self.w("Now let's take the number")
        self.go(t, FadeIn(cone), FadeIn(motes), Create(div), FadeIn(nu.fig), FadeIn(tri.fig), rt=0.6)
        self.go(self.w("one zero", after=t), FadeIn(symL, scale=0.9), FadeIn(symR, scale=0.9), FadeIn(tagL), FadeIn(tagR),
                rt=0.5, sfx="chime", gain=FX_KEY - 3)
        cL = [L, FY + 0.75, 0]
        cR = [R, FY + 0.75, 0]
        bl = [ball(p) for p in grid_spots(10, cL, cols=5, dx=0.5, dy=0.5)]
        br = [ball(p) for p in grid_spots(3, cR, cols=3, dx=0.5, dy=0.5)]
        self.go(self.w("in both number systems"), *[FadeIn(b, shift=DOWN * 0.8) for b in bl + br], rt=0.5,
                rate_func=rate_functions.ease_in_quad, sfx="riffle", gain=FX_TICK)
        # and arrange the objects into pairs.
        pl = pair_spots(10, cL, dx=0.62, dy=0.5)
        pr = pair_spots(3, cR, dx=0.62, dy=0.5)
        self.go(self.w("arrange the objects"), *[b.animate.move_to(p) for b, p in zip(bl, pl)],
                *[b.animate.move_to(p) for b, p in zip(br, pr)], rt=0.9, sfx="swish", gain=FX_MOVE)
        # In our number system, we get five complete pairs.
        ringsL = VGroup(*[pair_ring(pl[2 * j], pl[2 * j + 1]) for j in range(5)])
        nu.to(self.w("In our number system"), "point", rt=0.35)
        self.go(self.w("five complete pairs"), LaggedStart(*[Create(r) for r in ringsL], lag_ratio=0.25), rt=0.8,
                sfx="n1", gain=FX_NOTE)
        nu.to(self.now, "cheer", rt=0.35)
        # But in the other number system, we get one pair and one leftover object.
        tri.to(self.w("But in the other"), "point", rt=0.35)
        ringR = pair_ring(pr[0], pr[1])
        self.go(self.w("one pair"), Create(ringR), rt=0.4, sfx="n3", gain=FX_NOTE)
        lo = ball(pr[2], PINK)
        self.go(self.w("leftover"), Transform(br[2], lo), pulse(br[2], 1.3), rt=0.45, sfx="thud", gain=FX_BREAK)
        tri.to(self.now, "shock", rt=0.35)
        # The same written symbol. Two different quantities. Two different answers.
        self.go(self.w("The same written symbol"), pulse(symL, 1.1), pulse(symR, 1.1), rt=0.7, sfx="t3", gain=FX_TICK)
        qL = H("ten", 36, GOLD).move_to([L, FY - 0.45, 0])
        qR = H("three", 36, GOLD).move_to([R, FY - 0.45, 0])
        self.go(self.w("Two different quantities"), FadeIn(qL), FadeIn(qR), rt=0.4)
        aL = H("even", 52, GREEN).move_to([L, 0.55, 0])
        aR = H("odd", 52, PINK).move_to([R, 0.55, 0])
        self.go(self.w("Two different answers"), FadeIn(aL, scale=0.85), FadeIn(aR, scale=0.85), rt=0.45, sfx="bell1",
                gain=FX_KEY)
        # One zero in base ten is even. One zero in base three is odd.
        bL = H("base 10", 30, CHALK).next_to(symL, RIGHT, buff=0.3).shift(DOWN * 0.35)
        bR = H("base 3", 30, COPPER).next_to(symR, RIGHT, buff=0.3).shift(DOWN * 0.35)
        self.go(self.w("in base ten is even"), FadeIn(bL), pulse(aL, 1.15), rt=0.5)
        self.go(self.w("in base three is odd"), FadeIn(bR), pulse(aR, 1.15), rt=0.5)
        self.end_chapter(keep=[floor])


# =====================================================================================
BASES = [2, 3, 4, 5, 6, 7, 10, 11]
COL_X = [-4.25 + 1.42 * i for i in range(8)]
NAME = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 10: "ten", 11: "eleven"}


def column(n, x, r=0.12):
    g = VGroup()
    for k in range(n):
        row, side = divmod(k, 2)
        odd_last = (n % 2 == 1 and k == n - 1)
        px = x if odd_last else x + (side - 0.5) * 0.3
        g.add(ball([px, FY + 0.16 + row * 0.3, 0], PINK if odd_last else GOLD, r=r))
    return g


class S06Bases(Film):
    """Nu walks along eight stacks: the symbol 10 in base 2..11 is always the base itself."""

    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=0.6, spread=7.5, strength=0.06, seed=6)
        self.add(floor)
        t = self.w("Another mystery")
        title = line(H("does ending in", 40, CHALK), H("0", 44, GOLD), H("always mean even?", 40, CHALK)).move_to([0.9, 3.15, 0])
        nu = Actor(self, "stand", [-6.3, FY, 0], facing=1, scale=0.5)
        self.remove(nu.fig)
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), rt=0.5)
        self.go(self.w("Does ending in zero"), Write(title), rt=0.9)
        nu.to(self.now, "think", rt=0.3)
        tens = VGroup(*[H("10", 44, CHALK).move_to([x, 1.0, 0]) for x in COL_X])
        self.go(self.w("Let's examine"), LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in tens], lag_ratio=0.12),
                rt=1.0, sfx="riffle", gain=FX_TICK)

        cols, vals, labs, verdict = [], [], [], []
        for i, b in enumerate(BASES):
            x = COL_X[i]
            tb = self.w(f"In base {NAME[b]}")
            lab = H(f"base {b}", 26, DIM).move_to([x, FY - 0.35, 0])
            gap_x = x - 0.71
            nu.walk(tb - 0.15, [gap_x, FY, 0], end_pose="point", speed=4.5, rt=0.45, sfx=False)
            self.go(self.now, FadeIn(lab), rt=0.2)
            # "... means b" / "b."
            tv = self.w(NAME[b], after=self.w(f"In base {NAME[b]}", end=True) + 0.05)
            col = column(b, x)
            v = H(f"= {b}", 34, GOLD).move_to([x, 0.5, 0])
            self.go(tv, LaggedStart(*[FadeIn(bb, shift=DOWN * 0.5) for bb in col], lag_ratio=0.12), FadeIn(v), rt=0.5,
                    sfx=f"n{1 + i % 5}", gain=FX_NOTE)
            ev = b % 2 == 0
            vd = H("even" if ev else "odd", 30, GREEN if ev else PINK).move_to([x, 0.05, 0])
            self.go(self.w("Even." if ev else "Odd.", after=tv), FadeIn(vd, scale=0.8), rt=0.3,
                    sfx="t3" if ev else "thud", gain=FX_TICK if ev else FX_BREAK - 3)
            cols.append(col)
            vals.append(v)
            labs.append(lab)
            verdict.append(vd)
        nu.walk(self.now + 0.2, [6.6, FY, 0], end_pose="stand", speed=4.0, sfx=False)

        # Notice something? The symbol one zero always represents the base itself.
        nu.to(self.w("Notice something"), "think", rt=0.35, facing=-1)
        self.go(self.w("always represents"), *[pulse(m, 1.15) for m in tens], rt=0.6)
        self.go(self.w("the base itself"), *[l.animate.set_color(GOLD) for l in labs], *[pulse(v, 1.2) for v in vals],
                rt=0.6, sfx="chime", gain=FX_KEY - 2)
        rule = line(H("10", 40, CHALK), H("= the base", 40, GOLD)).move_to([0.9, 2.45, 0])
        self.go(self.now, FadeIn(rule), rt=0.35)
        # So whenever the base is odd, the symbol one zero represents an odd number.
        odd = [i for i, b in enumerate(BASES) if b % 2]
        self.go(self.w("whenever the base is odd"), *[labs[i].animate.set_color(PINK) for i in odd], rt=0.5)
        self.go(self.w("an odd number"), *[pulse(VGroup(cols[i][-1], verdict[i]), 1.3) for i in odd], rt=0.6, sfx="n2",
                gain=FX_NOTE)
        # Even the divisibility rules we memorized in school depend on the number system in which we're working.
        t = self.w("Even the divisibility rules")
        self.go(t, FadeOut(title), FadeOut(rule), rt=0.4)
        school = H("“ends in 0, 2, 4, 6, 8 → even”", 40, CHALK).move_to([0.9, 3.1, 0])
        self.go(self.now, FadeIn(school), rt=0.4)
        only = H("only true in even bases", 34, PINK).next_to(school, DOWN, buff=0.15)
        nu.to(self.w("depend on the number system"), "shrug", FadeIn(only), rt=0.4, sfx="thud", gain=FX_BREAK)
        self.end_chapter(keep=[floor])


# =====================================================================================
class S07Payoff(Film):
    """Ten balls stay five pairs; only the symbol changes: 1010, 101, 20, 10 all write ten."""

    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=-2.4, spread=4.0, seed=11)
        self.add(floor)
        nu = Actor(self, "stand", [-6.2, FY, 0], facing=1)
        self.remove(nu.fig)
        C = np.array([-2.4, FY + 0.75, 0])
        bl = [ball(p) for p in grid_spots(10, C, cols=5, dx=0.5, dy=0.5)]
        t = self.w("Now, does this mean")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), *[FadeIn(b, shift=DOWN * 0.6) for b in bl], rt=0.6,
                sfx="riffle", gain=FX_TICK)
        q = H("can ten become odd?", 40, PINK).move_to([-2.4, 0.6, 0])
        nu.to(self.w("the actual number ten"), "think", FadeIn(q), rt=0.4)
        # No. Ten objects will always form five complete pairs.
        nu.to(self.w("No."), "point", FadeOut(q), rt=0.35, sfx="t3", gain=FX_TICK)
        ps = pair_spots(10, C, dx=0.62, dy=0.5)
        self.go(self.w("Ten objects will always"), *[b.animate.move_to(p) for b, p in zip(bl, ps)], rt=0.8, sfx="swish",
                gain=FX_MOVE)
        rings = VGroup(*[pair_ring(ps[2 * j], ps[2 * j + 1]) for j in range(5)])
        self.go(self.w("five complete pairs"), LaggedStart(*[Create(r) for r in rings], lag_ratio=0.25), rt=0.8, sfx="n1",
                gain=FX_NOTE)
        ev = H("always even", 40, GREEN).move_to([-2.4, 0.6, 0])
        nu.to(self.now, "cheer", FadeIn(ev), rt=0.35, sfx="bell2", gain=FX_KEY - 2)

        # What changed was the meaning of the symbol we used to represent a quantity.
        qt = H("quantity", 34, GOLD).move_to([-2.4, FY - 0.45, 0])
        self.go(self.w("What changed"), FadeOut(ev), FadeIn(qt), rt=0.4)
        sym = H("symbol", 34, TEAL).move_to([3.4, 2.75, 0])
        self.go(self.w("the meaning of the symbol"), FadeIn(sym), rt=0.4, sfx="t2", gain=FX_TICK)
        nu.to(self.w("And that reveals"), "present", rt=0.4)

        # Numbers and the symbols we use to write them are two different things.
        rows = [("1010", "base 2", "0"), ("101", "base 3", "1"), ("20", "base 5", "0"), ("10", "base 10", "0")]
        R = VGroup()
        for k, (s, b, last) in enumerate(rows):
            r = line(H(s, 56, CHALK), H(b, 28, DIM), buff=0.35)
            r.move_to([3.4, 1.75 - 0.95 * k, 0])
            r[0].align_to(np.array([2.2, 0, 0]), LEFT)
            r[1].next_to(r[0], RIGHT, buff=0.35)
            R.add(r)
        arrow = Arrow([-0.3, -0.6, 0], [1.9, 0.3, 0], color=DIM, stroke_width=3, buff=0.1, tip_length=0.2)
        t = self.w("Numbers and the symbols")
        self.go(t, GrowArrow(arrow), rt=0.5)
        for k in range(4):
            self.go(t + 0.6 + 0.55 * k, FadeIn(R[k], shift=LEFT * 0.2), rt=0.35, sfx=f"n{k + 2}", gain=FX_NOTE)
        same = H("all of these are ten", 30, GOLD).next_to(R, DOWN, buff=0.3)
        self.go(self.w("two different things"), FadeIn(same), rt=0.4)
        # The quantities remain the same.
        self.go(self.w("The quantities remain"), *[pulse(b, 1.25) for b in bl], rt=0.7, sfx="chime", gain=FX_KEY - 3)
        # But the patterns we see in their digits can completely change depending on how we count.
        lastd = []
        for k, (s, b, last) in enumerate(rows):
            g = R[k][0][-1]
            lastd.append(g.animate.set_color(PINK if last == "1" else GREEN))
        self.go(self.w("the patterns we see"), *lastd, rt=0.5)
        self.go(self.w("completely change"), pulse(R[1], 1.15), rt=0.6, sfx="t3", gain=FX_TICK)
        nu.to(self.w("how we count"), "shrug", rt=0.4)
        from chapter import LAST_WORD
        self.clear_out(LAST_WORD + 1.4, keep=[floor, nu.fig] + bl + list(rings), rt=0.6)
        self.add(nu.fig)
        self.finish()
