"""The one-operator film (e^x - ln y): nine narration-locked chapters. Nu runs the calculator.

A docked 36-key calculator (the paper's Table 1) sits on the left from chapter 2 on: every level lights the
keys it unlocks. The EML button is drawn as a machine with two input slots (left feeds e^( ), right feeds
ln( )); values travel as tokens. Colour = meaning: BLUE the EML button, GOLD e / exponentials, TEAL logs,
GREEN unlocked / checked, PINK deleted / broken.
"""
from manim import *
import numpy as np

from film import *
from actors import Actor
from kit import tracked, lower_third, serif, stage_floor, light_cone, dust
from eml import (BLUE, RED, KEY_FILL, TABLE1, KEYS, T, key, eml_label, Calculator, lit_key, dim_key, eml_key, Gate,
                 token, level_tag, nand_gate, node_box, binary_tree, strike, HookCalc, cap_key, CAP_RIM, LCD_INK)

YELLOW_T = "#FFE14A"     # the thumbnail's yellow

FY = FLOOR_Y                     # -2.2
DOCK_C = np.array([-5.55, 1.05, 0])
DOCK_KW = dict(kw=0.36, kh=0.27, gap=0.05, screen_h=0.46, label_size=14)
TAG_AT = np.array([-2.55, 3.45, 0])
MX = 1.9                         # centre of the main stage (right of the dock)

UNLOCKS = [
    {"one"},
    {"exp", "x", "e"},
    {"ln"},
    {"minus", "y"},
    {"plus", "two"},
    {"times", "div", "pow", "sqrt", "sqr", "inv", "half", "log", "avg", "hyp"},
    {"m1", "neg", "i", "pi", "sin", "cos", "tan", "asin", "acos", "atan", "sinh", "cosh", "tanh", "asinh", "acosh",
     "atanh", "sig"},
]


def lit_upto(k):
    s = set()
    for u in UNLOCKS[:k + 1]:
        s |= u
    return s


def stage(cone_x=MX, spread=5.0, strength=0.07, seed=4):
    floor = stage_floor(FY)
    cone = light_cone(top=np.array([cone_x, 4.3, 0]), floor_y=FY, spread=spread, strength=strength)
    motes = dust(40, seed=seed, box=(-3.8, 7, -2, 3.6))
    return floor, cone, motes


def make_dock(lit):
    cal = Calculator(DOCK_C, **DOCK_KW)
    cal.remove(cal.keygroup)
    cal.k = {}
    for n in KEYS:
        if n in lit:
            k = lit_key(cal, n, CHALK if n == "one" else GREEN, size=14)
        else:
            k = dim_key(cal, n, size=14)
        cal.k[n] = k
        cal.add(k)
    cal.ek = eml_key(cal, size=15)
    cal.add(cal.ek)
    return cal


def on_screen(cal, tex, color=CHALK, size=24):
    m = T(tex, size, color)
    if m.width > cal.screen.width * 0.9:
        m.scale_to_fit_width(cal.screen.width * 0.9)
    return m.move_to(cal.screen.get_center())


class Op(Film):
    """Film + the docked calculator, unlock beats, level tags and token flights."""

    def dock_at(self, level):
        self.cal = make_dock(lit_upto(level))
        self.add(self.cal)
        return self.cal

    def unlock_anims(self, names):
        return [Transform(self.cal.k[n], lit_key(self.cal, n, GREEN, size=14)) for n in names]

    def pulse_keys(self, names, factor=2.4):
        return [StrokePulse(self.cal.k[n], color=GREEN, factor=factor) for n in names]

    def unlock(self, t, names, sfx="ok1", gain=0.0, rt=0.45, prt=0.4):
        self.go(t, *self.unlock_anims(names), rt=rt, sfx=sfx, gain=gain)
        self.go(self.now, *self.pulse_keys(names), rt=prt)

    def open(self, cone, motes, nu, rt=0.35):
        """Chapter opening: light and dust come up while Nu steps in (one beat, no stacked fades)."""
        self.remove(nu.fig)
        self.go(self.START + 0.02, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig, shift=DOWN * 0.25), rt=rt)

    def tag(self, t, n, color=GOLD, note=None):
        g = level_tag(n, color).move_to(TAG_AT)
        if note is not None:
            nt = tracked(note, 11, DIM).next_to(g, RIGHT, buff=0.3)
            g = VGroup(g, nt)
        self.go(t, FadeIn(g, shift=DOWN * 0.15), rt=0.4, sfx="sel3", gain=0)
        return g

    def fly(self, t, tok, to, rt=0.5, arc=-0.9, sfx="drop2", gain=0.0, extra=()):
        self.go(t, tok.animate(path_arc=arc).move_to(to), *extra, rt=rt, sfx=sfx, gain=gain)

    def screen(self, t, tex, color=CHALK, rt=0.3, sfx="key2", gain=0.0, old=None):
        m = on_screen(self.cal, tex, color)
        anims = [FadeIn(m, shift=UP * 0.08)]
        if old is not None:
            anims.append(FadeOut(old))
        self.go(t, *anims, rt=rt, sfx=sfx, gain=gain)
        return m


def above(slot_pt, tok, gap=0.1):
    return slot_pt + UP * (0.17 + gap + tok.height / 2)


def below(gate, tok, gap=0.14):
    return gate.out_pt() + DOWN * (gap + tok.height / 2)


def arrow_down(a, b, color=DIM):
    return Arrow(a, b, buff=0.05, stroke_width=3, color=color, tip_length=0.14, max_tip_length_to_length_ratio=0.4)


# ------------------------------------------------------------------ the hook's key burst
class key_burst:
    """34 keys blown off the calculator: each launches outward from `origin` (inner keys first), eases out,
    spins and tumbles, and drags three speed lines behind it while it is fast. Leaves the frame."""

    def __init__(self, keys, origin, seed=11, dist=13.0, flight=0.8, spread=0.32):
        rng = np.random.default_rng(seed)
        self.keys = keys
        self.orig = [k.copy() for k in keys]
        self.p0 = [k.get_center().copy() for k in keys]
        d = [p - origin for p in self.p0]
        r = np.array([np.linalg.norm(x) for x in d])
        self.delay = 0.28 * (r - r.min()) / max(r.max() - r.min(), 1e-6) + rng.uniform(0, 0.05, len(keys))
        self.dir = []
        for x in d:
            a = np.arctan2(x[1], x[0]) + rng.uniform(-spread, spread)
            v = np.array([np.cos(a), np.sin(a), 0]) + UP * 0.25
            self.dir.append(v / np.linalg.norm(v))
        self.dist = dist * rng.uniform(0.85, 1.15, len(keys))
        self.flight = flight * rng.uniform(0.85, 1.15, len(keys))
        self.spin = rng.uniform(-3.2, 3.2, len(keys))
        self.tum = rng.uniform(2.5, 5.5, len(keys))
        self.ph = rng.uniform(0, PI, len(keys))
        self.trails = [VGroup(*[Line(LEFT * 0.01, RIGHT * 0.01, stroke_color=CHALK, stroke_width=2.4,
                                     stroke_opacity=0) for _ in range(3)]) for _ in keys]
        for k in keys:
            k.set_z_index(5)
        for tr in self.trails:
            tr.set_z_index(4)

    def state(self, i, T):
        u = float(np.clip((T - self.delay[i]) / self.flight[i], 0, 1))
        return u, 1 - (1 - u) ** 2.6, 2.6 * (1 - u) ** 1.6

    def anims(self, rt):
        out = []
        for i, k in enumerate(self.keys):
            def upd_key(m, a, i=i):
                u, s, v = self.state(i, a * rt)
                m.become(self.orig[i])
                if u <= 0:
                    return
                m.rotate(self.spin[i] * s)
                m.stretch(0.62 + 0.38 * abs(np.cos(self.ph[i] + self.tum[i] * s)), 0)
                m.move_to(self.p0[i] + self.dir[i] * self.dist[i] * s)

            def upd_trail(m, a, i=i):
                u, s, v = self.state(i, a * rt)
                c = self.p0[i] + self.dir[i] * self.dist[i] * s
                dvec = self.dir[i]
                perp = np.array([-dvec[1], dvec[0], 0])
                L = 0.38 * v
                op = 0.0 if (u <= 0 or u >= 1) else 0.55 * min(1.0, v / 1.4)
                for j, ln in enumerate(m):
                    off = perp * (j - 1) * 0.13
                    back = 0.3 + 0.08 * abs(j - 1)
                    ln.put_start_and_end_on(c + off - dvec * back - dvec * max(L * (1 - 0.25 * abs(j - 1)), 0.02),
                                            c + off - dvec * back)
                    ln.set_stroke(opacity=op)
            out.append(UpdateFromAlphaFunc(k, upd_key, rate_func=linear))
            out.append(UpdateFromAlphaFunc(self.trails[i], upd_trail, rate_func=linear))
        return out


def shake(g, rt, amp=0.07, dur=0.45):
    c0 = g.get_center().copy()

    def upd(m, a):
        T = a * rt
        e = np.exp(-7 * T) if T < dur else 0.0
        m.move_to(c0 + np.array([amp * e * np.sin(70 * T), 0.6 * amp * e * np.sin(53 * T + 1), 0]))
    return UpdateFromAlphaFunc(g, upd, rate_func=linear)


