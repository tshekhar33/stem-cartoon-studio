"""Odds That Lie: the series kit. Reuses the Chasing Pi Facebook kit (paper, captions, headlines, gates) and adds
Pip the presenter, 3D dice that tumble and land on a chosen face, flipping coins, and the seven series icons."""
import sys
from pathlib import Path
import numpy as np
from manim import *

KIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT_DIR)); sys.path.insert(0, str(KIT_DIR.parent / "chasing_pi"))
import fbkit  # noqa: E402
from fbkit import (paper, tex, head, fit, two, swap, bleed, captions, caption_chunks, load_audio, make_w, FBScene,  # noqa: E402,F401
                   CX, HY, INK, TEAL, YELLOW, CORAL, GOLD, BG, TEXT_ONLY, HEAD_TOP)
from stickman import Pip, voice_envelope, stress_beats, rot_x, rot_y, rot_z, ease, ease_back, smooth, bump  # noqa: E402,F401

SERIES = 'ODDS THAT LIE'
DIE_A, DIE_B = '#FFFDF7', '#D7F0EE'          # die faces: cream (first die), pale teal (second die)
D = np.pi / 180


def odds_tag(n, total=7):
    t = Text(f'{SERIES}  ·  {n}/{total}', font='Inter', weight=BOLD, font_size=22, color=INK)
    box = RoundedRectangle(corner_radius=.16, width=t.width + .45, height=t.height + .28, stroke_width=0).set_fill(YELLOW, .9)
    return VGroup(box, t).move_to([3.15 - (t.width + .45) / 2, -3.72, 0])


class OddsScene(FBScene):
    """FBScene with Pip in place of Delta. Pip's mouth follows the narration, and he nods on stressed words."""
    PIP_X, PIP_SCALE, FLOOR = -3.0, 1.2, -3.9

    def setup_odds(self, here, yaw=0.):
        self.drift = []; self.always_update_mobjects = True; self.here = here
        self.TL, self.WT, self.LINE = load_audio(here); self.w = make_w(self.WT); self.TOTAL = self.TL['duration'] + self.TAIL
        self.add(paper())
        self.caps = captions(self, caption_chunks(self.WT, self.LINE, [l['id'] for l in self.TL['lines'] if l['id'] != 'h1'], phrases=self.PHRASES))
        self.tag = odds_tag(self.EP)
        self.pip = Pip(lambda: self.renderer.time, x=self.PIP_X, floor=self.FLOOR, scale=self.PIP_SCALE, yaw=yaw,
                       env=voice_envelope(here / 'audio' / 'narration.wav'),
                       beats=stress_beats(self.WT, [l['id'] for l in self.TL['lines']]))
        for l in self.TL['lines']: self.pip.talking(l['start'] - .04, l['end'] + .06)
        self.pipm = self.pip.mob() if not TEXT_ONLY else VGroup()          # Pip is decoration: hidden in the text-only proof

    def front(self, *extra): self.bring_to_front(*extra, self.pipm, self.caps, self.tag)

    def gesture(self, kind='up'):
        p, t = self.pip, self.t
        p.arm(t, 'L', 'up', .3); p.expression(t, 'grin'); p.arm(t + .55, 'L', 'rest', .45); p.expression(t + 1.0, 'smile')
        self.wait(.6)


# ---------------------------------------------------------------- dice: a real cube, tumbling, landing on a chosen face
FACES = {1: (0, 1, 0), 6: (0, -1, 0), 2: (0, 0, 1), 5: (0, 0, -1), 3: (1, 0, 0), 4: (-1, 0, 0)}     # opposite faces sum to 7
AXES = {(0, 1, 0): ((1, 0, 0), (0, 0, -1)), (0, -1, 0): ((1, 0, 0), (0, 0, 1)), (0, 0, 1): ((1, 0, 0), (0, 1, 0)),
        (0, 0, -1): ((-1, 0, 0), (0, 1, 0)), (1, 0, 0): ((0, 0, -1), (0, 1, 0)), (-1, 0, 0): ((0, 0, 1), (0, 1, 0))}
PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, -1), (-1, 1), (1, -1), (1, 1)],
        5: [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}
TOP = {1: np.eye(3), 6: rot_x(np.pi), 2: rot_x(-np.pi / 2), 5: rot_x(np.pi / 2), 3: rot_z(np.pi / 2), 4: rot_z(-np.pi / 2)}
VIEW = rot_x(36 * D)                          # we look down on the table, so the top face (the roll) reads


def axis_rot(axis, a):
    k = np.array(axis, float); k /= np.linalg.norm(k); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K


