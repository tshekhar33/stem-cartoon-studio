"""Chapters 1-5: the prime count and Gauss's bet, the promises, Euler's sum, the product over
primes, smooth against jumpy (0:00-1:17)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, pulse, tint_pulse
from components import (axes2, polyline, prime_pi, li, Strip, Choice, countdown_ring, check_mark,
                        card_panel, DATA, ZEROS, PRIMES, Plane)

WX = np.array(DATA["wave_x"])
SMOOTH = np.array(DATA["smooth"])
WAVES = np.array(DATA["wave_k"])


def wave_sum(K):
    """Riemann's smooth curve plus the first K waves (K may be fractional)."""
    k = int(np.floor(K))
    y = SMOOTH + WAVES[:k].sum(axis=0)
    if k < len(WAVES) and K > k:
        y = y + (K - k) * WAVES[k]
    return y


# ---------------------------------------------------------------- the hook's staircase world
HO = np.array([-6.35, -2.3, 0])     # graph origin
HW, HH = 6.6, 4.75                   # graph box
X0, X1 = 30.0, 1.0e6


def h_ym(xm):
    return max(prime_pi(xm), li(max(xm, 2.0))) * 1.1 + 1.0


def h_pt(x, y, xm, ym):
    return HO + np.array([x / xm * HW * 0.95, y / ym * HH * 0.92, 0])


def stair_points(xm, ym):
    n = prime_pi(xm)
    if n <= 260:
        pts, k = [h_pt(0, 0, xm, ym)], 0
        for p in PRIMES[:n]:
            pts += [h_pt(p, k, xm, ym), h_pt(p, k + 1, xm, ym)]
            k += 1
        pts.append(h_pt(xm, k, xm, ym))
        return pts
    xs = np.linspace(0, xm, 420)
    return [h_pt(x, y, xm, ym) for x, y in zip(xs, prime_pi(xs))]


def li_points(xm, ym, x_hi=None):
    x_hi = xm if x_hi is None else x_hi
    xs = np.geomspace(2.0, x_hi, 220)
    return [h_pt(x, y, xm, ym) for x, y in zip(xs, li(xs))]