def debris(hc, n=34, seed=5, rt=1.2, g=9.0):
    """Chips and dust from the sockets: flung out and up, falling, spinning, fading."""
    rng = np.random.default_rng(seed)
    names = list(hc.slots)
    chips, data = VGroup(), []
    origin = hc.keypad_center() + DOWN * 0.9
    for i in range(n):
        p0 = hc.p(names[rng.integers(len(names))]) + np.array([rng.uniform(-0.25, 0.25), rng.uniform(-0.12, 0.12), 0])
        sz = rng.uniform(0.04, 0.1)
        pts = [np.array([np.cos(a), np.sin(a), 0]) * sz * rng.uniform(0.6, 1.2)
               for a in np.sort(rng.uniform(0, TAU, 4))]
        c = Polygon(*pts, stroke_color="#7D8893", stroke_width=1, fill_color="#2B323A", fill_opacity=1)
        d = p0 - origin
        d = d / np.linalg.norm(d)
        v = d * rng.uniform(2.5, 6.5) + UP * rng.uniform(1.0, 3.0)
        data.append((c.copy(), p0, v, rng.uniform(-9, 9), rng.uniform(0.0, 0.18)))
        chips.add(c.move_to(p0).set_opacity(0))
    puffs = VGroup()
    pdata = []
    for i in range(12):
        p0 = hc.p(names[rng.integers(len(names))])
        pc = Circle(radius=0.1, stroke_width=0, fill_color="#B8B2A6", fill_opacity=0).move_to(p0)
        puffs.add(pc)
        pdata.append((p0, rng.uniform(0.0, 0.2)))
    grp = VGroup(chips, puffs).set_z_index(4)

    def upd(m, a):
        T = a * rt
        for c, (base, p0, v, w, dl) in zip(chips, data):
            t = T - dl
            c.become(base)
            if t <= 0:
                c.set_opacity(0)
                continue
            c.rotate(w * t)
            c.move_to(p0 + v * t + 0.5 * g * t * t * DOWN)
            c.set_opacity(max(0.0, 1 - max(0.0, t - 0.55) / 0.45))
        for pc, (p0, dl) in zip(puffs, pdata):
            t = max(0.0, T - dl)
            pc.become(Circle(radius=0.06 + 0.3 * min(t / 0.5, 1), stroke_width=0, fill_color="#B8B2A6",
                             fill_opacity=0.09 * max(0.0, 1 - t / 0.5) if T > dl else 0).move_to(p0))
    return UpdateFromAlphaFunc(grp, upd, rate_func=linear)


def counter(cnt, burst, rt, start=36):
    right = cnt.get_right().copy()

    def upd(m, a):
        n = start - sum(1 for i in range(len(burst.keys)) if a * rt >= burst.delay[i] + 0.04)
        m.become(Text(str(n), font="Montserrat", weight=BOLD, font_size=40, color=LCD_INK).move_to(right, aligned_edge=RIGHT))
    return UpdateFromAlphaFunc(cnt, upd, rate_func=linear)


# =====================================================================================
class S01Hook(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=-2.4, spread=5.5)
        self.add(floor, cone, motes)

        # frame 0 = the thumbnail: "2-BUTTON CALCULATOR", the calculator whose two big keys are question marks
        hc = HookCalc([-2.45, 0.42, 0], kw=0.72, kh=0.37, gap=0.085, screen_h=0.64, big_h=0.92)
        cal = hc
        one, small_e = hc.big1, hc.bigE
        others = [hc.keys[n] for n in KEYS if n not in ("one", "exp")]
        title = VGroup(Text("2-BUTTON", font="Montserrat", weight=HEAVY, font_size=96, color=YELLOW_T),
                       Text("CALCULATOR", font="Montserrat", weight=HEAVY, font_size=96, color=YELLOW_T))
        title.arrange(DOWN, buff=0.12, aligned_edge=LEFT).scale_to_fit_width(6.1).move_to([3.85, 2.2, 0])
        title_sh = title.copy().set_color(BLACK).set_opacity(0.55).shift(DOWN * 0.06 + RIGHT * 0.05)
        self.add(hc, title_sh, title)
        sc = hc.screen.get_center()

        # This looks like a broken calculator.
        nu = Actor(self, "stand", [4.3, FY, 0], facing=-1, add=False)
        self.go(self.w("broken calculator"), FadeIn(nu.fig, shift=DOWN * 0.25), rt=0.35)
        self.go(self.now + 0.1, *[k.body.animate.set_stroke(PINK, 2.2) for k in others], rt=0.3)
        self.go(self.now, *[k.body.animate.set_stroke(CAP_RIM, 2.0) for k in others], rt=0.3)

        # Thirty-four keys deleted.  (the keys burst off the calculator, the LCD counts down 36 -> 2)
        t = self.w("Thirty-four keys")
        self.sfx(t - 0.05, "whoosh", -2)
        self.sfx(t + 0.02, "glitch4", 0)
        cnt = Text("36", font="Montserrat", weight=BOLD, font_size=40, color=LCD_INK).move_to(sc + LEFT * 0.35)
        cntl = tracked("KEYS", 13, LCD_INK).next_to(cnt, RIGHT, buff=0.2).align_to(cnt, DOWN)
        cnt.set_z_index(3)
        cntl.set_z_index(3)
        self.add(cnt, cntl)
        burst = key_burst(others, hc.keypad_center() + DOWN * 0.9, seed=11)
        rt_b = 1.25
        anims = burst.anims(rt_b)
        shake_g = VGroup(hc.frame, hc.slotgroup, hc.big_sockets, one, small_e)
        anims.append(shake(shake_g, rt_b))
        dbr = debris(hc, n=34, seed=5, rt=rt_b)
        anims.append(dbr)
        anims.append(counter(cnt, burst, rt_b))
        flash = RoundedRectangle(width=hc.gw + 0.2, height=hc.slotgroup.height + 0.2, corner_radius=0.1, stroke_width=0,
                                 fill_color=CHALK, fill_opacity=0).move_to(hc.slotgroup).set_z_index(3)
        self.add(flash)
        anims.append(UpdateFromAlphaFunc(flash, lambda m, a: m.set_fill(opacity=0.22 * max(0, 1 - a * rt_b / 0.22)),
                                         rate_func=linear))
        nu.to(t, "shock", *anims, rt=rt_b)
        self.remove(flash, *others, *burst.trails, dbr.mobject)

        # No plus, no times, no square root. Not even zero.
        gone = []
        self.go(self.w("No plus"), FadeOut(VGroup(cnt, cntl)), FadeOut(VGroup(title, title_sh), shift=UP * 0.2), rt=0.25)
        for i, (ph, tx) in enumerate((("No plus", "+"), ("no times", r"\times"), ("no square root", r"\sqrt{\ }"),
                                      ("Not even zero", "0"))):
            m = T(tx, 40, PINK).move_to(sc + RIGHT * (i - 1.5) * 1.05)
            s_ = strike(m, PINK, 4)
            if i < 3:
                self.go(max(self.w(ph), self.now), FadeIn(m, scale=0.8), Create(s_), rt=0.35, sfx=f"err{4 + i % 2}", gain=-3)
            else:
                nu.to(self.w(ph), "slump", FadeIn(m, scale=0.8), Create(s_), rt=0.4, sfx="err4", gain=-3)
            gone += [m, s_]

        # Just one. And this strange button. e to the x minus natural log y.
        lab1 = T("1", 66, CHALK).move_to(one.lab)
        self.go(self.w("Just one"), FadeOut(VGroup(*gone)), one.lab.animate.stretch(0.02, 1), rt=0.16, sfx="key3", gain=0)
        self.remove(one.lab)
        lab1.stretch(0.02, 1)
        self.add(lab1)
        self.go(self.now, lab1.animate.stretch(50, 1), StrokePulse(one.body, factor=2.2), pulse(one, 1.08), rt=0.4)
        one.remove(one.lab)
        one.add(lab1)
        one.lab = lab1
        labE = eml_label(60, split=False).move_to(small_e.lab)
        nu.to(self.w("this strange button"), "point", small_e.lab.animate.stretch(0.02, 1), rt=0.16, facing=-1,
              sfx="key5", gain=0)
        self.remove(small_e.lab)
        labE.stretch(0.02, 1)
        self.add(labE)
        self.go(self.now, labE.animate.stretch(50, 1), StrokePulse(small_e.body, color=BLUE, factor=2.2), rt=0.4,
                sfx="max8", gain=0)
        small_e.remove(small_e.lab)
        small_e.add(labE)
        small_e.lab = labE
        self.go(self.w("x minus natural") + 0.15, labE[0].animate.set_color(GOLD), rt=0.3)
        self.go(self.w("natural log y"), labE[2].animate.set_color(TEAL), rt=0.35)

        # Using only one and e to the x minus log y, how would you compute e to the x? Or even just the number two?
        self.go(self.w("Using only one"), StrokePulse(one.body, factor=2.0), rt=0.45)
        self.go(self.w("e to the x minus log y"), StrokePulse(small_e.body, color=BLUE, factor=2.0),
                pulse(small_e, 1.04), rt=0.5)
        q1 = T(r"e^{x} = \,?", 34, GOLD).move_to(sc + LEFT * 1.1)
        nu.to(self.w("how would you compute"), "think", rt=0.45)
        self.go(self.w("compute e to the x"), FadeIn(q1, shift=UP * 0.1), rt=0.35, sfx="key2", gain=0)
        q2 = T(r"2 = \,?", 34, CHALK).move_to(sc + RIGHT * 1.1)
        self.go(self.w("the number two"), FadeIn(q2, shift=UP * 0.1), rt=0.35, sfx="key4", gain=0)
        pm = VGroup(T("+", 46, PINK), T("-", 46, PINK)).arrange(RIGHT, buff=0.6).move_to([2.0, 0.4, 0])
        pms = VGroup(*[strike(m, PINK, 4) for m in pm])
        self.go(self.w("With no plus"), FadeIn(pm), rt=0.3)
        self.go(self.w("minus key"), Create(pms), rt=0.35, sfx="err5", gain=-3)
        nu.to(self.w("looks impossible"), "shrug", rt=0.45)

        # Yet in 2026, physicist Andrzej Odrzywołek proved these two keys can rebuild every button you just
        # deleted, even sine and pi.
        nu.to(self.w("Yet in"), "lean_in", FadeOut(VGroup(pm, pms)), rt=0.4)
        lt = lower_third("Andrzej Odrzywołek", "INSTITUTE OF THEORETICAL PHYSICS, JAGIELLONIAN UNIVERSITY · ARXIV 2026")
        lt.to_corner(DR, buff=0.45)
        self.go(self.w("physicist"), FadeIn(lt, shift=UP * 0.12), rt=0.5, sfx="sel5", gain=0)
        self.go(self.w("these two keys"), StrokePulse(one.body, factor=2.2), StrokePulse(small_e.body, color=BLUE, factor=2.2),
                rt=0.6, sfx="key3", gain=0)
        names34 = [n for n in KEYS if n not in ("one", "exp")]
        back = [cap_key(dict(TABLE1)[n], hc.kw, hc.kh, rim=GREEN, size=22).move_to(hc.p(n)) for n in names34]
        self.go(self.w("can rebuild"), FadeOut(lt), FadeOut(VGroup(q1, q2)),
                LaggedStart(*[FadeIn(k, scale=0.6) for k in back], lag_ratio=0.03), rt=1.6, sfx="max5", gain=-2)
        nu.to(self.now, "cheer", rt=0.35)
        bk = dict(zip(names34, back))
        self.go(self.w("even sine"), pulse(bk["sin"], 1.4), StrokePulse(bk["sin"].body, color=GREEN, factor=2.4), rt=0.45,
                sfx="sel4", gain=0)
        self.go(self.w("and pi"), pulse(bk["pi"], 1.4), StrokePulse(bk["pi"].body, color=GREEN, factor=2.4), rt=0.45,
                sfx="sel6", gain=0)

        # Think of it like the NAND gate inside your phone, one tiny rule hiding all of math.
        nd = nand_gate([1.55, 1.75, 0], s=0.9, color=CHALK)
        r1 = VGroup(T(r"\to", 30, DIM), tracked("EVERY LOGIC CIRCUIT", 11, CHALK)).arrange(RIGHT, buff=0.18)
        r1.next_to(nd, RIGHT, buff=0.25)
        ndl = tracked("NAND", 12, DIM).next_to(nd, DOWN, buff=0.1)
        nu.to(self.w("NAND gate"), "present", Create(nd), FadeIn(ndl), rt=0.6, sfx="sel2", gain=0)
        self.go(self.w("inside your phone"), FadeIn(r1, shift=RIGHT * 0.1), rt=0.4)
        mini = key(eml_label(30), 1.6, 0.6, color=BLUE, width=3.2, r=0.1).move_to([1.65, 0.45, 0])
        r2 = VGroup(T(r"\to", 30, DIM), tracked("EVERY CALCULATOR KEY", 11, CHALK)).arrange(RIGHT, buff=0.18)
        r2.next_to(mini, RIGHT, buff=0.25).align_to(r1, LEFT)
        self.go(self.w("one tiny rule"), TransformFromCopy(small_e, mini), rt=0.5, sfx="max9", gain=0)
        self.go(self.w("all of math"), FadeIn(r2, shift=RIGHT * 0.1), StrokePulse(mini.body, color=BLUE, factor=2.0),
                rt=0.45)

        # Let's unlock every button from scratch, starting with the easiest click.
        t = self.w("Let's unlock")
        nu.to(t, "stand", FadeOut(VGroup(nd, ndl, r1, mini, r2)), *[FadeOut(k) for k in back], rt=0.45)
        dock = make_dock(lit_upto(0))
        cal_now = VGroup(hc.frame, hc.slotgroup, hc.big_sockets, one, small_e)
        k_ = dock.body.height / hc.body.height
        self.go(self.now + 0.04, cal_now.animate.scale(k_).move_to(dock.body.get_center()).set_opacity(0),
                FadeIn(dock, scale=1 / k_ * 0.9), rt=0.9, sfx="min6", gain=0)
        self.remove(cal_now)
        self.cal = dock
        nu.walk(self.now + 0.15, [-2.6, FY, 0], rt=1.0, sfx=False)
        nu.to(self.w("easiest click"), "stand", StrokePulse(dock.ek.body, color=BLUE, factor=2.4), facing=1, rt=0.4,
              sfx="key1", gain=0)
        self.clear_out(self.END - 0.45, keep=[floor, dock, nu.fig], rt=0.35)
        self.finish()


