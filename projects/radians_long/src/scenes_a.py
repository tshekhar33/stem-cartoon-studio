"""Chapters 1-3: calculator hook, stakes, small-angle question (0:00-0:50)."""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter
from components import (Calculator, Pendulum, Wheel, student_icon, circle_mob, angle_marker)


class StrokePulse(Animation):
    """Thicken a line and tint it toward `color`, then return to the original stroke."""

    def __init__(self, m, color=None, factor=1.9, max_add=8.0, **kw):
        super().__init__(m, rate_func=there_and_back, **kw)
        self.color = None if color is None else ManimColor(color)   # palette entries are hex strings
        self.factor, self.max_add = factor, max_add

    def begin(self):
        self.fam = self.mobject.family_members_with_points()
        self.w0 = [sm.get_stroke_width() for sm in self.fam]
        self.c0 = [sm.get_stroke_color() for sm in self.fam]
        super().begin()

    def interpolate_mobject(self, alpha):
        a = self.rate_func(alpha)
        for sm, w0, c0 in zip(self.fam, self.w0, self.c0):
            sm.set_stroke(width=w0 + min(w0 * (self.factor - 1), self.max_add) * a, family=False)
            if self.color is not None:
                sm.set_stroke(color=interpolate_color(c0, self.color, a), family=False)


def pulse(m, color=None, s=1.08):
    if s == 1.0:
        # Indicate at scale 1.0 in the line's own colour changes nothing on screen, and on an
        # always_redraw line its redrawn copies drop the colour too; emphasise the stroke instead
        return StrokePulse(m, color=color)
    if color is None:
        # a pure scale pulse keeps every part's own colour (Indicate would recolour the whole
        # group, and Tex parts report white from get_color())
        return ScaleInPlace(m, s, rate_func=there_and_back)
    return Indicate(m, scale_factor=s, color=color)


# ---------------------------------------------------------------- layouts
CALC_POS = np.array([-3.65, -0.3, 0])


def make_calc(mode="RAD"):
    c = Calculator(mode)
    c.move_to(CALC_POS)
    return c


def make_rule(size=58):
    r = tex(r"\frac{d}{dx}", r"\sin x", "=", r"\cos x", size=size)
    r.move_to([LANE_X, 2.45, 0])
    return r


RULE_SMALL = dict(scale=0.72, pos=np.array([LANE_X, 3.05, 0]))


def make_neq(rule):
    n = tex(r"\neq", size=58, color=INVALID).scale(rule[2].height / tex("=", size=58).height)
    n.move_to(rule[2])
    return n


LANE_LEFT = 0.95


def make_row_rad():
    r = tex(r"\sin(0.01)", "=", r"0.0099998", size=42)
    r.move_to([0, 1.3, 0]).align_to([LANE_LEFT, 0, 0], LEFT)
    return r


def make_approx(row_rad):
    a = tex(r"\approx", r"0.01", size=42, color=ACTIVE)
    a.next_to(row_rad[2], DOWN, buff=0.22).align_to(row_rad[2], LEFT)
    return a


def make_row_deg(value="{?}"):
    r = tex(r"\sin(0.01^\circ)", "=", value, size=42)
    r.move_to([0, -0.35, 0]).align_to([LANE_LEFT, 0, 0], LEFT)
    if value != "{?}":
        r[2].set_color(QUESTION)
    return r


BAR_X0, BAR_LEN = 1.75, 4.4
RATIO = 0.00999983333 / 0.000174532924  # = 57.2957...


def make_bars(frac_deg=1.0 / RATIO):
    rad = Rectangle(width=BAR_LEN, height=0.24, fill_color=PRIMARY, fill_opacity=1, stroke_width=0)
    rad.move_to([BAR_X0 + BAR_LEN / 2, -1.55, 0])
    wdeg = max(BAR_LEN * frac_deg, 0.02)
    deg = Rectangle(width=wdeg, height=0.24, fill_color=QUESTION, fill_opacity=1, stroke_width=0)
    deg.move_to([BAR_X0 + wdeg / 2, -2.2, 0])
    tag_r = txt("RAD", 20, PRIMARY, weight=MEDIUM).next_to(rad, LEFT, 0.18)
    tag_d = txt("DEG", 20, QUESTION, weight=MEDIUM).next_to([BAR_X0, -2.2, 0], LEFT, 0.18)
    return rad, deg, tag_r, tag_d


