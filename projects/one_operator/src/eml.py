"""Pieces of the one-operator film: calculator keys, the 36-key calculator from the paper's Table 1,
the EML gate, value tokens, and small symbols (NAND gate, slide rule, binary tree).

Colour = meaning:
    BLUE   the EML button (the thumbnail's blue key)
    GOLD   the e^x side, e, exponentials
    TEAL   the ln side, logarithms
    GREEN  an unlocked key, a checked result
    PINK   deleted keys, crashes, anything that breaks
    CHALK  structure, DIM context
"""
from manim import *
import numpy as np

from kit import CHALK, DIM, TEAL, GOLD, GREEN, PINK, BG, tracked

BLUE = "#3B8BFF"
KEY_FILL = "#0D111A"
RED = "#FF3B30"          # the thumbnail's headline red

# The paper's Table 1: 8 constants/variables, 20 unary functions, 8 binary operations (36 buttons).
TABLE1 = [
    ("pi", r"\pi"), ("e", r"e"), ("i", r"i"), ("m1", r"-1"), ("one", r"1"), ("two", r"2"),
    ("x", r"x"), ("y", r"y"), ("exp", r"e^{x}"), ("ln", r"\ln"), ("inv", r"1/x"), ("half", r"x/2"),
    ("neg", r"-x"), ("sqrt", r"\sqrt{x}"), ("sqr", r"x^2"), ("sig", r"\sigma"), ("sin", r"\sin"), ("cos", r"\cos"),
    ("tan", r"\tan"), ("asin", r"\arcsin"), ("acos", r"\arccos"), ("atan", r"\arctan"), ("sinh", r"\sinh"),
    ("cosh", r"\cosh"),
    ("tanh", r"\tanh"), ("asinh", r"\mathrm{arsinh}"), ("acosh", r"\mathrm{arcosh}"), ("atanh", r"\mathrm{artanh}"),
    ("plus", r"+"), ("minus", r"-"),
    ("times", r"\times"), ("div", r"\div"), ("log", r"\log_x y"), ("pow", r"x^y"), ("avg", r"\mathrm{avg}"),
    ("hyp", r"\mathrm{hypot}"),
]
KEYS = [k for k, _ in TABLE1]


def T(s, size=40, color=CHALK, **kw):
    m = MathTex(s, font_size=size, **kw)
    m.set_color(color)
    return m


def key(label, w=1.0, h=0.8, color=CHALK, size=40, width=4.0, fill=KEY_FILL, r=0.16):
    """One calculator key: rounded dark tile with a coloured rim and a LaTeX label."""
    body = RoundedRectangle(width=w, height=h, corner_radius=r, stroke_color=color, stroke_width=width,
                            fill_color=fill, fill_opacity=1)
    lab = T(label, size, CHALK) if isinstance(label, str) else label
    if lab.width > w * 0.84:
        lab.scale_to_fit_width(w * 0.84)
    if lab.height > h * 0.7:
        lab.scale_to_fit_height(h * 0.7)
    lab.move_to(body)
    g = VGroup(body, lab)
    g.body, g.lab = body, lab
    return g


def eml_label(size=40, split=False):
    """e^x - ln y with the e^x part GOLD and the ln y part TEAL when split=True."""
    m = MathTex(r"e^{x}", r"-", r"\ln y", font_size=size)
    m.set_color(CHALK)
    if split:
        m[0].set_color(GOLD)
        m[2].set_color(TEAL)
    return m


