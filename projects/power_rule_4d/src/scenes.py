"""Why the integral of x^n divides by n+1: the owner's recording of YouTube Studio's script (voice "Dan").

Nine narration-locked chapters (src/chapter.py). Dark reference style with the host Nu. The 2D, 3D and 4D shapes are
drawn with a hand-rolled projection (src/geo.py) so every piece is exact: piece k = {x_k is the biggest coordinate}.

    RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/p480
"""
from manim import *
import numpy as np

from film import *
from actors import Actor
from kit import tracked, stage_floor, light_cone, dust
from geo import (View, T4, CYAN, AMBER, GREEN, VIOLET, ROSE, YEL, PIECE, PIECE3, glow_line, verts, edges, cube3,
                 pyramid3, slice3, rot_axis, facet_squares, solid, stack, solid_pyr3, solid_box3)

FY = FLOOR_Y                      # -2.2
YAW4, PITCH4 = 0.25, 0.45         # 4D camera: all four base cells (green, violet, rose, amber) in sight
NUX = -5.45                       # Nu's spot on the floor
MX = 1.3                          # centre of the main stage
CHIP_Y = 3.47
ANTON = "Anton"


def stage(cone_x=MX, spread=5.6, strength=0.06, seed=4):
    floor = stage_floor(FY)
    cone = light_cone(top=np.array([cone_x, 4.3, 0]), floor_y=FY, spread=spread, strength=strength)
    motes = dust(40, seed=seed, box=(-3.8, 7, -2, 3.6))
    return floor, cone, motes


def M(tex, size=44, color=CHALK):
    return MathTex(tex, font_size=size, color=color)


def rule_tex(num, den, size=44, lhs=r"\int_0^t x^{%s}\,dx", n=None, den_color=AMBER):
    """\\int_0^t x^n dx = t^num / den with the denominator coloured (it is the last glyphs)."""
    m = MathTex((lhs % n if n is not None else lhs) + r"=\frac{t^{%s}}{%s}" % (num, den), font_size=size, color=CHALK)
    k = len(MathTex(den).submobjects[0])
    m[0][-k:].set_color(den_color)
    return m


def chips(lit):
    """Level strip at the top: 2D 3D 4D nD, the current one lit."""
    names = ["2D", "3D", "4D", "nD"]
    g = VGroup()
    for i, s in enumerate(names):
        c = AMBER if i == lit else (CHALK if i < lit else DIM)
        t = tracked(s, 13, c)
        g.add(t)
    g.arrange(RIGHT, buff=0.55).move_to([MX, CHIP_Y, 0])
    dots = VGroup(*[Dot(radius=0.025, color=DIM).move_to((a.get_right() + b.get_left()) / 2) for a, b in zip(g, g[1:])])
    if 0 <= lit < 4:
        u = Line(g[lit].get_corner(DL) + DOWN * 0.08, g[lit].get_corner(DR) + DOWN * 0.08, stroke_color=AMBER,
                 stroke_width=3)
        return VGroup(g, dots, u)
    return VGroup(g, dots)


def badge(s, color=AMBER, size=13):
    t = tracked(s, size, color)
    box = RoundedRectangle(width=t.width + 0.36, height=t.height + 0.24, corner_radius=0.08, stroke_color=color,
                           stroke_width=2, fill_color=BG, fill_opacity=0.85)
    return VGroup(box, t.move_to(box))


class Rig:
    """A drifting camera for the 3D/4D shapes. All builders re-read the trackers every frame."""

    def __init__(self, scene, c, size, yaw=-0.62, pitch=0.40, sway=0.07, period=22.0):
        self.s = scene
        self.cx, self.cy = ValueTracker(c[0]), ValueTracker(c[1])
        self.k = ValueTracker(1.0)
        self.size, self.yaw0, self.pitch0, self.sway, self.period = size, yaw, pitch, sway, period
        self.pt_ = ValueTracker(pitch)
        self.yw = ValueTracker(0.0)
        self.ex = ValueTracker(0.0)
        scene.add(self.cx, self.cy, self.k, self.pt_, self.yw, self.ex)

    def yaw(self):
        return self.yaw0 + self.yw.get_value() + self.sway * np.sin(TAU * self.s.clk.get_value() / self.period)

    def view(self):
        return View([self.cx.get_value(), self.cy.get_value(), 0], self.size * self.k.get_value(), self.yaw(),
                    self.pt_.get_value())

    def t4(self):
        return T4(self.view())

    # ---- 4D
    def explode_dir(self, t, k, amt=0.55):
        amt = amt * min(1.0, self.size * self.k.get_value())          # small icons burst apart less
        base = np.mean([t.pt(v) for v in verts(4) if v[k] == 1], axis=0)
        c = t.pt(np.full(4, 0.5))
        d = base - c
        n = np.linalg.norm(d)
        return d / n * amt if n > 1e-6 else ORIGIN

    def wire4(self, color=CYAN, w=2.6, op=1.0):
        return always_redraw(lambda: self.t4().wire(color, w, op))

    def piece4(self, k, color, op=0.95, w=2.4, extra=None, opt=None):
        """Solid hyper-pyramid k (hull of the tip and its base cell)."""
        def b():
            t = self.t4()
            off = self.explode_dir(t, k) * self.ex.get_value()
            if extra is not None:
                off = off + extra()
            o = op * (opt.get_value() if opt is not None else 1.0)
            return t.solid_piece(k, color, op=o, w=w, off=off)
        return always_redraw(b)

    def cell4(self, k, color, op=0.95, w=2.4):
        return always_redraw(lambda: self.t4().solid_cell(k, color, op=op, w=w))

    def asm4(self, ks=(0, 1, 2, 3), ops=None, wire_op=0.8, w=2.4):
        """The carved tesseract, clean: rays to the shared tip, the solid base cells, the cyan outline on top.
        R.ex pulls the pieces apart."""
        def b():
            t = self.t4()
            e = self.ex.get_value()
            offs = [self.explode_dir(t, k) * e for k in range(4)] if e > 1e-4 else None
            return t.assembled(ks, op=0.95, w=w, wire_op=wire_op, offs=offs,
                               cell_ops=[o.get_value() for o in ops] if ops else None)
        return always_redraw(b)

    def at4(self, v):
        return self.t4().pt(np.asarray(v, float))

    def travel(self, k, a, pos, ps, spin, lift=None, pop=None):
        """Piece k flying between a parade spot (a = 0: its own small view at `pos`, reshaped into the w-piece
        so all four look identical) and its slot in the tesseract (a = 1)."""
        def b():
            av = a.get_value()
            yw0 = self.yaw0 + spin.get_value()
            pz = ps * (pop.get_value() if pop is not None else 1.0)
            v0 = View(ORIGIN, pz, yw0, 0.45)
            t0 = T4(v0)
            cen = np.mean([v0(q) for q in t0.piece_pts(k, 0.0)], axis=0)
            c0 = np.array(pos, float) - cen + (UP * lift.get_value() if lift is not None else ORIGIN)
            v1 = self.view()
            e = smooth(av)
            v = View(c0 * (1 - e) + v1.c * e, pz * (1 - e) + v1.size * e, yw0 * (1 - e) + v1.yaw * e,
                     0.45 * (1 - e) + v1.pitch * e)
            return T4(v).solid_piece(k, PIECE[k], op=0.96, w=2.4, morph=e)
        return always_redraw(b)

    # ---- 3D (unit cube [0,1]^3, centred on the rig centre)
    def view3(self):
        v = self.view()
        v.c = v.c - (v(np.full(3, 0.5)) - v.c)
        return v

    def at3(self, p):
        return self.view3()(np.asarray(p, float))


class Pw(Film):
    """Film + the drift clock, level chips and the chapter opening."""

    def setup(self):
        super().setup()
        self.clk = ValueTracker(self.START)
        self.clk.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(self.clk)

    def open(self, cone, motes, nu=None, extra=(), rt=0.2):
        anims = [FadeIn(cone), FadeIn(motes), *extra]
        if nu is not None:
            self.remove(nu.fig)
            anims.append(FadeIn(nu.fig, shift=DOWN * 0.25))
        self.go(self.START + 0.02, *anims, rt=rt)

    def level(self, lit, t=None):
        c = chips(lit)
        if t is None:
            self.add(c)
        else:
            self.go(t, FadeIn(c, shift=DOWN * 0.1), rt=0.35, sfx="sel3", gain=0)
        return c

    def keep_dock(self):
        self.anchor = dock_icon()
        self.add(self.anchor)
        return self.anchor