def make_div_label(deg_bar):
    lab = tex(r"\div\,57.3", size=40, color=QUESTION)
    lab.next_to(deg_bar, RIGHT, buff=0.25)
    return lab


def hook_end_state():
    calc = make_calc("DEG")
    calc.input.add(calc.make_input("sin(0.01)"))
    calc.result.add(calc.make_result("0.000174533", color=QUESTION, size=23))
    rule = make_rule()
    rule.scale(RULE_SMALL["scale"]).move_to(RULE_SMALL["pos"])
    neq = make_neq(rule)
    rule[2].set_opacity(0)
    row_rad = make_row_rad()
    approx = make_approx(row_rad)
    row_deg = make_row_deg("0.000174533")
    rad_bar, deg_bar, tag_r, tag_d = make_bars()
    div = make_div_label(deg_bar)
    return dict(calc=calc, rule=rule, neq=neq, row_rad=row_rad, approx=approx, row_deg=row_deg,
                rad_bar=rad_bar, deg_bar=deg_bar, tag_r=tag_r, tag_d=tag_d, div=div)


# ---------------------------------------------------------------- S01
class S01Hook(Chapter):
    def construct(self):
        w = self.w
        calc = make_calc("RAD").scale(0.94)
        rule = make_rule()
        neq = make_neq(rule).set_opacity(0)
        rule_grp = VGroup(rule, neq)
        self.add(calc, rule, neq)
        # "has one setting" -> focus ring owned by the mode switch
        ring = SurroundingRectangle(calc.switch, buff=0.12, corner_radius=0.12, color=QUESTION,
                                    stroke_width=4)
        self.go(w("one setting"), Create(ring), rt=0.45)
        self.go(w("quietly breaks"), pulse(rule, INK, 1.04), rt=0.5)
        # "breaks": DEG flips the rule's relation (dependent state, atomic)
        self.go(w("breaks"), *calc.mode_anims("DEG"), rule[2].animate.set_opacity(0),
                neq.animate.set_opacity(1), rt=0.35)
        self.go(w("memorises."), pulse(VGroup(rule[0], rule[1], neq, rule[3]), s=1.05), rt=0.6)

        # "Grab it."
        self.go(w("Grab it."), FadeOut(ring), calc.animate.scale(1 / 0.94).move_to(CALC_POS),
                rule_grp.animate.scale(RULE_SMALL["scale"]).move_to(RULE_SMALL["pos"]), rt=0.55)
        # "Radian mode."
        self.go(w("Radian mode."), *calc.mode_anims("RAD"), rule[2].animate.set_opacity(1),
                neq.animate.set_opacity(0), rt=0.35)

        # typing "sin(0.01)" key by key on the spoken words
        inp = calc.make_input("sin(0.01)")
        g = inp.submobjects  # s i n ( 0 . 0 1 )
        pieces = [(w("Sine of"), g[0:4], "sin"), (w("zero point zero one."), [g[4]], "0"),
                  (w("point zero one."), [g[5]], "."), (w("zero one.", after=9.6), [g[6]], "0"),
                  (w("one.", after=9.9), [g[7]], "1")]
        for t, glyphs, key in pieces:
            self.go(t, FadeIn(VGroup(*glyphs), run_time=0.12),
                    pulse(calc.keys[key].bg, PRIMARY, 1.12), rt=0.3)
        self.go(w("one.", after=9.9) + 0.32, FadeIn(g[8], run_time=0.1),
                pulse(calc.keys[")"].bg, PRIMARY, 1.12), rt=0.3)

        # "You get back almost exactly what you typed."
        res = calc.make_result("0.0099998", size=30)
        row_rad = make_row_rad()
        self.go(w("You get back"), pulse(calc.keys["="].bg, PRIMARY, 1.12),
                FadeIn(res, shift=UP * 0.1), rt=0.25)
        self.go(w("back almost"), Write(row_rad), rt=0.6)
        approx = make_approx(row_rad)
        self.go(w("exactly what"), FadeIn(approx, shift=UP * 0.1), rt=0.4)
        self.go(w("you typed."), pulse(VGroup(row_rad[0]), ACTIVE, 1.06), pulse(approx[1], ACTIVE, 1.1),
                rt=0.6)

        # "Now switch to degrees and type the same thing."
        self.go(w("switch to degrees"), *calc.mode_anims("DEG"), rule[2].animate.set_opacity(0),
                neq.animate.set_opacity(1), FadeOut(inp), FadeOut(res), rt=0.4)
        inp2 = calc.make_input("sin(0.01)")
        g2 = inp2.submobjects
        t0 = w("type the same")
        seq = [(g2[0:4], "sin"), ([g2[4]], "0"), ([g2[5]], "."), ([g2[6]], "0"), ([g2[7]], "1"),
               ([g2[8]], ")")]
        for k, (glyphs, key) in enumerate(seq):
            self.go(t0 + 0.16 * k, FadeIn(VGroup(*glyphs), run_time=0.08),
                    pulse(calc.keys[key].bg, PRIMARY, 1.1), rt=0.16)
        row_deg = make_row_deg()
        q_mark = row_deg[2]
        self.go(t0 + 1.0, Write(VGroup(row_deg[0], row_deg[1])), rt=0.45)
        # "Before you press equals, guess: same answer?"
        key_ring = SurroundingRectangle(calc.keys["="], buff=0.07, corner_radius=0.08,
                                        color=QUESTION, stroke_width=4)
        self.go(w("press equals,"), Create(key_ring), rt=0.35)
        disp_q = calc.make_result("?", color=QUESTION, size=34)
        self.go(w("guess:"), FadeIn(q_mark, scale=1.4), FadeIn(disp_q), rt=0.35)
        self.go(w("same answer?"), pulse(q_mark, QUESTION, 1.3), pulse(disp_q, QUESTION, 1.3), rt=0.6)

        # "Fifty-seven times smaller."
        res2 = calc.make_result("0.000174533", color=QUESTION, size=23)
        val = make_row_deg("0.000174533")[2]
        rad_bar, deg_bar, tag_r, tag_d = make_bars()
        full_deg = make_bars(frac_deg=1.0)[1]
        self.go(w("Fifty-seven times"), FadeOut(key_ring), pulse(calc.keys["="].bg, QUESTION, 1.12),
                FadeOut(disp_q), FadeIn(res2), FadeOut(q_mark, run_time=0.12), FadeIn(val),
                FadeIn(rad_bar), FadeIn(full_deg), FadeIn(tag_r), FadeIn(tag_d), rt=0.45)
        self.go(w("times smaller."), Transform(full_deg, deg_bar), rt=0.8, rate_func=smooth)
        div = make_div_label(deg_bar)
        self.go(w("smaller.") + 0.42, FadeIn(div, shift=LEFT * 0.2), rt=0.4)
        self.finish()


