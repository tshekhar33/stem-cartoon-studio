"""Chapters 6-9: spinning arrows, the spiral into the first zero, the first zeros on the strip,
bet 2 and the line (1:17-2:20)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, pulse, tint_pulse
from components import (axes2, polyline, Strip, Choice, countdown_ring, check_mark, card_panel,
                        cplx_arrow, ZEROS, DATA, Plane, PRIMES, delta)
from scenes_a import SPL, ZPL, small_stairs, zeta_curve

T1 = float(ZEROS[0])
NS = np.arange(1, 4001)


def terms(sig, t, alt=False, N=4000):
    n = NS[:N]
    z = n ** (-sig) * np.exp(-1j * t * np.log(n))
    if alt:
        z = z * np.where(n % 2 == 1, 1.0, -1.0)
    return z


def to3(c, z, R):
    return np.array([c[0] + R * z.real, c[1] + R * z.imag, 0.0])


# ---------------------------------------------------------------- S06: a size and a turn
WC = np.array([2.6, -0.35, 0])      # centre of the arrow plane
WR = 1.9                             # length of the n = 1 arrow
SP = Plane([-6.2, -1.55, 0], 2.0, 0.16)     # the s-plane sketch: real part across, t up
SIG0, TA, TB, TC = 0.5, 1.0, 3.0, 6.0


def arrow_n(n, sig, t, c=WC, R=WR, width=5):
    z = n ** (-sig) * np.exp(-1j * t * np.log(n))
    return cplx_arrow(c, to3(c, z, R), width=width)


def s_plane():
    ax = axes2(SP.p(0, 0), 3.2, 3.6)
    l_re = txt("real part", 22, CONTEXT).next_to(ax.h, DOWN, 0.42)
    l_t = tex("t", size=34, color=CONTEXT).next_to(ax.v.get_end(), LEFT, 0.12)
    half = DashedLine(SP.p(0.5, 0), SP.p(0.5, 21), color=TEAL, stroke_width=3, dash_length=0.1)
    hl = tex(r"\tfrac12", size=30, color=TEAL).next_to(SP.p(0.5, 0), DOWN, 0.1)
    g = VGroup(ax, l_re, l_t, half, hl)
    return g


class S06Arrows(Film):
    def construct(self):
        w = self.w
        a1 = axes2(SPL.p(0, 0), 5.85, 3.95)
        a2 = axes2(ZPL.p(0, 0), 4.75, 3.95)
        st, risers = small_stairs()
        zc = zeta_curve()
        l1 = txt("primes", 28).next_to(a1, UP, 0.15).align_to(a1, LEFT).shift(RIGHT * 0.3)
        l2 = tex(r"\zeta(s)\ \text{for real } s > 1", size=36, color=AMBER).next_to(a2, UP, 0.15).align_to(a2, LEFT).shift(RIGHT * 0.3)
        sx = VGroup(*[tex(str(v), size=30, color=CONTEXT).next_to(ZPL.p(v - 1, 0), DOWN, 0.12) for v in (1, 2, 3, 4)])
        q = tex("?", size=110, color=PURPLE).move_to([0.25, 0.6, 0])
        self.add(a1, a2, st, zc, l1, l2, sx, q)
        self.guide_at(GUIDE_LANE, point=st.get_center())

        self.go(w("Don't watch"), FadeOut(VGroup(a1, st, l1, q)), rt=0.4)
        self.go(w("Watch the waves."), FadeOut(VGroup(a2, zc, l2, sx)), rt=0.35)
        sig, t = ValueTracker(SIG0), ValueTracker(TA)
        sp = s_plane()
        sdot = always_redraw(lambda: Dot(SP.p(sig.get_value(), t.get_value()), radius=0.08, color=INK).set_z_index(6))
        slab = always_redraw(lambda: tex("s", size=36).next_to(SP.p(sig.get_value(), t.get_value()), UR, 0.06).set_z_index(6))
        eq_s = tex("s", "=", r"\sigma", "+", "i", "t", size=46).move_to([-4.6, 3.05, 0])
        self.add(sig, t)
        self.go(w("Let s"), FadeIn(sp), FadeIn(sdot), FadeIn(slab), FadeIn(eq_s), self.pose_anim(point=sp.get_right()), rt=0.5)
        tline = always_redraw(lambda: DashedLine(SP.p(0, t.get_value()), SP.p(sig.get_value(), t.get_value()),
                                                 color=CONTEXT, stroke_width=2.5, dash_length=0.07).set_z_index(5))
        self.go(w("imaginary part t."), tint_pulse(eq_s[5], INK, 1.5), FadeIn(tline), rt=0.5)

        # each term: a size and a turn
        circ = Circle(radius=WR, color=CONTEXT, stroke_width=2, stroke_opacity=0.35).move_to(WC)
        wax = VGroup(Line(WC + LEFT * 2.1, WC + RIGHT * 2.1, color=CONTEXT, stroke_width=2, stroke_opacity=0.6),
                     Line(WC + DOWN * 2.1, WC + UP * 2.1, color=CONTEXT, stroke_width=2, stroke_opacity=0.6))
        arr = always_redraw(lambda: arrow_n(3, sig.get_value(), t.get_value()))
        eq = tex(r"\frac{1}{3^{s}}", "=", r"\frac{1}{3^{\sigma}}", r"\cdot", r"e^{-i\,t\ln 3}", size=46).move_to([2.6, 3.1, 0])
        self.go(w("Then each term"), FadeIn(wax), FadeIn(circ), FadeIn(eq[0]), FadeIn(arr),
                self.pose_anim(point=WC + RIGHT * 1.2), rt=0.45)
        self.go(w("splits"), FadeIn(eq[1:]), rt=0.5)
        b_size = Brace(eq[2], DOWN, color=INK, buff=0.08)
        b_turn = Brace(eq[4], DOWN, color=INK, buff=0.08)
        l_size = txt("size", 26).next_to(b_size, DOWN, 0.08)
        l_turn = txt("turn", 26).next_to(b_turn, DOWN, 0.08)
        self.go(w("size", after=86.0), GrowFromCenter(b_size), FadeIn(l_size), rt=0.35)
        self.go(w("turn."), GrowFromCenter(b_turn), FadeIn(l_turn), rt=0.35)
        self.go(w("The real part"), tint_pulse(eq_s[2], INK, 1.5), tint_pulse(eq[2], INK, 1.3), rt=0.5)
        self.go(w("sets the size."), sig.animate.set_value(0.12), rate_func=there_and_back, rt=1.0)
        sig.set_value(SIG0)

        ang = always_redraw(lambda: Arc(radius=0.75, start_angle=0, angle=-((t.get_value() * np.log(3)) % TAU),
                                        arc_center=WC, color=INK, stroke_width=3).set_fill(opacity=0))
        ang_l = tex(r"t\ln 3", size=34).move_to(WC + np.array([1.05, 0.45, 0]))
        self.go(w("The imaginary part spins"), tint_pulse(eq[4], INK, 1.2), FadeIn(ang), rt=0.4)
        self.go(w("it,", after=91.5), t.animate.set_value(TB), rt=w("radians.") - w("it,", after=91.5) + 0.4,
                rate_func=smooth)
        self.go(w("radians.") + 0.45, FadeIn(ang_l), rt=0.3)

        # callback: the i^i Short
        cb = card_panel(3.7, 1.15).move_to([-1.45, -2.4, 0])
        cb_t = tex(r"i^{\,i} = e^{-\pi/2} \approx 0.208", size=34).move_to(cb).shift(UP * 0.15)
        cb_c = txt("from the i^i Short", 20, CONTEXT).next_to(cb_t, DOWN, 0.12)
        self.go(w("It's the same"), FadeIn(VGroup(cb, cb_t, cb_c), shift=UP * 0.15),
                self.pose_anim(point=cb.get_right()), rt=0.45)
        self.go(w("real number."), pulse(cb_t, 1.08), rt=0.4)

        # every term spins at its own speed
        fan = always_redraw(lambda: VGroup(*[arrow_n(n, sig.get_value(), t.get_value(), width=5 - 0.4 * n)
                                             for n in range(1, 7)]))
        self.go(w("Every term"), FadeOut(VGroup(ang, ang_l, b_size, b_turn, l_size, l_turn, cb, cb_t, cb_c)),
                FadeOut(arr), FadeIn(fan), self.pose_anim(point=WC + RIGHT * 2.0), rt=0.35)
        t_end = self.END - 1 / FPS
        self.go(self.now, t.animate.set_value(TC), rt=t_end - self.now, rate_func=linear)
        self.finish()


# ---------------------------------------------------------------- S07: the spiral into zero
CC = np.array([1.9, -0.25, 0])      # centre of the chain plane
CR = 0.75


def chain(sig, t, N, alt, c=CC, R=CR, n_arrows=14, z_scale=1.0):
    z = terms(sig, t, alt, N)
    S = np.concatenate([[0], np.cumsum(z)])
    pts = [to3(c, s, R * z_scale) for s in S]
    g = VGroup()
    for k in range(min(n_arrows, N)):
        g.add(cplx_arrow(pts[k], pts[k + 1], width=max(2.0, 5 - 0.25 * k), tip=0.13))
    if N > n_arrows:
        g.add(polyline(pts[n_arrows:], AMBER, 2.2, z=3))
    return g


class S07Spiral(Film):
    def construct(self):
        w = self.w
        sp = s_plane()
        eq_s = tex("s", "=", r"\sigma", "+", "i", "t", size=46).move_to([-4.6, 3.05, 0])
        sig, t = SIG0, ValueTracker(TC)
        fan = VGroup(*[arrow_n(n, sig, TC, width=5 - 0.4 * n) for n in range(1, 7)])
        circ = Circle(radius=WR, color=CONTEXT, stroke_width=2, stroke_opacity=0.35).move_to(WC)
        wax = VGroup(Line(WC + LEFT * 2.1, WC + RIGHT * 2.1, color=CONTEXT, stroke_width=2, stroke_opacity=0.6),
                     Line(WC + DOWN * 2.1, WC + UP * 2.1, color=CONTEXT, stroke_width=2, stroke_opacity=0.6))
        eq = tex(r"\frac{1}{3^{s}}", "=", r"\frac{1}{3^{\sigma}}", r"\cdot", r"e^{-i\,t\ln 3}", size=46).move_to([2.6, 3.1, 0])
        sdot = always_redraw(lambda: Dot(SP.p(sig, t.get_value()), radius=0.08, color=INK).set_z_index(6))
        slab = always_redraw(lambda: tex("s", size=36).next_to(SP.p(sig, t.get_value()), UR, 0.06).set_z_index(6))
        tline = always_redraw(lambda: DashedLine(SP.p(0, t.get_value()), SP.p(sig, t.get_value()),
                                                 color=CONTEXT, stroke_width=2.5, dash_length=0.07).set_z_index(5))
        self.add(t, sp, eq_s, fan, circ, wax, eq, sdot, slab, tline)
        self.guide_at(GUIDE_LANE, point=WC + RIGHT * 2.0)

        # head to tail
        ch6 = chain(sig, TC, 6, False, n_arrows=6)
        hz = VGroup(Line(CC + LEFT * 3.3, CC + RIGHT * 3.3, color=CONTEXT, stroke_width=2, stroke_opacity=0.5),
                    Line(CC + DOWN * 3.0, CC + UP * 3.0, color=CONTEXT, stroke_width=2, stroke_opacity=0.5))
        self.go(w("Lay the arrows"), FadeOut(VGroup(circ, eq)), ReplacementTransform(wax, hz),
                *[Transform(fan[k], ch6[k]) for k in range(6)], rt=0.9)
        self.remove(fan)
        self.add(ch6)
        plain = tex("1", "+", r"\frac{1}{2^s}", "+", r"\frac{1}{3^s}", "+", r"\cdots", size=42).move_to([0.3, 3.3, 0])
        self.go(w("tail."), FadeIn(plain), rt=0.35)
        Np = ValueTracker(6)
        pch = always_redraw(lambda: chain(sig, TC, int(Np.get_value()), False))
        self.add(Np)
        self.snap(w("Inside"), pch, remove=[ch6])
        self.go(w("Inside"), Np.animate.set_value(400), rt=w("settles,") - w("Inside") - 0.1,
                rate_func=lambda a: a ** 2)
        nev = txt("never settles", 26, PURPLE).next_to(plain, RIGHT, 0.6)
        self.go(w("settles,") + 0.1, FadeIn(nev), rt=0.3)

        alt = tex("1", "-", r"\frac{1}{2^s}", "+", r"\frac{1}{3^s}", "-", r"\cdots", size=42).move_to(plain)
        alt[1].set_color(PURPLE)
        alt[5].set_color(PURPLE)
        Rt = ValueTracker(CR)
        Na = ValueTracker(30)
        ach = always_redraw(lambda: chain(sig, t.get_value(), int(Na.get_value()), True, R=Rt.get_value()))
        self.add(Rt, Na)
        self.go(w("alternating"), FadeOut(pch), FadeOut(nev), FadeIn(ach), *[Transform(plain[i], alt[i]) for i in range(7)],
                self.pose_anim(point=plain.get_bottom()), rt=0.6)
        same = txt("same zeros inside the strip", 22, CONTEXT).next_to(plain, RIGHT, 0.45)
        self.go(w("same zeros"), FadeIn(same), rt=0.35)

        # set s to the first zero
        chip = tex(r"s = \tfrac12 + 14.13\,i", size=42).move_to([-4.6, 3.05, 0])
        self.go(w("Now set"), FadeOut(eq_s), FadeIn(chip), Rt.animate.set_value(1.3), rt=0.35)
        self.go(w("one half,", after=109.0), t.animate.set_value(T1), rt=w("i.", after=111.0) - w("one half,", after=109.0) + 0.3,
                rate_func=smooth)
        # the long spiral: even partial sums (each pair of arrows) curl smoothly into the origin,
        # drawn while the view zooms in so the curl stays visible
        A = np.concatenate([[0], np.cumsum(terms(sig, T1, True))])
        EV = A[::2]                                    # S_0, S_2, S_4, ... S_4000
        M = ValueTracker(15.0)                         # number of pairs drawn
        Zt = ValueTracker(1.0)
        VIEW = 3.0

        def spiral():
            m = int(M.get_value())
            z = Zt.get_value()
            pts = [to3(CC, a, 1.3 * z) for a in EV[:m + 1]]
            keep = [p for p in pts if np.linalg.norm(p - CC) < VIEW]
            g = VGroup()
            if len(keep) > 1:
                g.add(polyline(keep, AMBER, 3.2, z=4, smooth=True))
            g.add(Dot(to3(CC, EV[m], 1.3 * z), radius=0.06, color=AMBER).set_z_index(6))
            return g
        sp_m = always_redraw(spiral)
        mag = DecimalNumber(abs(EV[70]), num_decimal_places=4, font_size=36, color=INK)
        mag_l = tex(r"|\text{sum}| =", size=36)
        zoom = DecimalNumber(1, num_decimal_places=0, font_size=30, color=CONTEXT)
        zoom_l = txt("zoom ×", 24, CONTEXT)
        r1 = VGroup(mag_l, mag).arrange(RIGHT, buff=0.18)
        r2 = VGroup(zoom_l, zoom).arrange(RIGHT, buff=0.1)
        rd = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([5.55, 1.95, 0])

        def upd(mm):
            mag.set_value(abs(EV[int(M.get_value())]))
            zoom.set_value(Zt.get_value())
            zoom.next_to(zoom_l, RIGHT, 0.1)
        rd.add_updater(upd)
        self.add(M, Zt)
        t_a = w("The arrows", after=112.0)
        t_b = w("curl")
        self.go(t_a, Na.animate.set_value(140), self.pose_anim(point=CC + RIGHT * 1.5), rt=t_b - t_a - 0.1,
                rate_func=linear)
        M.set_value(70)
        self.snap(t_b, sp_m, remove=[ach])
        self.go(t_b, FadeIn(rd), rt=0.2)
        t_end = w("zero.", after=115.0) - 0.2
        self.go(self.now, M.animate.set_value(2000), Zt.animate.set_value(25), rt=t_end - self.now,
                rate_func=lambda a: a ** 1.6)
        rd.clear_updaters()
        mag.set_value(abs(EV[2000]))
        zero = Dot(CC, radius=0.11, color=INK).set_z_index(9)
        zl = tex(r"0", size=36).next_to(mag_l, RIGHT, 0.18)
        self.go(self.now, FadeIn(zero, scale=2), FadeOut(mag), FadeIn(zl), rt=0.3)
        self.retire_all(keep=[zero], point=CC)
        self.finish()


# ---------------------------------------------------------------- S08: the first zeros on the strip
STRIP = Strip(cx=-3.4, y0=-2.45, unit=2.6, height=5.15, T=32)


def strip_world(S=STRIP):
    g = S.build()
    t_ax = VGroup(Line(S.p(-0.32, 0), S.p(-0.32, S.T), color=CONTEXT, stroke_width=2),
                  tex("t", size=34, color=CONTEXT).next_to(S.p(-0.32, S.T), UP, 0.1))
    return g, t_ax


def zero_labels(S=STRIP, n=3):
    return VGroup(*[tex(f"{ZEROS[k]:.2f}", size=34).next_to(S.p(0.5, ZEROS[k]), RIGHT, 0.22) for k in range(n)])


class S08Zeros(Film):
    def construct(self):
        w = self.w
        zero = Dot(CC, radius=0.11, color=INK).set_z_index(9)
        self.add(zero)
        self.guide_at(GUIDE_LANE, point=CC)
        g, t_ax = strip_world()
        d = [STRIP.zero_dot(z) for z in ZEROS[:3]]
        labs = zero_labels()
        self.go(w("That's the first"), FadeIn(g), FadeIn(t_ax), zero.animate.move_to(d[0]).scale(0.07 / 0.11),
                self.pose_anim(point=STRIP.p(0.9, ZEROS[0])), rt=0.8)
        self.snap(self.now, d[0], remove=[zero])
        lab1 = tex(r"\tfrac12 + 14.13\,i", size=34).next_to(d[0], RIGHT, 0.22)
        lab1.add_background_rectangle(color=BG, opacity=1, buff=0.06)   # it crosses the strip's edge
        lab1.set_z_index(6)
        self.go(self.now, FadeIn(lab1, shift=LEFT * 0.1), pulse(d[0], 1.8), rt=0.4)
        self.go(w("twenty-one"), FadeIn(d[1], scale=2), FadeIn(labs[1], shift=LEFT * 0.1),
                self.pose_anim(point=STRIP.p(0.9, ZEROS[1])), rt=0.4)
        self.go(w("twenty-five"), FadeIn(d[2], scale=2), FadeIn(labs[2], shift=LEFT * 0.1), rt=0.4)
        self.go(w("one.", after=121.5), FadeOut(lab1), rt=0.2)
        self.go(self.now, FadeIn(labs[0]), FadeIn(STRIP.zero_dot(ZEROS[3])), rt=0.2)   # S09 draws every zero below t = 32
        self.finish()


# ---------------------------------------------------------------- S09: plane or line? bet 2
class S09Line(Film):
    def construct(self):
        w = self.w
        T = ValueTracker(32.0)
        S = Strip(cx=STRIP.cx, y0=STRIP.y0, unit=STRIP.unit, height=STRIP.height, T=32)

        def world():
            S.T = T.get_value()
            g, t_ax = strip_world(S)
            return VGroup(g, t_ax)
        sw = always_redraw(world)

        def dots():
            S.T = T.get_value()
            r = 0.075 if S.T < 60 else max(0.035, 0.075 * (60 / S.T) ** 0.45)
            return S.zeros(r=r)
        dz = always_redraw(dots)
        labs = zero_labels()
        self.add(T, sw, dz, labs)
        self.guide_at(GUIDE_LANE, point=STRIP.p(0.9, ZEROS[1]))   # S08 ends pointing here
        self.go(w("So where"), *[pulse(lb, 1.1) for lb in labs], rt=0.4)

        pl = Choice("PLANE", width=2.3, size=30, is_tex=False).move_to([LANE_X - 1.3, 1.9, 0])
        ln = Choice("LINE", width=2.3, size=30, is_tex=False).move_to([LANE_X + 1.3, 1.9, 0])
        rng = np.random.default_rng(4)
        scat = VGroup(*[Dot([LANE_X - 1.3 + rng.uniform(-0.8, 0.8), 0.85 + rng.uniform(-0.45, 0.45), 0],
                            radius=0.05, color=INK) for _ in range(9)])
        lined = VGroup(*[Dot([LANE_X + 1.3, 0.4 + 0.12 * k, 0], radius=0.05, color=INK) for k in range(9)])
        self.go(w("Scattered"), FadeIn(pl, shift=UP * 0.15), FadeIn(scat), self.pose_anim(point=pl.get_bottom()), rt=0.35)
        self.go(w("lined up?"), FadeIn(ln, shift=UP * 0.15), FadeIn(lined), self.pose_anim(point=ln.get_bottom()), rt=0.35)
        tr = ValueTracker(0)
        cd = countdown_ring([LANE_X, -0.5, 0], tr)
        self.add(tr)
        self.go(w("Make a guess."), FadeIn(cd), rt=0.25)
        t_g = w("guess.", after=126.0) + 0.25
        t_ans = w("Lined up.", after=128.0)
        self.go(t_g, tr.animate.set_value(1), rt=t_ans - t_g - 0.1, rate_func=linear)
        self.go(t_ans, *ln.lit(), pl.animate.set_opacity(0.3), scat.animate.set_opacity(0.3), FadeOut(cd),
                FadeOut(labs), rt=0.35)

        # all the zeros found so far, on one line
        cnt = DecimalNumber(3, num_decimal_places=0, font_size=40, color=INK)
        cnt_l = txt("zeros drawn", 26, CONTEXT)
        crow = VGroup(cnt, cnt_l).arrange(RIGHT, buff=0.2).move_to([LANE_X, -0.45, 0])
        def upd_c(m):
            cnt.set_value(int((ZEROS <= T.get_value()).sum()))
            cnt.next_to(cnt_l, LEFT, 0.2)
        crow.add_updater(upd_c)
        self.go(w("Every zero"), FadeIn(crow), rt=0.3)
        self.go(self.now, T.animate.set_value(237.0), rt=w("exactly", after=133.0) - self.now, rate_func=smooth)
        crow.clear_updaters()
        cnt.set_value(100)
        half_hi = DashedLine(S.p(0.5, 0), S.p(0.5, S.T), color=TEAL, stroke_width=9, dash_length=0.12,
                             dashed_ratio=0.6).set_z_index(3)
        self.go(w("one half.", after=133.9), FadeIn(half_hi, rate_func=there_and_back), rt=0.7)
        self.remove(half_hi)
        big = tex(r"> 12{,}000{,}000{,}000{,}000", size=50).move_to([LANE_X - 0.35, -1.45, 0])
        big_c = txt("checked, all on the line", 24, CONTEXT).next_to(big, DOWN, 0.15)
        self.go(w("Computers"), FadeOut(crow), FadeIn(big, shift=UP * 0.1), self.pose_anim(point=big.get_bottom()), rt=0.4)
        self.go(w("twelve trillion"), FadeIn(big_c), pulse(big, 1.06), rt=0.45)

        # but what if one is off the line?
        S.T = 237.0
        t_h = 150.0
        mz = S.maybe_zero(0.5, t_h, r=0.14)
        mq = tex("?", size=64, color=PURPLE).next_to(S.p(0.82, t_h), RIGHT, 0.25)
        self.go(w("But what if"), FadeIn(mz), self.pose_anim(point=S.p(0.8, t_h)), rt=0.3)
        self.go(w("off the line?"), mz.animate.move_to(S.p(0.82, t_h)), rt=0.35)
        self.go(w("line?", after=139.0), FadeIn(mq, scale=1.3), rt=0.3)
        self.retire_all()
        self.finish()