# =====================================================================================
class S01Hook(Pw):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX, strength=0.05)
        self.add(floor, cone, motes)
        R = Rig(self, [3.45, -0.1], 1.02, yaw=YAW4, pitch=PITCH4, sway=0.06)
        W = self.w

        # Four identical 4D hyper-pyramids lock together to build a single tesseract.
        PX = [-4.5, -1.5, 1.5, 4.5]
        PY = -0.7
        A = [ValueTracker(0.0) for _ in range(4)]          # 0 parade spot, 1 slot in the tesseract
        LIFT = [ValueTracker(6.5) for _ in range(4)]       # drop in from above
        POP = [ValueTracker(1.0) for _ in range(4)]
        spin = ValueTracker(-0.5)
        self.add(*A, *LIFT, *POP, spin)
        spin.add_updater(lambda m, dt: m.increment_value(0.55 * dt))
        trav = [R.travel(k, A[k], [PX[i], PY, 0], 0.62, spin, lift=LIFT[k], pop=POP[k])
                for i, k in enumerate((3, 0, 1, 2))]
        order = (3, 0, 1, 2)
        self.add(*trav)
        for i in range(4):
            self.sfx(0.12 + 0.105 * i, "drop%d" % (i + 1), -5)
        self.go(0.0, LaggedStart(*[LIFT[k].animate(rate_func=rate_functions.ease_out_bounce).set_value(0.0)
                                   for k in order], lag_ratio=0.3), rt=0.56)
        eqs = VGroup(*[Text("=", font=ANTON, font_size=96, color=YEL).move_to([(PX[i] + PX[i + 1]) / 2, PY, 0])
                       for i in range(3)])
        self.go(W("identical"), LaggedStart(*[FadeIn(e, scale=1.8) for e in eqs], lag_ratio=0.25), rt=0.5,
                sfx="sel3", gain=-2)
        l1 = Text("4 PIECES", font=ANTON, font_size=120, color=WHITE)
        l2 = VGroup(Text("=", font=ANTON, font_size=150, color=YEL), Text("1/4", font=ANTON, font_size=165, color=YEL))
        l2.arrange(RIGHT, buff=0.35)
        head = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.25).scale_to_fit_width(5.0)
        head.to_corner(UL, buff=0.6).shift(DOWN * 0.35)
        l1c = l1.copy().move_to([0, 2.45, 0])
        self.go(W("4D"), FadeIn(l1c, scale=2.2), rt=0.3, sfx="thud1", gain=-3)
        self.go(W("hyper-pyramids"), *[POP[k].animate(rate_func=there_and_back).set_value(1.18) for k in order], rt=0.45,
                sfx="tick1", gain=-2)

        # lock together
        self.go(W("lock"), FadeOut(eqs), Transform(l1c, l1),
                LaggedStart(*[A[k].animate(rate_func=rate_functions.ease_in_cubic).set_value(1.0) for k in order],
                            lag_ratio=0.12), rt=0.6, sfx="whoosh1", gain=-4)
        asm = R.asm4()
        flash = Circle(radius=0.2, stroke_width=0, fill_color=WHITE, fill_opacity=0.9).move_to(R.at4(np.full(4, 0.5)))
        self.remove(*trav)
        self.add(asm)
        self.sfx(self.now + 0.1, "ok2", -2)
        self.go(self.now, FadeOut(flash, scale=9), R.k.animate(rate_func=there_and_back).set_value(1.09),
                FadeIn(l2, shift=RIGHT * 0.3), rt=0.4, sfx="drop2", gain=0)

        def ring_b():
            q = R.at4(np.zeros(4))
            r = DashedVMobject(Circle(radius=0.34, stroke_color=YEL, stroke_width=5), num_dashes=14).move_to(q)
            r.rotate(self.clk.get_value() * 0.8)
            return VGroup(r.copy().set_stroke(width=14, opacity=0.18), r, Dot(q, radius=0.06, color=YEL))
        ring = always_redraw(ring_b)
        cap = tracked("TESSERACT · A CUBE IN 4D", 12, CYAN).move_to([3.45, -3.3, 0])
        self.go(W("single tesseract"), FadeIn(ring), FadeIn(cap, shift=UP * 0.1), R.yw.animate.set_value(-0.6), rt=1.4,
                rate_func=rate_functions.ease_in_out_sine, sfx="rise1", gain=-4)

        # That exact 4D geometry is why the integral of x to the n always divides by n plus one.
        nu = Actor(self, "walk_a", [-7.6, FY, 0], facing=1, add=False)
        self.go(W("That exact"), FadeOut(head[0]), FadeOut(l1c), FadeOut(l2), FadeOut(cap), FadeOut(ring),
                R.cx.animate.set_value(3.3), R.cy.animate.set_value(0.2), R.yw.animate.set_value(0.0), rt=0.6)
        self.add(nu.fig)
        nu.jump(self.now, [NUX, FY, 0], h=1.1, rt=0.55, pose="stand", sfx="thud1", gain=-6)
        rule = rule_tex("n+1", "n+1", 60, n="n").move_to([-2.75, 1.95, 0])
        link = always_redraw(lambda: CurvedArrow(R.at4(np.full(4, 0.5)) + LEFT * 1.3 + UP * 0.9,
                                                 rule.get_right() + RIGHT * 0.25 + DOWN * 0.1, angle=0.6,
                                                 color=AMBER, stroke_width=3, tip_length=0.16))
        nu.to(W("is why"), "point", Write(rule[0][:7]), Create(link), rt=0.75, sfx="sel5", gain=0)
        self.go(W("always divides"), Write(rule[0][7:]), FadeOut(link), rt=0.6)
        den = rule[0][-3:]
        uline = Line(den.get_corner(DL) + DOWN * 0.1, den.get_corner(DR) + DOWN * 0.1, stroke_color=AMBER, stroke_width=5)
        burst = Circle(radius=0.3, stroke_color=AMBER, stroke_width=5).move_to(den)
        nu.to(W("by n plus one"), "cheer", Create(uline), Indicate(den, color=AMBER, scale_factor=1.35),
              FadeOut(burst, scale=3.5), rt=0.6, sfx="ok1", gain=-2)

        # Textbooks treat that denominator like a memorized rule, hiding the fact that you're actually slicing
        # higher-dimensional cubes into equal pieces.
        bk = book([-2.75, 0.2, 0], scale=1.1, title="textbook")
        bk.shift(UP * 5.5)
        nu.to(W("Textbooks"), "shock", bk.animate(rate_func=rate_functions.ease_out_bounce).shift(DOWN * 5.5), rt=0.6,
              sfx="thud1", gain=-3)
        stamp = VGroup(RoundedRectangle(width=2.3, height=0.55, corner_radius=0.06, stroke_color=PINK, stroke_width=4),
                       tracked("MEMORIZE IT", 14, PINK))
        stamp[1].move_to(stamp[0])
        stamp.rotate(0.14).move_to(bk.get_center() + DOWN * 0.05)
        nu.to(W("memorized rule"), "shrug", FadeIn(stamp, scale=2.4), rt=0.25, sfx="thud1", gain=-2)
        self.go(self.now, Wiggle(VGroup(bk, stamp), scale_value=1.06, rotation_angle=0.05 * TAU, n_wiggles=4), rt=0.45)
        cover = VGroup(bk, stamp)
        self.go(W("hiding the fact"), cover.animate.scale(0.62).move_to(den.get_center() + DOWN * 0.05).rotate(-0.08),
                rt=0.45, sfx="swish1", gain=-3)
        nu.to(self.now, "think", rt=0.3)

        # slicing: a blade crosses the tesseract, the book is knocked away, the pieces split apart
        cen = R.at4(np.full(4, 0.5))
        blade = Line(cen + UL * 2.3, cen + UL * 2.3 + RIGHT * 0.01, stroke_color=WHITE, stroke_width=6)
        self.add(blade)
        self.go(W("slicing"), blade.animate.put_start_and_end_on(cen + UL * 2.3, cen + DR * 2.3),
                cover.animate.shift(LEFT * 9 + UP * 2.5).rotate(1.6), rt=0.4, sfx="swish2", gain=-1)
        PX2 = [-1.9, 0.5, 2.9, 5.3]
        PY2 = -1.05
        A2 = [ValueTracker(1.0) for _ in range(4)]
        self.add(*A2)
        trav2 = [R.travel(k, A2[k], [PX2[i], PY2, 0], 0.5, spin) for i, k in enumerate(order)]
        self.remove(asm)
        self.add(*trav2)
        nu.to(W("higher-dimensional"), "point", FadeOut(blade),
              *[A2[k].animate(rate_func=rate_functions.ease_out_cubic).set_value(0.0) for k in order], rt=0.8,
              sfx="whoosh1", gain=-3)
        eqs2 = VGroup(*[Text("=", font=ANTON, font_size=80, color=YEL).move_to([(PX2[i] + PX2[i + 1]) / 2, PY2, 0])
                        for i in range(3)])
        lab = tracked("4 EQUAL PIECES", 14, CHALK).move_to([1.7, -2.75, 0])
        self.go(W("equal pieces"), LaggedStart(*[FadeIn(e, scale=1.8) for e in eqs2], lag_ratio=0.2), FadeIn(lab),
                rt=0.5, sfx="sel4", gain=-2)
        nu.to(self.now, "cheer", rt=0.3)

        # If every power fits this pattern, what happens when the shape collapses at one over x?
        self.go(W("If every"), FadeOut(eqs2), FadeOut(lab), *[A2[k].animate.set_value(1.0) for k in order], rt=0.35,
                rate_func=rate_functions.ease_in_cubic, sfx="whoosh1", gain=-4)
        self.remove(*trav2)
        self.add(asm)
        self.sfx(self.now, "drop3", -3)
        row = VGroup(*[M(t_, 46, c) for t_, c in ((r"x\to 2", GREEN), (r"x^2\to 3", VIOLET), (r"x^3\to 4", AMBER))])
        row.arrange(RIGHT, buff=0.5).move_to([-2.75, 0.5, 0])
        for r_, w_ in zip(row, ("power", "fits", "pattern")):
            self.go(W(w_), FadeIn(r_, scale=1.6), rt=0.3, sfx="tick1", gain=-2)
        nu.to(self.now, "present", rt=0.3)
        nu.to(W("what happens"), "lean_in", Wiggle(asm, scale_value=1.0, rotation_angle=0.01 * TAU, n_wiggles=6),
              rt=0.9)
        shock = Circle(radius=0.25, stroke_color=PINK, stroke_width=6).move_to(R.at4(np.full(4, 0.5)))
        nu.to(W("collapses"), "shock", R.k.animate(rate_func=rate_functions.ease_in_quad).set_value(0.02), rt=0.5,
              sfx="glitch3", gain=0)
        self.go(self.now, FadeOut(shock, scale=7), den.animate.set_color(PINK), rt=0.25)
        q = VGroup(M(r"\frac{1}{x}", 72, PINK), Text("?", font=ANTON, font_size=100, color=PINK)).arrange(RIGHT, buff=0.2)
        q.move_to([3.3, 0.25, 0])
        self.go(W("one over x"), FadeIn(q, scale=2.0), rt=0.3, sfx="q1", gain=0)
        self.go(self.now, Wiggle(q, scale_value=1.12, n_wiggles=5), rt=0.5)
        self.remove(asm)
        self.clear_out(self.END - 0.24, keep=[floor], rt=0.22)
        self.finish()