class Calculator(VGroup):
    """The 36-key calculator. keys[name] -> key mobject; slots[name] -> dashed outline of that key's place."""

    COLS, ROWS = 6, 6

    def __init__(self, center=ORIGIN, kw=0.62, kh=0.46, gap=0.09, screen_h=0.8, label_size=26):
        super().__init__()
        gw = self.COLS * kw + (self.COLS - 1) * gap
        gh = self.ROWS * kh + (self.ROWS - 1) * gap
        pad = 0.22
        W, Hh = gw + 2 * pad, gh + screen_h + 4 * pad + kh
        self.body = RoundedRectangle(width=W, height=Hh, corner_radius=0.22, stroke_color="#4B5661", stroke_width=3,
                                     fill_color="#13171C", fill_opacity=1)
        top = self.body.get_top()[1]
        self.screen = RoundedRectangle(width=gw, height=screen_h, corner_radius=0.08, stroke_color="#3D5640",
                                       stroke_width=2, fill_color="#17221A", fill_opacity=1)
        self.screen.move_to([0, top - pad - screen_h / 2, 0])
        self.keys, self.slots, self.pos = {}, {}, {}
        y0 = self.screen.get_bottom()[1] - pad - kh / 2
        x0 = -gw / 2 + kw / 2
        self.kw, self.kh = kw, kh
        keys = VGroup()
        slots = VGroup()
        for i, (name, tex) in enumerate(TABLE1):
            r, c = divmod(i, self.COLS)
            p = np.array([x0 + c * (kw + gap), y0 - r * (kh + gap), 0])
            self.pos[name] = p
            k = key(tex, kw, kh, color="#4A5560", size=label_size, width=2.0, r=0.07)
            k.move_to(p)
            self.keys[name] = k
            keys.add(k)
            s = DashedVMobject(RoundedRectangle(width=kw, height=kh, corner_radius=0.07, stroke_color="#2C343C",
                                                stroke_width=1.6), num_dashes=14).move_to(p)
            self.slots[name] = s
            slots.add(s)
        self.keygroup, self.slotgroup = keys, slots
        # the wide bar under the grid: where the strange EML button lives
        self.eml_pos = np.array([0, y0 - (self.ROWS - 1) * (kh + gap) - kh / 2 - pad - kh / 2, 0])
        self.eml_w, self.eml_h = gw, kh
        self.eml_slot = DashedVMobject(RoundedRectangle(width=gw, height=kh, corner_radius=0.07,
                                                        stroke_color="#2C343C", stroke_width=1.6),
                                       num_dashes=40).move_to(self.eml_pos)
        self.add(self.body, self.screen, slots, self.eml_slot, keys)
        self.move_to(center)

    def p(self, name):
        if name == "eml":
            return self.eml_slot.get_center()
        return self.slots[name].get_center()


def lit_key(cal, name, color=GREEN, size=26):
    """A copy of key `name` in its unlocked look, at the key's place in calculator `cal`."""
    tex = dict(TABLE1)[name]
    k = key(tex, cal.slots[name].width, cal.slots[name].height, color=color, size=size, width=2.6, r=0.07)
    k.lab.set_color(CHALK)
    k.move_to(cal.p(name))
    return k


def eml_key(cal, size=26, split=True):
    k = key(eml_label(size, split=split), cal.eml_slot.width, cal.eml_slot.height, color=BLUE, width=3.0, r=0.08)
    k.move_to(cal.p("eml"))
    return k


def dim_key(cal, name, size=26):
    """The locked look: dark tile, faint label."""
    tex = dict(TABLE1)[name]
    k = key(tex, cal.slots[name].width, cal.slots[name].height, color="#2C343C", size=size, width=1.6, r=0.07)
    k.lab.set_opacity(0.28)
    k.move_to(cal.p(name))
    return k


class Gate(VGroup):
    """The EML button as a machine: two input slots on top (left feeds e^(.), right feeds ln(.)), output below."""

    def __init__(self, at=ORIGIN, w=2.4, h=0.86, show_formula=True, size=34):
        super().__init__()
        self.body = RoundedRectangle(width=w, height=h, corner_radius=0.18, stroke_color=BLUE, stroke_width=4,
                                     fill_color=KEY_FILL, fill_opacity=1)
        k = h / 0.86
        sw, sh = 0.62 * k, 0.34 * k
        self.sl = RoundedRectangle(width=sw, height=sh, corner_radius=0.08, stroke_color=GOLD, stroke_width=2.5,
                                   fill_color=BG, fill_opacity=1).move_to(self.body.get_top() + LEFT * w * 0.26)
        self.sr = RoundedRectangle(width=sw, height=sh, corner_radius=0.08, stroke_color=TEAL, stroke_width=2.5,
                                   fill_color=BG, fill_opacity=1).move_to(self.body.get_top() + RIGHT * w * 0.26)
        self.lab = eml_label(size, split=True) if show_formula else tracked("EML", 14, BLUE)
        self.lab.move_to(self.body.get_center() + DOWN * 0.08)
        self.out = self.body.get_bottom()
        self.add(self.body, self.sl, self.sr, self.lab)
        self.move_to(at)

    # a point 0.17 below the slot's top edge, so above(slot_pt, token) seats a token on any size of slot
    def left_in(self):
        return self.sl.get_top() + DOWN * 0.17

    def right_in(self):
        return self.sr.get_top() + DOWN * 0.17

    def out_pt(self):
        return self.body.get_bottom()


