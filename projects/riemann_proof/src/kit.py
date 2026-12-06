"""NEUTRON AND NUMBERS dark-style kit: our own character, set, props, media recipes and layouts.

Learned from the reference study (/mnt/project-files/style_study/), built as original designs:
nothing here copies the references' characters or art.

    Nu      the channel's stick figure: a chalk ring head with an orbiting neutron dot, two
            eyes that carry the emotion, thin mono-line limbs on a joint rig. Poses are data
            (POSES), so a scene says nu.pose("lean_in") and the rig does the rest.
    Shade   the foil: a tall dark silhouette with a rim-light outline and two amber eye slits.
            Represents "the system", "the house", "the intuition that fools you".
    Set     a dark stage floor, one overhead light cone with a light pool, floating dust.
    Props   coins, value blocks (bars the character can stand on), a hanging chalk slate
            (the diegetic anchor that holds the rule of the game).
    Media   archival card, typeset document with highlighter, silhouette history scene,
            serif lower third and quote.
"""
from manim import *
import numpy as np

# ---------------------------------------------------------------- palette (dark chalk)
BG = "#08080B"
CHALK = "#ECE8DF"      # characters, structure
DIM = "#7E888E"        # context
TEAL = "#4DB6C6"       # the quantity we follow
GOLD = "#E9B949"       # gains, light, value
COPPER = "#C9683E"     # losses
GREEN = "#3FCCA4"      # checked answer
PINK = "#EC6A86"       # error / danger
AMBER_EYE = "#F2A93B"
FLOOR = "#15191F"
FLOOR_EDGE = "#2A323B"
PAPER = "#E9DFC8"

HAND = "Gaegu"                  # handwritten mono-line (labels and maths)
SERIF = "Cormorant Garamond"    # documentary layer only


def hand(s, size=40, color=CHALK, **kw):
    return Text(s, font=HAND, font_size=size, color=color, **kw)


def serif(s, size=30, color=CHALK, **kw):
    return Text(s, font=SERIF, font_size=size, color=color, **kw)


def tracked(s, size=14, color=DIM, spacing=0.06):
    """Tracked small caps caption (FLIP 3 OF 100, GOTTINGEN 1859)."""
    t = VGroup(*[Text(c, font="Montserrat", font_size=size, color=color, weight=BOLD) if c != " "
                 else Text("i", font_size=size).set_opacity(0) for c in s.upper()])
    t.arrange(RIGHT, buff=spacing, aligned_edge=DOWN)
    caps = [m for m, c in zip(t, s.upper()) if c.isalnum()]
    if caps:
        top, bot = max(m.get_top()[1] for m in caps), min(m.get_bottom()[1] for m in caps)
        for m, c in zip(t, s.upper()):
            if c in "·•-–":
                m.set_y((top + bot) / 2)
            elif c in "'’\"":
                m.align_to(caps[0], UP)
    return t


# ---------------------------------------------------------------- the character rig
def _dir(deg):
    """Unit vector of a limb hanging straight down, swung forward (CCW) by deg degrees."""
    a = np.deg2rad(deg)
    return np.array([np.sin(a), -np.cos(a), 0.0])