# =====================================================================================
class S02Square(Pw):
    def construct(self):
        floor, cone, motes = stage()
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        ch = chips(0)
        self.open(cone, motes, nu, extra=[FadeIn(ch)])
        O = np.array([-1.05, -1.55, 0])
        U = 3.45

        def P(x, y):
            return O + U * np.array([x, y, 0])
        ax = VGroup(Arrow(P(0, 0), P(1.18, 0), buff=0, stroke_width=3, color=DIM, tip_length=0.18),
                    Arrow(P(0, 0), P(0, 1.18), buff=0, stroke_width=3, color=DIM, tip_length=0.18))
        axl = VGroup(M("x", 30, DIM).next_to(ax[0].get_end(), DOWN, buff=0.12),
                     M("y", 30, DIM).next_to(ax[1].get_end(), LEFT, buff=0.12),
                     M("0", 28, DIM).next_to(P(0, 0), DL, buff=0.08))

        # Start in two dimensions with the integral of x.
        self.go(self.w("Start in two"), Create(ax), FadeIn(axl), rt=0.55, sfx="sel5", gain=0)
        nu.to(self.w("dimensions"), "point", Indicate(ch[0][0], color=AMBER, scale_factor=1.6), rt=0.45)
        diag = Line(P(0, 0), P(1.08, 1.08), stroke_color=CHALK, stroke_width=3.5)
        dl = M("y=x", 34, CHALK).next_to(P(1.08, 1.08), RIGHT, buff=0.12)
        goal = M(r"\int_0^t x\,dx", 44, CHALK).move_to([5.0, 2.35, 0])
        self.go(self.w("integral of x"), Create(diag), FadeIn(dl), FadeIn(goal, shift=DOWN * 0.1), rt=0.6)

        # Stacking thin vertical strips from zero to t builds a right triangle of base t and height t.
        N = 14
        strips = VGroup(*[Polygon(P(i / N, 0), P((i + 1) / N, 0), P((i + 1) / N, (i + 0.5) / N), P(i / N, (i + 0.5) / N),
                                  stroke_color=AMBER, stroke_width=1.5, fill_color=AMBER, fill_opacity=0.45)
                          for i in range(N)])
        tl = M("t", 34, CHALK).next_to(P(1, 0), DOWN, buff=0.15)
        nu.to(self.w("Stacking thin"), "point", rt=0.35)
        self.go(self.w("vertical strips"), LaggedStart(*[GrowFromEdge(s, DOWN) for s in strips], lag_ratio=0.18),
                FadeIn(tl), rt=1.6)
        for i in range(0, N, 3):
            self.sfx(self.w("vertical strips") + 1.6 * i / N, "tick1", -6)
        tri = Polygon(P(0, 0), P(1, 0), P(1, 1), stroke_color=AMBER, stroke_width=4, fill_color=AMBER, fill_opacity=0.5)
        self.go(self.w("right triangle"), ReplacementTransform(strips, tri), rt=0.55, sfx="ok1", gain=-2)
        bl = Brace(Line(P(0, 0), P(1, 0)), DOWN, buff=0.38, color=DIM)
        blt = M("t", 32, AMBER).next_to(bl, DOWN, buff=0.08)
        self.go(self.w("base t"), FadeOut(tl), GrowFromCenter(bl), FadeIn(blt), rt=0.4)
        br = Brace(Line(P(1, 0), P(1, 1)), RIGHT, buff=0.12, color=DIM)
        brt = M("t", 32, AMBER).next_to(br, RIGHT, buff=0.08)
        self.go(self.w("height t"), GrowFromCenter(br), FadeIn(brt), FadeOut(dl), rt=0.4)

        # Mirror an identical copy across the diagonal, and the two pieces snap into a t-by-t square.
        cp = tri.copy().set_stroke(GREEN).set_fill(GREEN, 0.5)
        self.go(self.w("Mirror an"), FadeIn(cp), rt=0.3, sfx="sel4", gain=0)
        self.go(self.w("across the diagonal"), Rotate(cp, PI, axis=np.array([1, 1, 0]), about_point=P(0.5, 0.5)),
                rt=0.9, sfx="swish1", gain=-2)
        sq = Square(U, stroke_color=CHALK, stroke_width=4).move_to(P(0.5, 0.5))
        nu.to(self.w("snap into"), "present", Create(sq), rt=0.45, sfx="drop2", gain=0)
        txt = M(r"t\times t", 40, CHALK).move_to(P(0.5, 1.12))
        self.go(self.w("t-by-t"), FadeIn(txt, shift=DOWN * 0.1), rt=0.35)

        # Two identical pieces means each triangle holds one-half the square: t squared over two.
        b2 = badge("2 PIECES").move_to([5.0, 1.2, 0])
        self.go(self.w("Two identical"), FadeIn(b2, scale=1.2), Indicate(tri, color=AMBER, scale_factor=1.04),
                Indicate(cp, color=GREEN, scale_factor=1.04), rt=0.6, sfx="sel3", gain=0)
        half = M(r"\tfrac{1}{2}", 56, CHALK).move_to(P(0.68, 0.3))
        self.go(self.w("one-half"), FadeIn(half, scale=1.3), rt=0.4, sfx="pop1", gain=-3)
        res = rule_tex("2", "2", 48, lhs=r"\int_0^t x\,dx").move_to([4.7, 2.35, 0])
        box = SurroundingRectangle(res, color=GREEN, buff=0.15, corner_radius=0.08)
        nu.to(self.w("t squared over"), "cheer", TransformMatchingShapes(goal, res), Create(box), rt=0.55, sfx="ok2",
              gain=0)
        self.end_chapter(keep_anchor=False, keep=[floor], rt=0.3)