class S01Hook(Film):
    def construct(self):
        w = self.w
        u = ValueTracker(0.0)
        xm = lambda: X0 * (X1 / X0) ** u.get_value()
        ax = axes2(HO, HW + 0.25, HH + 0.2)
        stair = always_redraw(lambda: polyline(stair_points(xm(), h_ym(xm())), INK, 4.5, z=3))
        x_lab = txt("numbers", 24, CONTEXT).next_to(ax.h.get_end(), DOWN, 0.15).shift(LEFT * 0.5)
        y_lab = txt("primes counted", 24, CONTEXT).next_to(ax.v.get_end(), RIGHT, 0.15)

        # counter: "up to N" and the count
        up = txt("up to", 28, CONTEXT)
        nx = DecimalNumber(30, num_decimal_places=0, group_with_commas=True, font_size=44, color=INK)
        row1 = VGroup(up, nx).arrange(RIGHT, buff=0.25).move_to([LANE_X, 2.55, 0])
        cnt = DecimalNumber(10, num_decimal_places=0, group_with_commas=True, font_size=78, color=INK)
        pr = txt("primes", 32, INK)
        row2 = VGroup(cnt, pr).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to([LANE_X, 1.55, 0])

        def upd_rows(m):
            nx.set_value(round(xm()))
            cnt.set_value(int(prime_pi(xm())))
            nx.next_to(up, RIGHT, 0.25)
            cnt.next_to(pr, LEFT, 0.3).align_to(pr, DOWN)
        rows = VGroup(row1, row2)
        rows.add_updater(upd_rows)
        self.add(u)
        self.guide_at(GUIDE_LANE)
        self.go(0.0, Create(ax), FadeIn(stair), FadeIn(rows), FadeIn(x_lab), FadeIn(y_lab), rt=0.4)
        self.go(0.45, u.animate.set_value(1.0), self.pose_anim(point=row2.get_bottom()), rt=4.2,
                rate_func=lambda a: smooth(a) ** 1.15)
        rows.clear_updaters()
        nx.set_value(1_000_000)
        cnt.set_value(78_498)
        self.go(w("prime numbers."), pulse(cnt, 1.1), rt=0.5)

        # Gauss's curve
        ym = h_ym(X1)
        gauss = polyline(li_points(X1, ym), TEAL, 5, z=4, smooth=True)
        g_lab = txt("Gauss's guess", 28, TEAL).move_to(h_pt(2.6e5, 6.6e4, X1, ym))
        self.go(w("Gauss"), Create(gauss), self.pose_anim(point=gauss.get_center()), rt=0.45)
        self.go(w("guessed"), FadeIn(g_lab, shift=UP * 0.1), rt=0.4)
        self.go(w("count."), pulse(cnt, 1.08), rt=0.4)

        # how far off at a million?
        end = h_pt(X1, li(X1), X1, ym)
        ring = Circle(radius=0.36, color=PURPLE, stroke_width=5).move_to(end).set_z_index(6)
        q = tex("?", size=54, color=PURPLE).next_to(ring, UP, 0.12).set_z_index(6)
        self.go(w("how far off"), Create(ring), self.pose_anim(point=end), rt=0.5)
        self.go(w("million?", after=10.5), FadeIn(q, scale=1.3), StrokePulse(gauss), rt=0.5)

        ch = [Choice(r"\approx 1{,}000", width=1.85, size=36), Choice(r"\approx 100", width=1.6, size=36),
              Choice(r"\approx 10", width=1.6, size=36)]
        for c, dx in zip(ch, (-2.0, 0.0, 1.9)):
            c.move_to([LANE_X + dx, 0.15, 0])
        self.go(w("About a thousand,"), FadeIn(ch[0], shift=UP * 0.15), self.pose_anim(point=ch[0].get_bottom()), rt=0.3)
        self.go(w("about a hundred,"), FadeIn(ch[1], shift=UP * 0.15), rt=0.3)
        self.go(w("or about ten?"), FadeIn(ch[2], shift=UP * 0.15), self.pose_anim(point=ch[2].get_bottom()), rt=0.3)
        tr = ValueTracker(0)
        cd = countdown_ring([LANE_X, -1.05, 0], tr)
        self.add(tr)
        self.go(w("Lock it in."), FadeIn(cd), rt=0.3)
        t_g = w("in.") + 0.25
        t_ans = w("About a hundred and thirty.")
        self.go(t_g, tr.animate.set_value(1), rt=t_ans - t_g - 0.1, rate_func=linear)

        # the answer: zoom into the gap at one million
        self.go(t_ans, *ch[1].lit(), ch[0].animate.set_opacity(0.3), ch[2].animate.set_opacity(0.3),
                FadeOut(cd), FadeOut(q), rt=0.35)
        lo_x, hi_x = 999_000.0, 1_000_000.0
        lo_y, hi_y = float(prime_pi(lo_x)) - 25, float(li(hi_x)) + 25
        panel = RoundedRectangle(width=4.9, height=2.75, corner_radius=0.14, stroke_color=PURPLE,
                                 stroke_width=3, fill_color=BG, fill_opacity=1).move_to([LANE_X, -0.45, 0])
        ipl = Plane(panel.get_corner(DL) + np.array([0.75, 0.45, 0]), 3.0 / (hi_x - lo_x),
                    1.85 / (hi_y - lo_y))
        xs = np.linspace(lo_x, hi_x, 260)
        i_st = polyline([ipl.p(x - lo_x, y - lo_y) for x, y in zip(xs, prime_pi(xs))], INK, 4, z=8)
        i_li = polyline([ipl.p(x - lo_x, y - lo_y) for x, y in zip(xs, li(xs))], TEAL, 5, z=8)
        a_top = ipl.p(hi_x - lo_x, float(li(hi_x)) - lo_y)
        a_bot = ipl.p(hi_x - lo_x, float(prime_pi(hi_x)) - lo_y)
        br = BraceBetweenPoints(a_bot, a_top, direction=RIGHT, color=PURPLE).set_z_index(8)
        br_l = tex(r"130", size=40, color=PURPLE).next_to(br, RIGHT, 0.08).set_z_index(8)
        ilab = VGroup(txt("999,000", 18, CONTEXT).next_to(ipl.p(0, 0), DOWN, 0.08),
                      txt("1,000,000", 18, CONTEXT).next_to(ipl.p(hi_x - lo_x, 0), DOWN, 0.08)).set_z_index(8)
        links = VGroup(Line(ring.get_top(), panel.get_corner(UL), color=PURPLE, stroke_width=2, stroke_opacity=0.6),
                       Line(ring.get_bottom(), panel.get_corner(DL), color=PURPLE, stroke_width=2, stroke_opacity=0.6))
        inset = VGroup(panel.set_z_index(7), i_st, i_li, ilab)
        self.go(self.now, FadeOut(VGroup(*ch)), Create(links), FadeIn(inset, scale=0.6),
                self.pose_anim(point=panel.get_left()), rt=0.4)
        self.go(w("thirty.", after=18.0) - 0.05, GrowFromCenter(br), FadeIn(br_l, shift=LEFT * 0.1), rt=0.4)
        ratio = tex(r"130", r"\text{ out of }", r"78{,}498", size=40).move_to([LANE_X, -2.2, 0])
        ratio[0].set_color(PURPLE)
        self.go(w("Out of"), FadeIn(ratio[:2]), rt=0.2)
        self.go(w("seventy-eight", after=19.0), FadeIn(ratio[2]), pulse(cnt, 1.08), rt=0.4)

        # luck or pattern?
        self.go(w("So was"), FadeOut(VGroup(inset, links, br, br_l, ratio, ring)), FadeOut(rows), rt=0.3)
        luck = Choice("LUCK", width=2.2, size=30, is_tex=False).move_to([LANE_X - 1.3, 1.7, 0])
        patt = Choice("PATTERN", width=2.2, size=30, is_tex=False).move_to([LANE_X + 1.3, 1.7, 0])
        self.go(w("luck,"), FadeIn(luck, shift=UP * 0.15), self.pose_anim(point=luck.get_bottom()), rt=0.3)
        self.go(w("pattern?"), FadeIn(patt, shift=UP * 0.15), rt=0.3)
        self.go(w("It's a pattern."), *patt.lit(), luck.animate.set_opacity(0.3),
                self.pose_anim(point=patt.get_bottom()), rt=0.4)
        S = Strip(cx=LANE_X, y0=-2.45, unit=1.55, height=2.75, T=40)
        sg = S.build()
        sg.labs.scale(0.8)
        dots = S.zeros(r=0.055)
        wl, wr = ValueTracker(0.0), ValueTracker(1.0)
        walls = always_redraw(lambda: VGroup(S.wall(wl.get_value(), dashed=True, width=6),
                                             S.wall(wr.get_value(), dashed=True, width=6)))
        self.go(w("this month,"), FadeIn(sg), FadeIn(dots), rt=0.4)
        self.add(wl, wr, walls)
        self.go(w("narrowed"), wl.animate.set_value(1 / 12), wr.animate.set_value(11 / 12),
                self.pose_anim(point=S.p(11 / 12, 20)), rt=1.0)
        self.go(w("can", after=27.8), *[pulse(d, 1.6) for d in dots], rt=0.35)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S02: the two promises