# Angles in degrees for a figure facing right. Arms are measured from hanging down, relative
# to the torso; forearms relative to the upper arm (positive bends forward/up); thighs from
# hanging down (absolute); shins relative to the thigh (negative = knee bends back).
POSES = {
    "stand":    dict(torso=0, head=0, sh_b=-8, el_b=6, sh_f=8, el_f=6, hip_b=-5, kn_b=0, hip_f=5, kn_f=0, eyes="neutral"),
    "lean_in":  dict(torso=20, head=8, sh_b=25, el_b=25, sh_f=45, el_f=35, hip_b=-6, kn_b=-6, hip_f=10, kn_f=-4, eyes="wide"),
    "think":    dict(torso=-4, head=12, sh_b=-25, el_b=95, sh_f=18, el_f=158, hip_b=-4, kn_b=0, hip_f=6, kn_f=0, eyes="up"),
    "point":    dict(torso=4, head=0, sh_b=-10, el_b=10, sh_f=88, el_f=4, hip_b=-8, kn_b=0, hip_f=8, kn_f=0, eyes="neutral"),
    "cheer":    dict(torso=-4, head=-10, sh_b=-122, el_b=-30, sh_f=122, el_f=30, hip_b=-10, kn_b=0, hip_f=10, kn_f=0, eyes="happy"),
    "shrug":    dict(torso=0, head=12, sh_b=-40, el_b=-95, sh_f=40, el_f=95, hip_b=-5, kn_b=0, hip_f=5, kn_f=0, eyes="flat"),
    "shock":    dict(torso=-12, head=-6, sh_b=-105, el_b=-45, sh_f=105, el_f=45, hip_b=-14, kn_b=-8, hip_f=12, kn_f=-4, eyes="wide"),
    "slump":    dict(torso=22, head=28, sh_b=4, el_b=2, sh_f=8, el_f=4, hip_b=-3, kn_b=-4, hip_f=3, kn_f=-4, eyes="sad"),
    "present":  dict(torso=-2, head=-4, sh_b=-8, el_b=8, sh_f=62, el_f=55, hip_b=-6, kn_b=0, hip_f=6, kn_f=0, eyes="happy"),
    "walk_a":   dict(torso=6, head=0, sh_b=28, el_b=20, sh_f=-26, el_f=10, hip_b=-22, kn_b=-10, hip_f=22, kn_f=-2, eyes="neutral"),
    "walk_b":   dict(torso=6, head=0, sh_b=-26, el_b=10, sh_f=28, el_f=20, hip_b=22, kn_b=-2, hip_f=-22, kn_f=-10, eyes="neutral"),
    "sit":      dict(torso=8, head=6, sh_b=35, el_b=40, sh_f=55, el_f=35, hip_b=86, kn_b=-88, hip_f=92, kn_f=-92, eyes="neutral"),
    "defeated": dict(torso=-8, head=40, sh_b=40, el_b=35, sh_f=55, el_f=30, hip_b=62, kn_b=-128, hip_f=70, kn_f=-128, eyes="sad"),
}