def die_mob(center, size, R, face=DIE_A, pip=INK):
    """A cube drawn with its visible faces (shaded by angle) and round pips, foreshortened properly."""
    g = VGroup(); h = .5; M = VIEW @ R; faces = []
    for v, n in FACES.items():
        nz = (M @ np.array(n, float))[2]
        if nz <= .02: continue
        u, w = (np.array(a, float) for a in AXES[n]); c = np.array(n, float) * h
        def P(p): q = M @ p; return np.array([center[0] + size * q[0], center[1] + size * q[1], 0])
        quad = [c + h * (a * u + b * w) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        shade = interpolate_color(ManimColor(face), ManimColor('#B9B2A3'), .45 * (1 - nz))
        poly = Polygon(*[P(p) for p in quad], color=INK, stroke_width=4.5 * size / .6, joint_type=LineJointType.ROUND).set_fill(shade, 1)
        pips = VGroup()
        for a, b in PIPS[v]:
            pc = c + .5 * h * (a * u + b * w)
            pts = [P(pc + .105 * (np.cos(th) * u + np.sin(th) * w)) for th in np.linspace(0, TAU, 12, endpoint=False)]
            pips.add(Polygon(*pts, stroke_width=0).set_fill(pip, 1))
        faces.append((nz, VGroup(poly, pips)))
    for _, f in sorted(faces, key=lambda x: x[0]): g.add(f)
    return g


class Toss:
    """A die thrown from p0 at t0, landing at p1 at t1 with the value `top` up; one bounce, then it settles."""
    def __init__(self, t0, t1, p0, p1, top, size=.5, spin=3.2, axis=(1, .3, .6), yaw=20., peak=1.6, face=DIE_A):
        self.t0, self.t1, self.size, self.face = t0, t1, size, face
        self.p0, self.p1 = np.array([p0[0], p0[1], 0.]), np.array([p1[0], p1[1], 0.])
        self.Rf = rot_y(yaw * D) @ TOP[top]; self.axis = axis; self.spin = spin * TAU; self.peak = peak

    def state(self, t):
        u = (t - self.t0) / (self.t1 - self.t0)
        if u <= 0: return self.p0, axis_rot(self.axis, self.spin) @ self.Rf
        if u <= 1:
            pos = self.p0 + (self.p1 - self.p0) * u + np.array([0, 4 * self.peak * u * (1 - u), 0])
            return pos, axis_rot(self.axis, self.spin * (1 - u) ** 1.3 + .5) @ self.Rf
        s = t - self.t1; hop = .32 * bump(s / .32); wob = .5 * np.exp(-s * 7) * np.cos(s * 22)
        return self.p1 + np.array([.12 * smooth(s / .32), hop, 0]), axis_rot(self.axis, wob * (1 if s < .32 else .5)) @ self.Rf

    def mob(self, time_fn, held=None):
        """held: (pip, side) to sit in the hand before t0."""
        def f():
            t = time_fn(); pos, R = self.state(t)
            if held and t < self.t0: pos = held[0].hand(t, held[1]) + np.array([0, .1, 0])
            return die_mob(pos, self.size, R, self.face)
        return always_redraw(f)


def die_icon(v, size=.42, face=DIE_A, yaw=18.): return die_mob((0, 0), size, rot_y(yaw * D) @ TOP[v], face)


# ---------------------------------------------------------------- coins
def coin_mob(center, r, angle, color=GOLD):
    """A coin seen edge-on as it spins: angle 0 shows heads, pi shows tails."""
    c = np.cos(angle); h = max(abs(c), .06) * r * 2
    disc = Ellipse(width=2 * r, height=h, color='#8A6510', stroke_width=5).set_fill(color, 1).move_to([center[0], center[1], 0])
    g = VGroup(disc)
    if abs(c) > .35:
        L = Text('H' if c > 0 else 'T', font='Inter', weight=BOLD, font_size=48, color='#5C4208')
        L.scale_to_fit_height(r * .82).stretch(abs(c), 1).move_to(disc); g.add(L)
    return g


def coin_row(seq, x0, y, r=.3, gap=.72):
    return VGroup(*[coin_mob((x0 + i * gap, y), r, 0. if s == 'H' else np.pi) for i, s in enumerate(seq)])


# ---------------------------------------------------------------- the seven series icons (dice, coin, birthday, cards, rain, test, roulette)
def series_icons(size=.75):
    s = size; ic = []
    ic.append(die_icon(5, s * .62))
    ic.append(coin_mob((0, 0), s * .42, 0.))
    cake = VGroup(RoundedRectangle(corner_radius=.06, width=s * .9, height=s * .45, color=INK, stroke_width=4).set_fill('#F6C9C4', 1).shift(DOWN * s * .12),
                  Line([-s * .45, s * .02, 0], [s * .45, s * .02, 0], color='#FFFDF7', stroke_width=6),
                  Rectangle(width=s * .08, height=s * .26, stroke_width=0).set_fill(TEAL, 1).shift(UP * s * .25),
                  Ellipse(width=s * .1, height=s * .16, stroke_width=0).set_fill(GOLD, 1).shift(UP * s * .45))
    ic.append(cake)
    card = VGroup(RoundedRectangle(corner_radius=.08, width=s * .62, height=s * .88, color=INK, stroke_width=4).set_fill('#FFFDF7', 1),
                  Text('A', font='Inter', weight=BOLD, font_size=48, color=CORAL).scale_to_fit_height(s * .26).shift(UP * s * .17),
                  Text('♥', font='DejaVu Sans', font_size=48, color=CORAL).scale_to_fit_height(s * .24).shift(DOWN * s * .17))
    ic.append(card)
    cloud = VGroup(*[Circle(radius=r * s, stroke_width=0).set_fill('#9FB3C8', 1).move_to([x * s, y * s, 0]) for x, y, r in
                     ((-.2, .05, .22), (.05, .15, .28), (.28, .03, .2), (.02, -.05, .22))],
                   *[Line([x * s, -.28 * s, 0], [(x - .06) * s, -.48 * s, 0], color=TEAL, stroke_width=5) for x in (-.18, .05, .28)])
    ic.append(cloud)
    test = VGroup(RoundedRectangle(corner_radius=.1, width=s * .36, height=s * .9, color=INK, stroke_width=4).set_fill('#FFFDF7', 1),
                  Rectangle(width=s * .2, height=s * .06, stroke_width=0).set_fill(CORAL, 1).shift(UP * s * .1),
                  Rectangle(width=s * .06, height=s * .2, stroke_width=0).set_fill(CORAL, 1).shift(UP * s * .1))
    ic.append(test)
    wheel = VGroup(*[AnnularSector(inner_radius=s * .18, outer_radius=s * .44, angle=TAU / 12, start_angle=k * TAU / 12, stroke_width=0)
                     .set_fill([CORAL, INK][k % 2] if k else '#3E8E5B', 1) for k in range(12)],
                   Circle(radius=s * .44, color=GOLD, stroke_width=4), Circle(radius=s * .12, stroke_width=0).set_fill(GOLD, 1))
    ic.append(wheel)
    return ic


# ---------------------------------------------------------------- little people (crowds) and party hats
def person_icon(x, y, h=.62, color=INK, hat=None):
    """A small standing stick person, feet at y; optional party hat colour."""
    s = h / .62; r = .085 * s; g = VGroup()
    hd = Circle(radius=r, color=color, stroke_width=3.5 * s).set_fill('#FFFDF7', 1).move_to([x, y + .62 * s - r, 0])
    neck = y + .62 * s - 2 * r; hip = y + .26 * s
    g.add(Line([x, neck, 0], [x, hip, 0], color=color, stroke_width=4 * s),
          Line([x, hip, 0], [x - .09 * s, y, 0], color=color, stroke_width=4 * s), Line([x, hip, 0], [x + .09 * s, y, 0], color=color, stroke_width=4 * s),
          Line([x, neck - .05 * s, 0], [x - .12 * s, hip + .02 * s, 0], color=color, stroke_width=4 * s),
          Line([x, neck - .05 * s, 0], [x + .12 * s, hip + .02 * s, 0], color=color, stroke_width=4 * s), hd)
    if hat:
        top = hd.get_top()
        g.add(Polygon(top + np.array([-.06 * s, -.01, 0]), top + np.array([.06 * s, -.01, 0]), top + np.array([.01 * s, .17 * s, 0]),
                      stroke_width=0).set_fill(hat, 1))
    return g


def flying_coin(t, t0, t1, base, final, h=.9, r=.36, turns=4.):
    """A coin flipped from base at t0, landing at t1 showing final ('H' or 'T')."""
    fa = 0. if final == 'H' else np.pi
    if t >= t1: return coin_mob(base, r, fa)
    u = max(0., (t - t0) / (t1 - t0))
    pos = (base[0], base[1] + h * 4 * u * (1 - u))
    return coin_mob(pos, r, fa + TAU * turns * (1 - u))


# ---------------------------------------------------------------- playing cards
RED_SUITS = '♥♦'


def card_mob(rank='A', suit='♠', up=True, w=.9, color=None):
    """A playing card centred on the origin: face (rank in the corners, big suit) or back (teal lattice)."""
    h = w * 1.4; g = VGroup(RoundedRectangle(corner_radius=w * .09, width=w, height=h, color=INK, stroke_width=4).set_fill('#FFFDF7', 1))
    if up:
        col = color or (CORAL if suit in RED_SUITS else INK)
        r = Text(rank, font='Inter', weight=BOLD, font_size=48, color=col).scale_to_fit_height(h * .14)
        s1 = Text(suit, font='DejaVu Sans', font_size=48, color=col).scale_to_fit_height(h * .12)
        g.add(VGroup(r, s1).arrange(DOWN, buff=.03).move_to([-w * .32, h * .3, 0]))
        g.add(Text(suit, font='DejaVu Sans', font_size=48, color=col).scale_to_fit_height(h * .36))
    else:
        g[0].set_fill(TEAL, 1)
        inner = RoundedRectangle(corner_radius=w * .06, width=w * .78, height=h * .84, color='#FFFDF7', stroke_width=3)
        lat = VGroup(*[Line([-w * .39, y, 0], [w * .39, y + w * .3, 0], color='#7FD0CC', stroke_width=2) for y in np.linspace(-h * .5, h * .3, 9)])
        g.add(inner, lat)
    return g


def flip_card(card_up, card_down, u):
    """Mid-flip: squash horizontally; show the back until halfway, then the face."""
    c = abs(np.cos(np.pi * u)); m = (card_down if u < .5 else card_up).copy()
    return m.stretch(max(c, .04), 0)