# =====================================================================================
class S03Cube(Pw):
    def construct(self):
        floor, cone, motes = stage()
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        ch = chips(1)
        R = Rig(self, [0.95, 0.2], 2.75, yaw=-0.62, pitch=1.45, sway=0.06)
        h = ValueTracker(0.0)

        def cube_b():
            v = R.view3()
            out = VGroup()
            for a, b in edges(3):
                aa, bb = a.copy(), b.copy()
                aa[2] *= h.get_value()
                bb[2] *= h.get_value()
                if np.linalg.norm(v(aa) - v(bb)) > 1e-3:
                    out.add(glow_line(v(aa), v(bb), CYAN, 2.6))
            return out
        cube = always_redraw(cube_b)
        self.open(cone, motes, nu, extra=[FadeIn(ch), FadeIn(cube)])

        # Now step up to x squared.
        goal = M(r"\int_0^t x^2\,dx", 44, CHALK).move_to([5.0, 2.35, 0])
        self.go(self.w("step up"), R.pt_.animate.set_value(0.40), h.animate.set_value(1.0), FadeIn(goal), rt=1.3,
                sfx="rise1", gain=-2)

        # Each slice is a square of area x squared, and stacking them from zero to t builds a slanted pyramid with a
        # square base and height t.
        s0 = ValueTracker(0.55)
        one = always_redraw(lambda: slice3(R.view3(), s0.get_value(), AMBER, fill=0.45))
        lab = always_redraw(lambda: M(r"x\times x", 34, AMBER).next_to(R.at3([s0.get_value() / 2, 0, s0.get_value()]),
                                                                       DOWN, buff=0.14))
        nu.to(self.w("Each slice"), "point", FadeIn(one), rt=0.4, sfx="sel4", gain=0)
        self.go(self.w("area x squared"), FadeIn(lab), rt=0.35)
        self.go(self.now + 0.1, s0.animate.set_value(0.85), rt=0.8, rate_func=there_and_back)
        n = 12
        slices = VGroup(*[slice3(R.view3(), (i + 1) / n, AMBER, fill=0.22, w=1.4) for i in range(n)])
        self.go(self.w("stacking them"), FadeOut(one), FadeOut(lab),
                LaggedStart(*[FadeIn(s, shift=UP * 0.05) for s in slices], lag_ratio=0.2), rt=1.4)
        for i in range(0, n, 3):
            self.sfx(self.w("stacking them") + 1.4 * i / n, "tick1", -6)
        pyr = always_redraw(lambda: solid_pyr3(R.view3(), 2, AMBER, op=0.95, w=2.4))
        self.go(self.w("slanted pyramid"), FadeOut(slices), FadeIn(pyr), rt=0.5, sfx="ok1", gain=-2)
        top = always_redraw(lambda: Polygon(*[R.at3(p) for p in ([0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1])],
                                            stroke_color=YEL, stroke_width=5, fill_opacity=0))
        self.go(self.w("square base"), FadeIn(top), rt=0.3)
        self.go(self.now, FadeOut(top), rt=0.5)
        ht = always_redraw(lambda: M("t", 34, AMBER).next_to(R.at3([0, 0, 0.5]), LEFT, buff=0.18))
        self.go(self.w("height t."), FadeIn(ht), rt=0.3)

        # Bring in two exact copies, tilt them onto the cube's other two faces, and all three lock together seamlessly.
        th = ValueTracker(0.0)
        AX = np.ones(3)

        def trio_b():
            v = R.view3()
            bodies = [solid_pyr3(v, 2, AMBER, op=0.95, w=2.4)]
            for k, color in ((1, GREEN), (2, VIOLET)):
                ang = th.get_value() * k * TAU / 3
                lift = np.array([0.55 * k, -0.2 * k, 0.55]) * (1 - th.get_value()) * cin.get_value()
                bodies.append(solid_pyr3(v, 2, color, op=0.95 * cin.get_value(), w=2.4,
                                         xf=lambda q, a=ang, l=lift: rot_axis(q, AX, a) + l))
            return stack(*bodies)
        cin = ValueTracker(0.0)
        self.add(cin)
        trio = always_redraw(trio_b)
        self.remove(pyr)
        self.add(trio)
        nu.to(self.w("Bring in"), "present", cin.animate.set_value(1.0), rt=0.5, sfx="sel3", gain=0)
        self.go(self.w("tilt them"), th.animate.set_value(1.0), FadeOut(ht), rt=1.6,
                rate_func=rate_functions.ease_in_out_cubic, sfx="swish2", gain=-2)
        self.go(self.w("lock together"), R.k.animate(rate_func=there_and_back).set_value(1.05), rt=0.3, sfx="drop2",
                gain=0)
        self.sfx(self.now, "ok2", -2)
        # swing round to the far corner: all three bases in view
        self.go(self.w("seamlessly"), R.yw.animate.set_value(-1.45), R.pt_.animate.set_value(0.55), rt=1.2,
                rate_func=rate_functions.ease_in_out_sine, sfx="swish1", gain=-5)

        # Three identical pieces means one pyramid equals one-third of the cube: t cubed over three.
        b3 = badge("3 PIECES").move_to([5.0, 1.2, 0])
        self.go(self.w("Three identical"), FadeIn(b3, scale=1.2), rt=0.4, sfx="sel3", gain=0)
        third = M(r"\tfrac{1}{3}", 56, CHALK).move_to([-2.0, 1.3, 0])
        arr = always_redraw(lambda: Arrow(third.get_right() + RIGHT * 0.05, R.at3([0.5, 0.5, 0.85]), buff=0.12,
                                          color=AMBER, stroke_width=3, tip_length=0.16))
        self.go(self.w("one-third"), FadeIn(third, scale=1.3), GrowArrow(arr), rt=0.45, sfx="pop1", gain=-3)
        res = rule_tex("3", "3", 48, lhs=r"\int_0^t x^2\,dx").move_to([4.7, 2.35, 0])
        box = SurroundingRectangle(res, color=GREEN, buff=0.15, corner_radius=0.08)
        nu.to(self.w("t cubed over"), "cheer", TransformMatchingShapes(goal, res), Create(box), rt=0.55, sfx="ok2",
              gain=0)
        self.remove(arr)
        self.add(arr.clear_updaters())
        self.end_chapter(keep_anchor=False, keep=[floor], rt=0.3)


# =====================================================================================
def mini_square(c, s=1.25):
    O = np.array(c) - np.array([s / 2, s / 2, 0])
    sq = Square(s, stroke_color=CYAN, stroke_width=3).move_to(c)
    t1 = Polygon(O, O + RIGHT * s, O + RIGHT * s + UP * s, stroke_width=0, fill_color=AMBER, fill_opacity=0.5)
    t2 = Polygon(O, O + UP * s, O + RIGHT * s + UP * s, stroke_width=0, fill_color=GREEN, fill_opacity=0.5)
    far = VGroup(Line(O + UP * s, O + UP * s + RIGHT * s), Line(O + RIGHT * s, O + RIGHT * s + UP * s))
    far.set_stroke(YEL, 6)
    return VGroup(t1, t2, sq), far, O + RIGHT * s + UP * s


