"""Chapters 1-3: the proof news, the prime staircase and Gauss's guess, Riemann's waves."""
from manim import *
import numpy as np
import mpmath as mp

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, Nu, tracked, serif, lower_third
from film import Film, H, StrokePulse, pulse, FX_KEY, FX_NOTE, FX_TICK, FX_MOVE, FX_BREAK
from stairs import CYAN, CORAL, VIOLET, fmt, ease, chip, stamp, tick, cross, strike
from actors import Actor
from timeline import o
from rh import (TEAL, ZEROS, PRIMES, DATA, Plot, glow_dot, crit_line, on_line, zero_dots, code_wall, card,
                note_page, MONO)

XS = np.array(DATA["xs"])
BASE = np.array(DATA["base"])
WAVES = np.array(DATA["waves"])


def heavy(s, size=60, color=CHALK):
    return Text(s, font="Montserrat", weight=HEAVY, font_size=size, color=color)


def roll(T, t0, t1, v0, v1, size, color, at, prefix="", suffix="", f=rate_functions.ease_out_cubic):
    """A number that rolls from v0 to v1 between film times t0 and t1."""
    return always_redraw(lambda: H(prefix + fmt(int(round(v0 + (v1 - v0) * ease(T.get_value(), t0, t1, f))))
                                   + suffix, size, color).move_to(at))


def drift_dots(T, n=26, seed=5, box=(-7.2, 7.2, -4.2, 4.2), color=CYAN, speed=0.12, op=0.35, t_in=None):
    """Faint glowing dots that drift upward forever (the hook's moving ground layer). Positions are a function of
    film time only, so the same set added in the next chapter continues exactly; t_in fades the set in over 0.8 s."""
    rng = np.random.default_rng(seed)
    xs, ys, rs = rng.uniform(*box[:2], n), rng.uniform(*box[2:], n), rng.uniform(0.02, 0.05, n)
    span = box[3] - box[2]

    def build():
        t = T.get_value()
        k = 1.0 if t_in is None else min(1.0, max(0.0, (t - t_in) / 0.8))
        g = VGroup()
        for x, y, r in zip(xs, ys, rs):
            yy = box[2] + (y - box[2] + speed * t * (r / 0.035)) % span
            g.add(Dot([x, yy, 0], radius=r, color=color).set_opacity(op * k))
        return g.set_z_index(-5)
    return always_redraw(build)


# ambient dot set per chapter (n, opacity); every other chapter uses AMB_DEFAULT
AMB = {"S01Hook": (26, 0.35), "S10Prize": (18, 0.22)}
AMB_DEFAULT = (14, 0.18)


def ambient(scene, T):
    """Add the chapter's drifting dots. 1080p QA (2026-12-07): a fresh set added at frame 0 popped in at every cut.
    Now a set identical to the previous chapter's is carried across the cut (kept by end_chapter), and a new set
    fades in."""
    from chapter import NAMES
    i = NAMES.index(type(scene).__name__)
    key = AMB.get(NAMES[i], AMB_DEFAULT)
    prev = AMB.get(NAMES[i - 1], AMB_DEFAULT) if i > 0 else None
    nxt = AMB.get(NAMES[i + 1], AMB_DEFAULT) if i + 1 < len(NAMES) else None
    m = drift_dots(T, n=key[0], op=key[1], t_in=None if prev in (None, key) else scene.START)
    scene.carry = m if nxt == key else None
    scene.add(m)
    return m