# ---------------------------------------------------------------- S02
EQ_R_POS = np.array([-2.2, 2.75, 0])
EQ_D_POS = np.array([3.3, 2.75, 0])


def make_eq_r():
    e = tex(r"\frac{d}{dx}\sin x", "=", r"\cos x", size=52).move_to(EQ_R_POS)
    tag = txt("RAD", 22, PRIMARY, weight=MEDIUM).next_to(e, LEFT, 0.35)
    return e, tag


def make_eq_d():
    e = tex(r"\frac{d}{dx}\sin x^\circ", r"\approx", r"\frac{\cos x^\circ}{57.3}", size=52)
    e.move_to(EQ_D_POS)
    e[2].set_color(INK)
    tag = txt("DEG", 22, QUESTION, weight=MEDIUM).next_to(e, LEFT, 0.35)
    return e, tag


def ghost_circle():
    return circle_mob(width=3, color=CONTEXT).set_stroke(opacity=0.45)


def stakes_end_state():
    eq_r, tag_r = make_eq_r()
    eq_d, tag_d = make_eq_d()
    den = eq_d[2][-4:]
    ul = Underline(den, color=QUESTION, stroke_width=4, buff=0.06)
    return dict(eq_r=eq_r, tag_r=tag_r, eq_d=eq_d, tag_d=tag_d, ul=ul, ghost=ghost_circle())