class S04Ladder(Pw):
    def construct(self):
        floor, cone, motes = stage()
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        ch = chips(1)
        self.open(cone, motes, nu, extra=[FadeIn(ch)])
        X = [-2.2, 1.0, 4.4]
        Y = 0.55

        # Two faces gave two triangles,
        sq, far2, fc2 = mini_square([X[0], Y, 0], 1.6)
        l2 = VGroup(tracked("2 TRIANGLES", 12, CHALK), M(r"\div\,2", 40, AMBER)).arrange(DOWN, buff=0.15)
        l2.move_to([X[0], -1.25, 0])
        nu.to(self.w("Two faces"), "point", FadeIn(sq, scale=0.9), rt=0.4, sfx="sel4", gain=0)
        self.go(self.w("gave two"), Create(far2), FadeIn(Dot(fc2, radius=0.07, color=YEL)), FadeIn(l2), rt=0.45)

        # and three faces gave three pyramids
        v = View([X[1], Y, 0], 1.45, yaw=-2.15, pitch=0.55)
        v.c = v.c - (v(np.full(3, 0.5)) - v.c)
        cub = VGroup(stack(*[solid_pyr3(v, k, PIECE3[k], op=0.95, w=2.0) for k in range(3)]), cube3(v, CYAN, 1.6, glow=False))
        farf = VGroup(*[Polygon(*[v(p) for p in q], stroke_color=YEL, stroke_width=4, fill_opacity=0)
                        for q in (facet_squares(3, 0)[0], facet_squares(3, 1)[0], facet_squares(3, 2)[0])])
        l3 = VGroup(tracked("3 PYRAMIDS", 12, CHALK), M(r"\div\,3", 40, AMBER)).arrange(DOWN, buff=0.15)
        l3.move_to([X[1], -1.25, 0])
        self.go(self.w("three faces"), FadeIn(cub, scale=0.9), rt=0.45, sfx="sel4", gain=0)
        self.go(self.w("three pyramids"), Create(farf), FadeIn(Dot(v(np.ones(3)), radius=0.07, color=YEL)), FadeIn(l3),
                rt=0.45)
        self.go(self.now + 0.15, FadeOut(farf), rt=0.4)

        # so how do four hyper-pyramids pack inside a four-dimensional cube?
        R = Rig(self, [X[2], Y + 0.05], 0.62, yaw=YAW4, pitch=PITCH4, sway=0.3, period=7)
        tw = R.wire4(CYAN, 2.2)
        q = Text("?", font=ANTON, font_size=72, color=AMBER).move_to([X[2], Y + 0.05, 0])
        l4 = VGroup(tracked("4 HYPER-PYRAMIDS", 12, CHALK), M(r"\div\,4\,?", 40, AMBER)).arrange(DOWN, buff=0.15)
        l4.move_to([X[2], -1.25, 0])
        self.go(self.w("so how do"), FadeIn(tw), rt=0.45, sfx="rise1", gain=-2)
        nu.to(self.w("four hyper-pyramids"), "think", FadeIn(q, scale=1.5), FadeIn(l4), rt=0.45, sfx="q2", gain=0)
        self.go(self.w("four-dimensional cube"), Indicate(q, color=YEL, scale_factor=1.3), rt=0.7)
        self.end_chapter(keep_anchor=False, keep=[floor], rt=0.3)


# =====================================================================================
TC = [1.05, 0.5]                # where the big tesseract sits in chapters 5-6
TS = 1.0


class S05Tesseract(Pw):
    def construct(self):
        floor, cone, motes = stage(cone_x=TC[0])
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        ch = chips(2)
        R = Rig(self, TC, TS, yaw=YAW4, pitch=PITCH4, sway=0.12)
        self.open(cone, motes, nu, extra=[FadeIn(ch)])

        # To integrate x cubed, every slice is a three-dimensional cube of volume x cubed.
        goal = M(r"\int_0^t x^3\,dx", 44, CHALK).move_to([5.0, 2.35, 0])
        s = ValueTracker(0.62)
        trail = ValueTracker(0.0)
        slab = always_redraw(lambda: R.t4().solid_slab(s.get_value(), AMBER, op=0.95, w=2.4))
        sl = always_redraw(lambda: M(r"x\times x\times x", 32, AMBER).next_to(
            R.at4([s.get_value()] * 4), UR, buff=0.12))
        self.go(self.w("To integrate"), FadeIn(goal), rt=0.4)
        nu.to(self.w("every slice"), "point", FadeIn(slab, scale=0.8), rt=0.45, sfx="sel4", gain=0)
        self.go(self.w("volume x"), FadeIn(sl), rt=0.35)

        # Extruding that growing cube along a fourth perpendicular axis creates a four-dimensional hyper-pyramid
        # inside a tesseract of hyper-volume t to the fourth.
        def axes_b():
            t = R.t4()
            o = t.pt(np.zeros(4))
            g = VGroup()
            e = np.zeros(4)
            e[3] = 1.0
            g.add(Arrow(o, t.pt(e), buff=0, stroke_color=AMBER, stroke_width=5, tip_length=0.2))
            g.add(tracked("4TH AXIS", 11, AMBER).next_to(t.pt(e * 0.5), UL, buff=0.12))
            return g
        axes = always_redraw(axes_b)
        self.go(self.w("Extruding"), FadeOut(sl), FadeIn(axes), s.animate.set_value(0.04), rt=0.7, sfx="swish1", gain=-3)

        def trail_b():
            t = R.t4()
            g = VGroup()
            for i in range(1, 11):
                si = i / 10
                if si <= trail.get_value() + 1e-6:
                    g.add(VGroup(*[m for m in t.slab(si, AMBER, fill=0.0, w=1.2) if isinstance(m, VGroup)]))
            return g.set_stroke(opacity=0.45)
        tr = always_redraw(trail_b)
        self.add(tr)
        self.go(self.w("fourth perpendicular"), s.animate.set_value(1.0), trail.animate.set_value(1.0), rt=1.95,
                rate_func=linear, sfx="rise1", gain=-2)
        pyr = R.piece4(3, AMBER, op=0.95, w=2.4)
        self.go(self.w("creates a"), FadeOut(tr), FadeOut(slab), FadeIn(pyr), rt=0.6, sfx="ok1", gain=-2)
        nu.to(self.w("hyper-pyramid inside"), "present", rt=0.35)
        wire = R.wire4(CYAN, 2.4, op=0.9)
        self.go(self.w("inside a tesseract"), FadeOut(axes), Create(wire), rt=0.8, sfx="sel5", gain=0)
        vol = VGroup(tracked("HYPER-VOLUME", 11, CYAN), M("t^4", 40, CYAN)).arrange(RIGHT, buff=0.2)
        vol.move_to([TC[0], -2.75, 0])
        self.go(self.w("hyper-volume"), FadeIn(vol, shift=UP * 0.1), rt=0.4)

        # Just like a 3D cube has three faces meeting at its far corner, a 4D tesseract has four bounding cubes
        # meeting at its opposite corner.
        v = View([-2.75, 1.75, 0], 1.0, yaw=-0.62, pitch=0.40)
        v.c = v.c - (v(np.full(3, 0.5)) - v.c)
        ic = VGroup(cube3(v, CYAN, 1.8))
        ff = VGroup(*[Polygon(*[v(p) for p in facet_squares(3, k)[0]], stroke_color=PIECE3[k], stroke_width=3,
                              fill_color=PIECE3[k], fill_opacity=0.35) for k in range(3)])
        fd = Dot(v(np.ones(3)), radius=0.07, color=YEL)
        self.go(self.w("Just like"), FadeIn(ic), FadeOut(vol), rt=0.4)
        self.go(self.w("three faces"), LaggedStart(*[FadeIn(f) for f in ff], lag_ratio=0.3), FadeIn(fd), rt=0.7,
                sfx="tick1", gain=-2)
        cells = [R.cell4(k, PIECE[k], op=0.95, w=0) for k in range(4)]
        fc = always_redraw(lambda: VGroup(Dot(R.at4(np.ones(4)), radius=0.16, color=YEL).set_opacity(0.3),
                                          Dot(R.at4(np.ones(4)), radius=0.08, color=YEL)))
        self.go(self.w("a 4D tesseract"), FadeOut(pyr), FadeIn(fc), rt=0.4)
        nu.to(self.w("four bounding"), "point", rt=0.2)
        for i, k in enumerate((3, 0, 1, 2)):
            self.add(cells[k])
            self.add(wire)
            self.go(self.w("four bounding") + 0.22 + 0.25 * i, FadeIn(cells[k]), rt=0.22, sfx="tick1", gain=-2)
        self.add(fc)
        fl = tracked("4 CUBES MEET HERE", 12, YEL).move_to([4.75, 1.15, 0])
        fll = always_redraw(lambda: Line(fl.get_left() + LEFT * 0.12, R.at4(np.ones(4)), buff=0.14, stroke_color=YEL,
                                         stroke_width=2))
        self.go(self.w("meeting at", after=self.w("four bounding")), FadeIn(fl, shift=LEFT * 0.1), Create(fll), rt=0.4,
                sfx="sel3", gain=-2)
        self.end_chapter(keep_anchor=False, keep=[floor, wire, ch], rt=0.3)


