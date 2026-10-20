"""Visual system for the integration-by-parts film (identity: mint-ledger-rectangles).

Series match with the radians film at the owner's request (same substrate, ink, type and the
studio's guide Delta); the accents are this film's own. design/VISUAL-SYSTEM.md has the contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate (series)
INK = "#172B33"        # structure, curves, rectangles, text
CONTEXT = "#526871"    # guides, dimmed context
PANEL = "#DCE7E4"      # cards, the u-times-v interior
RED = "#CF4A3E"        # the integral of u dv: "the red area" in the narration (solid fill)
RED_TXT = "#B23A30"    # red text on the substrate (legible at 480p)
GREY = "#97A5AA"       # the integral of v du: "the grey area" (lighter fill, dashed edge)
GREY_TXT = "#5C6B71"
U_COL = "#246D78"      # u: the vertical side, its labels
V_COL = "#8A682F"      # v: the horizontal side, its labels
CORNER = "#745E8A"     # the du dv corner, guesses, unknowns, the bad trade
ACTIVE = "#527F68"     # accepted / checked result

SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

LANE_X = 3.55          # centre of the right-hand equation lane
SAFE_BOTTOM = -3.0     # bottom 12% stays clear for platform UI


def txt(s, size=30, color=INK, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def tex(*parts, size=44, color=INK):
    return MathTex(*parts, font_size=size, color=color)


class Plane:
    """Maps maths coordinates to the screen: p(x, y) = origin + (x * sx, y * sy)."""

    def __init__(self, origin, sx, sy=None):
        self.o = np.array(origin, dtype=float)
        self.sx = sx
        self.sy = sx if sy is None else sy

    def p(self, x, y):
        return self.o + np.array([x * self.sx, y * self.sy, 0.0])


# the opening picture: y = ln x with v = x along the bottom and u = ln x up the side
LOG = Plane([-5.9, -1.3, 0], 2.0, 3.0)
# the abstract rectangle and the general curve (chapters 3 to 6), equal scales
GEN = Plane([-6.2, -2.6, 0], 1.25)
# the mirror picture needs equal scales so the diagonal is the true line y = x
MIR = Plane([-6.1, -2.75, 0], 1.55)


def V_of(t):
    """General curve: v along the bottom."""
    return 0.9 + 3.3 * t


def U_of(t):
    """General curve: u up the side."""
    return 0.6 + 2.3 * t ** 1.7
