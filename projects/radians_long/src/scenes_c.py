"""Chapters 8-12: the passenger pi/180, piling up, the pendulum, synthesis,
the passenger is one, and e^{i theta} (2:54-5:14)."""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter
from components import (circle_mob, axis_mob, center_dot, radius_line, arc_mob, sine_seg, cos_seg,
                        walker_dot, angle_marker, ticks, walker_group, dot_follow, delta_walker,
                        velocity_arrow, bent_radius, ZoomInset, Pendulum, compass_icon,
                        building_icon, setsquare_icon)
from scenes_a import pulse
from scenes_b import (world, make_lane_rule, up_component, sine_label_updater, TICK_DIM,
                      radius_label)


# ------------------------------------------------------------------ S07 end state
def test_end_state():
    st = world()
    rule = make_lane_rule()
    chk = tex(r"\checkmark", size=48, color=ACTIVE).next_to(rule, RIGHT, 0.25)
    eq = tex(r"\frac{d}{d\theta}\sin\theta", "=", r"v_{\uparrow}", size=52).move_to([LANE_X, 1.25, 0])
    cos_part = tex(r"\cos\theta", size=52, color=MEASURE).move_to(eq[2]).align_to(eq[2], LEFT)
    t_eq = tex(r"\left.\frac{d}{d\theta}\sin\theta\right|_{180^\circ}", "=", "{?}", size=50)
    t_eq.move_to([LANE_X - 0.2, -0.45, 0])
    m1 = tex("-1", size=50, color=INK).move_to(t_eq[2]).align_to(t_eq[2], LEFT)
    c180 = tex(r"\cos 180^\circ = -1", size=46).move_to([LANE_X - 0.3, -1.55, 0])
    c180k = tex(r"\checkmark", size=44, color=ACTIVE).next_to(c180, RIGHT, 0.3)
    ring = Circle(radius=0.24, stroke_color=QUESTION, stroke_width=4).move_to(P(PI))
    l180 = tex(r"180^\circ", size=40, color=QUESTION).move_to(P(PI) + np.array([-0.75, 0.78, 0]))
    st.update(dict(rule=rule, chk=chk, eq0=eq[0], eq1=eq[1], cos_part=cos_part, t0=t_eq[0],
                   t1=t_eq[1], m1=m1, c180=c180, c180k=c180k, ring=ring, l180=l180,
                   delta=delta_walker(PI, phase=PI * R / 0.16), wdot=walker_dot(PI),
                   v=velocity_arrow(PI), up=up_component(PI)))
    return st


# ------------------------------------------------------------------ S08
SLICE = TAU / 360


def slice_parts():
    sl = arc_mob(0, SLICE, color=QUESTION, width=16, r=R + 0.1)
    lab = tex(r"1^\circ", size=42, color=QUESTION).move_to(P(0) + np.array([0.75, 0.55, 0]))
    lead = Line(P(SLICE / 2, R + 0.14), lab.get_corner(DL) + np.array([0.02, 0.05, 0]),
                color=QUESTION, stroke_width=2)
    return sl, lab, lead


def passenger_eq():
    e = tex(r"\frac{d}{dx}\sin(x^\circ)", "=", r"\frac{\pi}{180}", r"\cos(x^\circ)", size=50)
    e.move_to([LANE_X, 1.0, 0])
    e[2].set_color(QUESTION)
    br = Brace(e[2], DOWN, buff=0.12, color=QUESTION)
    bl = txt("passenger", 28, QUESTION).next_to(br, DOWN, 0.12)
    return e, br, bl


