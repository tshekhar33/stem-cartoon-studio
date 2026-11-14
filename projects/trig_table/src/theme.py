"""Visual system for the trig-table film (identity: one line, two shadows).

Series match with the radians film the owner rates best: the same mint substrate, ink, IBM Plex
labels with Computer Modern maths, concentric phase ripples leaving the instrument, and the
studio's guide Delta. The instrument is a half circle on a diameter of length 1. The colour code
follows the radians film: sine (height) is rust and cosine (sideways reach) is amber, so the same
colours mean the same job in every chapter: the side and shadow made by sine are rust, the side and
shadow made by cosine are amber, tangent is purple, the radius and the hexagon are teal, a checked
result is green and anything that cancels is red. design/VISUAL-SYSTEM.md has the contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate (series)
INK = "#172B33"        # structure, circle, text
CONTEXT = "#526871"    # guides, dimmed context
PANEL = "#DCE7E4"      # cards, table cells, triangle fill
PAPER = "#F4F8F6"      # card interiors
TEAL = "#246D78"       # radius, centre, hexagon, pi (the radians film's primary)
SIN = "#B85C3E"        # sine: the side PB and the right shadow (radians: sine = height)
COS = "#8A682F"        # cosine: the side AP and the left shadow (radians: cosine = reach)
COS_FILL = "#E4AE4A"   # soft fill for the cosine triangle
SIN_FILL = "#E8A58C"   # soft fill for the sine triangle
TAN = "#745E8A"        # tangent
ACTIVE = "#527F68"     # checked results
RED = "#A43D4A"        # what cancels, strikes
GHOST = "#9AABB0"      # superseded or memorised-without-reason
AREA = "#E4AE4A"       # highlighter band under a question being read

SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

# The instrument: a half circle on a diameter of length 1 (D screen units)
D = 5.2
R = D / 2
O = np.array([-3.3, -0.3, 0.0])      # centre of the circle (the whole circle fits above the safe bottom)
A = O + LEFT * D / 2                 # left end of the diameter (the angle theta lives here)
B = O + RIGHT * D / 2

LANE_X = 3.75                        # centre of the right-hand lane (under the docked table)
SAFE_BOTTOM = -3.0                   # bottom 12% stays clear for platform UI
GUIDE_LANE = np.array([6.35, -2.85, 0])   # Delta's spot at the foot of the right lane


def P(th):
    """The point on the half circle that sees the diameter from A at angle th (radians):
    AP = cos th, so P = A + D cos th (cos th, sin th)."""
    return A + D * np.cos(th) * np.array([np.cos(th), np.sin(th), 0.0])


def F(th):
    """Foot of the drop from P(th) onto the diameter: AF = cos^2 th."""
    return A + RIGHT * D * np.cos(th) ** 2


def X(frac):
    """The point on the diameter a fraction `frac` of the way from A to B."""
    return A + RIGHT * D * frac


def txt(s, size=30, color=INK, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def tex(*parts, size=44, color=INK):
    return MathTex(*parts, font_size=size, color=color)