class Nu(VGroup):
    """Our stick figure. Nu(pose, at, facing, scale, ground=True).

    at is the feet point (ground=True) or the pelvis (ground=False, for sitting on a block).
    Build a new Nu per pose; tween with pose_tween()."""

    HEAD_R, NECK, TORSO = 0.27, 0.07, 0.86
    UPPER, FORE, THIGH, SHIN = 0.44, 0.42, 0.5, 0.52

    def __init__(self, pose="stand", at=ORIGIN, facing=1, scale=1.0, ground=True, color=CHALK,
                 width=7.0, orbit_phase=0.6, dim=1.0, **kw):
        super().__init__(**kw)
        p = dict(POSES[pose]) if isinstance(pose, str) else dict(pose)
        self.p, self.facing, self.k = p, facing, scale
        f = facing
        P = np.zeros(3)                                    # pelvis
        tdir = np.array([np.sin(np.deg2rad(p["torso"])) * f, np.cos(np.deg2rad(p["torso"])), 0])
        N = P + self.TORSO * tdir                          # neck base
        hd = p["torso"] + p["head"]
        hdir = np.array([np.sin(np.deg2rad(hd)) * f, np.cos(np.deg2rad(hd)), 0])
        H = N + (self.NECK + self.HEAD_R) * hdir           # head centre
        S = N - 0.12 * tdir                                # shoulders

        def arm(sh, el):
            a1 = p["torso"] + sh
            E = S + self.UPPER * np.array([_dir(a1)[0] * f, _dir(a1)[1], 0])
            a2 = a1 + el
            W = E + self.FORE * np.array([_dir(a2)[0] * f, _dir(a2)[1], 0])
            return [S, E, W]

        def leg(hip, kn):
            K = P + self.THIGH * np.array([_dir(hip)[0] * f, _dir(hip)[1], 0])
            a2 = hip + kn
            F = K + self.SHIN * np.array([_dir(a2)[0] * f, _dir(a2)[1], 0])
            return [P, K, F]

        def limb(pts, op=1.0):
            m = VMobject(stroke_color=color, stroke_width=width * scale, stroke_opacity=op * dim)
            m.set_points_as_corners(pts)
            m.joint_type = LineJointType.ROUND
            m.cap_style = CapStyleType.ROUND
            return m

        back = VGroup(limb(arm(p["sh_b"], p["el_b"]), 0.62), limb(leg(p["hip_b"], p["kn_b"]), 0.62))
        body = limb([P, N])
        front = VGroup(limb(leg(p["hip_f"], p["kn_f"])), limb(arm(p["sh_f"], p["el_f"])))
        head = Circle(radius=self.HEAD_R, stroke_color=color, stroke_width=width * 0.9 * scale,
                      stroke_opacity=dim).move_to(H)
        head.set_fill(BG, opacity=1)
        # the neutron: a faint tilted orbit and a bright dot (our signature, can circle as idle)
        orb = Ellipse(width=self.HEAD_R * 3.1, height=self.HEAD_R * 1.0, stroke_color=TEAL,
                      stroke_width=2 * scale, stroke_opacity=0.45 * dim).rotate(0.42 * f).move_to(H)
        ang = orbit_phase * TAU
        dot_pt = H + rotate_vector(np.array([np.cos(ang) * self.HEAD_R * 1.55, np.sin(ang) * self.HEAD_R * 0.5, 0]), 0.42 * f)
        neutron = Dot(dot_pt, radius=0.045, color=TEAL).set_opacity(dim)
        eyes = self._eyes(p.get("eyes", "neutral"), H, hd, f, color, scale, dim)
        self.add(back, body, front, head, eyes, orb, neutron)
        self.parts = dict(back=back, body=body, front=front, head=head, eyes=eyes, orbit=orb, neutron=neutron)
        self.H, self.P = H, P
        # place
        self.scale(scale, about_point=ORIGIN)
        if ground:
            low = min(m.get_bottom()[1] for m in (*back, *front))
            self.shift(np.array(at) - np.array([P[0] * scale, low, 0]))
        else:
            self.shift(np.array(at))

    def _eyes(self, kind, H, hd, f, color, k, dim):
        r = self.HEAD_R
        c = H + np.array([0.09 * f, 0.02, 0])
        L, R = c + LEFT * 0.075, c + RIGHT * 0.075
        g = VGroup()
        w = 3.2 * k
        if kind in ("neutral", "up", "wide"):
            rad = 0.034 if kind == "wide" else 0.026
            off = UP * 0.04 if kind == "up" else ORIGIN
            g.add(Dot(L + off, radius=rad, color=color), Dot(R + off, radius=rad, color=color))
        elif kind == "happy":
            for q in (L, R):
                g.add(Arc(radius=0.04, start_angle=0, angle=PI, stroke_color=color, stroke_width=w).move_to(q))
        elif kind == "sad":
            for q, s in ((L, 1), (R, -1)):
                g.add(Dot(q + DOWN * 0.03, radius=0.022, color=color))
                g.add(Line(q + UP * 0.045 + LEFT * 0.04 * s, q + UP * 0.07 + RIGHT * 0.04 * s,
                           stroke_color=color, stroke_width=w * 0.8))
        elif kind == "flat":
            for q in (L, R):
                g.add(Line(q + LEFT * 0.03, q + RIGHT * 0.03, stroke_color=color, stroke_width=w))
        return g.set_opacity(dim)


def pose_mix(a, b, t):
    pa, pb = POSES[a] if isinstance(a, str) else a, POSES[b] if isinstance(b, str) else b
    out = {k: pa[k] + (pb[k] - pa[k]) * t for k in pa if k != "eyes"}
    out["eyes"] = pa["eyes"] if t < 0.5 else pb["eyes"]
    return out


def pose_tween(scene, a, b, run_time=0.6, **nu_kw):
    """Animate the rig from pose a to pose b (returns the final Nu, already on screen)."""
    tr = ValueTracker(0)
    fig = always_redraw(lambda: Nu(pose_mix(a, b, smooth(tr.get_value())), **nu_kw))
    scene.add(fig)
    scene.play(tr.animate.set_value(1), run_time=run_time, rate_func=linear)
    scene.remove(fig)
    final = Nu(b, **nu_kw)
    scene.add(final)
    return final