class S08Degrees(Chapter):
    def construct(self):
        w = self.w
        s = test_end_state()
        self.add(*s.values())
        gone = [s[k] for k in ("rule", "chk", "eq0", "eq1", "cos_part", "t0", "t1", "m1", "c180",
                               "c180k", "ring", "l180", "delta", "wdot", "v", "up")]
        tk = s["ticks"]
        self.go(w("Now count"), *[FadeOut(m) for m in gone], rt=0.25)
        self.go(w("count in"), tk.animate.set_stroke(opacity=0.85), rt=0.45)
        sl, lab, lead = slice_parts()
        self.go(w("degree walks"), FadeIn(sl), Create(lead), FadeIn(lab), rt=0.4)
        r1 = tex(r"1^\circ", "=", r"\tfrac{1}{360}", r"\ \text{turn}", size=50)
        r1.move_to([LANE_X, 2.55, 0])
        r1.shift(RIGHT * (1.45 - r1[1].get_left()[0]))
        r1[0].set_color(QUESTION)
        self.go(w("three-hundred-sixtieth"), FadeIn(r1), rt=0.4)
        r2 = tex("=", r"\frac{2\pi}{360}", r"\approx 0.01745", r"\ \text{radius}", size=46)
        r2.next_to(r1[1], DOWN, buff=0.75, aligned_edge=LEFT)
        self.go(w("two pi over"), FadeIn(r2[0]), FadeIn(r2[1]), rt=0.4)
        self.go(w("about zero point"), FadeIn(r2[2]), rt=0.4)
        self.go(w("of a unit,"), FadeIn(r2[3]), rt=0.3)
        r3 = tex(r"\approx", r"\tfrac{1}{57.3}", r"\ \text{radius}", size=48)
        r3.next_to(r2[0], DOWN, buff=0.6, aligned_edge=LEFT)
        # ruler: one radius divided into 57.3 one-degree steps (enlarged)
        x0, x1, y = 0.95, 6.35, -1.75
        L = x1 - x0
        bar = Line([x0, y, 0], [x1, y, 0], color=INK, stroke_width=4)
        step = L / (180 / PI)
        tks = VGroup(*[Line([x0 + k * step, y - 0.07, 0], [x0 + k * step, y + 0.07, 0],
                            color=CONTEXT, stroke_width=1.5) for k in range(58)])
        piece = Rectangle(width=step, height=0.24, fill_color=QUESTION, fill_opacity=1,
                          stroke_width=0).move_to([x0 + step / 2, y, 0])
        rl = txt("one radius (enlarged)", 22, CONTEXT).next_to(bar, UP, 0.22)
        pl = tex(r"1^\circ", size=36, color=QUESTION).next_to(piece, DOWN, 0.18).align_to(piece, LEFT)
        nl = tex(r"57.3\ \text{steps}", size=34, color=CONTEXT).next_to(bar, DOWN, 0.2).shift(RIGHT * 1.4)
        ruler = VGroup(bar, tks, piece, rl, pl, nl)
        self.go(w("which is one"), FadeIn(r3), Create(bar), FadeIn(tks), FadeIn(rl), rt=0.5)
        self.go(w("fifty-seventh."), FadeIn(piece), FadeIn(pl), FadeIn(nl), rt=0.4)

        # per degree the height changes at cos / 57.3
        self.go(w("So per degree,"), FadeOut(ruler), FadeOut(r1), FadeOut(r2), FadeOut(r3), rt=0.3)
        e4 = tex(r"\frac{d}{dx}\sin(x^\circ)", r"\approx", r"\cos(x^\circ)", r"\div 57.3", size=44)
        e4.move_to([0.6, 1.0, 0], aligned_edge=LEFT)   # leaves room for the check inside the safe area
        e4[3].set_color(QUESTION)
        self.go(self.now, FadeIn(e4[0]), rt=0.35)
        self.go(w("cosine divided"), FadeIn(e4[1]), FadeIn(e4[2]), rt=0.35)
        self.go(w("divided by"), FadeIn(e4[3]), rt=0.35)
        cb = tex(r"0.000174533", r"\approx", r"0.0099998", r"\div 57.3", size=40).move_to([LANE_X, -0.75, 0])
        cb[0].set_color(QUESTION)
        cb[3].set_color(QUESTION)
        cbl = txt("the calculator, from the start", 22, CONTEXT).next_to(cb, DOWN, 0.25)
        self.go(w("fifty-seven from"), FadeIn(cb), FadeIn(cbl), pulse(e4[3], QUESTION, 1.15), rt=0.5)
        ck = tex(r"\checkmark", size=44, color=ACTIVE).next_to(e4, RIGHT, 0.22)
        self.go(w("Degrees do not"), FadeOut(cb), FadeOut(cbl), rt=0.3)
        self.go(w("wrong."), FadeIn(ck), rt=0.3)
        e5, br, bl = passenger_eq()
        self.go(w("passenger:"), FadeOut(e4), FadeOut(ck), FadeIn(e5), rt=0.4)
        self.go(w("pi over one eighty."), GrowFromCenter(br), FadeIn(bl), rt=0.5)
        self.finish()


# ------------------------------------------------------------------ S09
def chains():
    rad = tex(r"\sin x", r"\xrightarrow{d/dx}", r"\cos x", r"\xrightarrow{d/dx}", r"-\sin x",
              r"\xrightarrow{d/dx}", r"-\cos x", r"\xrightarrow{d/dx}", r"\sin x", size=44)
    rad.move_to([0.45, 1.45, 0])
    rtag = txt("RAD", 24, PRIMARY, weight=MEDIUM).next_to(rad, LEFT, 0.4)
    k = r"\tfrac{\pi}{180}"
    deg = tex(r"\sin", r"\to", k, r"\cos", r"\to", r"-\left(" + k + r"\right)^{2}", r"\sin", r"\to",
              r"-\left(" + k + r"\right)^{3}", r"\cos", r"\to", r"\left(" + k + r"\right)^{4}", r"\sin",
              size=44)
    deg.move_to([0.45, -0.3, 0])
    for i in (2, 5, 8, 11):
        deg[i].set_color(QUESTION)
    dtag = txt("DEG", 24, QUESTION, weight=MEDIUM).next_to(deg, LEFT, 0.4)
    return rad, rtag, deg, dtag


GX0, GX1, GY = 2.9, 6.5, -2.15


def mini_graph(amp):
    ax = Line([GX0, GY, 0], [GX1, GY, 0], color=CONTEXT, stroke_width=2)
    f = lambda x: GY + amp * np.sin((x - GX0) / (GX1 - GX0) * 2 * TAU)
    cur = FunctionGraph(f, x_range=[GX0, GX1], color=SECONDARY, stroke_width=4)
    return ax, cur


