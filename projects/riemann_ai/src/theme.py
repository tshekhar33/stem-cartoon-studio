"""Visual system for the Riemann + AI film (identity: mint-strip-and-walls).

Series match with the radians and integration-by-parts films (same substrate, ink, type and the
studio's guide Delta); the colour code is this film's own and follows the approved plan:
primes ink, Gauss's curve and the waves teal, zeros ink dots on the strip, the 1/2 line teal and
dashed, what is ruled out red, bets and open questions purple. design/VISUAL-SYSTEM.md has the
contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate (series)
INK = "#172B33"        # primes, staircase, zeros, text
CONTEXT = "#526871"    # axes, guides, dimmed context
PANEL = "#DCE7E4"      # cards, the strip's interior
TEAL = "#17777C"       # Gauss's curve, the waves, the 1/2 line, sizes and turns of the arrows
TEAL_LT = "#7FB8B5"    # a single wave before it joins the curve
RED = "#CF4A3E"        # ruled out: the old edges, the new walls, the ceiling on the error
RED_TXT = "#B23A30"
PURPLE = "#745E8A"     # bets, open questions, the hypothetical zero off the line, the gap
ACTIVE = "#527F68"     # accepted / checked result
AMBER = "#9A6B1F"      # the arrows of the zeta sum (one accent kept for the complex plane)

SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

LANE_X = 3.6           # centre of the right-hand lane
SAFE_BOTTOM = -3.0     # bottom 12% stays clear for platform UI
GUIDE_LANE = np.array([6.15, -2.85, 0])   # Delta's spot at the foot of the right lane


def txt(s, size=30, color=INK, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def tex(*parts, size=44, color=INK):
    return MathTex(*parts, font_size=size, color=color)


def num(n):
    """Integer with thousands separators, as LaTeX."""
    return f"{n:,}".replace(",", "{,}")
