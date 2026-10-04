"""Look of the radians Short: the film's calculator and colour meanings on a dark stage.

Same semantic contract as the long film (design/VISUAL-SYSTEM.md there): teal is radians, purple is
degrees, red marks only false claims, gold is slope and cosine, coral is sine. The stage is dark so
glows read as motion graphics on the Shorts feed and YouTube's white overlay text stays legible.
"""
from manim import *

# stage
STAGE_TOP = "#10262D"
STAGE_BOT = "#061015"
GRID = "#5C8790"
GLYPH = "#7FA7AE"

# ink
WHITE_HI = "#F1F7F6"
MUTED = "#93ADB2"
DIM = "#4E6C74"

# meanings (bright versions of the film's palette)
RAD = "#36C9D2"        # radians (film PRIMARY)
RAD_HI = "#8FF4EE"     # radian result on the display
RAD_DEEP = "#1D7E87"
DEG = "#B092F0"        # degrees (film QUESTION)
DEG_HI = "#D7C4FF"     # degree result on the display
DEG_DEEP = "#6C4FB0"
ALERT = "#FF4A5E"      # false claims only (film INVALID)
GOLD = "#F5C35A"       # slope / cosine / focus (film MEASURE)
OK = "#6BD69C"         # accepted result (film ACTIVE)
SINE = "#FF8D6A"       # sine (film SECONDARY)

# calculator
BODY_TOP = "#24434F"
BODY_BOT = "#132831"
BODY_RIM = "#4F8592"
KEY = "#2A4752"
KEY_TOP = "#365966"
KEY_LABEL = "#D5E4E6"
LCD = "#0A2226"
LCD_EDGE = "#2E6468"
LCD_DIM = "#4F9592"

HEAD = "IBM Plex Sans Condensed"
SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"


def txt(s, size=40, color=WHITE_HI, weight=NORMAL, font=SANS):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def head(s, size=90, color=WHITE_HI):
    return Text(s, font=HEAD, font_size=size, color=color, weight=BOLD)


def tex(*parts, size=60, color=WHITE_HI):
    return MathTex(*parts, font_size=size, color=color)