# =====================================================================================
class S06Carve(Pw):
    def construct(self):
        floor, cone, motes = stage(cone_x=TC[0])
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        ch = chips(2)
        R = Rig(self, TC, TS, yaw=YAW4, pitch=PITCH4, sway=0.12)
        wop = ValueTracker(0.9)
        self.add(wop)
        wire = always_redraw(lambda: R.t4().wire(CYAN, 2.4, wop.get_value()))   # = S05's wire, kept across the cut
        self.add(wire, ch)
        self.open(cone, motes, nu)
        tipd = always_redraw(lambda: VGroup(Dot(R.at4(np.zeros(4)), radius=0.17, color=YEL).set_opacity(0.3),
                                            Dot(R.at4(np.zeros(4)), radius=0.085, color=YEL)))

        # Connect the starting corner to each of those four bounding cubes, and you carve the entire tesseract into
        # four congruent 4D hyper-pyramids.
        self.go(self.w("Connect the"), FadeIn(tipd, scale=1.6), rt=0.4, sfx="sel4", gain=0)
        ops = [ValueTracker(0.0) for _ in range(4)]
        self.add(*ops)
        asm = R.asm4(ops=ops, wire_op=0.0)
        self.add(asm, wire, tipd)
        nu.to(self.w("to each"), "point", rt=0.18)
        for i, k in enumerate((3, 0, 1, 2)):
            self.go(self.w("to each") + 0.2 + 0.38 * i, ops[k].animate.set_value(1.0), rt=0.35, sfx="drop1", gain=-4)
        self.go(self.w("you carve"), R.ex.animate.set_value(1.0), wop.animate.set_value(0.2), rt=0.6, sfx="whoosh1",
                gain=-2)
        self.go(self.w("congruent"), R.ex.animate.set_value(0.0), wop.animate.set_value(0.9), rt=0.6, sfx="drop2", gain=0)
        cl = tracked("4 CONGRUENT HYPER-PYRAMIDS", 11, CHALK).move_to([TC[0], -2.75, 0])
        self.go(self.now, FadeIn(cl), rt=0.35)

        # Every point inside the hypercube belongs to whichever coordinate is largest, splitting the
        # four-dimensional volume into four equal shares.
        PTS = [np.array([0.35, 0.2, 0.3, 0.8]), np.array([0.85, 0.3, 0.45, 0.5]), np.array([0.25, 0.75, 0.4, 0.2]),
               np.array([0.3, 0.45, 0.9, 0.6])]
        idx = ValueTracker(0.0)

        def cur():
            u = idx.get_value()
            i = min(int(np.floor(u)), len(PTS) - 2)
            f = smooth(np.clip(u - i, 0, 1))
            return PTS[i] * (1 - f) + PTS[i + 1] * f

        BX, BY = -3.0, 0.35

        def bars_b():
            p = cur()
            k = int(np.argmax(p))
            g = VGroup()
            for i, nm in enumerate(("x", "y", "z", "w")):
                c = PIECE[i] if i == k else DIM
                x0 = BX + (i - 1.5) * 0.62
                r = Rectangle(width=0.4, height=max(0.02, 1.9 * p[i]), stroke_width=0, fill_color=c, fill_opacity=0.9)
                r.move_to([x0, BY, 0], aligned_edge=DOWN)
                g.add(r, M(nm, 32, c).move_to([x0, BY - 0.3, 0]))
            g.add(Line([BX - 1.25, BY, 0], [BX + 1.25, BY, 0], stroke_color=DIM, stroke_width=2))
            return g
        bars = always_redraw(bars_b)
        ptd = always_redraw(lambda: VGroup(Dot(R.at4(cur()), radius=0.17, color=WHITE).set_opacity(0.25),
                                           Dot(R.at4(cur()), radius=0.09, color=WHITE)))

        def hl_b():
            k = int(np.argmax(cur()))
            t = R.t4()
            return t.solid_piece(k, PIECE[k], op=0.95, w=2.6)
        hl = always_redraw(hl_b)
        self.go(self.w("Every point"), FadeOut(cl), FadeIn(ptd), FadeIn(bars), rt=0.45, sfx="sel3", gain=0)
        nu.to(self.w("belongs to"), "present", FadeIn(hl), *[o.animate.set_value(0.3) for o in ops], rt=0.4)
        self.go(self.w("whichever coordinate"), idx.animate.set_value(1.0), rt=0.7, sfx="tick1", gain=-2)
        self.go(self.now + 0.1, idx.animate.set_value(2.0), rt=0.7, sfx="tick1", gain=-2)
        self.go(self.now + 0.1, idx.animate.set_value(3.0), rt=0.7, sfx="tick1", gain=-2)
        shares = VGroup(*[VGroup(Rectangle(width=0.55, height=0.55, stroke_color=PIECE[k], stroke_width=3,
                                           fill_color=PIECE[k], fill_opacity=0.45),
                                 M(r"\tfrac14", 30, CHALK)) for k in (3, 0, 1, 2)])
        for sh in shares:
            sh[1].move_to(sh[0])
        shares.arrange(RIGHT, buff=0.12).move_to([BX, 1.05, 0])
        self.go(self.w("four equal shares"), FadeOut(bars), FadeOut(hl), FadeOut(ptd),
                *[o.animate.set_value(1.0) for o in ops],
                LaggedStart(*[FadeIn(s_, shift=UP * 0.1) for s_ in shares], lag_ratio=0.2), rt=0.7, sfx="ok1", gain=-2)

        # That is why the integral of x cubed divides by four: each hyper-pyramid is one-quarter of the tesseract.
        res = rule_tex("4", "4", 50, lhs=r"\int_0^t x^3\,dx").move_to([5.0, 2.35, 0])
        self.go(self.w("That is why"), FadeIn(res, shift=DOWN * 0.1), rt=0.5, sfx="sel5", gain=0)
        nu.to(self.w("divides by four"), "cheer", Indicate(res[0][-1], color=AMBER, scale_factor=1.6), rt=0.5,
              sfx="ok2", gain=0)
        box = SurroundingRectangle(res, color=GREEN, buff=0.15, corner_radius=0.08)
        self.go(self.now + 0.05, Create(box), rt=0.35)
        self.go(self.w("each hyper-pyramid"), *[ops[k].animate.set_value(0.22) for k in range(3)], rt=0.4)
        q4 = M(r"\tfrac14", 60, AMBER).move_to([TC[0] + 2.55, -1.2, 0])
        self.go(self.w("one-quarter"), FadeIn(q4, scale=1.4), rt=0.4, sfx="pop1", gain=-3)
        self.end_chapter(keep_anchor=False, keep=[floor], rt=0.3)