class S09PileUp(Chapter):
    def construct(self):
        w = self.w
        st = world(tick_opacity=0.85)
        sl, lab, lead = slice_parts()
        e5, br, bl = passenger_eq()
        self.add(*st.values(), sl, lab, lead, e5, br, bl)
        top = VGroup(e5, br, bl)
        # "And" and "passengers" are 0.21 s apart, so the clear-out and the move share one beat
        self.go(w("And passengers"), *[FadeOut(m) for m in (*st.values(), sl, lab, lead)],
                top.animate.scale(0.72).move_to([0.2, 3.05, 0]), rt=0.6)
        rad, rtag, deg, dtag = chains()
        self.go(w("In radians,"), FadeIn(rtag), FadeIn(rad[0]), rt=0.35)
        for i, cue in zip((1, 3, 5, 7), ("slope of sine four", "sine four times,", "four times,",
                                          "times, and")):
            self.go(w(cue), FadeIn(rad[i]), FadeIn(rad[i + 1], shift=RIGHT * 0.1), rt=0.3)
        ok = SurroundingRectangle(rad[8], color=ACTIVE, buff=0.1, stroke_width=4)
        okk = tex(r"\checkmark", size=46, color=ACTIVE).next_to(ok, RIGHT, 0.15)
        self.go(w("back on sine exactly."), Create(ok), rt=0.4)
        self.go(w("exactly."), FadeIn(okk), pulse(rad[0], ACTIVE, 1.1), rt=0.4)

        self.go(w("In degrees,"), FadeIn(dtag), FadeIn(deg[0]), rt=0.3)
        groups = [(1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12)]
        cues = [w("you land", after=209.5), w("land back", after=209.8), w("back on", after=210.0),
                w("on sine", after=210.3)]
        for g, t in zip(groups, cues):
            self.go(t, *[FadeIn(deg[i]) for i in g], rt=0.2)
        self.go(w("sine shrunk"), pulse(deg[11], QUESTION, 1.1), rt=0.3)
        res = tex(r"\left(\tfrac{\pi}{180}\right)^{4}", r"\approx", r"9.3\times10^{-8}", "<",
                  r"\tfrac{1}{10{,}000{,}000}", size=46).move_to([-2.3, -2.1, 0])
        res[0].set_color(QUESTION)
        ax, ref = mini_graph(0.6)
        ref.set_stroke(color=CONTEXT, opacity=0.6)
        ref = DashedVMobject(ref, num_dashes=40)
        amp = ValueTracker(0.0)
        cur = always_redraw(lambda: mini_graph(0.6 * (PI / 180) ** (4 * amp.get_value()))[1])
        gl = txt("sine after four slopes", 20, CONTEXT).next_to(ax, UP, 0.8)   # clears the 0.6 crest
        self.add(amp)
        self.go(w("shrunk"), FadeIn(ax), FadeIn(ref), FadeIn(cur), FadeIn(gl), rt=0.3)
        self.go(self.now, amp.animate.set_value(1.0), FadeIn(res[0]), FadeIn(res[1]), FadeIn(res[2]),
                rt=0.9)
        cur.clear_updaters()
        self.go(w("ten-millionth"), FadeIn(res[3]), FadeIn(res[4]), rt=0.4)
        self.finish()


# ------------------------------------------------------------------ S10
PIV = np.array([-3.2, 2.85, 0])
PL = 4.0
AMP = 10 * DEGREES