class S02Stakes(Chapter):
    def construct(self):
        w = self.w
        s = hook_end_state()
        self.add(*s.values())
        div = s["div"]
        rest = [s[k] for k in ("calc", "row_rad", "approx", "row_deg", "rad_bar", "deg_bar",
                               "tag_r", "tag_d")]
        rule_grp = VGroup(s["rule"], s["neq"])
        # atomic retirement; the 57.3 label is the inherited bridge
        self.go(w("That fifty-seven"), *[FadeOut(m) for m in rest], FadeOut(s["rule"]),
                FadeOut(s["neq"]), rt=0.3)
        self.go(w("That fifty-seven") + 0.3, div.animate.move_to([0.6, 0.6, 0]).scale(1.25), rt=0.4)
        eq_r, tag_r = make_eq_r()
        self.go(w("slope of sine is cosine"), Write(eq_r), rt=0.8)
        self.go(w("in one mode"), FadeIn(tag_r, shift=RIGHT * 0.1), pulse(eq_r, PRIMARY, 1.05), rt=0.5)
        eq_d, tag_d = make_eq_d()
        den = eq_d[2][-4:]
        self.go(w("not the other."), Write(VGroup(eq_d[0], eq_d[1])), FadeIn(tag_d),
                Write(eq_d[2][:-4]), div.animate.move_to(den).scale(0.8), rt=0.6)
        self.remove(div)
        self.add(den)
        self.go(w("not the other.") + 0.62, pulse(den, QUESTION, 1.15), rt=0.45)

        # study: 7 out of 10
        icons = VGroup(*[student_icon() for _ in range(10)]).arrange(RIGHT, buff=0.42)
        icons.move_to([0, 0.15, 0])
        src = txt("Study, arXiv 2503.01525 (2025): 70.7% of 769 students said sin′ = cos in degrees too",
                  20, CONTEXT)
        src.next_to(icons, DOWN, buff=0.45)
        top = VGroup(eq_r, tag_r, eq_d, tag_d)
        self.go(w("2025 study,"), LaggedStart(*[FadeIn(i, shift=UP * 0.15) for i in icons],
                                              lag_ratio=0.08), top.animate.set_opacity(0.4), rt=0.8)
        self.go(w("study,") + 0.4, FadeIn(src), rt=0.25)
        self.go(w("seven out of ten"),
                LaggedStart(*[i.animate.set_color(INVALID) for i in icons[:7]], lag_ratio=0.12),
                rt=0.9)
        cnt = tex(r"7\ \text{of}\ 10", size=46, color=INVALID).next_to(icons, UP, buff=0.35)
        self.go(w("university students"), FadeIn(cnt, shift=DOWN * 0.1), rt=0.4)

        # physics that swings or spins
        self.go(w("Physics formulas"), FadeOut(icons), FadeOut(src), FadeOut(cnt), rt=0.4)
        pend = Pendulum(pivot=[-2.6, 1.55, 0], length=2.0, amp=0.5, period=2.2, t0=0)
        wheel = Wheel(center=[2.6, -0.2, 0], radius=1.1, omega=1.6)
        self.go(w("swings"), FadeIn(pend), rt=0.4)
        self.go(w("spins"), FadeIn(wheel), rt=0.4)
        f1 = tex(r"T = 2\pi\sqrt{L/g}", size=38).next_to([-2.6, -0.85, 0], DOWN, 0.1)
        f2 = tex(r"v = r\,\omega", size=38).next_to(wheel, DOWN, 0.35)
        note = txt("both assume radians", 24, QUESTION).move_to([0, -2.55, 0])
        self.go(w("quietly depend"), FadeIn(f1), FadeIn(f2), rt=0.45)
        self.go(w("depend on it."), FadeIn(note), rt=0.4)

        # "once you see where the fifty-seven comes from"
        self.go(w("And once you"), FadeOut(pend), FadeOut(wheel), FadeOut(f1), FadeOut(f2),
                FadeOut(note), top.animate.set_opacity(1), rt=0.45)
        ul = Underline(den, color=QUESTION, stroke_width=4, buff=0.06)
        self.go(w("fifty-seven comes"), Create(ul), pulse(den, QUESTION, 1.15), rt=0.5)
        ghost = ghost_circle()
        self.go(w("comes from,"), Create(ghost), rt=0.9)
        self.go(w("memorise the rule"), pulse(VGroup(eq_r, tag_r), PRIMARY, 1.05), rt=0.6)
        self.finish()