# ===================================================================== S01 the news, then the one sentence
class S01Hook(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        bg = ambient(self, T)

        def column(x, speed, seed):
            def build():
                t = T.get_value()
                g = VGroup(Line([x, -4.3, 0], [x, 4.3, 0], stroke_color=CHALK, stroke_width=2, stroke_opacity=0.35))
                for k in range(12):
                    y = -4.3 + ((k * 0.75 + 0.2 * np.sin(k * 2.1) + speed * t + seed) % 9.0)
                    g.add(glow_dot([x, y, 0], CYAN, 0.055).set_opacity(0.5))
                return g.set_z_index(-4)
            return always_redraw(build)
        cols = VGroup(column(-5.6, 0.9, 0.0), column(5.6, 0.9, 3.3))
        self.add(cols)

        # "Is the Riemann hypothesis solved?"  -- title on screen at frame 0, stamp slams on "solved?"
        title = VGroup(heavy("THE RIEMANN", 64), heavy("HYPOTHESIS", 64)).arrange(DOWN, buff=0.12).move_to([0, 1.4, 0])
        self.add(title[0])
        self.go(0.0, FadeIn(title[0], shift=DOWN * 0.3), rt=0.25, sfx="whoosh", gain=-5)
        self.go(w("hypothesis"), FadeIn(title[1], shift=UP * 0.3), rt=0.3)
        st = stamp("SOLVED?", GOLD, 54, angle=0.1).move_to([2.9, -0.35, 0])
        self.go(w("solved?"), FadeIn(st, scale=2.2), rt=0.22, sfx="thud", gain=-6)
        self.go(w("solved?") + 0.25, Wiggle(st, scale_value=1.06, rotation_angle=0.02 * TAU), rt=0.5)

        # "A machine says yes."
        term = card(4.0, 1.6, "#5B6670", "#0D1216").move_to([-3.4, -2.2, 0])
        prompt = Text("> check proof", font=MONO, font_size=22, color=DIM).move_to(term.get_center() + UP * 0.35 + LEFT * 0.6)
        yes = VGroup(heavy("YES", 44, GREEN), tick(ORIGIN, 1.6)).arrange(RIGHT, buff=0.2).move_to(term.get_center() + DOWN * 0.25)
        self.go(w("machine"), FadeIn(term, shift=UP * 0.6), FadeIn(prompt), rt=0.3, sfx="key", gain=-4)
        cursor = Rectangle(width=0.14, height=0.3, stroke_width=0, fill_color=CHALK, fill_opacity=1)
        cursor.add_updater(lambda m: m.set_opacity(1.0 if int(T.get_value() * 3) % 2 == 0 else 0.15)
                           .next_to(prompt, RIGHT, buff=0.08))
        self.add(cursor)
        self.go(w("yes."), FadeIn(yes, scale=1.6), rt=0.25, sfx="ok", gain=-4)
        self.go(w("yes.") + 0.3, StrokePulse(term, GREEN, 2.5), rt=0.5)

        # "On November 20th, Levent Alpöge, a mathematician at Anthropic,"
        cursor.clear_updaters()
        date = chip("20 NOV 2026", GOLD, 72).move_to([0, 0.2, 0])
        for c in cols:
            c.clear_updaters()
        self.go(w("On") - 0.1, title.animate.scale(0.5).move_to([-3.6, 3.15, 0]), FadeOut(st, scale=0.5),
                FadeOut(VGroup(term, prompt, yes, cursor), shift=DOWN * 0.5), FadeIn(date, scale=1.6),
                FadeOut(cols), rt=0.4, sfx="thud", gain=-8)
        lt = lower_third("Levent Alpöge", "mathematician · Anthropic", at=DL)
        self.go(w("Levent"), FadeIn(lt[0], shift=RIGHT * 0.4), Create(lt[1]), rt=0.35)
        self.go(w("mathematician"), FadeIn(lt[2], shift=UP * 0.15), rt=0.3, sfx="tick", gain=-4)

        # "posted a four-page note."
        pages = VGroup(*[note_page(ORIGIN, 2.1, 2.8, lines=8 + k) for k in range(4)])
        fan = [np.array([1.0 + 1.45 * k - 2.2, 0.3 - 0.06 * k, 0]) for k in range(4)]
        for k, pg in enumerate(pages):
            pg.move_to([1.0, 0.0, 0]).rotate(0.0)
        self.go(w("posted"), date.animate.scale(0.47).move_to([4.2, 2.9, 0]), FadeIn(pages, shift=UP * 0.8), rt=0.4,
                sfx="riffle", gain=-3)
        self.go(w("four-page"), *[pg.animate.move_to(fan[k]).rotate((k - 1.5) * 0.08) for k, pg in enumerate(pages)],
                rt=0.5, sfx="swish", gain=-7)
        nums = VGroup(*[H(str(k + 1), 34, GOLD).next_to(fan[k] + DOWN * 1.45, DOWN, buff=0.05) for k in range(4)])
        for k in range(4):
            self.sfx(w("note.") - 0.15 + 0.12 * k, f"n{k + 1}", FX_NOTE)
        self.go(w("note.") - 0.15, LaggedStart(*[FadeIn(m, scale=0.5) for m in nums], lag_ratio=0.4), rt=0.45)

        # "It said, 'I believe I have, working with Claude, discovered a proof of the Riemann hypothesis.'"
        q_words = "I believe I have, working with Claude, discovered a proof of the Riemann hypothesis.".split()
        rows = [q_words[:5], q_words[5:9], q_words[9:]]
        qbox = card(8.6, 2.5, "#3A434C", "#0F1317").move_to([0.9, 0.0, 0])
        qtxt = VGroup()
        for r in rows:
            qtxt.add(VGroup(*[Text(x, font="Cormorant Garamond", slant=ITALIC, font_size=40, color=CHALK) for x in r])
                     .arrange(RIGHT, buff=0.16, aligned_edge=DOWN))
        qtxt.arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(qbox)
        mark = Text("“", font="Cormorant Garamond", font_size=90, color=GOLD).next_to(qbox.get_corner(UL), DR, buff=-0.05)
        self.go(w("It"), FadeOut(pages, shift=UP * 0.4), FadeOut(nums), FadeIn(qbox), FadeIn(mark, scale=0.6), rt=0.3,
                sfx="whoosh", gain=-8)
        flat = [m for r in qtxt for m in r]
        times = [w(x, after=w("said,")) for x in ['"I', "believe", "I", "have,", "working", "with", "Claude,",
                                                  "discovered", "a", "proof", "of", "the", "Riemann", 'hypothesis."']]
        # "I" occurs twice: the second one is after "believe"
        times[2] = w("I", after=w("believe"))
        times[8] = w("a", after=w("discovered"))
        times[11] = w("the", after=w("proof", after=o(13.0)))
        hl = Rectangle(width=flat[6].width + 0.1, height=flat[6].height + 0.12, stroke_width=0, fill_color=GOLD,
                       fill_opacity=0.28).move_to(flat[6])
        hl2 = Rectangle(width=VGroup(*flat[9:]).width + 0.1, height=flat[9].height + 0.14, stroke_width=0,
                        fill_color=CYAN, fill_opacity=0.22).move_to(VGroup(*flat[9:]))
        for k, (m, t) in enumerate(zip(flat, times)):
            extra = [FadeIn(hl, scale=0.7)] if k == 6 else ([FadeIn(hl2, scale=0.8)] if k == 13 else [])
            nxt = times[k + 1] if k + 1 < len(times) else t + 1.0
            self.go(t, FadeIn(m, shift=UP * 0.12), *extra, rt=max(1 / 30, min(0.12, nxt - t - 0.01)),
                    sfx="sparkle" if k == 6 else ("n5" if k == 13 else None), gain=-6)

        # "Attached were 17 million lines of code, and a checker called Lean passed every step."
        quote_all = VGroup(qbox, qtxt, mark, hl, hl2)
        self.go(w("Attached"), quote_all.animate.scale(0.42).move_to([-4.3, 1.6, 0]), FadeOut(lt), rt=0.45,
                sfx="swish", gain=-7)
        wall = code_wall([2.75, 0, 0], rows=40, width=6.4, size=17, seed=2)
        wall.align_to([0, 2.3, 0], UP)
        win = card(7.2, 4.2, "#3A434C", "#0B0F12").move_to([2.4, 0.15, 0]).set_z_index(-1)
        top_mask = Rectangle(width=7.6, height=2.0, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([2.4, 3.25, 0])
        bot_mask = Rectangle(width=7.6, height=2.2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([2.4, -3.0, 0])
        y_top = wall.get_y()
        t0s = w("were")
        wall.add_updater(lambda m: m.set_y(y_top + 0.9 * max(0.0, T.get_value() - t0s) +
                                           2.2 * ease(T.get_value(), t0s, t0s + 1.0, rate_functions.ease_in_quad)))
        top_mask.set_z_index(2)
        bot_mask.set_z_index(2)
        win_frame = card(7.2, 4.2, "#3A434C", BG).set_fill(opacity=0).move_to(win).set_z_index(3)
        self.go(w("were") - 0.1, FadeIn(win), FadeIn(wall), FadeIn(top_mask), FadeIn(bot_mask), FadeIn(win_frame), rt=0.2,
                sfx="whoosh", gain=-6)
        cnt = roll(T, w("17"), w("code,", end=True), 0, 17_000_000, 54, GOLD, [-4.3, -0.9, 0])
        cap = tracked("lines of code", 16, DIM).move_to([-4.3, -1.55, 0])
        self.snap(w("17"), cnt)
        self.go(w("17"), FadeIn(cap), rt=0.2, sfx="rise", gain=-4)
        lean = chip("LEAN", GREEN, 36).move_to([-4.3, -2.6, 0])
        self.go(w("checker"), FadeIn(lean, shift=UP * 0.3), rt=0.3, sfx="pop", gain=-6)
        # green ticks run down the code window, one per visible line, as Lean "passes every step"
        t_a, t_b = w("passed"), w("step.", end=True) + 0.4
        ticks = always_redraw(lambda: VGroup(*[
            tick([-0.88, y, 0], 0.7) for y in np.arange(1.95, -1.75, -0.34)
            if (1.95 - y) / 3.7 <= ease(T.get_value(), t_a, t_b, linear)]).set_z_index(4))
        self.add(ticks)
        for k in range(8):
            self.sfx(t_a + (t_b - t_a) * k / 8, "t1" if k % 2 == 0 else "t2", -6)
        self.go(w("step.", end=True) - 0.2, StrokePulse(lean[0], GREEN, 2.5), rt=0.3, sfx="ok", gain=-4)

        # "What it proves fits in one sentence."
        cnt.clear_updaters()
        ticks.clear_updaters()
        wall.clear_updaters()
        self.go(w("What"), *[FadeOut(m) for m in (wall, win, top_mask, bot_mask, win_frame, ticks, cnt, cap, lean,
                                                  quote_all, date)],
                title.animate.move_to([0, 3.2, 0]), rt=0.25, sfx="whoosh", gain=-8)
        sent = VGroup(H("Every zero of", 44, CHALK), H("ζ", 50, CYAN), H("sits on the line", 44, CHALK),
                      H("Re(s) = ½", 44, CYAN)).arrange(RIGHT, buff=0.18).move_to([0, 2.15, 0])
        self.go(w("proves"), LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in sent], lag_ratio=0.3), rt=0.75)
        self.go(w("one", after=o(23.0)), Circumscribe(sent, color=GOLD, stroke_width=3), rt=0.7, sfx="shimmer", gain=-6)

        # "Every one of these dots sits on this one line."
        cl = crit_line([-1.2, -3.6, 0], 5.0, tmax=60, strip=True, label=True)
        self.go(w("Every", after=o(24.0)), FadeOut(title, shift=UP * 0.4), FadeIn(cl[0]), Create(cl[1]), FadeIn(cl[2]), rt=0.4)
        zs = ZEROS[:13]
        dots = VGroup(*[glow_dot(on_line(cl, z), CYAN, 0.075) for z in zs])
        t1, t2 = w("these"), w("line.", after=o(26.0))
        for k, d in enumerate(dots):
            self.sfx(t1 + 0.2 + (t2 - t1 - 0.2) * k / len(dots), f"t{k % 5 + 1}", -7)
        self.go(t1, LaggedStart(*[FadeIn(d, shift=DOWN * 1.6 + LEFT * (1.2 if k % 2 else -1.2),
                                         rate_func=rate_functions.ease_out_back) for k, d in enumerate(dots)],
                                lag_ratio=0.35), rt=t2 - t1 + 0.1)
        self.go(w("line.", after=o(26.0)) + 0.15, StrokePulse(cl[1], CYAN, 3.0), rt=0.6)

        # "So why would dots on a line decide where the prime numbers fall?"
        P = Plot(0, 60, 0, 18, 1.0, -3.3, 5.6, 4.4)
        ax = P.axes(DIM)
        stairs = P.stairs(60, GOLD, 4)
        self.go(w("why"), FadeIn(ax), sent.animate.scale(0.75).move_to([0, 3.35, 0]), rt=0.35)
        ripple_t0 = w("decide")

        def ripples():
            t = T.get_value()
            g = VGroup()
            for k in range(3):
                s = ((t - ripple_t0) * 0.45 + k / 3) % 1.0
                if t < ripple_t0:
                    continue
                y0 = on_line(cl, zs[k])[1]
                xs = np.linspace(-1.0, -1.0 + 7.0 * s + 0.01, 60)
                pts = [[x, y0 + 0.3 * np.sin(5 * (x + 1.0) - 6 * t), 0] for x in xs]
                g.add(VMobject(stroke_color=CYAN, stroke_width=3, stroke_opacity=0.8 * (1 - s))
                      .set_points_smoothly(pts))
            return g
        rip = always_redraw(ripples)
        self.add(rip)
        nu = Actor(self, "think", [5.6, -3.65, 0], facing=-1, scale=0.55, add=False)
        self.go(w("decide") - 0.3, FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.25)
        self.go(w("decide"), Create(stairs), rt=w("fall?") - w("decide") - 0.05, rate_func=linear,
                sfx="rise", gain=-6)
        qm = H("?", 120, GOLD).move_to([4.6, 1.2, 0])
        self.go(w("fall?"), FadeIn(qm, scale=0.3), rt=0.3, sfx="q", gain=-4)
        rip.clear_updaters()
        self.end_chapter(keep_anchor=False, rt=0.3)


# ===================================================================== S02 the staircase, Gauss's guess, the test
class S02Primes(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        # "Prime numbers look random."  grid 1..60
        cells = VGroup()
        for n in range(1, 61):
            r, c = divmod(n - 1, 10)
            sq = Square(0.8, stroke_color="#2A323B", stroke_width=2, fill_color="#0F1317", fill_opacity=1)
            t = H(str(n), 34, DIM)
            cells.add(VGroup(sq, t.move_to(sq)).move_to([-4.05 + 0.9 * c, 2.4 - 0.9 * r, 0]))
        cells.shift(LEFT * 0.4)
        self.go(self.START + 0.05, LaggedStart(*[FadeIn(c, scale=0.6) for c in cells], lag_ratio=0.01), rt=0.6)
        pr = [n for n in range(1, 61) if n in PRIMES]
        self.go(w("random."), LaggedStart(*[cells[n - 1][0].animate.set_fill(GOLD, 0.9) for n in pr], lag_ratio=0.08),
                *[cells[n - 1][1].animate.set_color(BG) for n in pr], rt=0.8, sfx="sparkle", gain=-6)
        for k, word in enumerate(["Two,", "three,", "five,", "seven,", "eleven,"]):
            n = [2, 3, 5, 7, 11][k]
            self.go(w(word), pulse(cells[n - 1], 1.35), rt=0.3, sfx=f"n{k + 1}", gain=FX_NOTE)

        # "then gaps that grow and shrink with no pattern."  -> a number line with gap arcs
        P = Plot(0, 60, 0, 22, -5.6, -3.0, 9.6, 4.6)
        axis = Line(P.p(0, 0), P.p(60, 0), stroke_color=DIM, stroke_width=2)
        NL = Plot(0, 60, 0, 1, -6.4, -0.6, 12.4, 1)
        nlaxis = Line(NL.p(0, 0), NL.p(60, 0), stroke_color=DIM, stroke_width=2)
        nlmarks = VGroup(*[Dot(NL.p(q, 0), radius=0.07, color=GOLD) for q in pr])
        nllabs = VGroup(*[H(str(q), 22, GOLD).next_to(NL.p(q, 0), DOWN, buff=0.15) for q in pr])
        marks = VGroup(*[Dot(P.p(q, 0), radius=0.06, color=GOLD) for q in pr])
        self.go(w("then") - 0.2, ReplacementTransform(VGroup(*[cells[n - 1] for n in pr]), nlmarks),
                FadeOut(VGroup(*[cells[n - 1] for n in range(1, 61) if n not in pr])), FadeIn(nlaxis), FadeIn(nllabs),
                rt=0.35,
                sfx="swish", gain=-7)
        arcs = VGroup()
        for a, b in zip(pr, pr[1:]):
            arc = ArcBetweenPoints(NL.p(a, 0), NL.p(b, 0), angle=-PI * 0.9, stroke_color=CORAL, stroke_width=3)
            lab = H(str(b - a), 24, CORAL).next_to(arc, UP, buff=0.05)
            if b - a == 1:
                lab.set_opacity(0)
            arcs.add(VGroup(arc, lab))
        self.sfx(w("shrink"), "tick", -6)
        nu = Actor(self, "shrug", [5.8, -3.65, 0], facing=-1, scale=0.55, add=False)
        self.go(w("gaps") + 0.1, LaggedStart(*[AnimationGroup(Create(a[0]), FadeIn(a[1], scale=0.5)) for a in arcs],
                                            lag_ratio=0.12), FadeIn(nu.fig, shift=DOWN * 0.2),
                rt=w("Count") - w("gaps") - 0.45)

        # "Count them as you go and you get a staircase."
        ax = P.axes(DIM, xt=[(20, "20"), (40, "40"), (60, "60")], yt=[(5, "5"), (10, "10"), (15, "15"), (20, "20")])
        X = ValueTracker(0)
        self.go(w("Count") - 0.3, FadeOut(arcs), FadeOut(nllabs), FadeIn(ax), FadeIn(axis),
                ReplacementTransform(nlmarks, marks), FadeOut(nlaxis), rt=0.3)
        live = always_redraw(lambda: P.stairs(max(0.01, X.get_value()), GOLD, 5))
        head = always_redraw(lambda: glow_dot(P.p(X.get_value(), sum(q <= X.get_value() for q in PRIMES)), GOLD, 0.08))
        readout = always_redraw(lambda: H(f"{sum(q <= X.get_value() for q in PRIMES)} primes", 34, GOLD)
                                .move_to(P.p(X.get_value(), sum(q <= X.get_value() for q in PRIMES)) + UP * 0.55 + LEFT * 0.3))
        self.add(live, head, readout)
        for q in pr:
            self.sfx(w("Count") + (w("staircase.", end=True) - w("Count")) * q / 60, "k" + str(pr.index(q) % 5 + 1), -10)
        self.go(w("Count"), X.animate.set_value(60), rt=w("staircase.", end=True) - w("Count"), rate_func=linear)
        nu.to(self.now, "point", rt=0.3)

        # "As a teenager, Gauss guessed how fast the primes thin out, and that guess draws a smooth curve."
        hist = card(3.6, 1.5, "#5B6670", "#14120E").move_to([-3.4, 3.0, 0])
        htxt = VGroup(serif("C. F. GAUSS", 32, CHALK), tracked("age 15 · 1792", 13, "#B7B0A2"))
        htxt.arrange(DOWN, buff=0.15).move_to(hist)
        self.go(w("teenager,"), FadeIn(hist, shift=RIGHT * 0.5), FadeIn(htxt, shift=RIGHT * 0.5), rt=0.4,
                sfx="riffle", gain=-4)
        dens = VGroup(H("chance a number near x is prime ≈", 26, DIM), H("1 / ln x", 34, TEAL)).arrange(RIGHT, buff=0.15)
        dens.next_to(hist, RIGHT, buff=0.4)
        self.go(w("thin") - 0.1, FadeIn(dens, shift=UP * 0.2), rt=0.35, sfx="n3", gain=FX_NOTE)
        lx = np.linspace(2, 60, 120)
        li = [float(mp.li(x)) for x in lx]
        gauss = P.curve(lx, li, TEAL, 5)
        glab = H("Gauss's curve", 28, TEAL).next_to(P.p(60, li[-1]), UP, buff=0.15).shift(LEFT * 0.6)
        self.go(w("draws") - 0.2, Create(gauss), rt=0.9, sfx="rise", gain=-6)
        self.go(self.now, FadeIn(glab, shift=UP * 0.15), rt=0.3)

        # "Let's test it at 1 million."
        live.clear_updaters(); head.clear_updaters(); readout.clear_updaters()
        plot = VGroup(ax, live, head, readout, gauss, glab, marks, axis)
        self.go(w("Let's"), plot.animate.scale(0.38).move_to([-4.6, -2.2, 0]), FadeOut(VGroup(hist, htxt, dens)),
                rt=0.5, sfx="whoosh", gain=-6)
        mil = H("x = 1,000,000", 46, CHALK).move_to([1.2, 2.6, 0])
        self.go(w("1"), FadeIn(mil, scale=1.4), rt=0.3, sfx="pop", gain=-4)
        nu.to(w("million."), "lean_in", rt=0.3)
        # "His curve predicts 78,628 primes."  "The real count is 78,498,"
        lab1 = H("Gauss's curve", 34, TEAL).move_to([-0.8, 1.2, 0])
        n1 = roll(T, w("predicts"), w("78,628", end=True), 0, 78628, 64, TEAL, [3.0, 1.2, 0])
        self.go(w("curve", after=o(50.0)), FadeIn(lab1, shift=RIGHT * 0.3), rt=0.3)
        self.add(n1)
        self.sfx(w("predicts"), "count", -6)
        lab2 = H("real count", 34, GOLD).move_to([-0.8, 0.0, 0])
        n2 = roll(T, w("is", after=o(55.0)), w("78,498,", end=True), 0, 78498, 64, GOLD, [3.0, 0.0, 0])
        self.go(w("real"), FadeIn(lab2, shift=RIGHT * 0.3), rt=0.3)
        self.add(n2)
        self.sfx(w("is", after=o(55.0)), "count", -6)
        # "off by about 130 out of a million numbers."
        diff = VGroup(H("off by", 34, CORAL), H("130", 64, CORAL)).arrange(RIGHT, buff=0.25).move_to([2.2, -1.1, 0])
        brace = Line([5.1, 1.2, 0], [5.1, 0.0, 0], stroke_color=CORAL, stroke_width=4)
        self.go(w("off"), FadeIn(diff, shift=UP * 0.3), Create(brace), rt=0.35, sfx="n2", gain=FX_NOTE)
        self.go(w("130"), pulse(diff[1], 1.3), rt=0.4)
        bar = Rectangle(width=6.8, height=0.32, stroke_color=CHALK, stroke_width=2).move_to([1.4, -2.3, 0])
        sliver = Rectangle(width=0.05, height=0.32, stroke_width=0, fill_color=CORAL, fill_opacity=1).align_to(bar, RIGHT).set_y(bar.get_y())
        blab = tracked("one million numbers", 13, DIM).next_to(bar, DOWN, buff=0.15)
        lens = Circle(radius=0.38, stroke_color=CORAL, stroke_width=3).move_to(sliver)
        self.go(w("out", after=o(60.0)), FadeIn(bar), FadeIn(blab), rt=0.3)
        self.go(w("million", after=o(60.3)), FadeIn(sliver), Create(lens), rt=0.35, sfx="tick", gain=-4)
        n1.clear_updaters(); n2.clear_updaters()
        self.end_chapter(keep_anchor=False, rt=0.3)


# ===================================================================== S03 Riemann's curve and the waves
def curve_k(P, K, color=VIOLET, width=5):
    k = int(np.floor(K))
    fr = K - k
    ys = BASE - WAVES[:k].sum(0) - (fr * WAVES[k] if k < len(WAVES) else 0)
    m = XS <= P.x1
    return P.curve(XS[m], ys[m], color, width)


class S03Waves(Film):
    def construct(self):
        T = self.clock()
        w = self.w
        ambient(self, T)
        # "Then, Riemann sharpened the curve, and at 1 million, his version misses by only 29."
        rows = VGroup(
            VGroup(H("Gauss's curve", 34, TEAL), H("78,628", 52, TEAL), H("off by 130", 34, CORAL)),
            VGroup(H("Riemann's curve", 34, VIOLET), H("78,527", 52, VIOLET), H("off by 29", 34, CORAL)),
            VGroup(H("real count", 34, GOLD), H("78,498", 52, GOLD), H("", 34, CORAL)))
        for i, r in enumerate(rows):
            r[0].move_to([-3.6, 1.6 - 1.25 * i, 0])
            r[1].move_to([0.6, 1.6 - 1.25 * i, 0])
            r[2].move_to([4.2, 1.6 - 1.25 * i, 0])
        self.go(self.START, FadeIn(VGroup(rows[0], rows[2][:2]), shift=UP * 0.15), rt=0.4)
        self.go(w("Riemann"), FadeIn(rows[1][0], shift=RIGHT * 0.4), rt=0.35, sfx="swish", gain=-7)
        n = roll(T, w("sharpened"), w("curve,", after=o(62.0), end=True), 0, 78527, 52, VIOLET, rows[1][1].get_center())
        self.add(n)
        self.go(w("misses", after=o(65.0)), FadeIn(rows[1][2], shift=LEFT * 0.3), rt=0.3)
        self.go(w("29."), pulse(rows[1][2], 1.35), Indicate(rows[0][2], color=DIM, scale_factor=0.9), rt=0.5,
                sfx="chime", gain=-6)

        # "How can something this random be this predictable?"
        n.clear_updaters()
        nu = Actor(self, "think", [5.8, -3.65, 0], facing=-1, scale=0.55, add=False)
        self.go(w("How"), FadeOut(VGroup(rows, n), shift=UP * 0.4), rt=0.35)
        rng = np.random.default_rng(3)
        speck = VGroup(*[Dot([rng.uniform(-6, -1.5), rng.uniform(-1.5, 1.8), 0], radius=0.05, color=GOLD) for _ in range(40)])
        speck.add_updater(lambda m, dt: [d.shift(0.6 * dt * np.array([np.sin(9 * T.get_value() + i), np.cos(7 * T.get_value() + 2 * i), 0]))
                                         for i, d in enumerate(m)])
        rnd = heavy("RANDOM", 54, GOLD).move_to([-3.7, 2.6, 0])
        self.go(w("random", after=o(68.0)) - 0.3, FadeIn(speck, lag_ratio=0.05), FadeIn(rnd, scale=1.3),
                FadeIn(nu.fig, shift=DOWN * 0.2), rt=0.4, sfx="glitch", gain=-6)
        pq = heavy("PREDICTABLE", 54, TEAL).move_to([3.0, 2.6, 0])
        smooth_line = FunctionGraph(lambda x: 0.6 * np.log(x + 2.5) - 0.6, x_range=[0.2, 6.0], color=TEAL, stroke_width=5)
        self.go(w("predictable?"), FadeIn(pq, scale=1.3), Create(smooth_line), rt=0.5, sfx="n4", gain=FX_NOTE)
        nu.to(self.now, "shrug", rt=0.2)

        # "In 1859, Riemann found the answer."
        speck.clear_updaters()
        self.go(w("In", after=o(70.0)) - 0.3, FadeOut(VGroup(speck, rnd, pq, smooth_line)), rt=0.3)
        hist = card(4.6, 2.4, "#5B6670", "#14120E").move_to([-2.0, 0.6, 0])
        ht = VGroup(serif("B. RIEMANN · 1859", 34, CHALK),
                    Text("Ueber die Anzahl der Primzahlen", font="Cormorant Garamond", slant=ITALIC, font_size=24, color="#B7B0A2"),
                    Text("unter einer gegebenen Grösse", font="Cormorant Garamond", slant=ITALIC, font_size=24, color="#B7B0A2"),
                    tracked("8 pages", 12, DIM)).arrange(DOWN, buff=0.12).move_to(hist)
        pg = VGroup(*[note_page([2.6 + 0.12 * k, 0.6 - 0.08 * k, 0], 1.4, 1.9, lines=7) for k in range(3)])
        self.go(w("1859,") + 0.05, FadeIn(hist, shift=UP * 0.4), FadeIn(ht, shift=UP * 0.4), rt=0.4, sfx="riffle", gain=-4)
        self.go(self.now, LaggedStart(*[FadeIn(p, shift=LEFT * 0.5) for p in pg], lag_ratio=0.25), rt=0.6)
        self.go(max(self.now, w("answer.")), *[p.animate.rotate(0.06 * (k - 1)) for k, p in enumerate(pg)], rt=0.4, sfx="n3", gain=FX_NOTE)

        # "His smooth curve is only the start."  plot 2..60 with the staircase and R(x)
        P = Plot(1.6, 60, 0, 18, -3.8, -3.1, 9.6, 5.6)
        ax = P.axes(DIM, xt=[(20, "20"), (40, "40"), (60, "60")], yt=[(5, "5"), (10, "10"), (15, "15")])
        st = P.stairs(60, GOLD, 5)
        K = ValueTracker(0)
        cur = always_redraw(lambda: curve_k(P, K.get_value()))
        self.go(w("His", after=o(73.5)), FadeOut(VGroup(hist, ht, pg), shift=UP * 0.4), FadeIn(ax), FadeIn(st), rt=0.4)
        c0 = curve_k(P, 0)
        self.go(self.now, Create(c0), rt=0.7)
        nu.to(self.now, "point", rt=0.3)
        self.remove(c0)
        self.add(cur)
        kl = always_redraw(lambda: H(f"waves added: {int(np.ceil(K.get_value() - 1e-6))}", 34, CYAN).move_to([3.6, -2.3, 0]))
        # "Add one wave and it bends closer to the steps."
        P2 = Plot(1.6, 60, -0.8, 0.8, -3.8, 2.75, 9.6, 1.0)
        w1 = P2.curve(XS, -WAVES[0], CYAN, 3)
        self.go(w("Add"), FadeIn(kl), Create(w1), rt=0.6, sfx="n2", gain=FX_NOTE)
        self.go(w("bends"), K.animate.set_value(1), w1.animate.set_opacity(0.25), rt=0.9, sfx="shimmer", gain=-8)
        # "Add all of the waves and the curve becomes the staircase exactly,"
        t0, t1 = w("all"), w("exactly,", end=True)
        self.go(t0, FadeOut(w1), K.animate.set_value(99.999), rt=t1 - t0, rate_func=rate_functions.ease_in_quad)
        for k in range(10):
            self.sfx(t0 + (t1 - t0) * (k / 10) ** 0.5, f"t{k % 5 + 1}", -8)
        self.sfx(t1, "chime", -5)
        # "every prime in its place."
        pr = [q for q in PRIMES if q <= 60]
        jumps = VGroup(*[glow_dot(P.p(q, i + 0.5), GOLD, 0.06) for i, q in enumerate(pr)])
        self.go(w("every", after=o(83.0)), LaggedStart(*[FadeIn(j, scale=0.3) for j in jumps], lag_ratio=0.12),
                rt=w("place.", end=True) - w("every", after=o(83.0)), sfx="sparkle", gain=-6)
        # "And each wave comes from one of those dots. One zero, one wave."
        cur.clear_updaters()
        kl.clear_updaters()
        plot = VGroup(ax, st, cur, jumps, kl)
        self.go(w("And", after=o(85.0)), plot.animate.scale(0.62).move_to([2.4, -1.4, 0]), rt=0.45)
        cl = crit_line([-5.0, -3.4, 0], 6.0, tmax=36, strip=True)
        dts = zero_dots(cl, 4)
        labs = VGroup(*[H(f"{z:.2f}", 22, DIM).next_to(on_line(cl, z), LEFT, buff=0.25) for z in ZEROS[:3]])
        self.go(self.now, FadeIn(cl), LaggedStart(*[FadeIn(d, scale=0.4) for d in dts], lag_ratio=0.2), rt=0.6)
        nu.to(self.now, "present", rt=0.3)
        # wave k drawn from its dot
        Pw = Plot(1.6, 60, -1.5, 1.5, -3.5, 1.1, 5.4, 1.5)
        wv = VGroup(*[Pw.curve(XS, -WAVES[k] * 1.4, CYAN, 3).shift(UP * (0.0 + 0.0 * k)) for k in range(1)])
        link = DashedLine(on_line(cl, ZEROS[0]), Pw.p(1.6, 0), stroke_color=CYAN, stroke_width=2)
        self.go(max(self.now, w("those")), Create(link), FadeIn(labs[0]), rt=0.4)
        self.go(w("One", after=o(87.5)), pulse(dts[0], 1.8), Indicate(labs[0], color=CYAN), rt=0.5, sfx="n1", gain=FX_NOTE)
        self.go(w("one", after=o(88.6)), Create(wv[0]), rt=0.6, sfx="n4", gain=FX_NOTE)
        self.end_chapter(keep_anchor=False, rt=0.3)