# =====================================================================================
class S07General(Pw):
    def construct(self):
        floor, cone, motes = stage()
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        ch = chips(3)
        self.open(cone, motes, nu, extra=[FadeIn(ch)])

        # That single coordinate rule works in any dimension—so what happens when we push it to n dimensions and
        # then push it past zero?
        Y = 1.25
        sq, _, _ = mini_square([-2.4, Y, 0], 1.1)
        v = View([-0.4, Y, 0], 1.0, yaw=-2.15, pitch=0.55)
        v.c = v.c - (v(np.full(3, 0.5)) - v.c)
        cb = VGroup(stack(*[solid_pyr3(v, k, PIECE3[k], op=0.95, w=1.6) for k in range(3)]), cube3(v, CYAN, 1.4, glow=False))
        R = Rig(self, [1.75, Y], 0.42, yaw=YAW4, pitch=PITCH4, sway=0.25, period=8)
        tw = R.asm4(w=1.6)
        dots = M(r"\cdots", 60, DIM).move_to([3.35, Y, 0])
        nb = VGroup(RoundedRectangle(width=1.3, height=1.3, corner_radius=0.12, stroke_color=AMBER, stroke_width=3),
                    M(r"(n{+}1)\text{D}", 30, AMBER)).move_to([4.75, Y, 0])
        nb[1].move_to(nb[0])
        counts = VGroup(*[M(s, 36, c) for s, c in (("2", CHALK), ("3", CHALK), ("4", CHALK), ("", CHALK),
                                                   ("n+1", AMBER))])
        for c_, x in zip(counts, (-2.4, -0.4, 1.75, 3.35, 4.75)):
            c_.move_to([x, Y - 1.05, 0])
        pl = tracked("PIECES", 11, DIM).move_to([-3.75, Y - 1.05, 0])
        self.go(self.w("That single"), FadeIn(sq), FadeIn(cb), FadeIn(tw), FadeIn(pl), FadeIn(counts[:3]), rt=0.5,
                sfx="sel5", gain=0)
        nu.to(self.w("any dimension"), "present", rt=0.35)
        self.go(self.w("push it to n"), FadeIn(dots), FadeIn(nb, scale=0.8), FadeIn(counts[4]), rt=0.5, sfx="rise1",
                gain=-2)
        back = Arrow([-3.1, Y, 0], [-4.4, Y, 0], buff=0, color=PINK, stroke_width=4, tip_length=0.2)
        pq = Text("?", font=ANTON, font_size=56, color=PINK).next_to(back, UP, buff=0.1)
        nu.to(self.w("past zero"), "think", GrowArrow(back), FadeIn(pq, scale=1.4), rt=0.45, sfx="q1", gain=0)

        # In general, integrating x to the n stacks n-dimensional cubes inside an n-plus-one-dimensional hypercube.
        top = VGroup(sq, cb, dots, nb, counts, pl, back, pq)
        K, TGT = 0.56, np.array([MX + 0.2, 2.42, 0])
        c0 = VGroup(top, tw).get_center()
        tx, ty, _ = TGT + K * (np.array([1.75, Y, 0]) - c0)
        self.go(self.w("In general"), top.animate.scale(K).move_to(TGT + K * (top.get_center() - c0)),
                R.cx.animate.set_value(tx), R.cy.animate.set_value(ty), R.k.animate.set_value(K), rt=0.6)
        RY = [1.05, 0.45, -0.15, -0.75]
        l1 = VGroup(tracked("EACH SLICE", 11, DIM), M(r"n\text{-cube},\ \ \text{volume } x^n", 38, AMBER))
        l2 = VGroup(tracked("ALL SLICES", 11, DIM), M(r"(n{+}1)\text{-cube},\ \ \text{volume } t^{n+1}", 38, CYAN))
        l3 = VGroup(tracked("FACETS AT THE FAR CORNER", 11, DIM), M(r"n+1", 38, YEL))
        l4 = VGroup(tracked("IDENTICAL PIECES", 11, DIM), M(r"n+1", 38, AMBER))
        for l_, y_ in zip((l1, l2, l3, l4), RY):
            l_.arrange(RIGHT, buff=0.3)
            l_.move_to([0, y_, 0]).align_to([MX - 2.3, 0, 0], LEFT)
        self.go(self.w("n-dimensional cubes"), FadeIn(l1, shift=RIGHT * 0.1), rt=0.45, sfx="sel4", gain=0)
        self.go(self.w("n-plus-one-dimensional"), FadeIn(l2, shift=RIGHT * 0.1), rt=0.45, sfx="sel4", gain=0)

        # Because that hypercube has n plus one outer facets meeting at its far corner, symmetry splits it into n plus
        # one identical hyper-pyramids.
        nu.to(self.w("outer facets"), "point", FadeIn(l3, shift=RIGHT * 0.1), rt=0.45, sfx="sel4", gain=0)
        self.go(self.w("symmetry splits"), FadeIn(l4, shift=RIGHT * 0.1), Indicate(counts[4], color=AMBER), rt=0.5,
                sfx="ok1", gain=-2)
        nu.to(self.w("identical hyper-pyramids"), "present", R.ex.animate(rate_func=there_and_back).set_value(0.5),
              Indicate(l4[1], color=AMBER, scale_factor=1.25), rt=1.2, sfx="drop1", gain=-5)

        # That single geometric count is the entire reason the integral of x to the n divides by n plus one.
        res = rule_tex("n+1", "n+1", 66, n="n").move_to([MX + 0.2, 0.55, 0])
        self.go(self.w("That single geometric"), FadeOut(l1), FadeOut(l2), FadeOut(l3),
                l4.animate.move_to([MX + 0.2, -1.15, 0]), rt=0.45)
        self.go(self.w("the integral of x"), FadeIn(res, shift=UP * 0.1), rt=0.5, sfx="sel5", gain=0)
        arr = CurvedArrow(l4[1].get_right() + RIGHT * 0.12, res[0][-3:].get_right() + RIGHT * 0.15, angle=1.1,
                          color=AMBER, stroke_width=3, tip_length=0.16)
        box = SurroundingRectangle(res, color=GREEN, buff=0.15, corner_radius=0.08)
        nu.to(self.w("divides by n"), "cheer", Create(arr), Indicate(res[0][-3:], color=AMBER, scale_factor=1.3),
              Create(box), rt=0.55, sfx="ok2", gain=0)
        self.end_chapter(keep_anchor=False, keep=[floor], rt=0.3)