# =====================================================================================
class S02Exp(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(0)
        nu = Actor(self, "stand", [-2.6, FY, 0], facing=1)
        two = on_screen(cal, r"2 = \,?")
        self.go(self.START + 0.05, FadeIn(cone), FadeIn(motes), FadeIn(two), rt=0.4)

        # Level one. Forget two for a moment.
        lv = self.tag(self.w("Level one"), 1)
        self.go(self.w("Forget two"), two.animate.set_opacity(0.25), rt=0.4)
        self.go(self.w("for a moment"), FadeOut(two), rt=0.3)

        # How do you erase the minus log y half of this button?
        g = Gate([MX, 0.15, 0], w=3.4, h=1.15, size=52)
        nu.to(self.w("How do you erase"), "think", GrowFromCenter(g), rt=0.5, sfx="max8", gain=0)
        half = SurroundingRectangle(VGroup(g.lab[1], g.lab[2]), color=TEAL, buff=0.06, corner_radius=0.06)
        self.go(self.w("minus log y"), Create(half), StrokePulse(g.sr, factor=2.2), rt=0.5)

        # Simple. Feed one into the right slot.
        one = token("1", CHALK).move_to(nu.hand("point") + UP * 0.25)
        nu.to(self.w("Simple"), "point", FadeIn(one, scale=0.7), rt=0.35)
        self.fly(self.w("Feed one"), one, above(g.right_in(), one), rt=0.6)
        xt = token("x", GOLD)
        xt.move_to(above(g.left_in(), xt) + UP * 0.9)
        self.go(self.w("right slot"), FadeIn(xt), xt.animate.move_to(above(g.left_in(), xt)), rt=0.45, sfx="drop3",
                gain=0)

        # Since natural log of one is zero, that second term vanishes completely, leaving e to the x.
        f = MathTex(r"e^{x}", r"-", r"\ln 1", font_size=48).move_to([MX + 0.2, 2.6, 0])
        f[0].set_color(GOLD)
        f[2].set_color(TEAL)
        self.go(self.w("Since natural log"), FadeOut(half), FadeIn(f, shift=DOWN * 0.1), rt=0.4)
        zero = T("0", 48, TEAL).move_to(f[2])
        self.go(self.w("is zero"), Transform(f[2], zero), rt=0.4, sfx="sel1", gain=0)
        self.go(self.w("vanishes"), FadeOut(VGroup(f[1], f[2]), shift=DOWN * 0.2), f[0].animate.move_to([MX, 2.6, 0]),
                rt=0.6, sfx="min8", gain=0)
        out = token(r"e^{x}", GOLD)
        out.move_to(below(g, out))
        res = MathTex(r"\mathrm{eml}(x,\,1)", r"=", r"e^{x}", font_size=46).move_to([MX, 2.6, 0])
        res[2].set_color(GOLD)
        nu.to(self.w("leaving e to the x"), "present", FadeIn(out, shift=DOWN * 0.25), ReplacementTransform(f[0], res[2]),
              FadeIn(res[0]), FadeIn(res[1]), rt=0.5, sfx="drop2", gain=0)
        self.unlock(self.w("leaving e to the x") + 0.6, ["exp", "x"])

        # Tap one and one and Euler's number e pops out for free.
        one2 = token("1", CHALK).move_to(nu.hand("point") + UP * 0.25)
        nu.to(self.w("Tap one"), "point", FadeIn(one2, scale=0.7), FadeOut(xt), rt=0.35)
        self.fly(self.w("and one and"), one2, above(g.left_in(), one2), rt=0.5)
        out2 = token(r"e \approx 2.718", GOLD)
        out2.move_to(below(g, out2))
        res2 = MathTex(r"\mathrm{eml}(1,\,1)", r"=", r"e", font_size=46).move_to([MX, 2.6, 0])
        res2[2].set_color(GOLD)
        self.go(self.w("Euler's number"), ReplacementTransform(out, out2), ReplacementTransform(res, res2), rt=0.5,
                sfx="ok2", gain=0)
        nu.to(self.w("pops out"), "cheer", *self.unlock_anims(["e"]), rt=0.45, sfx="ok4", gain=0)
        self.go(self.now, *self.pulse_keys(["e"]), rt=0.35)
        self.clear_out(self.END - 0.45, keep=[floor, cal], rt=0.35)
        self.finish()


# =====================================================================================
class S03Log(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(1)
        nu = Actor(self, "stand", [-2.6, FY, 0], facing=1, add=False)
        self.open(cone, motes, nu)

        # Level two. How do you rescue natural log x when it's trapped behind a minus sign?
        self.tag(self.w("Level two"), 2)
        lab = eml_label(64, split=True).move_to([MX + 1.2, 1.2, 0])
        cage = SurroundingRectangle(lab[1], color=PINK, buff=0.08, corner_radius=0.05)
        nu.to(self.w("How do you rescue"), "think", FadeIn(lab, shift=UP * 0.1), rt=0.45)
        self.go(self.w("natural log x"), StrokePulse(lab[2], color=TEAL, factor=3.0), pulse(lab[2], 1.15), rt=0.5)
        self.go(self.w("trapped behind"), Create(cage), rt=0.3, sfx="err6", gain=-4)

        # Plug one and x into the button, giving e minus log x.
        A = Gate([-0.45, 2.0, 0], w=2.2, h=0.78, size=32)
        nu.to(self.w("Plug one"), "point", FadeOut(VGroup(lab, cage)), GrowFromCenter(A), rt=0.4, sfx="max8", gain=0)
        a1, ax = token("1", CHALK, 30), token("x", GOLD, 30)
        a1.move_to(above(A.left_in(), a1) + UP * 0.7)
        ax.move_to(above(A.right_in(), ax) + UP * 0.7)
        a1.set_opacity(0)
        ax.set_opacity(0)
        self.go(self.w("one and x"), a1.animate.set_opacity(1).move_to(above(A.left_in(), a1)), rt=0.35, sfx="drop2",
                gain=0)
        self.go(self.w("and x into"), ax.animate.set_opacity(1).move_to(above(A.right_in(), ax)), rt=0.35, sfx="drop3",
                gain=0)
        oA = token(r"e - \ln x", CHALK, 30)
        oA.move_to(below(A, oA))
        self.go(self.w("giving e minus"), FadeIn(oA, shift=DOWN * 0.2), rt=0.4, sfx="sel2", gain=0)

        # Push that through our new e to the x key, turning it into e to the e divided by x.
        B = Gate([1.55, 0.45, 0], w=2.2, h=0.78, size=32)
        self.go(self.w("Push that"), GrowFromCenter(B), rt=0.4, sfx="max8", gain=0)
        b1 = token("1", CHALK, 30)
        b1.move_to(above(B.right_in(), b1))
        self.fly(self.w("through our new"), oA, above(B.left_in(), oA), rt=0.55, extra=[FadeIn(b1)])
        self.go(self.w("e to the x key"), StrokePulse(cal.k["exp"], color=GREEN, factor=2.4), rt=0.4)
        oB = token(r"\dfrac{e^{e}}{x}", GOLD, 28)
        oB.move_to(below(B, oB))
        self.go(self.w("turning it into"), FadeIn(oB, shift=DOWN * 0.2), rt=0.45, sfx="sel4", gain=0)

        # Finally, feed one and that fraction back into the main button.
        C = Gate([3.55, -1.0, 0], w=2.2, h=0.78, size=32)
        nu.walk(self.w("divided by x") + 0.6, [-1.6, FY, 0], rt=0.85, sfx=False)
        self.go(self.w("Finally"), GrowFromCenter(C), rt=0.35, sfx="max8", gain=0)
        c1 = token("1", CHALK, 30).move_to(nu.hand("point") + UP * 0.2)
        nu.to(self.w("feed one"), "point", FadeIn(c1, scale=0.7), rt=0.3)
        self.fly(self.now + 0.05, c1, above(C.left_in(), c1), rt=0.5)
        self.fly(self.w("that fraction"), oB, above(C.right_in(), oB), rt=0.6, sfx="drop4")

        # Log flips the division upside down, e cancels minus e, and double negatives reveal natural log x.
        X = 5.2
        r1 = MathTex(r"\ln \dfrac{e^{e}}{x}", r"=", r"e - \ln x", font_size=36).move_to([X, 2.15, 0])
        r1[0].set_color(TEAL)
        r2 = MathTex(r"e", r"-", r"(", r"e", r"-\ln x", r")", font_size=36).move_to([X, 1.3, 0])
        r3 = MathTex(r"=", r"\ln x", font_size=40).move_to([X, 0.5, 0])
        r3[1].set_color(TEAL)
        self.go(self.w("Log flips"), FadeIn(r1, shift=LEFT * 0.1), rt=0.45, sfx="sel3", gain=0)
        self.go(self.w("upside down"), Indicate(r1[2], color=TEAL, scale_factor=1.1), rt=0.5)
        self.go(self.w("e cancels"), FadeIn(r2, shift=DOWN * 0.1), rt=0.4)
        s1, s2 = strike(r2[0], PINK, 3), strike(r2[3], PINK, 3)
        self.go(self.w("minus e,"), Create(s1), Create(s2), rt=0.4, sfx="sel1", gain=0)
        nu.to(self.now + 0.15, "think", rt=0.4)
        self.go(self.w("double negatives"), Indicate(r2[1], color=GOLD), Indicate(r2[4][0], color=GOLD), rt=0.5)
        oC = token(r"\ln x", TEAL, 34)
        oC.move_to(below(C, oC))
        nu.to(self.w("reveal natural log x"), "cheer", FadeIn(r3, shift=DOWN * 0.1), FadeIn(oC, shift=DOWN * 0.2),
              rt=0.5, sfx="ok1", gain=0)
        self.unlock(self.w("natural log x", after=89.5, end=True), ["ln"], sfx="ok4")

        # Now we own both e to the x and natural log x.
        nu.to(self.w("Now we own"), "present", rt=0.4)
        self.go(self.w("both e to the x"), StrokePulse(cal.k["exp"], color=GREEN, factor=2.6), pulse(cal.k["exp"], 1.3),
                rt=0.5)
        self.go(self.w("and natural log x", after=93), StrokePulse(cal.k["ln"], color=GREEN, factor=2.6),
                pulse(cal.k["ln"], 1.3), pulse(oC, 1.15), rt=0.5)
        self.clear_out(self.END - 0.45, keep=[floor, cal], rt=0.35)
        self.finish()


# =====================================================================================
class S04Minus(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(2)
        nu = Actor(self, "stand", [-2.6, FY, 0], facing=1, add=False)
        self.open(cone, motes, nu)

        # So, level three. Using those two unlocked keys, how do you build ordinary subtraction?
        self.tag(self.w("level three"), 3)
        self.go(self.w("those two unlocked"), StrokePulse(cal.k["exp"], color=GREEN, factor=2.6),
                StrokePulse(cal.k["ln"], color=GREEN, factor=2.6), pulse(cal.k["exp"], 1.3), pulse(cal.k["ln"], 1.3),
                rt=0.6)
        goal = MathTex(r"x - y", r"=", r"\,?", font_size=56).move_to([MX, 2.55, 0])
        nu.to(self.w("how do you build"), "think", rt=0.4)
        self.go(self.w("ordinary subtraction"), FadeIn(goal[0], shift=DOWN * 0.1), rt=0.45, sfx="key2", gain=0)
        g = Gate([MX, 0.15, 0], w=3.4, h=1.15, size=52)
        q1 = T("?", 30, GOLD).move_to(above(g.left_in(), T("?", 30)))
        q2 = T("?", 30, TEAL).move_to(above(g.right_in(), T("?", 30)))
        self.go(self.w("x minus y in"), FadeIn(goal[1:]), GrowFromCenter(g), rt=0.5, sfx="max8", gain=0)
        self.go(self.w("one single click"), FadeIn(q1), FadeIn(q2), rt=0.4, sfx="key4", gain=0)

        # Take three seconds.  (three seconds of room, a 3-2-1 ring)
        RC = np.array([5.35, 0.35, 0])
        base = Circle(radius=0.55, stroke_color="#2C343C", stroke_width=6).move_to(RC)
        t0 = self.w("Take three seconds")
        self.go(t0, FadeIn(base), rt=0.3)
        num = None
        t_end = self.w("Put natural log")
        span = t_end - 0.35 - self.now
        for i, n in enumerate((3, 2, 1)):
            arc = Arc(radius=0.55, start_angle=PI / 2, angle=-TAU, stroke_color=GOLD, stroke_width=6).move_to(RC)
            m = Text(str(n), font="Montserrat", weight=BOLD, font_size=40, color=GOLD).move_to(RC)
            anims = [Create(arc), FadeIn(m, scale=0.7)]
            if num is not None:
                anims.append(FadeOut(num))
            self.sfx(self.now, "t2" if n > 1 else "t4", FX_TICK - 2)
            self.go(self.now, *anims, rt=round(span / 3, 3), rate_func=linear)
            self.remove(arc)
            num = m
        self.go(self.now, FadeOut(num), FadeOut(base), rt=0.3)

        # Put natural log x on the left and e to the y on the right.
        L, R = token(r"\ln x", TEAL, 34), token(r"e^{y}", GOLD, 34)
        L.move_to(nu.hand("point") + UP * 0.25)
        nu.to(self.w("Put natural log"), "point", FadeIn(L, scale=0.7), FadeOut(q1), rt=0.35)
        self.fly(self.w("on the left"), L, above(g.left_in(), L), rt=0.5)
        R.move_to(nu.hand("point") + UP * 0.25)
        self.go(self.w("and e to the y"), FadeIn(R, scale=0.7), FadeOut(q2), rt=0.3)
        self.fly(self.w("on the right"), R, above(g.right_in(), R), rt=0.5, sfx="drop3")

        # On the left, e and log cancel straight to x. On the right, log and e collapse to y.
        w1 = MathTex(r"e^{\ln x}", r"-", r"\ln e^{y}", font_size=50).move_to([MX, 2.55, 0])
        w1[0].set_color(GOLD)
        w1[2].set_color(TEAL)
        self.go(self.w("On the left", after=112), FadeOut(goal), FadeIn(w1, shift=DOWN * 0.1), rt=0.4)
        xx = T("x", 50, CHALK).move_to(w1[0])
        self.go(self.w("cancel straight"), Transform(w1[0], xx), Indicate(L.v, color=TEAL), StrokePulse(L.pill, color=TEAL), rt=0.5, sfx="sel1", gain=0)
        nu.to(self.w("On the right", after=115), "point", Indicate(R.v, color=GOLD, scale_factor=1.15), StrokePulse(R.pill, color=GOLD), rt=0.5)
        yy = T("y", 50, CHALK).move_to(w1[2])
        self.go(self.w("collapse to"), Transform(w1[2], yy), rt=0.45, sfx="sel2", gain=0)

        # Subtraction is unlocked.
        out = token(r"x - y", GREEN, 38)
        out.move_to(below(g, out))
        xy = MathTex(r"x - y", font_size=56, color=GREEN).move_to(w1)
        nu.to(self.w("Subtraction is"), "cheer", FadeIn(out, shift=DOWN * 0.25), ReplacementTransform(w1, xy),
              *self.unlock_anims(["minus", "y"]), rt=0.5, sfx="ok2", gain=0)
        self.go(self.w("unlocked", after=119), *self.pulse_keys(["minus", "y"]), rt=0.4, sfx="ok4", gain=0)
        self.clear_out(self.END - 0.45, keep=[floor, cal], rt=0.35)
        self.finish()


# =====================================================================================
class S05Plus(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(3)
        nu = Actor(self, "stand", [-2.6, FY, 0], facing=1, add=False)
        self.open(cone, motes, nu)

        # Wait, if we have subtraction, surely one plus one equals two is easy.
        nu.to(self.w("Wait, if we"), "think", rt=0.4)
        self.tag(self.w("we have subtraction"), 4)
        goal = MathTex(r"1 + 1", r"=", r"\,?", font_size=56).move_to([MX, 2.55, 0])
        self.go(self.w("one plus one"), FadeIn(goal, shift=DOWN * 0.1), rt=0.45, sfx="key2", gain=0)
        nu.to(self.w("is easy"), "shrug", rt=0.4)

        # Just build zero and subtract minus one. Careful. Feed zero into natural log and your calculator crashes
        # at minus infinity.
        z = MathTex(r"0", r"=", r"\ln 1", font_size=44).move_to([MX - 1.6, 1.45, 0])
        z[2].set_color(TEAL)
        self.go(self.w("build zero"), FadeIn(z, shift=RIGHT * 0.1), rt=0.4, sfx="sel1", gain=0)
        m1 = MathTex(r"0 - 1", r"=", r"\,?", font_size=44).move_to([MX + 1.6, 1.45, 0])
        self.go(self.w("subtract minus one"), FadeIn(m1, shift=LEFT * 0.1), rt=0.4)
        g = Gate([MX, -0.35, 0], w=3.4, h=1.15, size=52)
        nu.to(self.w("Careful"), "point", GrowFromCenter(g), rt=0.45, sfx="max8", gain=0)
        lz = token(r"\ln 0", TEAL, 34).move_to(nu.hand("point") + UP * 0.25)
        self.go(self.w("Feed zero"), FadeIn(lz, scale=0.7), rt=0.3)
        self.fly(self.w("into natural log"), lz, above(g.left_in(), lz), rt=0.5)
        boom = MathTex(r"\ln 0 = -\infty", font_size=46, color=PINK).move_to([MX + 3.35, -0.35, 0])
        err = on_screen(cal, r"\mathrm{ERROR}", PINK, 22)
        nu.to(self.w("crashes"), "shock", FadeIn(boom, scale=1.2), FadeIn(err), g.body.animate.set_stroke(PINK, 5),
              Wiggle(g, scale_value=1.05, rotation_angle=0.03 * TAU), rt=0.55, sfx="err3", gain=0)
        self.sfx(self.now - 0.2, "glitch2", 0)
        self.go(self.w("minus infinity"), Indicate(boom, color=PINK), rt=0.4)

        # Instead, borrow e as a temporary shield.
        self.go(self.w("Instead"), FadeOut(VGroup(g, lz, boom, err, z, m1)), rt=0.35)
        sh = token("e", GOLD, 44)
        shield = VGroup(*[Circle(radius=0.42 + 0.12 * i, stroke_color=GOLD, stroke_width=2.5 - 0.6 * i,
                                 stroke_opacity=0.6 - 0.15 * i) for i in range(3)])
        sh.move_to([MX - 3.3, 0.7, 0])
        shield.move_to(sh)
        nu.to(self.w("borrow e"), "present", FadeIn(sh, scale=0.6), rt=0.45, sfx="sel5", gain=0)
        self.go(self.w("temporary shield"), Create(shield), rt=0.4, sfx="max9", gain=0)

        # Compute e minus x using one and e to the x. Subtract y to get e minus x minus y. Then subtract that whole
        # piece from e one more time. The e's cancel, signs flip, and out comes x plus y.
        X0 = MX + 0.55
        rows = [MathTex(r"e - x", r"=", r"\mathrm{eml}(1,\, e^{x})", font_size=42),
                MathTex(r"(e - x) - y", font_size=42),
                MathTex(r"e", r"-", r"(", r"e", r"- x - y", r")", font_size=42)]
        for r_, y in zip(rows, (1.45, 0.55, -0.35)):
            r_.move_to([X0, y, 0])
        rows[0][2].set_color(BLUE)
        nu.to(self.w("Compute e minus x"), "point", rt=0.35)
        self.go(self.w("Compute e minus x") + 0.2, FadeIn(rows[0][0]), rt=0.35)
        self.go(self.w("using one"), FadeIn(rows[0][1:]), rt=0.45, sfx="key3", gain=0)
        self.go(self.w("Subtract y"), FadeIn(rows[1], shift=DOWN * 0.1), rt=0.45, sfx="key5", gain=0)
        nu.to(self.w("to get e minus"), "think", Indicate(rows[1], color=GOLD, scale_factor=1.06), rt=0.6)
        self.go(self.w("Then subtract"), FadeIn(rows[2], shift=DOWN * 0.1), rt=0.45, sfx="key2", gain=0)
        self.go(self.w("from e one more"), Indicate(rows[2][0], color=GOLD), Indicate(sh.v, color=GOLD), StrokePulse(sh.pill, color=GOLD), rt=0.5)
        s1, s2 = strike(rows[2][0], PINK, 3), strike(rows[2][3], PINK, 3)
        self.go(self.w("The e's cancel"), Create(s1), Create(s2), FadeOut(shield), rt=0.45, sfx="sel1", gain=0)
        res = MathTex(r"=", r"x + y", font_size=50).next_to(rows[2], RIGHT, buff=0.3)
        res[1].set_color(GREEN)
        self.go(self.w("signs flip"), Indicate(rows[2][4], color=GOLD), rt=0.45)
        nu.to(self.w("out comes"), "present", FadeIn(res, shift=LEFT * 0.1), rt=0.45, sfx="ok2", gain=0)

        # Plug in one and one and two finally lights up.
        fin = MathTex(r"1 + 1", r"=", r"2", font_size=56).move_to([MX, 2.55, 0])
        fin[2].set_color(GREEN)
        self.go(self.w("Plug in one"), ReplacementTransform(goal[0], fin[0]), FadeOut(goal[2]),
                ReplacementTransform(goal[1], fin[1]), rt=0.45, sfx="key4", gain=0)
        two = on_screen(cal, "2", GREEN, 26)
        nu.to(self.w("two finally"), "cheer", FadeIn(fin[2], scale=1.6), FadeIn(two), *self.unlock_anims(["plus", "two"]),
              rt=0.5, sfx="ok4", gain=0)
        self.go(self.w("lights up"), *self.pulse_keys(["plus", "two"]), rt=0.45, sfx="ok1", gain=0)
        self.clear_out(self.END - 0.45, keep=[floor, cal], rt=0.35)
        self.finish()


# =====================================================================================
def slide_rule(x0, y, L=5.0, top=True, color=CHALK):
    """One log-scale ruler from 1 to 10 (length L): tick at x0 + L*log10(n)."""
    g = VGroup()
    h = 0.42
    bar = Rectangle(width=L + 0.3, height=h, stroke_color=DIM, stroke_width=2, fill_color="#10151A",
                    fill_opacity=1).move_to([x0 + L / 2, y, 0])
    g.add(bar)
    for n in range(1, 11):
        x = x0 + L * np.log10(n)
        tk = Line([x, y - h / 2, 0], [x, y - h / 2 + 0.16, 0]) if top else Line([x, y + h / 2, 0], [x, y + h / 2 - 0.16, 0])
        tk.set_stroke(color, 2)
        lab = Text(str(n), font="Montserrat", font_size=14, color=color)
        lab.move_to([x, y + (0.06 if top else -0.06), 0])
        g.add(tk, lab)
    return g


class S06Algebra(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(4)
        nu = Actor(self, "stand", [-2.6, FY, 0], facing=1, add=False)
        self.open(cone, motes, nu)

        # With plus and minus unlocked, level five brings back the rest of algebra.
        self.go(self.w("With plus and minus"), StrokePulse(cal.k["plus"], color=GREEN, factor=2.6),
                StrokePulse(cal.k["minus"], color=GREEN, factor=2.6), rt=0.6)
        self.tag(self.w("level five"), 5)
        nu.to(self.w("brings back"), "present", rt=0.4)
        self.go(self.w("rest of algebra"), *[StrokePulse(cal.k[n], color=GOLD, factor=2.2) for n in sorted(UNLOCKS[5])],
                rt=0.7)

        # Remember the slide rule trick? Adding logarithms multiplies numbers, and subtracting logarithms divides them.
        L, x0 = 5.0, MX - 2.5
        bot = slide_rule(x0, 0.55, L, top=False)
        topr = slide_rule(x0, 1.05, L, top=True, color=GOLD)
        nu.to(self.w("Remember the slide"), "think", FadeIn(bot, shift=UP * 0.1), FadeIn(topr, shift=DOWN * 0.1), rt=0.6,
              sfx="sel5", gain=0)
        d2 = L * np.log10(2)
        self.go(self.w("Adding logarithms"), topr.animate.shift(RIGHT * d2), rt=0.8, sfx="max6", gain=0)
        x3 = x0 + d2 + L * np.log10(3)
        ptr = Line([x3, 1.55, 0], [x3, 0.1, 0], stroke_color=GREEN, stroke_width=3)
        eq1 = MathTex(r"\ln 2 + \ln 3 = \ln 6", r"\;\Rightarrow\;", r"2 \times 3 = 6", font_size=36).move_to([MX, 2.45, 0])
        eq1[0].set_color(TEAL)
        eq1[2].set_color(GREEN)
        nu.to(self.w("multiplies numbers"), "point", Create(ptr), FadeIn(eq1, shift=DOWN * 0.1), rt=0.5, sfx="sel2",
              gain=0)
        eq2 = MathTex(r"\ln 6 - \ln 3 = \ln 2", r"\;\Rightarrow\;", r"6 \div 3 = 2", font_size=36).move_to([MX, -0.55, 0])
        eq2[0].set_color(TEAL)
        eq2[2].set_color(GREEN)
        self.go(self.w("subtracting logarithms"), FadeIn(eq2, shift=UP * 0.1), Indicate(ptr, color=GREEN), rt=0.5,
                sfx="sel3", gain=0)

        # Apply subtraction to log x and log y, then wrap the result in e to the x. Division locks in with seventeen
        # operators.
        self.go(self.w("Apply subtraction"), FadeOut(VGroup(bot, topr, ptr, eq1, eq2)), rt=0.45)
        d = MathTex(r"x \div y", r"=", r"e^{\,\ln x \,-\, \ln y}", font_size=50).move_to([MX, 2.35, 0])
        d[2].set_color(GOLD)
        self.go(self.w("log x and log y"), FadeIn(d[2][1:], shift=DOWN * 0.1), rt=0.45, sfx="key2", gain=0)
        self.go(self.w("wrap the result"), FadeIn(d[2][0], scale=1.4), FadeIn(d[:2]), rt=0.45, sfx="key4", gain=0)

        def cells(y, color):
            c = VGroup(*[RoundedRectangle(width=0.22, height=0.22, corner_radius=0.04, stroke_color=color, stroke_width=2,
                                          fill_color=color, fill_opacity=0.25) for _ in range(17)])
            c.arrange(RIGHT, buff=0.06).move_to([MX, y, 0])
            cap = tracked("17 SYMBOLS, SHORTEST FORM FOUND", 10, DIM).next_to(c, DOWN, buff=0.08)
            return VGroup(c, cap)

        c1 = cells(1.6, BLUE)
        self.go(self.w("Division locks"), LaggedStart(*[FadeIn(x, scale=0.5) for x in c1[0]], lag_ratio=0.08),
                FadeIn(c1[1]), rt=1.0, sfx="sel7", gain=0)
        self.unlock(self.w("seventeen operators"), ["div"], sfx="ok1")

        # Swap subtraction for addition, and multiplication unlocks in seventeen operators too, bringing powers and
        # square roots right behind it.
        m = MathTex(r"x \times y", r"=", r"e^{\,\ln x \,+\, \ln y}", font_size=50).move_to([MX, 0.65, 0])
        m[2].set_color(GOLD)
        nu.to(self.w("Swap subtraction"), "present", FadeIn(m, shift=DOWN * 0.1), rt=0.45, sfx="key3", gain=0)
        self.go(self.w("for addition"), Indicate(m[2][4], color=GREEN, scale_factor=1.6), rt=0.45)
        c2 = cells(-0.1, BLUE)
        self.go(self.w("multiplication unlocks"), LaggedStart(*[FadeIn(x, scale=0.5) for x in c2[0]], lag_ratio=0.08),
                FadeIn(c2[1]), rt=1.0, sfx="sel7", gain=0)
        self.unlock(self.w("seventeen operators too"), ["times"], sfx="ok1")
        p = MathTex(r"x^{y} = e^{\,y \ln x}", r"\qquad", r"\sqrt{x} = x^{1/2}", font_size=44).move_to([MX, -1.05, 0])
        p.set_color(GOLD)
        self.go(self.w("bringing powers"), FadeIn(p[0], shift=UP * 0.1), rt=0.4, sfx="key2", gain=0)
        self.go(self.w("square roots"), FadeIn(p[2], shift=UP * 0.1), rt=0.4, sfx="key5", gain=0)
        self.unlock(self.w("right behind it"), ["pow", "sqrt", "sqr", "inv", "half", "log", "avg", "hyp"], sfx="ok4")

        # Wait a second.
        rest = [cal.k[n] for n in UNLOCKS[6]]
        nu.to(self.w("Wait a second"), "think", *[StrokePulse(k, color=PINK, factor=2.2) for k in rest], rt=0.5,
              sfx="q4", gain=0)
        self.clear_out(self.END - 0.4, keep=[floor, cal], rt=0.3)
        self.finish()


# =====================================================================================
class S07Complex(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(5)
        nu = Actor(self, "stand", [-2.6, FY, 0], facing=1, add=False)

        # Every button so far stays trapped inside combinations of e.
        O = np.array([MX - 0.2, 0.25, 0])
        U = 1.35
        line_ = NumberLine(x_range=[-2.5, 3.2, 1], length=5.7 * U / 1.0 * 0.62, include_numbers=False,
                           color=DIM, stroke_width=3).move_to(O)
        U = line_.get_unit_size()
        line_.shift(O - line_.n2p(0))
        ticks = VGroup(*[Text(s, font="Montserrat", font_size=16, color=DIM).next_to(line_.n2p(v), DOWN, buff=0.15)
                         for v, s in ((-2, "-2"), (-1, "-1"), (0, "0"), (1, "1"), (2, "2"), (3, "3"))])
        vals = VGroup(*[Dot(line_.n2p(v), radius=0.07, color=c) for v, c in ((1, CHALK), (np.e, GOLD), (2, GREEN),
                                                                            (0, GREEN), (0.5, GREEN), (1.5, GREEN))])
        cap = tracked("EVERYTHING SO FAR: REAL NUMBERS", 12, DIM).next_to(line_, UP, buff=0.5)
        self.go(self.w("Every button so far"), FadeIn(cone), FadeIn(motes), FadeIn(nu.fig, shift=DOWN * 0.25),
                Create(line_), FadeIn(ticks), rt=0.6)
        self.go(self.w("stays trapped"), LaggedStart(*[FadeIn(v, scale=0.5) for v in vals], lag_ratio=0.15), FadeIn(cap),
                rt=0.8, sfx="sel1", gain=0)
        trap = DashedVMobject(SurroundingRectangle(VGroup(line_, ticks, cap), color=GOLD, buff=0.22, corner_radius=0.12),
                              num_dashes=60)
        nu.to(self.w("combinations of e"), "point", Create(trap), rt=0.7)

        # So level six, the final boss. Where could pi and sine x possibly come from?
        self.tag(self.w("So level six"), 6, color=PINK, note="THE FINAL BOSS")
        nu.to(self.w("final boss"), "lean_in", FadeOut(trap), rt=0.45)
        boss = VGroup(T(r"\pi", 60, CHALK), T(r"\sin x", 54, CHALK)).arrange(RIGHT, buff=0.9).move_to([MX + 0.2, 2.5, 0])
        qq = VGroup(*[T("?", 40, PINK).next_to(b, UR, buff=0.02) for b in boss])
        nu.to(self.w("Where could pi"), "think", FadeIn(boss[0], scale=0.8), FadeOut(cap),
              StrokePulse(cal.k["pi"], color=PINK, factor=2.5), rt=0.45, sfx="q2", gain=0)
        self.go(self.w("sine x possibly"), FadeIn(boss[1], scale=0.8), StrokePulse(cal.k["sin"], color=PINK, factor=2.5),
                rt=0.45)
        self.go(self.w("come from"), FadeIn(qq), rt=0.35)

        # Subtract two from one to build minus one and feed it into our logarithm.
        r1 = MathTex(r"1 - 2 = -1", font_size=44).move_to([5.25, 1.45, 0])
        self.go(self.w("Subtract two"), FadeOut(VGroup(boss, qq)), FadeIn(r1, shift=LEFT * 0.1), rt=0.45, sfx="key2",
                gain=0)
        pm1 = Dot(line_.n2p(-1), radius=0.1, color=PINK)
        self.go(self.w("build minus one"), FadeIn(pm1, scale=2), rt=0.35, sfx="drop2", gain=0)
        r2 = MathTex(r"\ln(-1)", r"=", r"\,?", font_size=44).move_to([5.25, 0.65, 0])
        r2[0].set_color(TEAL)
        self.go(self.w("feed it into"), FadeIn(r2, shift=LEFT * 0.1), rt=0.4)

        # On the real line, natural log of minus one doesn't exist.
        dom = Line(line_.n2p(0.04), line_.n2p(3.2), stroke_color=TEAL, stroke_width=8, stroke_opacity=0.6)
        domc = tracked("LN WORKS HERE", 10, TEAL).next_to(dom, UP, buff=0.12)
        self.go(self.w("On the real line"), Create(dom), FadeIn(domc), rt=0.5)
        xm = VGroup(Line(UL * 0.16, DR * 0.16), Line(UR * 0.16, DL * 0.16)).set_stroke(PINK, 5).move_to(pm1).shift(UP * 0.4)
        nu.to(self.w("doesn't exist"), "slump", Create(xm), rt=0.45, sfx="err5", gain=-2)

        # Cross into the complex plane and Euler's identity gives i times pi.
        vax = Line(line_.n2p(0) + DOWN * U * 1.35, line_.n2p(0) + UP * U * 1.35, stroke_color=DIM, stroke_width=3)
        circ = Circle(radius=U, stroke_color=CHALK, stroke_width=2, stroke_opacity=0.5).move_to(line_.n2p(0))
        il = T("i", 30, CHALK).next_to(line_.n2p(0) + UP * U, LEFT, buff=0.12)
        nu.to(self.w("Cross into"), "lean_in", FadeOut(VGroup(xm, domc, dom)), Create(vax), Create(circ), FadeIn(il),
              FadeOut(ticks[0]), FadeOut(ticks[-1]), rt=0.8, sfx="max5", gain=0)
        mv = Dot(line_.n2p(1), radius=0.09, color=GOLD)
        trail = Arc(radius=U, start_angle=0, angle=PI, stroke_color=GOLD, stroke_width=5).move_to(line_.n2p(0), aligned_edge=DOWN)
        trail.shift(line_.n2p(0) - trail.get_arc_center())
        pil = T(r"\pi", 34, GOLD).move_to(line_.n2p(0) + UP * U * 0.45 + RIGHT * 0.25)
        self.snap(self.w("Euler's identity"), mv)
        self.go(self.now, MoveAlongPath(mv, trail), Create(trail), rt=0.85, sfx="max9", gain=0)
        r2b = MathTex(r"\ln(-1)", r"=", r"i\pi", font_size=44).move_to(r2)
        r2b[0].set_color(TEAL)
        r2b[2].set_color(GOLD)
        e1 = MathTex(r"e^{i\pi} = -1", font_size=40, color=GOLD).move_to([5.25, 2.25, 0])
        self.go(self.w("gives i times pi"), FadeIn(pil), FadeIn(e1, shift=DOWN * 0.1), ReplacementTransform(r2, r2b),
                rt=0.5, sfx="ok3", gain=0)

        # Take the square root of minus one to isolate i. Divide out minus i and pi drops straight onto your screen.
        idot = Dot(line_.n2p(0) + UP * U, radius=0.09, color=GREEN)
        r3 = MathTex(r"\sqrt{-1} = i", font_size=44).move_to([5.25, -0.15, 0])
        self.go(self.w("Take the square root"), FadeIn(r3, shift=LEFT * 0.1), rt=0.45, sfx="key3", gain=0)
        self.go(self.w("isolate i"), FadeIn(idot, scale=2), Indicate(il, color=GREEN), rt=0.45)
        r4 = MathTex(r"i\pi \div i", r"=", r"\pi", font_size=44).move_to([5.25, -0.95, 0])
        r4[2].set_color(GREEN)
        self.go(self.w("Divide out"), FadeIn(r4[0], shift=LEFT * 0.1), rt=0.4, sfx="key5", gain=0)
        pis = on_screen(cal, r"3.14159\ldots", GREEN, 22)
        nu.to(self.w("pi drops"), "cheer", FadeIn(r4[1:], scale=1.3), FadeIn(pis), rt=0.45, sfx="ok2", gain=0)
        self.unlock(self.w("onto your screen"), ["pi", "i", "m1", "neg"], sfx="ok4")

        # Once i is unlocked, Euler's formula builds sine and cosine automatically.
        ef = MathTex(r"e^{ix} = \cos x + i \sin x", font_size=40).move_to([MX + 0.4, 2.55, 0])
        ef.set_color(GOLD)
        self.go(self.w("Once i is"), FadeOut(VGroup(r1, r2b, r3, r4, e1, pil, trail)), rt=0.4)
        th = ValueTracker(PI)
        c0 = line_.n2p(0)
        mv.add_updater(lambda d: d.move_to(c0 + U * np.array([np.cos(th.get_value()), np.sin(th.get_value()), 0])))
        proj = always_redraw(lambda: VGroup(
            DashedLine(mv.get_center(), [mv.get_x(), c0[1], 0], stroke_color=TEAL, stroke_width=2.5, dash_length=0.06),
            DashedLine(mv.get_center(), [c0[0], mv.get_y(), 0], stroke_color=GREEN, stroke_width=2.5, dash_length=0.06)))
        self.add(proj)
        self.go(self.w("Euler's formula"), FadeIn(ef, shift=DOWN * 0.1), th.animate.set_value(PI + 1.2), rt=0.8,
                sfx="key2", gain=0)
        rest = sorted(UNLOCKS[6] - {"pi", "i", "m1", "neg"})
        self.go(self.w("builds sine"), th.animate.set_value(PI + 2.6), rt=0.8, rate_func=linear)
        self.go(self.w("and cosine"), *self.unlock_anims(rest), th.animate(rate_func=linear).set_value(PI + 3.6), rt=0.7,
                sfx="ok1", gain=0)
        self.go(self.now, *self.pulse_keys(rest, 2.0), th.animate(rate_func=linear).set_value(PI + 4.4),
                StrokePulse(cal.body, color=GREEN, factor=1.8), rt=0.7, sfx="ok4", gain=0)
        mv.clear_updaters()
        self.remove(proj)
        self.clear_out(self.END - 0.45, keep=[floor, cal], rt=0.35)
        self.finish()


# =====================================================================================
class S08Tree(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(6)
        nu = Actor(self, "stand", [-2.9, FY, 0], facing=1, add=False)
        self.go(self.START + 0.05, FadeIn(cone), FadeIn(motes), rt=0.3)

        # Zoom out and look at what happened.
        self.go(self.w("Zoom out"), StrokePulse(cal.body, color=GREEN, factor=1.8), rt=0.5, sfx="min6", gain=0)
        nu.appear(self.w("look at what"), rt=0.35)

        # Every scientific formula, from multiplication to sine x, has collapsed into a uniform binary tree made of
        # one repeating node, just like silicon chips built from NAND gates.
        nodes, edges, leaves = binary_tree([MX + 0.5, -1.55, 0], 4, 2.3, 0.95, leaf_labels=["1", "x", "1", "y"], s=0.44,
                                           size=24)
        self.go(self.w("Every scientific"), LaggedStart(*[Create(e) for e in edges], lag_ratio=0.01),
                LaggedStart(*[FadeIn(n, scale=0.5) for n in nodes], lag_ratio=0.01), rt=1.6, sfx="max5", gain=0)
        self.go(self.w("from multiplication"), LaggedStart(*[FadeIn(l) for l in leaves], lag_ratio=0.02), rt=0.8,
                sfx="sel7", gain=-2)
        gram = MathTex(r"S \;\to\; 1 \;\mid\; x \;\mid\; \mathrm{eml}(S,\,S)", font_size=36).move_to([MX + 0.5, 3.45, 0])
        self.go(self.w("collapsed into"), FadeIn(gram, shift=DOWN * 0.1), rt=0.45)
        nu.to(self.w("binary tree"), "present", Indicate(gram, color=BLUE, scale_factor=1.06), rt=0.6)
        self.go(self.w("one repeating node"), *[StrokePulse(n, color=BLUE, factor=2.0) for n in nodes], rt=0.6,
                sfx="key3", gain=0)
        chip = VGroup(*[nand_gate(ORIGIN, s=0.3, color=DIM, width=2) for _ in range(6)]).arrange_in_grid(2, 3, buff=0.18)
        chipbox = SurroundingRectangle(chip, color="#4A5560", buff=0.14, corner_radius=0.08)
        chipg = VGroup(chipbox, chip, tracked("CHIP: NAND ONLY", 9, DIM).next_to(chipbox, DOWN, buff=0.08))
        chipg.move_to([5.75, -1.55, 0])
        nu.to(self.w("just like silicon"), "point", FadeIn(chipg, shift=LEFT * 0.1), rt=0.5, sfx="sel2", gain=0)

        # And because every EML node is smooth and differentiable, an AI optimizer can tune weights along a single
        # fixed tree and snap onto hidden physics equations straight from data.
        tree = VGroup(edges, nodes, leaves)
        self.go(self.w("And because every"), FadeOut(chipg), tree.animate.scale(0.62).move_to([-0.55, 0.65, 0]),
                gram.animate.move_to([-0.55, 3.45, 0]).scale(0.8), rt=0.8, sfx="min8", gain=0)
        nu.to(self.now, "stand", rt=0.3)
        ax = Axes(x_range=[0.2, 4.2, 1], y_range=[-1.8, 1.6, 1], x_length=3.6, y_length=2.8,
                  axis_config=dict(color=DIM, stroke_width=2, include_ticks=False)).move_to([4.6, 0.75, 0])
        rng = np.random.default_rng(3)
        xs = np.linspace(0.3, 4.1, 16)
        pts = VGroup(*[Dot(ax.c2p(x, np.log(x) + rng.normal(0, 0.05)), radius=0.05, color=CHALK) for x in xs])
        self.go(self.w("smooth and differentiable"), Create(ax), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.05),
                rt=0.8, sfx="sel5", gain=0)
        k = ValueTracker(0)

        def guess(x):
            a = k.get_value()
            return (1 - a) * (0.6 * np.sin(1.7 * x) - 0.2) + a * np.log(x)

        curve = always_redraw(lambda: ax.plot(guess, x_range=[0.25, 4.15], color=interpolate_color(
            ManimColor(PINK), ManimColor(GREEN), k.get_value()), stroke_width=4))
        wl = VGroup(*[Text("w", font="Montserrat", font_size=12, color=GOLD).move_to(n.get_center() + UR * 0.13)
                      for n in nodes[:7]])
        self.go(self.w("AI optimizer"), FadeIn(curve), FadeIn(wl), rt=0.5)
        self.go(self.w("tune weights"), k.animate.set_value(0.75), *[Indicate(w_, color=GOLD) for w_ in wl], rt=1.6,
                rate_func=there_and_back_with_pause, sfx="max6", gain=-2)
        self.go(self.now, k.animate.set_value(0.6), rt=0.5)
        lab = T(r"\ln x", 40, GREEN).move_to(ax.c2p(3.4, 1.55))
        nu.to(self.w("snap onto"), "cheer", k.animate.set_value(1.0), rt=0.45, sfx="ok2", gain=0)
        self.go(self.now, FadeIn(lab, scale=1.3), rt=0.35)
        cap = tracked("PAPER'S TESTS: EXACT FORMULAS RECOVERED FROM DATA, TREES UP TO DEPTH 4", 10, DIM)
        cap.move_to([2.6, -1.45, 0])
        self.go(self.w("straight from data"), FadeIn(cap), rt=0.45)
        self.clear_out(self.END - 0.45, keep=[floor, cal], rt=0.35)
        self.finish()


# =====================================================================================
class S09Catch(Op):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        cal = self.dock_at(6)
        nu = Actor(self, "stand", [-2.6, FY, 0], facing=1, add=False)
        self.open(cone, motes, nu)

        # Still, there is an honest catch.
        ttl = tracked("THE HONEST CATCH", 15, GOLD).move_to(TAG_AT + RIGHT * 0.5)
        nu.to(self.w("honest catch"), "shrug", FadeIn(ttl, shift=DOWN * 0.1), rt=0.45, sfx="q1", gain=0)

        # Standard floats trap log of zero, Lean four assigns log of zero to zero, and negative inputs jump across
        # complex branch cuts unless standardized.
        def row(tag, tex, color, y, note=None):
            t_ = tracked(tag, 12, DIM)
            m = MathTex(tex, font_size=36, color=color)
            g = VGroup(t_, m).arrange(RIGHT, buff=0.35)
            g.move_to([MX + 0.3, y, 0]).align_to([-2.4, 0, 0], LEFT)
            if note:
                n = tracked(note, 9, DIM).next_to(g, DOWN, buff=0.1).align_to(g, LEFT)
                g.add(n)
            return g

        a = row("PYTHON", r"\texttt{math.log(0)} \to \text{error}", PINK, 2.35, "C AND NUMPY RETURN -INFINITY, WHICH EML NEEDS")
        b = row("LEAN 4", r"\texttt{Complex.log 0} = 0", GOLD, 1.25)
        self.go(self.w("Standard floats"), FadeIn(a[:2], shift=RIGHT * 0.1), rt=0.45, sfx="err5", gain=-3)
        self.go(self.w("trap log of zero"), FadeIn(a[2]), rt=0.4)
        nu.to(self.w("Lean four"), "point", FadeIn(b, shift=RIGHT * 0.1), rt=0.45, sfx="sel3", gain=0)
        self.go(self.w("zero to zero"), Indicate(b[1], color=GOLD, scale_factor=1.08), rt=0.6)
        P = np.array([MX + 1.6, -0.6, 0])
        hx = Line(P + LEFT * 1.6, P + RIGHT * 1.6, stroke_color=DIM, stroke_width=2)
        vx = Line(P + DOWN * 0.95, P + UP * 0.95, stroke_color=DIM, stroke_width=2)
        cut = VMobject(stroke_color=PINK, stroke_width=4)
        zz = [P + LEFT * 1.6 + RIGHT * 1.6 * i / 10 + UP * (0.06 if i % 2 else -0.06) for i in range(11)]
        cut.set_points_as_corners(zz)
        cutl = tracked("BRANCH CUT", 9, PINK).next_to(cut, DOWN, buff=0.12).shift(LEFT * 0.5)
        up, dn = Dot(P + LEFT * 0.9 + UP * 0.35, radius=0.08, color=GOLD), Dot(P + LEFT * 0.9 + DOWN * 0.35, radius=0.08,
                                                                              color=GOLD)
        jl = MathTex(r"\pm i\pi", font_size=30, color=GOLD).next_to(up, LEFT, buff=0.15)
        self.go(self.w("negative inputs"), Create(hx), Create(vx), rt=0.4)
        self.go(self.w("jump across"), FadeIn(up), rt=0.25)
        self.go(self.now, Transform(up, dn), rt=0.35, sfx="glitch3", gain=0)
        self.go(self.w("branch cuts"), Create(cut), FadeIn(cutl), FadeIn(jl), rt=0.45)
        nu.to(self.w("unless standardized"), "stand", rt=0.4)

        # Even wilder, in the same 2026 paper, Odrzywołek spotted a three-input cousin that might need no constant
        # button at all.
        self.go(self.w("Even wilder"), FadeOut(VGroup(ttl, a, b, hx, vx, cut, cutl, up, jl)), rt=0.45)
        paper = VGroup(RoundedRectangle(width=1.5, height=1.9, corner_radius=0.06, stroke_color=DIM, stroke_width=2,
                                        fill_color="#14181D", fill_opacity=1),
                       tracked("ARXIV", 9, DIM), Text("2603.21852", font="Montserrat", font_size=13, color=CHALK))
        paper[1].move_to(paper[0].get_top() + DOWN * 0.3)
        paper[2].next_to(paper[1], DOWN, buff=0.12)
        for i in range(4):
            paper.add(Line(LEFT * 0.5, RIGHT * 0.5, stroke_color="#3A434C", stroke_width=2).move_to(
                paper[0].get_center() + DOWN * (0.05 + 0.22 * i)))
        paper.move_to([-1.6, 1.15, 0])
        self.go(self.w("in the same"), FadeIn(paper, shift=UP * 0.15), rt=0.45, sfx="sel5", gain=0)
        nu.to(self.w("spotted"), "point", StrokePulse(paper[0], color=CHALK, factor=2.0), Indicate(paper[2], color=GOLD), rt=0.45)
        tg = VGroup(RoundedRectangle(width=3.3, height=1.35, corner_radius=0.18, stroke_color=BLUE, stroke_width=4,
                                     fill_color=KEY_FILL, fill_opacity=1))
        for i, c in enumerate((GOLD, CHALK, TEAL)):
            tg.add(RoundedRectangle(width=0.55, height=0.32, corner_radius=0.07, stroke_color=c, stroke_width=2.5,
                                    fill_color=BG, fill_opacity=1).move_to(tg[0].get_top() + RIGHT * (i - 1) * 1.0))
        tf = MathTex(r"T(x,y,z) = \frac{e^{x}}{\ln x}\cdot\frac{\ln z}{e^{y}}", font_size=34)
        tf.scale_to_fit_width(2.8)
        tf.move_to(tg[0].get_center() + DOWN * 0.08)
        tg.add(tf)
        tg.move_to([2.6, 1.35, 0])
        nu.to(self.w("three-input"), "present", FadeIn(tg, scale=0.9), rt=0.5, sfx="max8", gain=0)
        tx = MathTex(r"T(x,x,x) = 1", font_size=34, color=GREEN).next_to(tg, DOWN, buff=0.35)
        one = key("1", 0.7, 0.6, color=CHALK, size=34, width=3, r=0.1).next_to(tx, RIGHT, buff=0.6)
        so = strike(one, PINK, 4)
        st = tracked("A CANDIDATE, NOT YET PROVEN", 10, DIM).next_to(VGroup(tx, one), DOWN, buff=0.3)
        self.go(self.w("might need"), FadeIn(tx), FadeIn(one), rt=0.4)
        self.go(self.w("constant button"), Create(so), FadeIn(st), rt=0.45, sfx="sel1", gain=0)

        # What formula do you think sits inside a one-button calculator? Share your guess below.
        body = RoundedRectangle(width=2.3, height=3.0, corner_radius=0.22, stroke_color="#5B6670", stroke_width=3,
                                fill_color="#0B0E13", fill_opacity=1)
        scr = RoundedRectangle(width=1.8, height=0.6, corner_radius=0.08, stroke_color="#3A434C", stroke_width=2,
                               fill_color="#121A20", fill_opacity=1).move_to(body.get_top() + DOWN * 0.55)
        qk = key("?", 1.4, 1.2, color=BLUE, size=64, width=5, r=0.2).move_to(body.get_center() + DOWN * 0.45)
        onec = VGroup(body, scr, qk).move_to([MX + 0.9, 0.55, 0])
        self.go(self.w("What formula"), FadeOut(VGroup(paper, tg, tx, one, so, st)), rt=0.4)
        nu.to(self.w("do you think"), "think", FadeIn(onec, scale=0.9), rt=0.5, sfx="q3", gain=0)
        self.go(self.w("one-button"), StrokePulse(qk.body, color=BLUE, factor=2.4), pulse(qk, 1.1), rt=0.6, sfx="key3",
                gain=0)
        bub = VGroup(RoundedRectangle(width=1.3, height=0.8, corner_radius=0.2, stroke_color=CHALK, stroke_width=3),
                     Polygon([-0.15, -0.4, 0], [0.12, -0.4, 0], [-0.25, -0.7, 0], stroke_color=CHALK, stroke_width=3))
        dots = VGroup(*[Dot(radius=0.06, color=CHALK) for _ in range(3)]).arrange(RIGHT, buff=0.16).move_to(bub[0])
        bub.add(dots)
        bub.move_to([5.7, 2.0, 0])
        arr = Arrow([5.7, 1.3, 0], [5.7, -1.4, 0], buff=0, stroke_width=5, color=GOLD, tip_length=0.25)
        nu.to(self.w("Share your guess"), "present", FadeIn(bub, scale=0.8), GrowArrow(arr), rt=0.6, sfx="sel4", gain=0)
        # end tail: the ? key keeps breathing, the dots blink
        t = self.now + 0.6
        i = 0
        while t < self.END - 1.0:
            self.go(t, pulse(qk, 1.06), dots[i % 3].animate.set_opacity(0.3), dots[(i + 2) % 3].animate.set_opacity(1),
                    rt=0.9)
            t += 1.2
            i += 1
        self.finish()
