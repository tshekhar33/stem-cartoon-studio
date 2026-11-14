"""Visual system for the product rule vs chain rule film (identity: mint-rectangle-and-corner).

Series match with the radians, integration-by-parts and Riemann films (same substrate, ink, type
and the studio's guide Delta). The colour code is this film's own: everything that comes from f's
change is teal, everything from g's change is amber, the third term and the corner are red, the
step is purple and a checked result is green. design/VISUAL-SYSTEM.md has the contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate (series)
INK = "#172B33"        # text, outlines, the rectangle's edges
CONTEXT = "#526871"    # axes, guides, dimmed context
PANEL = "#DCE7E4"      # cards, the rectangle's interior
TEAL = "#17777C"       # f, the slope of f, the strip g·Δf; the inner function of a chain
AMBER = "#9A6B1F"      # g, the slope of g, the strip f·Δg; the outer function of a chain
RED = "#CF4A3E"        # the third term, the corner, f'g'
RED_TXT = "#B23A30"
PURPLE = "#745E8A"     # the step Δx, questions
ACTIVE = "#527F68"     # checked result, the rule that survives
GHOST = "#9AABB0"      # pieces that cancel

SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

LANE_X = 3.6           # centre of the right-hand lane
SAFE_BOTTOM = -3.0     # bottom 12% stays clear for platform UI
GUIDE_LANE = np.array([6.15, -2.85, 0])   # Delta's spot at the foot of the right lane


def txt(s, size=30, color=INK, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def tex(*parts, size=44, color=INK):
    return MathTex(*parts, font_size=size, color=color)
