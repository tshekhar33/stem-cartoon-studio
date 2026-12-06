"""Shared pictures of the Riemann-proof film: the critical line with its zeros, prime staircases, plots, the
arrow chain whose tip lands on 0 at a zero, code walls.

Colour = meaning for the whole film:
    GOLD    primes and the real prime count (the staircase)
    TEAL    Gauss's smooth curve li(x)
    VIOLET  Riemann's sharpened curve R(x)
    CYAN    zeros and the waves they make (one zero, one wave)
    PINK    a zero off the line / anything that breaks
    GREEN   the ceiling, checked steps (Lean), proved
    CORAL   a miss (how far a curve is from the real count)
    CHALK   structure, DIM context
"""
import json
import pathlib

import numpy as np
from manim import *

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, HAND, tracked
from film import H
from stairs import CYAN, CYAN_EDGE, CORAL, VIOLET, AMBER, fmt, ease

TEAL = "#4DD6C6"
DATA = json.loads((pathlib.Path(__file__).resolve().parent.parent / "analysis" / "rdata.json").read_text())
ZEROS = DATA["zeros"]
PRIMES = DATA["primes_1000"]
MONO = "DejaVu Sans Mono"


def glow_dot(at, color=CYAN, r=0.075, halo=3):
    g = VGroup(*[Circle(radius=r * (1.6 + 0.9 * k), stroke_width=0, fill_color=color, fill_opacity=0.16 - 0.04 * k)
                 for k in range(halo)])
    g.add(Dot(at, radius=r, color=color))
    for m in g[:-1]:
        m.move_to(at)
    return g


class Plot:
    """Data -> screen map for a rectangle [x0,x1] x [y0,y1] drawn at box (left, bottom, width, height)."""

    def __init__(self, x0, x1, y0, y1, left, bottom, width, height):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.L, self.B, self.W, self.Hh = left, bottom, width, height

    def p(self, x, y):
        return np.array([self.L + (x - self.x0) / (self.x1 - self.x0) * self.W,
                         self.B + (y - self.y0) / (self.y1 - self.y0) * self.Hh, 0])

    def axes(self, color=DIM, xt=(), yt=(), xl=None, yl=None, size=22):
        g = VGroup(Line(self.p(self.x0, self.y0), self.p(self.x1, self.y0), stroke_color=color, stroke_width=2),
                   Line(self.p(self.x0, self.y0), self.p(self.x0, self.y1), stroke_color=color, stroke_width=2))
        for x, s in xt:
            g.add(Line(self.p(x, self.y0), self.p(x, self.y0) + DOWN * 0.08, stroke_color=color, stroke_width=2))
            g.add(H(s, size, DIM).next_to(self.p(x, self.y0), DOWN, buff=0.12))
        for y, s in yt:
            g.add(Line(self.p(self.x0, y), self.p(self.x0, y) + LEFT * 0.08, stroke_color=color, stroke_width=2))
            g.add(H(s, size, DIM).next_to(self.p(self.x0, y), LEFT, buff=0.12))
        if xl:
            g.add(H(xl, size, DIM).next_to(self.p(self.x1, self.y0), UR, buff=0.08))
        if yl:
            g.add(H(yl, size, DIM).next_to(self.p(self.x0, self.y1), UP, buff=0.1))
        return g

    def curve(self, xs, ys, color, width=4, clip=True):
        pts = [self.p(x, np.clip(y, self.y0 - 0.02 * (self.y1 - self.y0), self.y1) if clip else y)
               for x, y in zip(xs, ys)]
        return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)

    def stairs(self, xmax, color=GOLD, width=4, primes=PRIMES):
        """pi(x) for x in [x0, xmax] as a step line."""
        pts = [self.p(self.x0, 0)]
        n = 0
        for q in primes:
            if q > xmax:
                break
            if q < self.x0:
                n += 1
                continue
            pts += [self.p(q, n), self.p(q, n + 1)]
            n += 1
        pts.append(self.p(xmax, n))
        return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)


def crit_line(at, height=5.2, tmax=30.0, strip=True, label=True):
    """The critical line Re(s) = 1/2 drawn vertically, heights 0..tmax over `height` units, foot at `at`."""
    at = np.array(at, float)
    g = VGroup()
    if strip:
        g.add(Rectangle(width=0.9, height=height, stroke_width=0, fill_color=CYAN, fill_opacity=0.06)
              .move_to(at + UP * height / 2))
    g.add(Line(at, at + UP * height, stroke_color=CHALK, stroke_width=2.5))
    if label:
        g.add(H("½", 30, DIM).next_to(at, DOWN, buff=0.12))
    g.foot, g.h, g.tmax = at, height, tmax
    return g


def on_line(cl, t, dx=0.0):
    return cl.foot + UP * cl.h * t / cl.tmax + RIGHT * dx