def token(tex, color=CHALK, size=38, pad=0.14):
    """A value travelling through the machine: a pill with a LaTeX value."""
    v = T(tex, size, CHALK) if isinstance(tex, str) else tex
    w = max(v.width + 2 * pad, 0.52)
    h = max(v.height + 2 * pad * 0.8, 0.46)
    pill = RoundedRectangle(width=w, height=h, corner_radius=min(h / 2, 0.23), stroke_color=color, stroke_width=3,
                            fill_color="#0E1216", fill_opacity=1)
    v.move_to(pill)
    g = VGroup(pill, v)
    g.pill, g.v = pill, v
    return g


def level_tag(n, color=GOLD):
    return VGroup(tracked("LEVEL", 15, color), Text(str(n), font="Montserrat", weight=BOLD, font_size=30,
                                                    color=color)).arrange(RIGHT, buff=0.16)


def nand_gate(at=ORIGIN, s=1.0, color=CHALK, width=3.5):
    """The NAND logic symbol: a D shape with a bubble, two inputs, one output."""
    w, h = 0.9 * s, 0.8 * s
    body = VMobject(stroke_color=color, stroke_width=width)
    arc = Arc(radius=h / 2, start_angle=-PI / 2, angle=PI).shift(RIGHT * (w - h / 2))
    pts_top = [np.array([0, h / 2, 0]), np.array([w - h / 2, h / 2, 0])]
    pts_bot = [np.array([w - h / 2, -h / 2, 0]), np.array([0, -h / 2, 0]), np.array([0, h / 2, 0])]
    body.set_points_as_corners(pts_top)
    body.append_vectorized_mobject(arc)
    tail = VMobject().set_points_as_corners(pts_bot)
    body.append_vectorized_mobject(tail)
    bub = Circle(radius=0.09 * s, stroke_color=color, stroke_width=width).move_to([w + 0.09 * s, 0, 0])
    i1 = Line([-0.3 * s, h * 0.25, 0], [0, h * 0.25, 0], stroke_color=color, stroke_width=width)
    i2 = Line([-0.3 * s, -h * 0.25, 0], [0, -h * 0.25, 0], stroke_color=color, stroke_width=width)
    o = Line([w + 0.18 * s, 0, 0], [w + 0.45 * s, 0, 0], stroke_color=color, stroke_width=width)
    g = VGroup(body, bub, i1, i2, o).move_to(at)
    return g


def node_box(at, s=0.34, color=BLUE, fill=KEY_FILL, width=2.5):
    return RoundedRectangle(width=s, height=s * 0.78, corner_radius=s * 0.18, stroke_color=color, stroke_width=width,
                            fill_color=fill, fill_opacity=1).move_to(at)


def binary_tree(root, depth, dx, dy, leaf_labels=None, s=0.34, color=BLUE, edge=DIM, seed=2, size=18):
    """A full binary tree of identical EML nodes; root at the bottom, leaves on top (values flow down).
    Returns (nodes VGroup, edges VGroup, leaves VGroup)."""
    rng = np.random.default_rng(seed)
    nodes, edges, leaves = VGroup(), VGroup(), VGroup()

    def build(p, d, w):
        nodes.add(node_box(p, s, color))
        if d == 0:
            return
        for sgn in (-1, 1):
            q = p + np.array([sgn * w, dy, 0])
            if d == 1:
                lab = rng.choice(leaf_labels) if leaf_labels else "1"
                lf = T(lab, size, CHALK if lab == "1" else GOLD).move_to(q)
                leaves.add(lf)
                edges.add(Line(p + UP * s * 0.39, lf.get_bottom() + DOWN * 0.04, stroke_color=edge, stroke_width=1.6))
            else:
                edges.add(Line(p + UP * s * 0.39, q + DOWN * s * 0.39, stroke_color=edge, stroke_width=1.6))
                build(q, d - 1, w / 2)

    build(np.array(root, float), depth, dx)
    return nodes, edges, leaves


