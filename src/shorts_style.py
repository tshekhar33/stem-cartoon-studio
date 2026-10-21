"""House style for Shorts (2026-10-21, owner review): dark backgrounds, a brand typeface instead of the LaTeX
default, and every element inside the Shorts safe zone.

Frame: 9 x 16 units (1 unit = 120 px at 1080 x 1920).
Safe zone: left 5 %, right 14 % (action buttons), top 10 %, bottom 25 % (title, channel, subscribe).
Use T() for words and numbers (auto-fitted to the safe width) and MathTex only where layout needs TeX
(fractions, roots).
"""
from manim import Text, VGroup, ManimColor, BOLD, NORMAL
import numpy as np

FRAME_W, FRAME_H = 9., 16.
SAFE_L, SAFE_R = -FRAME_W/2 + .05*FRAME_W, FRAME_W/2 - .14*FRAME_W
SAFE_T, SAFE_B = FRAME_H/2 - .10*FRAME_H, -FRAME_H/2 + .25*FRAME_H
SAFE_W = SAFE_R - SAFE_L
CX = (SAFE_L + SAFE_R)/2           # horizontal centre of the safe zone (left of frame centre)
HEAD_Y = SAFE_T - .9               # headline centre line

DEFAULT = 'midnight'          # owner decision, 2026-10-21

PALETTES = {
    # A: near-black with the blue/yellow/red/teal family popularised by 3Blue1Brown-style math channels
    'midnight':  dict(bg='#14161B', ink='#ECEFF4', mute='#8B93A1', a='#58C4DD', b='#F9D65C', c='#FC6255', d='#5CD0B3', font='Lexend'),
    # B: chalkboard: green-black board, chalk colours, handwriting
    'chalk':     dict(bg='#1E2B26', ink='#F1F1E8', mute='#9DB0A6', a='#8EC5E8', b='#F3D46B', c='#F28AA0', d='#A8E0B5', font='Kalam'),
    # C: deep navy blueprint with cyan and amber
    'blueprint': dict(bg='#0B1D33', ink='#F3F6FA', mute='#7F95B2', a='#4FD1E8', b='#FFB547', c='#FF6B6B', d='#7CE0C3', font='Outfit Thin'),
}


def fit_safe(m, w=None, margin=.15):
    """Scale a mobject down (never up) so it fits the safe width, and keep it inside the safe box."""
    w = SAFE_W - 2*margin if w is None else w
    if m.width > w: m.scale_to_fit_width(w)
    l, r = m.get_left()[0], m.get_right()[0]
    if l < SAFE_L + margin: m.shift(np.array([SAFE_L + margin - l, 0, 0]))
    if r > SAFE_R - margin: m.shift(np.array([SAFE_R - margin - r, 0, 0]))
    return m


def make_T(pal):
    def T(s, size=72, color=None, weight=BOLD, w=None):
        return fit_safe(Text(s, font=pal['font'], weight=weight, font_size=size, color=color or pal['ink']), w)
    return T


def headline(pal, *parts, y=HEAD_Y, buff=.3):
    """parts: (text, size, colour key or hex) tuples, laid out in one line and fitted to the safe width."""
    T = make_T(pal)
    g = VGroup(*[T(s, size, pal.get(c, c)) for s, size, c in parts]).arrange(np.array([1, 0, 0]), buff=buff, aligned_edge=np.array([0, -1, 0]))
    return fit_safe(g).move_to([CX, y, 0])


def delta_dark(pal=None, scale=1.):
    """Delta for dark backgrounds: navy outlines and legs become the palette's muted tone, so the character
    stays readable. Owner decision (2026-10-21): in Shorts Delta appears only at the hook and the payoff, small,
    inside the safe zone."""
    import sys, os
    sys.path.insert(0, os.path.dirname(__file__))
    from characters.delta import DeltaCharacter
    pal = pal or PALETTES[DEFAULT]
    d = DeltaCharacter().scale(scale)
    navy = {'#16243A', '#1B2A44', '#14213A'}
    for m in d.family_members_with_points():
        if m.get_stroke_width() > 0 and ManimColor(m.get_stroke_color()).to_hex().upper() in navy:
            m.set_stroke(color=pal['mute'])
    d.legs.set_stroke(color=pal['mute'])
    d.eyes.set_color('#16243A'); d.mouth.set_stroke(color='#16243A')
    return d
