"""Visual system for the Class 10 trig identities film (identity: mint-and-the-area-1-rectangle).

Series match with the radians, integration-by-parts, Riemann, product-vs-chain and linear-geometry
films (same substrate, ink, type and the studio's guide Delta). The colour code is this film's own
and follows the triangle's roles, so the same colour means the same job in every chapter: the
hypotenuse (cosec θ, later sec θ) is teal, the free leg (cot θ, later tan θ) is purple, the side of
length 1 and every region of area 1 are amber, a checked result is green and anything that cancels
is red. design/VISUAL-SYSTEM.md has the contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate (series)
INK = "#172B33"        # text, outlines
CONTEXT = "#526871"    # guides, dimmed context, card outlines
PANEL = "#DCE7E4"      # cards, the cot square's interior
PAPER = "#F4F8F6"      # the cosec square's interior
TEAL = "#17777C"       # hypotenuse: cosec θ, sec θ
PURPLE = "#745E8A"     # free leg: cot θ, tan θ
AMBER = "#9A6B1F"      # the side of length 1, labels on area-1 regions
AREA = "#E4AE4A"       # fill of every region of area 1 (the L, the rectangle)
RED = "#CF4A3E"        # what cancels, strikes
RED_TXT = "#B23A30"
ACTIVE = "#527F68"     # checked results
GHOST = "#9AABB0"      # superseded working

SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

LANE_X = 4.15          # centre of the right-hand lane
SAFE_BOTTOM = -3.0     # bottom 12% stays clear for platform UI
GUIDE_LANE = np.array([6.3, -2.85, 0])   # Delta's spot at the foot of the right lane


def txt(s, size=30, color=INK, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def _tex(s):
    return s.replace(r"\cosec", r"\operatorname{cosec}")


def tex(*parts, size=44, color=INK):
    """MathTex with \\cosec available (Indian notation for csc)."""
    return MathTex(*[_tex(p) for p in parts], font_size=size, color=color)