class S10Pendulum(Chapter):
    def construct(self):
        w = self.w
        # S09 end state
        e5, br, bl = passenger_eq()
        top = VGroup(e5, br, bl).scale(0.72).move_to([0.2, 3.05, 0])
        rad, rtag, deg, dtag = chains()
        ok = SurroundingRectangle(rad[8], color=ACTIVE, buff=0.1, stroke_width=4)
        okk = tex(r"\checkmark", size=46, color=ACTIVE).next_to(ok, RIGHT, 0.15)
        res = tex(r"\left(\tfrac{\pi}{180}\right)^{4}", r"\approx", r"9.3\times10^{-8}", "<",
                  r"\tfrac{1}{10{,}000{,}000}", size=46).move_to([-2.3, -2.1, 0])
        res[0].set_color(QUESTION)
        ax, ref = mini_graph(0.6)
        ref.set_stroke(color=CONTEXT, opacity=0.6)
        ref = DashedVMobject(ref, num_dashes=40)
        cur = mini_graph(0.6 * (PI / 180) ** 4)[1]
        gl = txt("sine after four slopes", 20, CONTEXT).next_to(ax, UP, 0.8)   # clears the 0.6 crest
        old = [top, rad, rtag, deg, dtag, ok, okk, res, ax, ref, cur, gl]
        self.add(*old)
        self.go(w("That is not just"), *[FadeOut(m) for m in old], rt=0.4)

        # the pendulum (period chosen so it reaches +10 degrees on "A ten degree swing")
        t_pen = w("Physics rides")
        t_max = w("ten degree swing")
        self.at(t_pen)
        pen = Pendulum(PIV, PL, AMP, period=(t_max - self.now) / 4, t0=0.0)
        path = Arc(radius=PL, start_angle=-PI / 2 - 0.26, angle=0.52, arc_center=PIV,
                   color=CONTEXT, stroke_width=2)
        path = DashedVMobject(path, num_dashes=14).set_stroke(opacity=0.7)
        rest = VGroup(*[DashedLine(PIV + DOWN * a, PIV + DOWN * b, color=CONTEXT, stroke_width=2,
                                   dash_length=0.1).set_stroke(opacity=0.6)
                        for a, b in ((0.0, 1.5), (PL - 0.55, PL + 0.25))])
        self.add(path, rest, pen)
        self.go(t_pen, FadeIn(path), FadeIn(rest), rt=0.4)
        T_ = tex("T", "=", r"2\pi", r"\sqrt{L/g}", size=60).move_to([LANE_X, 2.4, 0])
        self.go(w("period,"), FadeIn(T_[0]), FadeIn(T_[1]), rt=0.3)
        self.go(w("two pi times"), FadeIn(T_[2]), rt=0.3)
        self.go(w("square root"), FadeIn(T_[3]), rt=0.35)
        Llab = tex("L", size=40)
        Llab.add_updater(lambda m: m.move_to((PIV + pen.bob_point()) / 2 + LEFT * 0.35))
        garr = Arrow(ORIGIN, DOWN * 0.7, buff=0, color=INK, stroke_width=4,
                     max_tip_length_to_length_ratio=0.3)
        glab = tex("g", size=38)
        gg = VGroup(garr, glab)
        gg.add_updater(lambda m: (m[0].put_start_and_end_on(pen.bob_point() + DOWN * 0.22,
                                                            pen.bob_point() + DOWN * 0.92),
                                  m[1].next_to(m[0], RIGHT, 0.1)))
        self.go(w("L over"), FadeIn(Llab), rt=0.25)
        self.go(w("over g,") + 0.21, FadeIn(gg), rt=0.25)
        row2 = tex(r"\sin\theta", r"\;\to\;", r"\theta", size=54).move_to([LANE_X, 0.95, 0])
        cap = txt("for a small swing", 24, CONTEXT).next_to(row2, DOWN, 0.22)
        self.go(w("the sine of the swing"), FadeIn(row2[0]), rt=0.3)
        amk = always_redraw(lambda: Arc(radius=0.9, start_angle=-PI / 2, angle=pen.theta if abs(pen.theta) > 1e-3 else 1e-3,
                                        arc_center=PIV, color=PRIMARY, stroke_width=4))
        thl = tex(r"\theta", size=36, color=PRIMARY)
        thl.move_to(PIV + np.array([0.62, -1.08, 0]))   # rod reaches x <= 0.19 at this height
        self.go(w("swing angle"), FadeIn(amk), FadeIn(thl), rt=0.3)
        self.go(w("angle itself."), FadeIn(row2[1]), FadeIn(row2[2]), rt=0.35)
        self.go(w("itself.", after=225.0), FadeIn(cap), rt=0.3)

        # stop at the +10 degree extreme and measure
        self.at(t_max)
        pen.running = False
        pen.theta = AMP
        pen._apply()
        amk.clear_updaters()
        thl.clear_updaters()
        Llab.clear_updaters()
        gg.clear_updaters()
        ten = tex(r"10^\circ", size=36, color=QUESTION).move_to(PIV + np.array([0.72, -1.08, 0]))
        self.go(t_max, FadeOut(thl), FadeIn(ten), FadeOut(Llab), FadeOut(gg), FadeOut(cap), rt=0.3)
        r3 = tex(r"10^\circ", "=", r"0.1745\ \text{rad}", size=48).move_to([LANE_X, -0.25, 0])
        r3[0].set_color(QUESTION)
        self.go(self.now, FadeIn(r3[0]), rt=0.25)
        bob = pen.bob_point()
        arcw = Arc(radius=PL, start_angle=-PI / 2, angle=AMP, arc_center=PIV, color=PRIMARY,
                   stroke_width=9)
        self.go(w("zero point one seven four five"), FadeIn(r3[1]), FadeIn(r3[2]), Create(arcw), rt=0.5)
        hseg = Line([PIV[0], bob[1], 0], bob, color=SECONDARY, stroke_width=6)
        r4 = tex(r"\sin(0.1745)", "=", "0.1736", size=48).move_to([LANE_X, -1.2, 0])
        r4[0].set_color(SECONDARY)
        self.go(w("its sine"), FadeIn(r4[0]), Create(hseg), rt=0.4)
        self.go(w("zero point one seven three six,"), FadeIn(r4[1]), FadeIn(r4[2]), rt=0.4)
        r5 = tex(r"\approx 0.5\%\ \text{apart}", size=46, color=ACTIVE).move_to([LANE_X, -2.1, 0])
        self.go(w("half a percent"), FadeIn(r5), rt=0.4)
        r6 = tex(r"\sin 10", "=", "10", size=48, color=INVALID).move_to([LANE_X, -2.1, 0])
        self.go(w("In degrees,", after=234.0), FadeOut(r5), rt=0.3)
        self.go(w("sine of ten"), FadeIn(r6[0]), rt=0.3)
        self.go(w("is ten."), FadeIn(r6[1]), FadeIn(r6[2]), rt=0.2)
        x6 = Cross(r6, stroke_color=INVALID, stroke_width=5)
        self.go(w("ten.", after=237.8), Create(x6), rt=0.35)

        # "what the number thirty actually measured"
        pen.clear_updaters()
        olds = [pen, path, rest, amk, ten, arcw, hseg, T_, row2, r3, r4, r6, x6]
        self.go(w("I used"), *[FadeOut(m) for m in olds], rt=0.4)
        V = np.array([-3.3, -1.9, 0])
        LR = 4.8
        a30 = 30 * DEGREES
        ray0 = Line(V, V + RIGHT * LR, color=INK, stroke_width=4)
        ray1 = Line(V, V + LR * np.array([np.cos(a30), np.sin(a30), 0]), color=INK, stroke_width=4)
        l30 = tex(r"30^\circ", size=56, color=QUESTION).move_to(V + 2.0 * np.array([np.cos(a30 / 2), np.sin(a30 / 2), 0]))
        self.go(w("degrees for years"), Create(ray0), Create(ray1), FadeIn(l30), rt=0.5)
        qm = tex("?", size=56, color=QUESTION).next_to(l30, RIGHT, 0.15)
        self.go(w("thirty actually"), pulse(l30, QUESTION, 1.15), rt=0.4)
        self.go(w("actually measured."), FadeIn(qm), rt=0.3)
        sl30 = VGroup(*[Line(V + 3.3 * np.array([np.cos(k * DEGREES), np.sin(k * DEGREES), 0]),
                             V + 3.6 * np.array([np.cos(k * DEGREES), np.sin(k * DEGREES), 0]),
                             color=QUESTION, stroke_width=2.5) for k in range(31)])
        cnt = txt("30 of 360 equal slices", 26, QUESTION).move_to([2.6, -0.2, 0])
        self.go(w("measured."), LaggedStart(*[Create(x) for x in sl30], lag_ratio=0.05), FadeIn(cnt),
                rt=0.7)

        # angles that stay put
        self.go(w("Degrees are still"), *[FadeOut(m) for m in (ray0, ray1, l30, qm, sl30, cnt)], rt=0.35)
        ic1, ic2, ic3 = compass_icon([-4.3, 0.1, 0]), building_icon([0.0, 0.1, 0]), setsquare_icon([4.3, 0.1, 0])
        n1 = txt("maps", 26, CONTEXT).next_to(ic1, DOWN, 0.45)
        n2 = txt("buildings", 26, CONTEXT).next_to(ic2, DOWN, 0.45)
        n3 = txt("set squares", 26, CONTEXT).next_to(ic3, DOWN, 0.45)
        self.go(w("right tool"), FadeIn(ic1), rt=0.35)
        self.go(w("maps,"), FadeIn(n1), rt=0.3)
        self.go(w("buildings"), FadeIn(ic2), FadeIn(n2), rt=0.35)
        self.go(w("set squares,"), FadeIn(ic3), FadeIn(n3), rt=0.35)
        stay = txt("angles stay put", 28, QUESTION).move_to([0, -2.3, 0])
        self.go(w("angles stay put."), FadeIn(stay), rt=0.35)

        # radians win when angles change
        self.go(w("Radians win"), *[FadeOut(m) for m in (ic1, ic2, ic3, n1, n2, n3, stay)], rt=0.3)
        t_w = w("Radians win")
        t_ch = w("start changing.")
        wheel = WheelAbs(self.now - 1 / FPS, t_w, t_ch)   # its first update lands on self.now
        ro = wheel_readout(wheel)
        self.add(wheel, ro)
        self.go(self.now, FadeIn(ro), rt=0.3)
        self.finish()