# ---------------------------------------------------------------- S03
SA_POS = np.array([LANE_X, 0.95, 0])


def make_sa():
    e = tex(r"\sin x", r"\approx", "x", size=64).move_to(SA_POS)
    note = tex(r"x\ \text{small, in radians}", size=30, color=CONTEXT).next_to(e, DOWN, 0.3)
    ex = tex(r"\sin(0.01) = 0.0099998", size=34, color=CONTEXT).next_to(note, DOWN, 0.35)
    return e, note, ex


WEDGE_A = 40 * DEGREES


def make_wedge():
    r0 = Line(C, C + RIGHT * R, color=INK, stroke_width=4)
    r1 = Line(C, C + R * np.array([np.cos(WEDGE_A), np.sin(WEDGE_A), 0]), color=INK, stroke_width=4)
    mk = angle_marker(WEDGE_A, r=0.75, color=PRIMARY, width=4)
    lab = tex("x", size=40, color=PRIMARY).move_to(C + 1.05 * np.array([np.cos(WEDGE_A / 2), np.sin(WEDGE_A / 2), 0]))
    return r0, r1, mk, lab


def make_units():
    return tex(r"\text{rad}\ \text{or}\ {}^\circ\,?", size=34, color=QUESTION).move_to(
        C + np.array([1.35, -0.48, 0]))


def small_angle_end_state():
    eq_r, tag_r = make_eq_r()
    e, note, ex = make_sa()
    r0, r1, mk, lab = make_wedge()
    units = make_units()
    q = tex("?", size=64, color=QUESTION).next_to(e, RIGHT, 0.3)
    return dict(eq_r=eq_r, tag_r=tag_r, e=e, note=note, ex=ex, ghost=ghost_circle(), r0=r0, r1=r1,
                mk=mk, lab=lab, units=units, q=q)


class S03SmallAngle(Chapter):
    def construct(self):
        w = self.w
        s = stakes_end_state()
        self.add(*s.values())
        self.go(w("In radian mode,"), FadeOut(s["eq_d"]), FadeOut(s["tag_d"]), FadeOut(s["ul"]),
                pulse(VGroup(s["eq_r"], s["tag_r"]), PRIMARY, 1.04), rt=0.4)
        e, note, ex = make_sa()
        self.go(w("the sine of"), Write(e[0]), rt=0.5)
        self.go(w("small angle"), FadeIn(ex, shift=UP * 0.1), rt=0.4)
        self.go(w("is the angle"), Write(e[1]), rt=0.3)
        self.go(w("angle itself."), Write(e[2]), rt=0.35)
        self.go(w("itself."), FadeIn(note), rt=0.4)
        r0, r1, mk, lab = make_wedge()
        self.go(w("Why would"), Create(r0), Create(r1), rt=0.35)
        self.go(w("unit of angle"), Create(mk), FadeIn(lab), rt=0.4)
        units = make_units()
        self.go(w("of angle care?"), FadeIn(units, shift=LEFT * 0.1), rt=0.4)
        q = tex("?", size=64, color=QUESTION).next_to(e, RIGHT, 0.3)
        self.go(w("care?"), FadeIn(q, scale=1.3), rt=0.4)
        self.finish()