def zero_dots(cl, n, r=0.07, color=CYAN):
    return VGroup(*[glow_dot(on_line(cl, z), color, r) for z in ZEROS[:n] if z <= cl.tmax])


# ------------------------------------------------------------------ the arrow chain (eta at s = 1/2 + i t)
NCHAIN = 80


def chain_points(t, n=NCHAIN):
    """Partial sums of 1 - 2^-s + 3^-s - ... at s = 1/2 + i t; the last point adds half the next term
    (the average of two partial sums), so the tip sits on eta(s) to plotting accuracy."""
    k = np.arange(1, n + 2)
    terms = (-1.0) ** (k + 1) * k ** -0.5 * np.exp(-1j * t * np.log(k))
    ps = np.concatenate([[0], np.cumsum(terms[:-1])])
    ps[-1] = ps[-1] + terms[-1] / 2
    return ps


def eta_tip(t):
    return chain_points(t)[-1]


def chain_mob(t, origin, scale, n_arrows=NCHAIN, color=CHALK, tip_color=CYAN, opacity=1.0):
    ps = chain_points(t)
    pts = [origin + scale * np.array([z.real, z.imag, 0]) for z in ps]
    g = VGroup()
    for k in range(len(pts) - 1):
        a, b = pts[k], pts[k + 1]
        wdt = max(1.0, 5.0 * (k + 1) ** -0.45)
        op = opacity * (1.0 if k < 12 else max(0.35, 1 - k / n_arrows))
        g.add(Line(a, b, stroke_color=color, stroke_width=wdt, stroke_opacity=op))
        if k < 10 and np.linalg.norm(b - a) > 0.12:
            d = (b - a) / np.linalg.norm(b - a)
            s = 0.13 * (k + 1) ** -0.4
            tri = Polygon(b, b - d * s + np.array([-d[1], d[0], 0]) * s * 0.55,
                          b - d * s - np.array([-d[1], d[0], 0]) * s * 0.55,
                          stroke_width=0, fill_color=color, fill_opacity=op)
            g.add(tri)
    g.add(Dot(pts[-1], radius=0.07, color=tip_color))
    return g


# ------------------------------------------------------------------ code / documents
CODE = ["theorem zeta_zero_re (s : ℂ) (h : ζ s = 0) ...", "  have h1 := xi_functional_eq s", "  rcases h with ⟨t, ht⟩",
        "  apply le_antisymm", "  · exact bound_left h1 ht", "  · simpa using bound_right h1", "  norm_num [Complex.ext_iff]",
        "lemma step_4417 : ∀ x ≥ 2, ...", "  intro x hx", "  nlinarith [sq_nonneg (x - 1)]",
        "  exact (mul_pos ha hb).le", "  field_simp", "  ring_nf", "  linarith"]


def code_wall(at, rows=14, width=5.6, size=15, seed=1, color="#7FA3B0"):
    rng = np.random.default_rng(seed)
    lines = VGroup()
    for i in range(rows):
        s = CODE[(i + seed) % len(CODE)]
        lines.add(Text(s, font=MONO, font_size=size, color=color))
    lines.arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    for l in lines:
        if l.width > width:
            l.stretch_to_fit_width(width)
    return lines.move_to(at)


def card(w, h, color=CHALK, fill="#11161B", r=0.14, sw=2.5):
    return RoundedRectangle(width=w, height=h, corner_radius=r, stroke_color=color, stroke_width=sw,
                            fill_color=fill, fill_opacity=1)


def note_page(at, w=2.0, h=2.6, lines=9, title=None):
    sheet = Polygon([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2 - 0.25, 0], [w / 2 - 0.25, h / 2, 0],
                    [-w / 2, h / 2, 0], fill_color="#E9DFC8", fill_opacity=1, stroke_color="#FFF6E0", stroke_width=1.5)
    rng = np.random.default_rng(lines)
    ls = VGroup(*[Line([-w / 2 + 0.18, y, 0], [-w / 2 + 0.18 + (w - 0.36) * rng.uniform(0.55, 1.0), y, 0],
                       stroke_color="#8C8576", stroke_width=2)
                  for y in np.linspace(h / 2 - 0.55, -h / 2 + 0.3, lines)])
    g = VGroup(sheet, ls)
    if title:
        g.add(Text(title, font="Cormorant Garamond", font_size=18, color="#2A2620").move_to([0, h / 2 - 0.3, 0]))
    return g.move_to(at)


def counter_text(value, size=48, color=CHALK, prefix="", suffix=""):
    return H(prefix + fmt(int(round(value))) + suffix, size, color)


def wave_mob(plot, xs, amp_fn, freq, color=CYAN, width=3, phase=0.0, y0=0.0):
    ys = [y0 + amp_fn(x) * np.cos(freq * np.log(x) + phase) for x in xs]
    return plot.curve(xs, ys, color, width, clip=False)
