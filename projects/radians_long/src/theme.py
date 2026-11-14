"""Visual system for the radians long video (identity: arctic-phase-walk).

Palette roles come from STYLE_LIBRARY.json "arctic-science"; see
design/VISUAL-SYSTEM.md for the semantic contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#E9F0EE"         # cool mint-grey substrate
INK = "#172B33"        # structure, circle, text
CONTEXT = "#526871"    # guides, dimmed context
PRIMARY = "#246D78"    # walked distance = radian angle
SECONDARY = "#B85C3E"  # sine = height
MEASURE = "#8A682F"    # cosine = sideways reach (always dashed)
QUESTION = "#745E8A"   # degrees, slices, the passenger
ACTIVE = "#527F68"     # accepted / checked result
INVALID = "#A43D4A"    # false claims only
PANEL = "#DCE7E4"      # calculator display, inset paper

SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

# Stable zones (16:9 frame is 14.22 x 8 units; bottom 12% below y=-3.04 is reserved)
C = np.array([-3.0, -0.45, 0.0])   # unit-circle centre
R = 2.4                            # one radius on screen
LANE_X = 3.55                      # centre of the right-hand equation lane
SAFE_BOTTOM = -3.0


def P(theta, r=R):
    """Point on the unit circle (screen coordinates) at angle theta (radians)."""
    return C + r * np.array([np.cos(theta), np.sin(theta), 0.0])


def txt(s, size=30, color=INK, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def tex(*parts, size=44, color=INK):
    return MathTex(*parts, font_size=size, color=color)
