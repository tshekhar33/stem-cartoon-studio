"""Visual system for the linear geometry film (identity: mint-paper-and-printer).

Series match with the radians, integration-by-parts, Riemann and product-vs-chain films (same
substrate, ink, type and the studio's guide Delta). The colour code is this film's own: the first
command is teal, the second (tilted) command amber, the third arrow red, targets and questions
purple, and everything reachable green. design/VISUAL-SYSTEM.md has the contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate (series)
INK = "#172B33"        # text, the printer head, the pattern it prints
CONTEXT = "#526871"    # the line, the grid, dimmed context
PANEL = "#DCE7E4"      # cards
PAPER = "#F4F8F6"      # the printer's sheet: the window onto the plane
TEAL = "#17777C"       # the first command u
AMBER = "#9A6B1F"      # the second command v (twice u, then tilted)
RED = "#CF4A3E"        # the third arrow w, redundancy, "dependent"
RED_TXT = "#B23A30"
PURPLE = "#745E8A"     # targets, predictions, questions
ACTIVE = "#527F68"     # reachable: the span, "independent", checks
GHOST = "#9AABB0"      # removed or superseded pieces

SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

LANE_X = 4.9           # centre of the right-hand lane
SAFE_BOTTOM = -3.0     # bottom 12% stays clear for platform UI
GUIDE_LANE = np.array([6.3, -2.85, 0])   # Delta's spot at the foot of the right lane


def txt(s, size=30, color=INK, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def tex(*parts, size=44, color=INK):
    return MathTex(*parts, font_size=size, color=color)