# ---------------------------------------------------------------- the foil
def shade(at=ORIGIN, height=3.2, facing=-1):
    """A tall dark silhouette with a rim light and two amber eye slits (no mouth, no face)."""
    h = height
    pts = [(-0.55, 0), (-0.62, 0.55), (-0.7, 1.45), (-0.62, 1.95), (-0.38, 2.15), (-0.22, 2.3),
           (-0.26, 2.62), (-0.18, 2.92), (0, 3.0), (0.18, 2.92), (0.26, 2.62), (0.22, 2.3),
           (0.38, 2.15), (0.62, 1.95), (0.7, 1.45), (0.62, 0.55), (0.55, 0)]
    s = h / 3.0
    body = Polygon(*[np.array([x * s, y * s, 0]) for x, y in pts], stroke_color="#5B6670",
                   stroke_width=2.2, fill_color="#0D0F13", fill_opacity=1)
    body.round_corners(0.08)
    eyes = VGroup(*[Line(LEFT * 0.07, RIGHT * 0.07, stroke_color=AMBER_EYE, stroke_width=6)
                    .rotate(0.25 * sgn).move_to(np.array([0.1 * sgn * s, 2.62 * s, 0])) for sgn in (-1, 1)])
    glow = VGroup(*[e.copy().set_stroke(width=18, opacity=0.18) for e in eyes])
    g = VGroup(body, glow, eyes)
    g.shift(np.array(at) - body.get_bottom())
    return g


# ---------------------------------------------------------------- the set
def light_cone(top=UP * 4.2, floor_y=-2.2, spread=2.8, color="#FFE7B0", strength=0.10, layers=16):
    """An overhead light: stacked soft trapezoids plus an elliptical pool on the floor."""
    g = VGroup()
    for i in range(layers):
        k = 1 - i / layers
        w_top, w_bot = 0.15 + 0.1 * k, spread * (0.55 + 0.45 * k)
        g.add(Polygon(top + LEFT * w_top, top + RIGHT * w_top,
                      np.array([w_bot, floor_y, 0]) + RIGHT * top[0], np.array([-w_bot, floor_y, 0]) + RIGHT * top[0],
                      stroke_width=0, fill_color=color, fill_opacity=strength / layers * 1.6))
    for i in range(6):
        g.add(Ellipse(width=spread * 2.3 * (1 - i * 0.12), height=0.55 * (1 - i * 0.12), stroke_width=0,
                      fill_color=color, fill_opacity=0.035).move_to(np.array([top[0], floor_y, 0])))
    return g


def stage_floor(y=-2.2, depth=1.5, color=FLOOR):
    f = Polygon([-8, y, 0], [8, y, 0], [8, y - depth, 0], [-8, y - depth, 0], stroke_width=0,
                fill_color=color, fill_opacity=1)
    edge = Line([-8, y, 0], [8, y, 0], stroke_color=FLOOR_EDGE, stroke_width=2)
    return VGroup(f, edge)


def dust(n=60, seed=3, box=(-7, 7, -2, 4), color="#FFF3D6"):
    rng = np.random.default_rng(seed)
    return VGroup(*[Dot([rng.uniform(*box[:2]), rng.uniform(*box[2:]), 0], radius=rng.uniform(0.006, 0.02),
                        color=color).set_opacity(rng.uniform(0.15, 0.5)) for _ in range(n)])


# ---------------------------------------------------------------- props
def coin(at=ORIGIN, r=0.32, kind="gold", label=None):
    fill, rim = (GOLD, "#F7D98A") if kind == "gold" else (COPPER, "#E6956C")
    glow = VGroup(*[Circle(radius=r * (1.3 + 0.35 * i), stroke_width=0, fill_color=fill, fill_opacity=0.10 - 0.025 * i)
                    for i in range(4)])
    face = Circle(radius=r, stroke_color=rim, stroke_width=3, fill_color=fill, fill_opacity=1)
    inner = Circle(radius=r * 0.74, stroke_color=rim, stroke_width=1.5, stroke_opacity=0.8)
    mark = hand(label or ("+" if kind == "gold" else "−"), size=int(r * 90), color="#3A2A10")
    if mark.width > 1.35 * r:
        mark.scale_to_fit_width(1.35 * r)
    mark.move_to(face)
    return VGroup(glow, face, inner, mark).move_to(at)


