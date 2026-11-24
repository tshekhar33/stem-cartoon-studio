"""Visual system for the absolute-value film (identity: a ruler that ignores direction).

Series match with the radians film the owner rates best: the same mint substrate, ink, IBM Plex
labels with Computer Modern maths, the phase ripples, and the studio's guide Delta. The colour
code: teal is a distance (how far, the absolute value), amber is a movement with a direction,
rust is the negative half that folds or flips, green is a checked answer, red is what cannot
happen. design/VISUAL-SYSTEM.md has the contract.
"""
from manim import *
import re
import numpy as np

FPS = 30

# DARK-STYLE TEST (2026-11-24): the reference "dark chalk" look from style_study/STYLE_GUIDE.md.
# Same meanings as the series palette, re-tuned to glow on charcoal.
BG = "#08080B"         # near-black charcoal (vignette + bloom are added in post)
INK = "#E6E3DC"        # chalk white: structure, lines, text
CONTEXT = "#8A949A"    # axes, tick labels, dimmed context
TEAL = "#4DB6C6"       # distance: how far, |x|, the straight line, the magnitude
TEAL_2 = "#2E7C88"     # soft teal: fills
RUST = "#E8875A"       # the negative half: what folds over and what flips up
AMBER = "#E9C46A"      # a movement with a direction
ACTIVE = "#3FCCA4"     # checked answers
RED = "#EC6A86"        # what cannot happen
GHOST = "#3C454B"      # superseded

SANS = "Gaegu"         # handwritten mono-line font for labels AND maths (reference style)

# Stable zones (16:9 frame is 14.22 x 8 units; the bottom 12 % below y = -3.0 stays clear)
LANE_X = 3.75                      # centre of the right-hand formula lane
LANE_W = 5.9                       # widest a lane row may be (x from 0.8 to 6.7)
ANCHOR = np.array([LANE_X, 2.95, 0.0])
ROW_Y = {1: 1.75, 2: 0.55, 3: -0.65}
TOP = np.array([0.0, 2.85, 0.0])   # centred formula above the full-width number line
TOP_ROW = np.array([0.0, 1.85, 0.0])
SAFE_BOTTOM = -3.0


def row_pos(n):
    return np.array([LANE_X, ROW_Y[n], 0.0])


def txt(s, size=30, color=INK, weight=NORMAL):
    return Text(s, font=SANS, font_size=size, color=color, weight=weight)


def _hand(part):
    s = part
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
    s = s.replace("{-}", "\u2212").replace("-", "\u2212").replace("{", "").replace("}", "")
    return s


def tex(*parts, size=44, color=INK):
    """Hand-font stand-in for MathTex: one Text per part, laid left to right, indexable like
    MathTex parts (m[part][glyph]). Only plain parts are supported (the S01-S02 test needs no more)."""
    pieces = []
    for part in parts:
        s = _hand(part)
        t = Text(s, font=SANS, font_size=size * 1.25, color=color)
        pieces.append(t)
    g = VGroup(*pieces).arrange(RIGHT, buff=0.15 * size / 44, aligned_edge=DOWN)
    for t, part in zip(pieces, parts):   # bars and symbols sit on the same centre line
        if _hand(part) in ("|", "=", "\u2212"):
            t.set_y(g.get_y())
    return g


class Frame:
    """A coordinate frame on screen: origin o (screen point) and one unit = u screen units."""

    def __init__(self, o, u):
        self.o = np.array([o[0], o[1], 0.0])
        self.u = u

    def p(self, x, y=0.0):
        return self.o + self.u * np.array([x, y, 0.0])


# the frames each chapter works in
LINE = Frame((0.0, -1.3), 1.1)       # full-width number line, -5.5 .. 5.5 (hook, fold, close)
GRAPH = Frame((-3.15, -0.05), 0.9)    # y = x and y = |x|, -3 .. 3 on both axes
SHIFT = Frame((-3.9, -0.6), 0.72)    # |x - 2| = 3 on the number line, -2 .. 6
GRID = Frame((-4.9, -2.35), 1.0)     # three right and four up, 0 .. 4.5
PLANE = Frame((-3.1, 0.0), 0.58)     # 3 + 4i and the circle |z| = 5
TRI = Frame((-5.6, -1.6), 0.8)       # the triangle inequality: b turns about the tip of a