class WheelAbs(VGroup):
    """Wheel on the unit circle whose angle is a function of absolute film time:
    0.8 rad/s from t_w, then 2 rad/s from t_ch (deterministic across chapter cuts)."""

    def __init__(self, t_now, t_w, t_ch, **kw):
        super().__init__(**kw)
        self.t, self.t_w, self.t_ch = t_now, t_w, t_ch
        self.rim = Circle(radius=R, stroke_color=INK, stroke_width=4.5).move_to(C)
        self.spokes = VGroup(*[Line(C, C + R * np.array([np.cos(TAU * k / 6), np.sin(TAU * k / 6), 0]),
                                    color=INK, stroke_width=3) for k in range(6)])
        self.marker = Dot(C + RIGHT * R, radius=0.09, color=SECONDARY)
        self.hub = Dot(C, radius=0.08, color=INK)
        self.add(self.rim, self.spokes, self.marker, self.hub)
        self.cur = 0.0
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))

    def angle_at(self, t):
        return 0.8 * (min(t, self.t_ch) - self.t_w) + 2.0 * max(0.0, t - self.t_ch)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        a = self.angle_at(self.t)
        d = a - self.cur
        self.spokes.rotate(d, about_point=C)
        self.marker.rotate(d, about_point=C)
        self.cur = a


def wheel_readout(wheel):
    l = tex(r"\theta =", size=50)
    n = DecimalNumber(0, num_decimal_places=2, font_size=50, color=INK)
    u = tex(r"\text{rad}", size=44, color=CONTEXT)
    g = VGroup(l, n, u)
    l.move_to([LANE_X - 1.1, 0.4, 0])

    def upd(m):
        m[1].set_value(wheel.cur)
        m[1].next_to(m[0], RIGHT, 0.2)
        m[2].next_to(m[1], RIGHT, 0.18)
    g.add_updater(upd)
    upd(g)
    return g


# ------------------------------------------------------------------ S11
TH_SYN = 7.0 - TAU   # where the walker stops on "results" (speed 1 from theta = 1)