def block(base, height, width=0.9, color=PAPER, label=None, label_color=GOLD):
    """A value block standing on base (a bar the character can climb)."""
    b = Rectangle(width=width, height=height, stroke_color="#FFF6E0", stroke_width=1.5,
                  fill_color=color, fill_opacity=0.92)
    b.move_to(np.array(base) + UP * height / 2)
    shade_side = Rectangle(width=width * 0.18, height=height, stroke_width=0, fill_color="#B9AA88",
                           fill_opacity=0.6).align_to(b, RIGHT).align_to(b, DOWN)
    g = VGroup(b, shade_side)
    if label:
        g.add(hand(label, 40, label_color).next_to(b, UP, buff=0.16))
    return g


def slate(rule, at=UP * 3.0, width=3.2):
    """The diegetic anchor: a small hanging chalk slate that holds the rule of the game."""
    board = RoundedRectangle(width=width, height=0.95, corner_radius=0.08, stroke_color="#4A5560",
                             stroke_width=3, fill_color="#12171C", fill_opacity=1)
    txt = hand(rule, 40, CHALK).move_to(board)
    strings = VGroup(Line(board.get_corner(UL) + RIGHT * 0.25, board.get_top() + UP * 1.4, stroke_color="#3A434C", stroke_width=1.5),
                     Line(board.get_corner(UR) + LEFT * 0.25, board.get_top() + UP * 1.4, stroke_color="#3A434C", stroke_width=1.5))
    return VGroup(strings, board, txt).move_to(at)


def counter(value, caption, at=UL, color=GOLD):
    """Big running value with a tiny tracked caption under it (top-left by default)."""
    v = hand(value, 64, color)
    c = tracked(caption, 12, DIM)
    g = VGroup(v, c).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    return g.to_corner(at, buff=0.45)


# ---------------------------------------------------------------- documentary layer
def lower_third(name, place, at=DL):
    n = serif(name.upper(), 34, CHALK)
    rule = Line(ORIGIN, RIGHT * max(n.width, 2.2), stroke_color=DIM, stroke_width=1)
    p = tracked(place, 11, "#B7B0A2")
    g = VGroup(n, rule, p).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    return g.to_corner(at, buff=0.6)


def quote(lines, attribution, at=RIGHT * 3.6 + UP * 0.6, size=30):
    mark = serif("“", 64, GOLD).set_opacity(0.85)
    body = VGroup(*[Text(l, font=SERIF, slant=ITALIC, font_size=size, color=CHALK) for l in lines]
                  ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    rule = Line(ORIGIN, RIGHT * 0.5, stroke_color=DIM, stroke_width=1)
    att = tracked(attribution, 10, DIM)
    foot = VGroup(rule, att).arrange(RIGHT, buff=0.12)
    g = VGroup(body, foot).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    mark.next_to(body, UL, buff=0.02).shift(RIGHT * 0.15 + DOWN * 0.15)
    return VGroup(mark, g).move_to(at)


def highlighter(mob, color="#F5C842", opacity=0.55, pad=0.05):
    r = Rectangle(width=mob.width + 2 * pad, height=mob.height + 2 * pad, stroke_width=0,
                  fill_color=color, fill_opacity=opacity).move_to(mob)
    return r  # animate with GrowFromEdge(r, LEFT)


def vignette_overlay(strength=0.75, rings=48):
    g = VGroup()
    for i in range(rings):
        k = i / rings
        g.add(Annulus(inner_radius=7.2 - 3.2 * k, outer_radius=9.5, stroke_width=0, fill_color=BLACK,
                      fill_opacity=strength / rings * 1.3))
    return g.stretch(0.62, 1)


def euler(size=150, color=CHALK):
    """e^(i pi) + 1 = 0 in the hand font with a real superscript (Text has no ^)."""
    e = hand("e", size, color)
    ex = hand("iπ", int(size * 0.58), color).next_to(e, UR, buff=0.02).shift(DOWN * e.height * 0.32)
    rest = hand("+ 1 = 0", size, color).next_to(e, RIGHT, buff=0.3 * size / 44 + ex.width).align_to(e, DOWN)
    return VGroup(e, ex, rest)