def strike(m, color=PINK, width=4):
    return Line(m.get_corner(DL) + LEFT * 0.04, m.get_corner(UR) + RIGHT * 0.04, stroke_color=color,
                stroke_width=width)


def countdown_ring(at, r=0.5, color=GOLD):
    base = Circle(radius=r, stroke_color="#2C343C", stroke_width=5).move_to(at)
    return base


# ------------------------------------------------------------------ the hook's calculator (thumbnail look)
LCD_FILL, LCD_RIM, LCD_INK = "#17221A", "#3D5640", "#A7D9A0"
CAP_FILL, CAP_RIM, SKIRT = "#1D232A", "#56616C", "#090B0E"


def cap_key(label, w, h, rim=CAP_RIM, size=22, width=2.0, r=0.07, depth=0.045, fill=CAP_FILL):
    """A key cap with depth: dark skirt under it, a faint shine along the top, LaTeX (or mobject) label.
    .body is the cap outline (for pulses), .lab the label."""
    skirt = RoundedRectangle(width=w, height=h, corner_radius=r, stroke_width=0, fill_color=SKIRT,
                             fill_opacity=1).shift(DOWN * depth)
    body = RoundedRectangle(width=w, height=h, corner_radius=r, stroke_color=rim, stroke_width=width,
                            fill_color=fill, fill_opacity=1)
    shine = Line(LEFT * (w / 2 - r - 0.02), RIGHT * (w / 2 - r - 0.02), stroke_color="#A5B0BA", stroke_width=1.4,
                 stroke_opacity=0.35).shift(UP * (h / 2 - 0.035))
    lab = T(label, size, CHALK) if isinstance(label, str) else label
    if lab.width > w * 0.82:
        lab.scale_to_fit_width(w * 0.82)
    if lab.height > h * 0.68:
        lab.scale_to_fit_height(h * 0.68)
    lab.move_to(body)
    g = VGroup(skirt, body, shine, lab)
    g.body, g.lab, g.skirt = body, lab, skirt
    return g


def socket(w, h, r=0.07):
    """The empty hole a key leaves: recessed well with a little plus-shaped stem."""
    well = RoundedRectangle(width=w, height=h, corner_radius=r, stroke_color="#222930", stroke_width=1.5,
                            fill_color="#06080A", fill_opacity=1)
    s = min(w, h) * 0.18
    stem = VGroup(Line(LEFT * s, RIGHT * s), Line(DOWN * s, UP * s)).set_stroke("#353D46", 3)
    ring = Circle(radius=s * 0.55, stroke_color="#2A3139", stroke_width=1.5)
    return VGroup(well, ring, stem)


