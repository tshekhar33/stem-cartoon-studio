"""Three thumbnail variants for YouTube Test & Compare (plan stage, before the film exists).

The title asks why the product rule adds and the chain rule multiplies. The thumbnails show the
answer's two objects without repeating a title word: a growing rectangle whose two strips add and
whose corner (the product of the changes) is the one bright accent, and one nudge stretched twice.

    cd projects/product_vs_chain/packaging
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/pvc_thumbs thumbnails.py ThumbA ThumbB ThumbC
    ~/.venv-manim/bin/python downsample.py /tmp/pvc_thumbs OUT_DIR     # 1280x720 PNGs + feed-size check sheet
"""
from manim import *
import numpy as np

BG = "#E9F0EE"         # series substrate
INK = "#172B33"
PANEL = "#D3E0DC"      # the original rectangle
STRIP = "#2E8C8A"      # the two strips that survive (teal, not bright)
CORNER = "#E0443A"     # the corner: the single bright accent
CONTEXT = "#526871"
SERIF = "IBM Plex Serif"


def glow(mob, color, widths=((44, 0.07), (28, 0.13), (16, 0.22))):
    """Soft halo: copies of the outline at falling opacity behind the shape."""
    g = VGroup()
    for w, op in widths:
        g.add(mob.copy().set_fill(opacity=0).set_stroke(color, width=w, opacity=op))
    return g


def grown_rect(w, h, dw, dh, origin=ORIGIN):
    """Rectangle w by h with its bottom-left at origin, grown by dw and dh: body, two strips, corner."""
    o = np.array(origin, dtype=float)
    def box(x0, y0, x1, y1, fill, op=1.0):
        return Rectangle(width=x1 - x0, height=y1 - y0, stroke_width=0, fill_color=fill,
                         fill_opacity=op).move_to(o + [(x0 + x1) / 2, (y0 + y1) / 2, 0])
    body = box(0, 0, w, h, PANEL)
    side = box(w, 0, w + dw, h, STRIP)
    top = box(0, h, w, h + dh, STRIP)
    corner = box(w, h, w + dw, h + dh, CORNER)
    edges = VGroup(
        Rectangle(width=w, height=h, stroke_color=INK, stroke_width=9, fill_opacity=0).move_to(body),
        Rectangle(width=w + dw, height=h + dh, stroke_color=INK, stroke_width=9,
                  fill_opacity=0).move_to(o + [(w + dw) / 2, (h + dh) / 2, 0]),
        Line(o + [w, 0, 0], o + [w, h + dh, 0], color=INK, stroke_width=6),
        Line(o + [0, h, 0], o + [w + dw, h, 0], color=INK, stroke_width=6),
    )
    return VGroup(body, side, top, glow(corner, CORNER), corner, edges), corner


def glyph(s, size, color=INK):
    return Text(s, font=SERIF, weight=BOLD, color=color, font_size=size)


def stretch_bars(x0, y_top, unit, gap=1.05, thick=0.34):
    """One nudge, stretched by 2 then by 3: bars of length 1, 2 and 6 units, left-aligned."""
    g = VGroup()
    ys = [y_top - k * gap for k in range(3)]
    for L, y in zip((1, 2, 6), ys):
        bar = RoundedRectangle(width=L * unit, height=thick, corner_radius=thick / 2, stroke_width=0,
                               fill_color=INK, fill_opacity=1).move_to([x0 + L * unit / 2, y, 0])
        g.add(bar)
    labs = VGroup()
    for k, s in ((0, "×2"), (1, "×3")):
        pad = thick / 2 + 0.08
        a = Arrow([x0 + 0.25, ys[k] - pad, 0], [x0 + 0.25, ys[k + 1] + pad, 0], buff=0, color=CONTEXT,
                  stroke_width=9, tip_length=0.22, max_tip_length_to_length_ratio=0.5)
        t = glyph(s, 86, CONTEXT).next_to(a, RIGHT, buff=0.2)
        labs.add(a, t)
    return VGroup(g, labs)


class _Thumb(Scene):
    def setup(self):
        self.camera.background_color = BG


class ThumbA(_Thumb):
    """Recommended. One object: the two strips are the plus pieces; the corner is the times piece,
    and it goes to zero."""

    def construct(self):
        rect, corner = grown_rect(5.2, 3.6, 1.5, 1.5, origin=[-6.7, -3.5, 0])
        c = corner.get_center()
        lens = Circle(radius=1.75, stroke_color=INK, stroke_width=10, fill_color=BG,
                      fill_opacity=1).move_to([4.4, 1.55, 0])
        lines = VGroup(*[Line(corner.get_corner(d), lens.point_at_angle(a), color=INK, stroke_width=5)
                         for d, a in ((UL, PI * 0.78), (DR, PI * 1.32))])
        times = glyph("×", 300, CORNER).move_to(lens)
        zero = MathTex(r"\to 0", font_size=190, color=INK).next_to(lens, DOWN, buff=0.35)
        plus1 = glyph("+", 170, BG).move_to(rect[1].get_center())    # on the side strip
        plus2 = glyph("+", 170, BG).move_to(rect[2].get_center())    # on the top strip
        self.add(rect, lines, glow(lens, CORNER, ((30, 0.08), (18, 0.14))), lens, times, zero, plus1, plus2)


