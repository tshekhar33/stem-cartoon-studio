"""Visual system for the (-1)^pi film (identity: walk pi times as far).

Series match with the radians film the owner rates best: the same mint substrate, ink, IBM Plex
labels with Computer Modern maths, the phase ripples, and the studio's guide Delta standing on the
rim of the unit circle. The radians film ends on e^(i theta) walking the unit circle; this film
starts there. The colour code is the radians code: teal is a walked distance (an angle, a
logarithm), rust is sine (height), amber is cosine (reach), green is a checked result, red is
what breaks. design/VISUAL-SYSTEM.md has the contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate (series)
INK = "#172B33"        # structure, circle, text
CONTEXT = "#526871"    # axes, guides, dimmed context
PANEL = "#DCE7E4"
TEAL = "#246D78"       # walked distance = angle = logarithm (the radians film's primary)
TEAL_2 = "#5E9BA3"     # later laps of the walk
SIN = "#B85C3E"        # sine = height
COS = "#8A682F"        # cosine = sideways reach (dashed)
VIOLET = "#745E8A"     # the integer k and the values it picks
ACTIVE = "#527F68"     # checked results
RED = "#A43D4A"        # what breaks
GHOST = "#9AABB0"      # superseded, values not picked

SANS = "IBM Plex Sans"

# Stable zones (16:9 frame is 14.22 x 8 units; the bottom 12 % below y = -3.0 stays clear)
C = np.array([-3.0, -0.45, 0.0])   # centre of the unit circle (the radians film's)
R = 2.4                            # one unit on screen
LANE_X = 3.75                      # centre of the right-hand formula lane
LANE_W = 5.9                       # widest a lane row may be (x from 0.8 to 6.7)
ANCHOR = np.array([LANE_X, 2.95, 0.0])
ROW_Y = {1: 1.75, 2: 0.55, 3: -0.65}
SAFE_BOTTOM = -3.0

PI2 = np.pi ** 2                   # the principal walk: pi half-turns


def P(theta, r=R):
    """Point on the unit circle (screen coordinates) at angle theta (radians)."""
    return C + r * np.array([np.cos(theta), np.sin(theta), 0.0])


def Z(z):
    """Screen point of the complex number z."""
    return C + R * np.array([z.real, z.imag, 0.0])


def row_pos(n):
    return np.array([LANE_X, ROW_Y[n], 0.0])


def txt(s, size=30, color=INK, weight=NORMAL):
    return Text(s, font=SANS, font_size=size, color=color, weight=weight)


def tex(*parts, size=44, color=INK):
    return MathTex(*parts, font_size=size, color=color)
