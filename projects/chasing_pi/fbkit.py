"""Shared look for the Facebook series (Chasing Pi): full-bleed paper, no flat margins.

Facebook limits reels that look bordered, and a plain cream margin reads as a border (tools/border_check.py fails the
older house masters on the top, bottom and right bands). Every frame here has graph paper to the edges and a soft
vertical tone, drawn as vectors (no image files, so it does not depend on the Pillow version).
Text and key numbers still stay inside the UI-safe area; decorative objects may run off the frame.
"""
from manim import *
import numpy as np

INK = '#16243A'; TEAL = '#18A6A6'; YELLOW = '#F4C542'; CORAL = '#EF6A67'; GOLD = '#D9A21B'; BG = '#F7F3E8'
PAPER_TOP, PAPER_BOTTOM = '#EFE9DA', '#F7F3E8'
GRID_MINOR, GRID_MAJOR = '#C9D3DC', '#AEBBC7'


def paper(w=9., h=16.):
    """Graph paper filling the whole frame: minor lines every 0.5, major every 2, over a soft top-to-bottom tone."""
    g = VGroup()
    sheet = Rectangle(width=w + .2, height=h + .2, stroke_width=0).set_fill([PAPER_TOP, PAPER_BOTTOM, PAPER_TOP], 1)
    sheet.set_sheen_direction(DOWN)
    g.add(sheet)
    for v in np.arange(-h / 2, h / 2 + .01, .5):
        major = abs(v / 2 - round(v / 2)) < 1e-6
        g.add(Line([-w / 2 - .1, v, 0], [w / 2 + .1, v, 0], color=GRID_MAJOR if major else GRID_MINOR, stroke_width=3 if major else 1.6))
    for u in np.arange(-4.5, 4.51, .5):
        major = abs(u / 2 - round(u / 2)) < 1e-6
        g.add(Line([u, -h / 2 - .1, 0], [u, h / 2 + .1, 0], color=GRID_MAJOR if major else GRID_MINOR, stroke_width=3 if major else 1.6))
    return g