# =====================================================================================
class S08OneOverX(Pw):
    def construct(self):
        floor, cone, motes = stage()
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        ch = chips(3)
        rule = rule_tex("n+1", "n+1", 50, n="n").move_to([MX - 0.6, 2.55, 0])
        self.open(cone, motes, nu, extra=[FadeIn(ch), FadeIn(rule)])

        # Now answer the opening question: what happens at one over x, where n equals negative one?
        q = VGroup(M(r"\frac{1}{x}", 56, PINK), M(r"=x^{-1}", 50, CHALK)).arrange(RIGHT, buff=0.15)
        LX = -3.55
        q.move_to([0, 1.15, 0]).align_to([LX, 0, 0], LEFT)
        nu.to(self.w("opening question"), "think", rt=0.4)
        self.go(self.w("one over x"), FadeIn(q[0], scale=1.3), rt=0.4, sfx="q1", gain=0)
        nm = M(r"n=-1", 50, PINK).next_to(q, RIGHT, buff=0.7)
        self.go(self.w("n equals"), FadeIn(q[1]), FadeIn(nm, shift=LEFT * 0.1), rt=0.45, sfx="sel4", gain=0)

        # Plug negative one into n plus one, and your hypercube drops to zero dimensions.
        sub = M(r"n+1=-1+1=0", 50, CHALK).move_to([0, 0.15, 0]).align_to([LX, 0, 0], LEFT)
        sub[0][-1].set_color(PINK)
        nu.to(self.w("Plug negative"), "point", FadeIn(sub, shift=DOWN * 0.1), rt=0.45, sfx="sel3", gain=0)
        DX = 4.2
        DYc = 0.05
        R = Rig(self, [DX, DYc], 0.68, yaw=YAW4, pitch=PITCH4, sway=0.0)
        v3 = View([DX, DYc, 0], 1.45)
        v3.c = v3.c - (v3(np.full(3, 0.5)) - v3.c)
        shapes = [
            R.wire4(CYAN, 2.4),
            cube3(v3, CYAN, 2.6),
            Square(1.5, stroke_color=CYAN, stroke_width=4).move_to([DX, DYc, 0]),
            Line([DX - 0.85, DYc, 0], [DX + 0.85, DYc, 0], stroke_color=CYAN, stroke_width=5),
            Dot([DX, DYc, 0], radius=0.12, color=CYAN),
        ]
        dl = [tracked(s, 14, CYAN) for s in ("4D", "3D", "2D", "1D", "0D")]
        for d in dl:
            d.move_to([DX, DYc - 1.55, 0])
        self.go(self.w("your hypercube"), FadeIn(shapes[0]), FadeIn(dl[0]), rt=0.35)
        t0 = self.w("drops to zero")
        for i in range(1, 5):
            self.go(t0 + 0.32 * (i - 1), ReplacementTransform(shapes[i - 1], shapes[i]),
                    ReplacementTransform(dl[i - 1], dl[i]), rt=0.3, sfx="min6" if i == 4 else "tick1", gain=-3)

        # The box collapses to a single point, and you would have to split it into zero pieces, which is why the
        # hyper-pyramid rule breaks completely—forcing the area under one over x to invent logarithms instead.
        halo = Circle(radius=0.4, stroke_color=CYAN, stroke_width=3).move_to([DX, DYc, 0])
        self.go(self.w("single point"), Create(halo), rt=0.4)
        self.go(self.now, FadeOut(halo, scale=1.6), rt=0.4)
        zp = VGroup(tracked("SPLIT INTO", 11, DIM), M(r"0", 52, PINK), tracked("PIECES", 11, DIM)).arrange(RIGHT, buff=0.2)
        zp.move_to([0, -0.8, 0]).align_to([LX, 0, 0], LEFT)
        nu.to(self.w("zero pieces"), "shrug", FadeIn(zp, scale=1.2), rt=0.45, sfx="err5", gain=-3)
        bad = M(r"\frac{t^{0}}{0}", 64, PINK).move_to([1.35, -0.95, 0])
        self.go(self.w("which is why"), FadeIn(bad, scale=1.2), rule.animate.set_opacity(0.5), rt=0.4)
        crack = tear(rule[0][-3:].get_center(), 0.3)
        nu.to(self.w("breaks completely"), "shock", Create(crack), Wiggle(bad, scale_value=1.15), rt=0.6, sfx="glitch3",
              gain=0)

        old = VGroup(q, nm, sub, zp, bad, shapes[4], dl[4])
        ax = Axes(x_range=[0, 4.2, 1], y_range=[0, 3.2, 1], x_length=4.4, y_length=2.9, tips=False,
                  axis_config=dict(color=DIM, stroke_width=2, include_ticks=False)).move_to([MX + 0.6, -0.55, 0])
        curve = ax.plot(lambda x: 1 / x, x_range=[0.33, 4.15], color=CHALK, stroke_width=3.5)
        cl = M(r"y=\frac{1}{x}", 34, CHALK).move_to(ax.c2p(3.1, 1.25))
        self.go(self.w("forcing the area"), FadeOut(old), Create(ax), Create(curve), FadeIn(cl), rt=0.6)
        area = ax.get_area(curve, x_range=[1, 3.3], color=GREEN, opacity=0.45)
        one = M("1", 30, DIM).next_to(ax.c2p(1, 0), DOWN, buff=0.12)
        tt = M("t", 30, DIM).next_to(ax.c2p(3.3, 0), DOWN, buff=0.12)
        self.go(self.w("under one over"), FadeIn(area), FadeIn(one), FadeIn(tt), rt=0.55, sfx="rise1", gain=-2)
        ln = M(r"\ln t", 52, GREEN).move_to(ax.c2p(2.0, 0.42))
        cap = tracked("AREA FROM 1 TO t", 11, GREEN).next_to(ax, DOWN, buff=0.45)
        nu.to(self.w("invent logarithms"), "present", FadeIn(ln, scale=1.3), FadeIn(cap), rt=0.4, sfx="ok2", gain=0)
        self.clear_out(self.END - 0.24, keep=[floor], rt=0.22)
        self.finish()


# =====================================================================================
def skin_icons(x_tex=2.35, x_ic=4.35, ys=(1.6, 0.85, 0.1, -0.65)):
    """The four layers of (x+dx)^4 - x^4 as a table: 4 slabs (3D), 6 plates (2D), 4 rods (1D), 1 corner (0D)."""
    S = 0.33

    def slab():
        v = View(ORIGIN, S * 0.78)
        v.c = v.c - (v(np.full(3, 0.5)) - v.c)
        return cube3(v, AMBER, 2.0, glow=False)

    def plate():
        return Square(S * 0.82, stroke_color=CHALK, stroke_width=2, fill_color=CHALK, fill_opacity=0.25)

    def rod():
        return Line(LEFT * S * 0.45, RIGHT * S * 0.45, stroke_color=CHALK, stroke_width=4)

    def dot():
        return Dot(radius=0.07, color=CHALK)
    rows = VGroup()
    for (n, f, lab, tex), y in zip(((4, slab, "SLABS", r"4x^3\,dx"), (6, plate, "PLATES", r"6x^2\,dx^2"),
                                    (4, rod, "RODS", r"4x\,dx^3"), (1, dot, "CORNER", r"dx^4")), ys):
        col = AMBER if lab == "SLABS" else CHALK
        icons = VGroup(*[f() for _ in range(n)]).arrange(RIGHT, buff=0.09)
        icons.move_to([0, y, 0]).align_to([x_ic, 0, 0], LEFT)
        t = M(tex, 36, col).move_to([0, y + 0.08, 0]).align_to([x_tex, 0, 0], LEFT)
        lb = tracked(f"{n} {lab}", 10, AMBER if lab == "SLABS" else DIM).next_to(t, DOWN, buff=0.08).align_to(t, LEFT)
        rows.add(VGroup(t, lb, icons))
    return rows


class S09Peel(Pw):
    def construct(self):
        floor, cone, motes = stage(cone_x=MX)
        self.add(floor)
        nu = Actor(self, "stand", [NUX, FY, 0], facing=1, add=False)
        R = Rig(self, [MX - 1.3, 0.55], 0.72, yaw=YAW4, pitch=PITCH4, sway=0.15)
        wire = R.wire4(CYAN, 2.2, op=0.9)
        asm = R.asm4()
        pieces = [asm]
        self.open(cone, motes, nu, extra=[FadeIn(asm)])

        # We just sliced a 4D tesseract from the inside out to integrate x cubed.
        inn = tracked("INSIDE OUT", 13, AMBER).move_to([4.5, 1.25, 0])
        res = rule_tex("4", "4", 50, lhs=r"\int_0^t x^3\,dx").next_to(inn, DOWN, buff=0.3)
        self.go(self.w("We just sliced"), R.ex.animate.set_value(0.8), FadeIn(inn), rt=0.6, sfx="whoosh1", gain=-3)
        self.go(self.w("from the inside"), R.ex.animate.set_value(0.0), FadeIn(res), rt=0.6, sfx="drop2", gain=-2)

        # What happens when you peel that exact same tesseract from the outside in, and why do three whole layers
        # vanish when you differentiate?
        br = ValueTracker(1.12)
        skin = always_redraw(lambda: R.t4().wire(YEL, 2.0, op=0.85).scale(br.get_value(),
                                                                          about_point=R.at4(np.full(4, 0.5))))
        nu.to(self.w("peel that"), "point", *[FadeOut(p) for p in pieces], FadeOut(res), FadeOut(inn), FadeIn(skin),
              FadeIn(wire),
              rt=0.5, sfx="rise1", gain=-2)
        rows = skin_icons()
        out = tracked("OUTSIDE IN", 13, YEL).move_to([MX - 1.3, -1.75, 0])
        self.go(self.w("outside in"), FadeIn(out), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                                                              lag_ratio=0.3), rt=1.0, sfx="sel5", gain=0)
        nu.to(self.w("three whole layers"), "think", *[r.animate.set_opacity(0.2) for r in rows[1:]], rt=0.6,
              sfx="min8", gain=-2)
        qq = Text("?", font=ANTON, font_size=96, color=YEL).move_to([4.6, -1.5, 0])
        self.go(self.w("differentiate"), FadeIn(qq, scale=1.5), Indicate(rows[0], color=AMBER, scale_factor=1.06), rt=0.6,
                sfx="q2", gain=0)

        # end tail: the skin breathes, the ? pulses, Nu keeps thinking
        t = self.now + 0.5
        i = 0
        poses = ["present", "think", "stand", "think"]
        while t < self.END - 1.3:
            nu.to(t, poses[i % 4], br.animate(rate_func=there_and_back).set_value(1.2),
                  qq.animate(rate_func=there_and_back).scale(1.1), rt=1.1, sfx=None)
            t += 1.6
            i += 1
        self.finish()