class ThumbB(_Thumb):
    """The two-rule split (the "+ versus ×" layout GPT suggested): f·g with a plus over the rectangle,
    f(g) with a times over the stretched nudge."""

    def construct(self):
        rect, corner = grown_rect(4.0, 2.75, 1.25, 1.25, origin=[-6.75, -3.4, 0])
        plus = glyph("+", 300, STRIP)
        fg = MathTex(r"f\cdot g", font_size=150, color=INK)
        head_l = VGroup(fg, plus).arrange(RIGHT, buff=0.5).move_to([-3.75, 2.45, 0])
        times = glyph("\u00d7", 300, INK)
        fog = MathTex(r"f(g)", font_size=150, color=INK)
        head_r = VGroup(fog, times).arrange(RIGHT, buff=0.5).move_to([3.75, 2.45, 0])
        bars = stretch_bars(0.85, 0.55, 1.0, gap=1.45, thick=0.42)
        div = Line([0.1, 3.7, 0], [0.1, -3.7, 0], color=CONTEXT, stroke_width=5, stroke_opacity=0.45)
        self.add(div, rect, head_l, head_r, bars)


class ThumbC(_Thumb):
    """No text: the grown rectangle alone, large, with the corner glowing."""

    def construct(self):
        rect, corner = grown_rect(7.4, 4.3, 1.9, 1.9, origin=[-4.65, -3.35, 0])
        self.add(rect)


# --- v2 set (23 Oct): script v2 opens on the third term the product rule throws away -------------

NIGHT = "#13222A"      # dark ground so the image separates from the white feed
CHALK = "#F2F5F3"      # the familiar formula
RED_HI = "#FF5A4E"     # the thrown-away term, brightened for the dark ground


class _Dark(Scene):
    def setup(self):
        self.camera.background_color = NIGHT


def product_rule(size=200):
    return MathTex(r"(fg)'", "=", r"f'g", "+", r"fg'", font_size=size, color=CHALK)


def thrown_term(size=230, angle=-14):
    """The third term, red, tipped and flying out of the formula with motion streaks behind it."""
    t = MathTex(r"+\,f'g'", font_size=size, color=RED_HI)
    t.rotate(angle * DEGREES)
    return t


class ThumbD(_Dark):
    """v2 recommended. The product rule every student knows, with a red third term flying out of it.

    Only the right-hand side is drawn, so the glyphs can be large enough to read at 160 px."""

    def construct(self):
        f = MathTex(r"f'g", "+", r"fg'", font_size=200, color=CHALK).set_stroke(CHALK, width=5)
        f.scale_to_fit_width(9.6).move_to([-1.6, 1.7, 0])
        t = thrown_term(250).set_stroke(RED_HI, width=6)
        t.scale_to_fit_height(3.0).move_to([3.55, -1.65, 0])
        tail = t.get_left() + LEFT * 0.15
        streaks = VGroup(*[
            Line(tail + UP * dy, tail + UP * dy + np.array([-2.4 + abs(dy) * 1.2, 1.35 - abs(dy) * 0.6, 0]),
                 color=RED_HI, stroke_width=w, stroke_opacity=op)
            for dy, w, op in ((0.5, 8, 0.35), (0.0, 12, 0.6), (-0.5, 8, 0.35))])
        halo = VGroup(*[t.copy().set_stroke(RED_HI, width=w, opacity=o).set_fill(opacity=0)
                        for w, o in ((44, 0.06), (28, 0.12), (16, 0.2))])
        self.add(f, streaks, halo, t)


class ThumbE(_Dark):
    """The same formula with the third term struck out in red: what the product rule drops."""

    def construct(self):
        f = MathTex(r"(fg)'", "=", r"f'g", "+", r"fg'", r"+\,f'g'", font_size=190, color=CHALK)
        f[5].set_color(RED_HI)
        f.scale_to_fit_width(12.4).move_to([0, 0.2, 0])
        strike = Line(f[5].get_corner(DL) + LEFT * 0.1 + DOWN * 0.05, f[5].get_corner(UR) + RIGHT * 0.1 + UP * 0.05,
                      color=RED_HI, stroke_width=26)
        box = SurroundingRectangle(f[5], buff=0.25, color=RED_HI, stroke_width=10, corner_radius=0.12)
        self.add(f, box, strike)
