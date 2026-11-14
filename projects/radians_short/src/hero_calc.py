"""The film's calculator, rebuilt as a lit hero object for the dark stage.

Same layout as the long film's Calculator (display, DEG/RAD switch, sin/cos/tan keypad) so the
Related-video click lands on a familiar object. Every part is its own layer: the knob, the track,
each key, the display lines, the mode indicator, the countdown ring on "=".
"""
import numpy as np
from manim import *

from engine import (DynNode, Node, Track, glow_disc, inout_cubic, mix, out_back, out_cubic,
                    prog, pulse, rgb, set_path, window)
from short_theme import *

KEY_LABELS = [["sin", "cos", "tan", "("],
              ["7", "8", "9", ")"],
              ["4", "5", "6", "÷"],
              ["1", "2", "3", "×"],
              ["0", ".", "−", "="]]

BODY_W, BODY_H = 3.2, 5.2
DISP_C, DISP_W, DISP_H = np.array([0.0, 1.62]), 2.76, 1.36
SW_C = np.array([0.0, 0.52])
KEY_W, KEY_H = 0.6, 0.42


def key_center(r, c):
    return np.array([(c - 1.5) * 0.7, 0.12 - 0.21 - r * 0.52])


class HeroCalc:
    def __init__(self, scale=1.25, pos=(-0.35, 1.05)):
        self.S, self.P = scale, np.array(pos, float)
        self.key_rc = {lab: (r, c) for r, row in enumerate(KEY_LABELS) for c, lab in enumerate(row)}

    # local -> world
    def w(self, p):
        return self.P + self.S * np.asarray(p, float)

    def W(self, mob):
        return mob.scale(self.S, about_point=ORIGIN).shift([*self.P, 0])

    @property
    def center(self): return self.P

    @property
    def display_center(self): return self.w(DISP_C)

    @property
    def switch_center(self): return self.w(SW_C)

    def knob_at(self, m):
        return self.w(SW_C + np.array([0.27 - 0.54 * m, 0.0]))     # m = 0 RAD (right), 1 DEG (left)

    def key_world(self, lab):
        return self.w(key_center(*self.key_rc[lab]))

    @property
    def result_anchor(self):
        """World point at the right end of the result line."""
        return self.w(DISP_C + np.array([DISP_W / 2 - 0.16, -0.27]))

    @property
    def input_anchor(self):
        """World point at the left end of the input line (vertical centre)."""
        return self.w(DISP_C + np.array([-DISP_W / 2 + 0.16, 0.3]))

    @property
    def check_center(self):
        """Badge position: on the input line, right of the typed sin(0.01)."""
        return self.w(DISP_C + np.array([0.62, 0.3]))

    def result_text(self, s, color, size=32):
        t = Text(s, font=MONO, font_size=size, color=color, weight=MEDIUM)
        t.scale(self.S)
        a = self.result_anchor
        t.move_to([a[0] - t.width / 2, a[1], 0])
        return t

    def input_text(self, s, size=26):
        t = Text(s, font=MONO, font_size=size, color=LCD_DIM)
        t.scale(self.S)
        a = self.input_anchor
        t.move_to([a[0] + t.width / 2, a[1], 0])
        return t

    # ------------------------------------------------------------------ build
    def build(self, mode, presses, inputs, results, idle_end, root_fn, keys_op, question=None,
              check_t=None, check_end=None, eq_glow=None, countdown=None):
        """mode: Track 0 = RAD .. 1 = DEG.  presses: [(t, label)].  inputs: [(t_from, t_to, str)].
        results: [(t0, t_end, final, colour, decode_dur)].  root_fn: whole-calculator transform."""
        self.mode = mode
        mval = lambda T: float(np.clip(mode(T), 0, 1))
        root = Node(fn=root_fn, pivot=self.P)
        self.root = root

        # light pool behind the device, tinted by mode
        spot = glow_disc(self.P + np.array([0, 0.3]), 4.8, "#1E6E78", peak=0.62)
        rad_c, deg_c = rgb("#1E6E78"), rgb("#5B3F96")
        root.add(Node(spot, z=-8, fn=lambda T: {"tint": (mix(rad_c, deg_c, mval(T)), 1.0)}))

        # soft shadow
        for k, (grow, dy, op) in enumerate([(1.02, -0.10, 0.30), (1.06, -0.20, 0.16), (1.11, -0.32, 0.08)]):
            sh = RoundedRectangle(width=BODY_W * grow, height=BODY_H * grow, corner_radius=0.36,
                                  stroke_width=0, fill_color="#000000", fill_opacity=op)
            sh.move_to([0, dy, 0])
            root.add(Node(self.W(sh), z=-6))

        body = RoundedRectangle(width=BODY_W, height=BODY_H, corner_radius=0.34, stroke_width=0)
        body.set_fill([BODY_TOP, BODY_BOT], 1).set_sheen_direction(DOWN)
        rim = RoundedRectangle(width=BODY_W, height=BODY_H, corner_radius=0.34, fill_opacity=0)
        rim.set_stroke(["#7DB9C4", "#1B3540"], width=3).set_sheen_direction(DOWN)
        root.add(Node(self.W(body), z=0), Node(self.W(rim), z=1))

        # display
        lcd = RoundedRectangle(width=DISP_W, height=DISP_H, corner_radius=0.14, stroke_color=LCD_EDGE,
                               stroke_width=2.5, fill_color=LCD, fill_opacity=1).move_to([*DISP_C, 0])
        glare = Polygon([-1.2, 2.24, 0], [-0.2, 2.24, 0], [-0.9, 1.02, 0], [-1.25, 1.02, 0],
                        stroke_width=0, fill_color=WHITE, fill_opacity=0.035)
        root.add(Node(self.W(lcd), z=2), Node(self.W(glare), z=3))

        # mode indicator on the LCD
        for name, col, f in (("RAD", RAD, lambda T: 1 - mval(T)), ("DEG", DEG, mval)):
            t = Text(name, font=MONO, font_size=15, color=col, weight=BOLD)
            t.move_to([DISP_W / 2 - 0.2 - t.width / 2, DISP_C[1] + DISP_H / 2 - 0.16, 0])
            root.add(Node(self.W(t), z=5, fn=lambda T, f=f: {"op": f(T)}))

        # switch
        track = RoundedRectangle(width=0.9, height=0.36, corner_radius=0.18, stroke_width=0,
                                 fill_color=RAD_DEEP, fill_opacity=1).move_to([*SW_C, 0])
        lbl_deg = Text("DEG", font=SANS, font_size=19, weight=BOLD, color=WHITE_HI).next_to(track, LEFT, 0.16)
        lbl_rad = Text("RAD", font=SANS, font_size=19, weight=BOLD, color=WHITE_HI).next_to(track, RIGHT, 0.16)
        root.add(Node(self.W(track), z=4, fn=lambda T: {"tint": (mix(rgb(RAD_DEEP), rgb(DEG_DEEP), mval(T)), 1.0)}))
        dim = rgb("#5E7A80")
        root.add(Node(self.W(lbl_deg), z=4, fn=lambda T: {"tint": (mix(dim, rgb(DEG_HI), mval(T)), 1.0)}),
                 Node(self.W(lbl_rad), z=4, fn=lambda T: {"tint": (mix(dim, rgb(RAD_HI), 1 - mval(T)), 1.0)}))
        knob = Circle(radius=0.13, stroke_width=0, fill_color=WHITE_HI, fill_opacity=1)
        knob.move_to([*(SW_C + np.array([0.27, 0])), 0])
        knob_rest = self.knob_at(0.0)
        root.add(Node(self.W(knob), z=6, fn=lambda T: {"x": self.knob_at(mode(T))[0] - knob_rest[0]}))

        # keypad
        pad = Node(fn=keys_op)
        root.add(pad)
        press_by_key = {}
        for t, lab in presses:
            press_by_key.setdefault(lab, []).append(t)
        self.presses = presses
        for lab, (r, c) in self.key_rc.items():
            kc = key_center(r, c)
            fill = "#3B6470" if lab == "=" else KEY
            bg = RoundedRectangle(width=KEY_W, height=KEY_H, corner_radius=0.09, stroke_width=0,
                                  fill_color=fill, fill_opacity=1).move_to([*kc, 0])
            bevel = Line([kc[0] - KEY_W / 2 + 0.1, kc[1] + KEY_H / 2 - 0.02, 0],
                         [kc[0] + KEY_W / 2 - 0.1, kc[1] + KEY_H / 2 - 0.02, 0],
                         stroke_color=KEY_TOP, stroke_width=2.2)
            lt = Text(lab, font=SANS, font_size=17 if len(lab) > 1 else 21, color=KEY_LABEL,
                      weight=MEDIUM).move_to([*kc, 0])
            times = press_by_key.get(lab, [])

            def pp(T, times=times):
                return min(1.0, sum(pulse(T, t, 0.02, 0.15) for t in times)) if times else 0.0

            def fbg(T, pp=pp):
                p = pp(T)
                if p <= 1e-3:
                    return None
                col = mix(rgb(RAD), rgb(DEG), mval(T))
                return {"s": 1 - 0.09 * p, "tint": (col, 0.85 * p)}

            def flab(T, pp=pp):
                p = pp(T)
                if p <= 1e-3:
                    return None
                return {"s": 1 - 0.09 * p, "tint": (rgb("#FFFFFF"), p)}
            wc = self.w(kc)
            pad.add(Node(self.W(bg), z=4, fn=fbg, pivot=wc),
                    Node(self.W(bevel), z=5, fn=fbg, pivot=wc),
                    Node(self.W(lt), z=6, fn=flab, pivot=wc))

        # "=" countdown ring and glow
        eq = self.key_world("=")
        if eq_glow is not None:
            g = glow_disc(eq, 1.0, GOLD, peak=0.75, core_white=0.15)
            root.add(Node(g, z=3, fn=eq_glow))
        if countdown is not None:
            root.add(CountdownRing(eq, 0.42 * self.S, countdown))

        # display content: idle zero, input states, cursor, results
        zero = self.result_text("0", RAD_HI)
        root.add(Node(zero, z=8, fn=lambda T: {"op": 1.0 - prog(T, idle_end - 0.06, idle_end)}))
        cur_rest = None
        cursor_x = []
        for t0, t1, s in inputs:
            if s:
                node = Node(self.input_text(s), z=8,
                            fn=lambda T, t0=t0, t1=t1: {"op": 1.0 if t0 <= T < t1 else 0.0})
                root.add(node)
                right = node.mob.get_right()[0]
            else:
                right = self.input_anchor[0] - 0.02
            cursor_x.append((t0, t1, right + 0.05))
        cur = Rectangle(width=0.035 * self.S, height=0.22 * self.S, stroke_width=0, fill_color=LCD_DIM,
                        fill_opacity=1)
        a = self.input_anchor
        cur.move_to([a[0], a[1], 0])
        cur_rest = a[0]
        first_t = inputs[0][0] if inputs else 0

        def fcur(T):
            for t0, t1, x in cursor_x:
                if t0 <= T < t1:
                    on = 1.0 if (T * 2.2) % 1.0 < 0.6 else 0.0
                    return {"x": x - cur_rest, "op": on}
            return {"op": 0.0}
        root.add(Node(cur, z=8, fn=fcur))

        self.result_nodes = []
        for t0, t_end, final, col, dur in results:
            for node in decoder_nodes(final, col, t0, t_end, dur, self.result_text, z=9):
                root.add(node)

        if question is not None:
            q = self.result_text("?", DEG_HI, size=44)
            root.add(Node(q, z=9, fn=question))

        if check_t is not None:
            c0 = self.check_center
            badge = Circle(radius=0.15 * self.S, stroke_width=0, fill_color=OK, fill_opacity=1).move_to([*c0, 0])
            tick = VMobject(stroke_color=LCD, stroke_width=4.5)
            set_path(tick, np.array([[-0.065, 0.0], [-0.018, -0.05], [0.07, 0.055]]) * self.S + c0)

            def fb(T):
                u = prog(T, check_t, check_t + 0.3)
                if u <= 0:
                    return {"op": 0.0}
                return {"s": 0.3 + 0.7 * out_back(u, 2.5), "op": min(1, u * 3) * (1.0 if T < check_end else 0.0)}
            self.check_nodes = [Node(badge, z=9, fn=fb, pivot=c0), Node(tick, z=10, fn=fb, pivot=c0)]
            root.add(*self.check_nodes)
        return root