def mini_inset():
    zi = ZoomInset(center=np.array([1.75, 1.25, 0]), width=1.5, height=1.95, k=150.0,
                   origin_offset=DOWN * 0.78)
    rim = zi.rim(t0=0.0, t1=0.0118, width=3)
    return zi, rim, zi.arc(0.01, width=11), zi.sine(0.01, width=4), zi.dot(0.01)


class S11Synthesis(Chapter):
    def construct(self):
        w = self.w
        t_w = w("Radians win", after=249.0)        # cues live in S10; the wheel carries over
        t_ch = w("start changing.", after=249.0)
        wheel = WheelAbs(self.START, t_w, t_ch)
        ro = wheel_readout(wheel)
        self.add(wheel, ro)
        self.at(w("Put all"))
        wheel.clear_updaters()
        ro.clear_updaters()
        self.go(self.now, FadeOut(wheel.spokes), FadeOut(wheel.marker), FadeOut(wheel.hub), FadeOut(ro),
                rt=0.4)
        st = world(tick_opacity=0.85)
        circle = st["circle"]
        self.remove(wheel.rim)
        self.add(circle)
        self.go(w("one circle,"), FadeIn(st["axis"]), FadeIn(st["cdot"]), rt=0.35)
        self.go(w("clicks."), pulse(circle, INK, 1.03), rt=0.5)
        rad = radius_line()
        rlab = radius_label().shift(DOWN * 0.6)   # below the line, clear of the "1 rad" wedge label
        self.go(w("A circle of radius"), Create(rad), rt=0.4)
        self.go(w("radius one.", after=256.0), FadeIn(rlab), rt=0.3)
        rc = radius_line(color=PRIMARY, width=10)
        self.go(w("Bend the radius"), Transform(rc, Line(P(0), P(0) + UP * R, color=PRIMARY, stroke_width=10)),
                rt=0.4)
        kap = ValueTracker(0.0)
        bent = always_redraw(lambda: bent_radius(kap.get_value()))
        self.remove(rc)
        self.add(kap, bent)
        self.go(w("around the rim:"), kap.animate.set_value(1.0), rt=0.6)
        bent.clear_updaters()
        wedge = angle_marker(1.0, r=0.6)
        r1line = radius_line(1.0)
        l1r = tex(r"1\ \text{rad}", size=40, color=PRIMARY).move_to(C + 1.05 * np.array([np.cos(0.5), np.sin(0.5), 0]))
        self.go(w("length is"), Create(r1line), Create(wedge), rt=0.35)
        self.go(w("one radian."), FadeIn(l1r), rt=0.3)

        # every radian angle is a distance; speed one
        th = ValueTracker(1.0)
        alpha = ValueTracker(0.0)
        delta = walker_group(th, alpha)
        wdot = dot_follow(th)
        sseg = always_redraw(lambda: sine_seg(th.get_value()))
        slab = sine_label_updater(th)
        self.at(w("Every radian"))
        self.add(th, alpha, sseg, slab, delta, wdot)
        self.go(self.now, alpha.animate.set_value(1.0), FadeOut(wedge), FadeOut(r1line), FadeOut(l1r),
                FadeOut(rad), FadeOut(rlab), rt=0.3)
        rowA = tex(r"\theta = s", r"\;\Rightarrow\;", r"\frac{d\theta}{dt} = 1", size=48).move_to([LANE_X, 2.85, 0])
        rowA[0].set_color(PRIMARY)
        self.go(w("distance along"), FadeIn(rowA[0]), pulse(bent, PRIMARY, 1.0), rt=0.4)
        t_walk = w("walking at")
        self.at(t_walk)
        th.add_updater(lambda m, dt: m.increment_value(dt))
        trail = always_redraw(lambda: arc_mob(th.get_value() - 1.0, th.get_value(), width=10))
        self.add(trail)
        self.go(t_walk, FadeOut(bent), rt=0.3)
        self.go(w("one radian per"), FadeIn(rowA[1]), FadeIn(rowA[2]), rt=0.4)
        self.go(w("single fact"), pulse(rowA, INK, 1.05), rt=0.5)
        self.at(t_walk + (7.0 - 1.0) - 0.0)
        th.clear_updaters()
        th.set_value(TH_SYN)
        trail.clear_updaters()
        self.go(self.now, FadeOut(trail), rt=0.3)

        # result 1: tiny steps
        zi, zrim, zarc, zsine, zdot = mini_inset()
        rowB = tex(r"\sin x", r"\approx", "x", size=50).move_to([4.5, 1.25, 0])
        self.go(w("tiny steps,"), FadeIn(zi.frame), FadeIn(zrim), FadeIn(zarc), FadeIn(zsine), FadeIn(zdot),
                rt=0.35)
        self.go(w("height equals"), pulse(zsine, SECONDARY, 1.0), rt=0.4)
        self.go(w("distance, so"), pulse(zarc, PRIMARY, 1.0), rt=0.4)
        self.go(w("sine of x"), FadeIn(rowB), rt=0.4)

        # result 2: every step
        p = P(TH_SYN)
        v = velocity_arrow(TH_SYN)
        up = up_component(TH_SYN)
        self.go(w("every step,"), GrowArrow(v), rt=0.4)
        self.go(w("height changes"), Create(up), rt=0.4)
        cl = cos_seg(TH_SYN, width=6).set_z_index(3)
        cl_lab = tex(r"\cos", size=34, color=MEASURE).next_to(cl, DOWN, 0.16)
        slab.clear_updaters()
        slab_fixed = tex(r"\sin\theta", size=34, color=SECONDARY).move_to(
            [C[0] + R * np.cos(TH_SYN) - 0.55, C[1] + 0.37, 0])
        self.go(w("sideways reach,"), Create(cl), FadeIn(cl_lab), FadeOut(slab), FadeIn(slab_fixed), rt=0.4)
        rowC = tex(r"\frac{d}{dx}\sin x", "=", r"\cos x", size=48).move_to([LANE_X, -0.45, 0])
        rowC[2].set_color(MEASURE)
        self.go(w("slope of sine is cosine."), FadeIn(rowC[0]), rt=0.35)
        self.go(w("cosine.", after=280.4), FadeIn(rowC[1]), FadeIn(rowC[2]), rt=0.35)

        # degree ticks: the passenger
        tk = st["ticks"]
        slab2 = sine_label_updater(th)
        self.go(w("Degree ticks"), FadeOut(v), FadeOut(up), FadeOut(cl), FadeOut(cl_lab),
                FadeOut(slab_fixed), FadeIn(slab2), rt=0.3)
        self.go(w("ticks cut"), LaggedStart(*[FadeIn(t) for t in tk], lag_ratio=0.01), rt=1.2)
        sl, lab, lead = slice_parts()
        rowD = tex(r"1^\circ", r"\approx", r"\tfrac{1}{57.3}", r"\ \text{radius}", size=48).move_to([LANE_X, -2.0, 0])
        rowD[0].set_color(QUESTION)
        self.go(w("each one fifty-seventh"), FadeIn(rowD[0]), FadeIn(rowD[1]), FadeIn(sl), rt=0.35)
        self.go(w("fifty-seventh of a radius"), FadeIn(rowD[2]), rt=0.3)
        self.go(w("radius long."), FadeIn(rowD[3]), rt=0.3)
        rowD2 = tex(r"\text{passenger}", "=", r"\tfrac{\pi}{180}", size=48, color=QUESTION).move_to([LANE_X, -2.0, 0])
        self.go(w("the passenger."), FadeOut(rowD), FadeIn(rowD2), rt=0.4)
        self.finish()