class HookCalc(VGroup):
    """The hook's calculator, drawn like the thumbnail: soft shadow, bevelled body, green LCD, 34 function keys
    (the paper's Table 1 without 1 and e^x) with depth, and two big keys at the bottom: the 1 key and the EML key.
    keys[name], slots[name] (sockets), p(name); big1 / bigE are the two survivors (labelled "?" at first)."""

    COLS = 6

    def __init__(self, center=ORIGIN, kw=0.74, kh=0.40, gap=0.09, screen_h=0.72, big_h=1.0, label_size=22):
        super().__init__()
        names = [n for n in KEYS if n not in ("one", "exp")]
        rows = (len(names) + self.COLS - 1) // self.COLS
        gw = self.COLS * kw + (self.COLS - 1) * gap
        gh = rows * kh + (rows - 1) * gap
        pad = 0.22
        W, Hh = gw + 2 * pad, screen_h + gh + big_h + 4 * pad + 0.06
        self.kw, self.kh, self.gw = kw, kh, gw
        shadow = VGroup(*[RoundedRectangle(width=W + 0.16 * i, height=Hh + 0.1 * i, corner_radius=0.32 + 0.06 * i,
                                           stroke_width=0, fill_color=BLACK, fill_opacity=0.16)
                          .shift(DOWN * 0.14 + RIGHT * 0.06) for i in range(4)])
        self.body = RoundedRectangle(width=W, height=Hh, corner_radius=0.3, stroke_color="#4B5661", stroke_width=3,
                                     fill_color="#13171C", fill_opacity=1)
        bevel = RoundedRectangle(width=W - 0.14, height=Hh - 0.14, corner_radius=0.24, stroke_color="#232A31",
                                 stroke_width=2)
        rim_hi = Line(LEFT * (W / 2 - 0.4), RIGHT * (W / 2 - 0.4), stroke_color="#7B8792", stroke_width=2,
                      stroke_opacity=0.45).shift(UP * (Hh / 2 - 0.05))
        top = Hh / 2
        self.screen = RoundedRectangle(width=gw, height=screen_h, corner_radius=0.08, stroke_color=LCD_RIM,
                                       stroke_width=2.5, fill_color=LCD_FILL, fill_opacity=1)
        self.screen.move_to([0, top - pad - screen_h / 2, 0])
        glow = VGroup(*[RoundedRectangle(width=gw - 0.06 * i, height=screen_h - 0.06 * i, corner_radius=0.07,
                                         stroke_color="#6FA56C", stroke_width=5, stroke_opacity=0.05 + 0.02 * i)
                        .move_to(self.screen) for i in range(1, 4)])
        glare = Polygon([-gw / 2 + 0.3, screen_h / 2 - 0.06, 0], [-gw / 2 + 0.75, screen_h / 2 - 0.06, 0],
                        [-gw / 2 + 0.45, -screen_h / 2 + 0.06, 0], [-gw / 2 + 0.0 + 0.05, -screen_h / 2 + 0.06, 0],
                        stroke_width=0, fill_color=WHITE, fill_opacity=0.04).move_to(self.screen.get_center() + LEFT * (gw / 2 - 0.6))
        self.keys, self.slots, self.pos = {}, {}, {}
        y0 = self.screen.get_bottom()[1] - pad - kh / 2
        keys, slots = VGroup(), VGroup()
        for i, name in enumerate(names):
            r, c = divmod(i, self.COLS)
            n_in_row = min(self.COLS, len(names) - r * self.COLS)
            x = (c - (n_in_row - 1) / 2) * (kw + gap)
            p = np.array([x, y0 - r * (kh + gap), 0])
            self.pos[name] = p
            s = socket(kw, kh).move_to(p)
            self.slots[name] = s[0]
            slots.add(s)
            k = cap_key(dict(TABLE1)[name], kw, kh, size=label_size).move_to(p)
            self.keys[name] = k
            keys.add(k)
        yb = y0 - (rows - 1) * (kh + gap) - kh / 2 - pad - big_h / 2
        w1 = gw * 0.3
        wE = gw - w1 - 0.16
        self.big1 = cap_key(Text("?", font="Montserrat Black", font_size=64, color=CHALK), w1, big_h, rim=CHALK,
                            width=5, r=0.16, depth=0.07)
        self.big1.move_to([-gw / 2 + w1 / 2, yb, 0])
        self.bigE = cap_key(Text("?", font="Montserrat Black", font_size=64, color=CHALK), wE, big_h, rim=BLUE,
                            width=5, r=0.16, depth=0.07)
        self.bigE.move_to([gw / 2 - wE / 2, yb, 0])
        self.big_sockets = VGroup(socket(w1, big_h, 0.16).move_to(self.big1), socket(wE, big_h, 0.16).move_to(self.bigE))
        self.keygroup, self.slotgroup = keys, slots
        self.frame = VGroup(shadow, self.body, bevel, rim_hi, self.screen, glow, glare)
        self.add(self.frame, slots, self.big_sockets, keys, self.big1, self.bigE)
        self.move_to(center)

    def p(self, name):
        return self.slots[name].get_center()

    def keypad_center(self):
        return self.slotgroup.get_center()