def scramble(final, k, n, rng):
    """Decoder text: the first round(k / n * len) characters are final, the rest random digits."""
    m = int(round(len(final) * k / n))
    out = list(final[:m])
    for ch in final[m:]:
        out.append(str(rng.integers(0, 10)) if ch.isdigit() else ch)
    return "".join(out)


def decoder_nodes(final, color, t0, t_end, dur, make, z=9, fps=60, seed=11, size=None):
    """Nodes that show scrambled digits resolving left to right over `dur`, then the final value
    until t_end. `make(s, color)` builds a positioned Text."""
    rng = np.random.default_rng(seed + len(final))
    n = max(1, int(round(dur * fps / 2)))          # a new scramble every second frame
    nodes = []
    for k in range(n):
        s = scramble(final, k, n, rng)
        a, b = t0 + k * dur / n, t0 + (k + 1) * dur / n
        nodes.append(Node(make(s, color), z=z, fn=lambda T, a=a, b=b: {"op": 1.0 if a <= T < b else 0.0}))
    nodes.append(Node(make(final, color), z=z,
                      fn=lambda T: {"op": 1.0 if t0 + dur <= T < t_end else 0.0}))
    return nodes


class CountdownRing(DynNode):
    """A gold ring around "=" that fills one step per clock tick."""

    def __init__(self, center, radius, frac_fn, z=7):
        self.c, self.r, self.frac = np.array(center[:2]), radius, frac_fn
        m = VMobject(stroke_color=GOLD, stroke_width=7, fill_opacity=0)
        set_path(m, self.c + np.array([[0, radius], [0.01, radius]]))
        super().__init__(m, z=z)

    def build(self, T):
        f = self.frac(T)
        if f is None or f <= 0.002:
            return False
        a = np.linspace(PI / 2, PI / 2 - TAU * min(f, 1.0), max(3, int(80 * f)))
        set_path(self.mob, self.c + self.r * np.stack([np.cos(a), np.sin(a)], 1))