def mini_waves(center, K, w=4.6, h=2.6):
    pl = Plane(np.array(center) + np.array([-w / 2, -h / 2, 0]), w / 12.5, h / 5.6)
    pts = [pl.p(x, y) for x, y in zip(WX, wave_sum(K))]
    return polyline(pts, TEAL, 4, z=5, smooth=False)


def mini_stairs(center, w=4.6, h=2.6):
    pl = Plane(np.array(center) + np.array([-w / 2, -h / 2, 0]), w / 12.5, h / 5.6)
    pts, k = [pl.p(0, 0)], 0
    for p in PRIMES[:5]:
        pts += [pl.p(p, k), pl.p(p, k + 1)]
        k += 1
    pts.append(pl.p(12.5, k))
    return polyline(pts, INK, 3, z=4)


class S02Promise(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        c1 = card_panel(5.6, 3.7).move_to([-3.35, 0.55, 0])
        c2 = card_panel(5.6, 3.7).move_to([2.75, 0.55, 0])
        cap1 = txt("waves make the steps", 26, TEAL).next_to(c1, DOWN, 0.2)
        cap2 = txt("the wall", 26, RED_TXT).next_to(c2, DOWN, 0.2)
        K = ValueTracker(0.0)
        st = mini_stairs(c1.get_center() + DOWN * 0.1)
        wv = always_redraw(lambda: mini_waves(c1.get_center() + DOWN * 0.1, K.get_value()))
        self.add(K)
        self.go(w("By the end,"), FadeIn(c1), FadeIn(st), FadeIn(wv), self.pose_anim(point=c1.get_bottom()), rt=0.4)
        self.go(w("primes"), StrokePulse(st), rt=0.4)
        self.go(w("need waves"), FadeIn(cap1), K.animate.set_value(100), rt=w("them,") - w("need waves") + 0.2,
                rate_func=lambda a: a ** 2)
        S = Strip(cx=c2.get_center()[0], y0=c2.get_bottom()[1] + 0.55, unit=1.6, height=2.8, T=40)
        sg = S.build()
        sg.labs.scale(0.75)
        dots = S.zeros(r=0.055)
        wl, wr = ValueTracker(0.0), ValueTracker(1.0)
        walls = always_redraw(lambda: VGroup(S.wall(wl.get_value(), width=6), S.wall(wr.get_value(), width=6)))
        self.go(w("the wall"), FadeIn(c2), FadeIn(sg), FadeIn(dots), FadeIn(cap2),
                self.pose_anim(point=c2.get_bottom()), rt=0.4)
        self.add(wl, wr, walls)
        self.go(w("built"), wl.animate.set_value(1 / 8), wr.animate.set_value(7 / 8), rt=0.9)
        link = CurvedArrow(S.p(0.5, 26) + LEFT * 0.12, c1.get_right() + UP * 0.35 + LEFT * 0.15, angle=0.6,
                           color=TEAL, stroke_width=4, tip_length=0.18).set_z_index(9)
        self.go(w("those waves"), *[pulse(d, 1.6) for d in dots], Create(link), rt=0.45)
        self.go(w("come"), StrokePulse(wv), rt=0.3)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S03: Euler's sum
BX0, BS, BY = -6.1, 7.0, -0.35       # bar: value v sits at x = BX0 + v * BS
PI26 = np.pi ** 2 / 6


def bar_block(a, b, k, h=0.62):
    x0, x1 = BX0 + a * BS, BX0 + b * BS
    m = Rectangle(width=max(1e-3, x1 - x0), height=h, stroke_color=BG, stroke_width=1.5,
                  fill_color=INK if k % 2 else CONTEXT, fill_opacity=0.9 if k % 2 else 0.6)
    m.move_to([(x0 + x1) / 2, BY, 0])
    m.set_z_index(3)
    return m


def euler_eq(size=50):
    E = tex("1", "+", r"\frac{1}{2^2}", "+", r"\frac{1}{3^2}", "+", r"\cdots", "=", r"\frac{\pi^2}{6}", size=size)
    E.move_to([-0.6, 2.35, 0])
    return E


def bar_axis():
    ln = Line([BX0, BY - 0.45, 0], [BX0 + 1.78 * BS, BY - 0.45, 0], color=CONTEXT, stroke_width=2.5)
    ticks = VGroup()
    for v, lab in ((0, "0"), (1, "1"), (1.5, "1.5")):
        p = np.array([BX0 + v * BS, BY - 0.45, 0])
        ticks.add(VGroup(Line(p + UP * 0.09, p + DOWN * 0.09, color=CONTEXT, stroke_width=2.5),
                         tex(lab, size=32, color=CONTEXT).next_to(p, DOWN, 0.14)))
    tgt = DashedLine([BX0 + PI26 * BS, BY - 0.75, 0], [BX0 + PI26 * BS, BY + 0.95, 0], color=INK,
                     stroke_width=3.5, dash_length=0.1).set_z_index(5)
    return ln, ticks, tgt


class S03Euler(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        E = euler_eq()
        ln, ticks, tgt = bar_axis()
        name = txt("Euler", 28, CONTEXT).next_to(E[0], LEFT, 0.6)
        self.go(w("Start with"), Create(ln), FadeIn(ticks), rt=0.4)
        self.go(w("Euler"), FadeIn(name), rt=0.3)
        S = np.cumsum([1 / n ** 2 for n in range(1, 1001)])
        b1 = bar_block(0, S[0], 1)
        self.go(w("One,"), FadeIn(E[0]), GrowFromEdge(b1, LEFT), self.pose_anim(point=b1.get_top()), rt=0.45)
        b2 = bar_block(S[0], S[1], 2)
        self.go(w("plus one over two"), FadeIn(E[1:3]), GrowFromEdge(b2, LEFT), rt=0.45)
        b3 = bar_block(S[1], S[2], 3)
        self.go(w("plus one over three"), FadeIn(E[3:5]), GrowFromEdge(b3, LEFT), rt=0.45)
        self.go(w("on forever."), FadeIn(E[5:7]), rt=0.4)
        rest = [bar_block(S[k - 1], S[k], k + 1) for k in range(3, 10)]
        cur = DecimalNumber(S[2], num_decimal_places=4, font_size=40, color=INK)
        n_lab = tex(r"3", r"\text{ terms}", size=36, color=CONTEXT)
        read = VGroup(n_lab, cur).arrange(RIGHT, buff=0.35).move_to([-2.4, -1.75, 0])
        self.go(w("Ten terms"), FadeIn(read), rt=0.25)
        t0 = self.now
        for k, b in enumerate(rest):
            self.go(t0 + 0.08 * k, FadeIn(b), rt=0.07)
        n10 = tex(r"10", r"\text{ terms}", size=36, color=CONTEXT).move_to(n_lab)
        self.snap(self.now, n10, remove=[n_lab])
        cur.set_value(S[9])
        self.go(w("one point five five."), pulse(cur, 1.15), self.pose_anim(point=rest[-1].get_top()), rt=0.5)
        fill = bar_block(S[9], S[999], 2)
        fill.set_fill(CONTEXT, 0.6)
        n1k = tex(r"1{,}000", r"\text{ terms}", size=36, color=CONTEXT).move_to(n10).align_to(n10, RIGHT)
        self.go(w("A thousand"), GrowFromEdge(fill, LEFT), FadeOut(n10), FadeIn(n1k),
                ChangeDecimalToValue(cur, S[999]), rt=1.2)
        self.go(w("six four four."), pulse(cur, 1.15), rt=0.5)
        t_lab = tex(r"\frac{\pi^2}{6} = 1.6449\ldots", size=38).next_to(tgt, UP, 0.1).shift(LEFT * 0.9)
        self.go(w("settles"), Create(tgt), self.pose_anim(point=tgt.get_top()), rt=0.4)
        self.go(w("pi squared"), FadeIn(E[7:9]), FadeIn(t_lab), rt=0.5)
        self.go(w("six.", after=50.0), StrokePulse(tgt), rt=0.5)
        self.finish()


# ---------------------------------------------------------------- S04: made of primes
def factor(p, size=44):
    f = tex(r"(1-", str(p), r"^{-s})^{-1}", size=size)
    f[1].set_color(TEAL)
    return f


def series(p, size=34):
    return tex(r"\Big(1", "+", r"\frac{1}{" + str(p) + r"^s}", "+", r"\frac{1}{" + str(p * p) + r"^s}",
               "+", r"\cdots\Big)", size=size)


class S04Product(Film):
    def construct(self):
        w = self.w
        E = euler_eq()
        ln, ticks, tgt = bar_axis()
        S = np.cumsum([1 / n ** 2 for n in range(1, 1001)])
        blocks = VGroup(*[bar_block(0 if k == 0 else S[k - 1], S[k], k + 1) for k in range(10)])
        fill = bar_block(S[9], S[999], 2).set_fill(CONTEXT, 0.6)
        # the readout exactly as S03 leaves it: laid out for "3 terms", the label swapped twice
        cur = DecimalNumber(S[2], num_decimal_places=4, font_size=40, color=INK)
        n_lab = tex(r"3", r"\text{ terms}", size=36, color=CONTEXT)
        VGroup(n_lab, cur).arrange(RIGHT, buff=0.35).move_to([-2.4, -1.75, 0])
        n10 = tex(r"10", r"\text{ terms}", size=36, color=CONTEXT).move_to(n_lab)
        n1k = tex(r"1{,}000", r"\text{ terms}", size=36, color=CONTEXT).move_to(n10).align_to(n10, RIGHT)
        cur.set_value(S[9])
        cur.set_value(S[999])
        read = VGroup(n1k, cur)
        t_lab = tex(r"\frac{\pi^2}{6} = 1.6449\ldots", size=38).next_to(tgt, UP, 0.1).shift(LEFT * 0.9)
        name = txt("Euler", 28, CONTEXT).next_to(E[0], LEFT, 0.6)
        self.add(E, ln, ticks, tgt, blocks, fill, read, t_lab, name)
        self.guide_at(GUIDE_LANE, point=tgt.get_top())

        self.go(w("Then Euler"), FadeOut(VGroup(ln, ticks, tgt, blocks, fill, read, t_lab)), FadeOut(E[7:9]),
                FadeOut(name), rt=0.4)
        E2 = tex("1", "+", r"\frac{1}{2^s}", "+", r"\frac{1}{3^s}", "+", r"\cdots", size=50).move_to([0, 2.45, 0])
        self.go(w("Swap"), *[Transform(E[i], E2[i]) for i in range(7)], self.pose_anim(point=E2.get_bottom()), rt=0.7)
        cond = tex(r"s > 1", size=38, color=CONTEXT).next_to(E2, RIGHT, 0.7)
        self.go(w("above one,"), FadeIn(cond, shift=LEFT * 0.1), rt=0.35)
        eqs = tex("=", size=48).move_to([-4.6, 1.05, 0])
        fs = [factor(2), factor(3), factor(5)]
        dots = tex(r"\cdots", size=48)
        row2 = VGroup(eqs, *fs, dots).arrange(RIGHT, buff=0.42).move_to([0, 1.05, 0])
        self.go(w("rebuilt"), FadeIn(eqs), rt=0.3)
        self.go(w("primes alone."), pulse(E[0:7], 1.04), rt=0.4)
        self.go(w("two,", after=60.0), FadeIn(fs[0], shift=DOWN * 0.1), self.pose_anim(point=fs[0].get_bottom()), rt=0.35)
        self.go(w("three,", after=61.0), FadeIn(fs[1], shift=DOWN * 0.1), rt=0.35)
        self.go(w("five,"), FadeIn(fs[2], shift=DOWN * 0.1), rt=0.35)
        self.go(w("every prime."), FadeIn(dots), self.pose_anim(point=dots.get_bottom()), rt=0.35)

        # multiply them out: one pick from each bracket gives each whole number once
        sr = [series(2), series(3), series(5)]
        row3 = VGroup(*sr).arrange(RIGHT, buff=0.12).move_to([0, -0.35, 0])
        links = VGroup(*[Line(f.get_bottom() + DOWN * 0.06, s.get_top() + UP * 0.06, color=CONTEXT,
                              stroke_width=2, stroke_opacity=0.7) for f, s in zip(fs, sr)])
        self.go(w("Multiply"), FadeIn(row3), Create(links), rt=0.45)
        picks = [sr[0][4], sr[1][2], sr[2][0][-1]]
        rings = VGroup(*[SurroundingRectangle(m, color=PURPLE, buff=0.06, corner_radius=0.08, stroke_width=4)
                         for m in picks])
        res = tex(r"\frac{1}{4^s}\cdot\frac{1}{3^s}\cdot 1", "=", r"\frac{1}{12^s}", size=38).move_to([-3.5, -1.65, 0])
        res[2].set_color(PURPLE)
        self.go(w("out,", after=65.0), Create(rings), FadeIn(res), rt=0.45)
        tiles = VGroup()
        for n in range(1, 13):
            sq = RoundedRectangle(width=0.5, height=0.5, corner_radius=0.08, stroke_color=CONTEXT,
                                  stroke_width=2, fill_color=PANEL, fill_opacity=1)
            tiles.add(VGroup(sq, tex(str(n), size=28).move_to(sq)))
        tiles.arrange(RIGHT, buff=0.1).move_to([1.85, -1.65, 0])
        self.go(w("every whole"), FadeIn(tiles), rt=0.2)
        t0 = self.now
        order = [11] + list(range(11))
        for j, k in enumerate(order):
            self.go(t0 + 0.08 * j, tiles[k][0].animate.set_stroke(ACTIVE, 3.5).set_fill(ACTIVE, 0.22), rt=0.08)
        self.go(w("exactly once."), pulse(tiles, 1.06), rt=0.4)
        zl = tex(r"\zeta(s)", "=", size=50).next_to(E2, LEFT, 0.25)
        zl[0].set_color(AMBER)
        self.go(w("This is"), FadeOut(VGroup(row3, links, rings, res, tiles)), rt=0.3)
        self.go(w("zeta"), FadeIn(zl, shift=RIGHT * 0.1), self.pose_anim(point=zl.get_bottom()), rt=0.4)
        br = Brace(row2[1:], DOWN, color=TEAL)
        bl = txt("made of primes", 28, TEAL).next_to(br, DOWN, 0.12)
        self.go(w("made of"), GrowFromCenter(br), FadeIn(bl), self.pose_anim(point=bl.get_right()), rt=0.3)
        self.go(w("primes.", after=70.5), *[pulse(f[1], 1.4) for f in fs], rt=0.35)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S05: smooth against jumpy
SPL = Plane([-6.4, -2.0, 0], 5.6 / 30, 3.7 / 11)      # staircase up to 30
ZPL = Plane([0.7, -2.0, 0], 4.5 / 3.2, 3.7 / 13.5)     # zeta(s) for real s from 1 to 4 (x = s - 1)


def small_stairs():
    pts, k = [SPL.p(0, 0)], 0
    risers = VGroup()
    for p in PRIMES[:10]:
        pts += [SPL.p(p, k), SPL.p(p, k + 1)]
        risers.add(Line(SPL.p(p, k), SPL.p(p, k + 1), color=INK, stroke_width=5).set_z_index(4))
        k += 1
    pts.append(SPL.p(30, k))
    return polyline(pts, INK, 4.5, z=3), risers


def zeta_curve():
    zr = np.array(DATA["zeta_real"])
    return polyline([ZPL.p(s - 1, z) for s, z in zr], AMBER, 5, z=3, smooth=True)


class S05Smooth(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        a1 = axes2(SPL.p(0, 0), 5.85, 3.95)
        a2 = axes2(ZPL.p(0, 0), 4.75, 3.95)
        st, risers = small_stairs()
        zc = zeta_curve()
        l1 = txt("primes", 28).next_to(a1, UP, 0.15).align_to(a1, LEFT).shift(RIGHT * 0.3)
        l2 = tex(r"\zeta(s)\ \text{for real } s > 1", size=36, color=AMBER).next_to(a2, UP, 0.15).align_to(a2, LEFT).shift(RIGHT * 0.3)
        sx = VGroup(*[tex(str(v), size=30, color=CONTEXT).next_to(ZPL.p(v - 1, 0), DOWN, 0.12) for v in (1, 2, 3, 4)])
        self.go(w("But primes"), Create(a1), Create(st), FadeIn(l1), self.pose_anim(point=st.get_center()), rt=0.5)
        self.go(w("jump,"), *[StrokePulse(r, factor=2.2, color=PURPLE) for r in risers], rt=0.6)
        self.go(w("this sum"), Create(a2), FadeIn(l2), FadeIn(sx), rt=0.4)
        self.go(w("smooth."), Create(zc), self.pose_anim(point=zc.get_center()), rt=0.8)
        q = tex("?", size=110, color=PURPLE).move_to([0.25, 0.6, 0])
        self.go(w("How can"), FadeIn(q, scale=1.4), rt=0.4)
        self.go(w("smooth", after=75.0), StrokePulse(zc), self.pose_anim(point=zc.get_center()), rt=0.5)
        self.go(w("jumpy?"), *[StrokePulse(r, factor=2.2, color=PURPLE) for r in risers],
                self.pose_anim(point=st.get_center()), rt=0.6)
        self.finish()