# ------------------------------------------------------------------ S12
STEP = 0.869


class S12Passenger(Chapter):
    def construct(self):
        w = self.w
        # S11 end state
        st = world(tick_opacity=0.85)
        th = ValueTracker(TH_SYN)
        self.add(th)
        delta = walker_group(th)
        wdot = dot_follow(th)
        sseg = always_redraw(lambda: sine_seg(th.get_value()))
        slab = sine_label_updater(th)
        zi, zrim, zarc, zsine, zdot = mini_inset()
        rowA = tex(r"\theta = s", r"\;\Rightarrow\;", r"\frac{d\theta}{dt} = 1", size=48).move_to([LANE_X, 2.85, 0])
        rowA[0].set_color(PRIMARY)
        rowB = tex(r"\sin x", r"\approx", "x", size=50).move_to([4.5, 1.25, 0])
        rowC = tex(r"\frac{d}{dx}\sin x", "=", r"\cos x", size=48).move_to([LANE_X, -0.45, 0])
        rowC[2].set_color(MEASURE)
        sl, lab, lead = slice_parts()
        rowD2 = tex(r"\text{passenger}", "=", r"\tfrac{\pi}{180}", size=48, color=QUESTION).move_to([LANE_X, -2.0, 0])
        self.add(*st.values(), sseg, slab, delta, wdot, zi.frame, zrim, zarc, zsine, zdot, rowA, rowB,
                 rowC, sl, rowD2)
        tk = st["ticks"]
        self.go(w("A radian is the only"), *[FadeOut(m) for m in (zi.frame, zrim, zarc, zsine, zdot, rowA,
                                                                 rowB, rowC, sl)],
                tk.animate.set_stroke(opacity=TICK_DIM), rt=0.35)
        dtag = txt("DEG", 24, QUESTION, weight=MEDIUM)
        self.go(self.now, rowD2.animate.move_to([LANE_X + 0.3, 1.3, 0]), rt=0.5)
        dtag.next_to(rowD2, LEFT, 0.35)
        self.go(self.now, FadeIn(dtag), rt=0.25)
        harc = arc_mob(0, TH_SYN, width=11)
        hl = tex(r"\theta = s", size=42, color=PRIMARY).move_to(P(TH_SYN / 2, R + 0.85))
        self.go(w("the angle is the distance"), Create(harc), FadeIn(hl), rt=0.5)
        rrow = tex(r"\text{passenger}", "=", "1", size=48).move_to([LANE_X + 0.3, 0.0, 0])
        rrow[2].set_color(ACTIVE)
        rtag = txt("RAD", 24, PRIMARY, weight=MEDIUM).next_to(rrow, LEFT, 0.35)
        self.go(w("passenger is"), FadeIn(rtag), FadeIn(rrow[0]), FadeIn(rrow[1]), rt=0.35)
        self.go(w("is one.", after=296.3), FadeIn(rrow[2], scale=1.3), rt=0.35)
        self.go(w("prefer radians"), pulse(rrow, ACTIVE, 1.06), rt=0.5)

        # derivatives measure change per step
        self.go(w("Derivatives"), FadeOut(harc), FadeOut(hl), FadeOut(rowD2), FadeOut(dtag), FadeOut(rrow),
                FadeOut(rtag), rt=0.35)
        steps = VGroup()
        a = TH_SYN
        STEP_ = (TAU + PI / 2 - (w("i to the i") - w("walks the unit")) - TH_SYN) / 3
        for cue in ("change per", "step, and", "only a radian"):
            b = a + STEP_
            seg = arc_mob(a, b, width=10)
            ends = VGroup(Line(P(b, R - 0.14), P(b, R + 0.14), color=PRIMARY, stroke_width=4))
            self.go(w(cue), th.animate.set_value(b), Create(seg), FadeIn(ends), rt=0.45)
            steps.add(seg, ends)
            a = b
        dl = tex(r"\Delta\theta", "=", r"\Delta s", size=56).move_to([LANE_X, 1.2, 0])
        dl[0].set_color(PRIMARY)
        dl[2].set_color(PRIMARY)
        self.go(w("radian step"), pulse(steps[-2], PRIMARY, 1.0), rt=0.4)
        self.go(w("real distance."), FadeIn(dl), rt=0.4)

        # e^{i theta} walks the unit circle at speed one
        sseg.clear_updaters()
        slab.clear_updaters()
        self.go(w("That is also"), FadeOut(steps), FadeOut(dl), FadeOut(tk), FadeOut(sseg), FadeOut(slab),
                rt=0.3)
        vax = DashedLine(C + DOWN * (R + 0.15), C + UP * (R + 0.15), color=CONTEXT, stroke_width=2,
                         dash_length=0.09, stroke_opacity=0.65)
        re = tex(r"\mathrm{Re}", size=30, color=CONTEXT).next_to(C + RIGHT * (R + 0.55), RIGHT, 0.1)
        im = tex(r"\mathrm{Im}", size=30, color=CONTEXT).move_to(C + UP * (R + 0.2) + RIGHT * 0.42)
        self.go(w("also why"), Create(vax), FadeIn(re), FadeIn(im), rt=0.4)
        el = tex(r"e^{i\theta}", size=44, color=PRIMARY)
        def el_pos(m):
            # radially beyond the walker's head (0.6) plus the label's half-width, which also clears
            # the ends of both dashed axes
            m.move_to(P(th.get_value(), R + 1.0))
        el.add_updater(el_pos)
        el_pos(el)
        self.go(w("e to the"), FadeIn(el), rt=0.35)
        t_go = w("walks the unit")
        target = TAU + PI / 2   # the top of the circle, one more turn on
        spd = (target - th.get_value()) / (w("i to the i") - t_go)
        self.at(t_go)
        th.add_updater(lambda m, dt: m.set_value(min(target, m.get_value() + dt * spd)))
        def el_fade(m):
            # below the circle there is no room beyond the walker, so the label rests while the
            # walker crosses the lower half (sliding it inside would cross the walker)
            m.set_fill(opacity=1 - float(np.clip((-np.sin(th.get_value()) - 0.1) / 0.4, 0, 1)))
        el.add_updater(el_fade)
        vop = ValueTracker(0.0)
        def varrow():
            a = velocity_arrow(th.get_value())
            a.set_stroke(opacity=vop.get_value())
            a.tip.set_fill(opacity=vop.get_value())
            return a
        vdyn = always_redraw(varrow)
        vl = tex(r"i\,e^{i\theta}", size=38)
        def vl_pos(m):
            # always on the circle side of the arrow, near its tip: the gap there is wide enough
            # for the label, so it never touches the rim and never has to switch sides
            t = th.get_value()
            tang = np.array([-np.sin(t), np.cos(t), 0])
            out = np.array([np.cos(t), np.sin(t), 0])
            m.move_to(P(t) + 2.1 * tang - 0.45 * out)
            m.set_fill(opacity=vop.get_value())
        vl.add_updater(vl_pos)
        vl_pos(vl)
        self.add(vop, vdyn, vl)
        d1 = tex(r"\frac{d}{d\theta}e^{i\theta}", "=", r"i\,e^{i\theta}", size=50).move_to([LANE_X, 1.6, 0])
        # axis labels retire before the arrow sweeps through Re and the walker reaches Im
        self.go(w("exactly speed"), vop.animate.set_value(1.0), FadeIn(d1), FadeOut(re), FadeOut(im), rt=0.35)
        d2 = tex(r"|\,i\,e^{i\theta}| = 1", size=50, color=ACTIVE).move_to([LANE_X, 0.35, 0])
        self.go(w("speed one,", after=310.0), FadeIn(d2), rt=0.35)
        self.at(w("i to the i"))
        th.clear_updaters()
        th.set_value(target)
        el.clear_updaters()
        vl.clear_updaters()
        top_i = tex(r"= i", size=44, color=PRIMARY).next_to(el, RIGHT, 0.12)
        d3 = tex(r"e^{i\pi/2} = i", size=50).move_to([LANE_X, -0.9, 0])
        self.go(self.now, FadeIn(top_i), FadeIn(d3), rt=0.35)
        ii = tex(r"i^{\,i}", size=72, color=QUESTION).move_to([LANE_X, -2.15, 0])
        self.go(w("i video."), FadeIn(ii, scale=1.2), rt=0.4)
        self.finish()
