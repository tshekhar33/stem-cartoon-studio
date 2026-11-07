"""Photo-style thumbnail for the speedometer-calculus film (2026-11-07), in the style of the 1/x photo thumbnail
(projects/one_over_x/publish/photo_thumb/), on the same vidIQ plate: person, hands, desk and board kept, everything
written replaced with this film's own content, all of it from its first 30 seconds and exact:

- headline "0 ÷ 0 = 72?!" (A) or "SPEEDOMETER... DIVIDES BY 0!" (B), in the 1/x headline style;
- left diary "THE SPEED RULE (AT ONE INSTANT)": speed = distance / time = 0 m / 0 s, circled, with a box
  "0 ÷ 0 = ERROR!" (the frozen instant: no distance in no time, the calculator says Error);
- right diary "BUT THE DIAL SAYS (RIGHT NOW!)": a speedometer, 0-120 km/h over 240 degrees, the needle on 72, a red
  "?" and the readout box "72 km/h";
- board: chalk.py (the film's s = t^2/4 with the tangent at 40 s; its window speeds; v = lim ds/dt), after the
  plate's own board formulas and its d/dx(ln x) box are removed.

    ~/.venv-manim/bin/manim -s -t -r 1280,720 --disable_caching --media_dir MEDIA chalk.py ChalkLayer
    ~/.venv-manim/bin/python -I compose.py PLATE.jpg MEDIA/images/chalk/ChalkLayer_ManimCE_v0.21.0.png OUT_A.png A
    ~/.venv-manim/bin/python -I compose.py PLATE.jpg MEDIA/images/chalk/ChalkLayer_ManimCE_v0.21.0.png OUT_B.png B
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../one_over_x/publish/photo_thumb"))
import compose as ox  # noqa: E402  (the 1/x thumbnail: paper, masks, page placement, chalk and headline helpers)

W, H, INK, RED = ox.W, ox.H, ox.INK, ox.RED
HEADLINES = {"A": ("0 ÷ 0 = 72?!", 1.25), "B": ("SPEEDOMETER... DIVIDES BY 0!", 1.0)}   # (words, size boost)


def frac(d, cx, y, num, den, size, bar_pad=18, gap=12):
    """A stacked fraction centred at (cx, y): returns its width."""
    f = ox.font(size)
    w = max(f.getlength(num), f.getlength(den)) + 2 * bar_pad
    d.line([(cx - w / 2, y), (cx + w / 2, y)], fill=INK, width=7)
    d.text((cx, y - gap), num, font=f, fill=INK, anchor="ms")
    d.text((cx, y + gap), den, font=f, fill=INK, anchor="mt")
    return w


def left_page():
    im, d = ox.paper()
    ox.title(d, "THE SPEED RULE", "(AT ONE INSTANT)")
    # speed = distance / time
    y1 = 470
    s1 = ox.font(96)
    lw = s1.getlength("speed =")
    fw = max(ox.font(78).getlength("distance"), ox.font(78).getlength("time")) + 36
    x0 = (W - lw - 24 - fw) / 2
    d.text((x0, y1), "speed =", font=s1, fill=INK, anchor="lm")
    frac(d, x0 + lw + 24 + fw / 2, y1 + 4, "distance", "time", 78)
    # = 0 m / 0 s, circled
    y2 = 735
    eqw = ox.font(150).getlength("=")
    fw2 = max(ox.font(150).getlength("0 m"), ox.font(150).getlength("0 s")) + 36
    x1 = (W - eqw - 30 - fw2) / 2
    d.text((x1, y2), "=", font=ox.font(150), fill=INK, anchor="lm")
    cx = x1 + eqw + 30 + fw2 / 2
    frac(d, cx, y2 + 4, "0 m", "0 s", 150, gap=14)
    d.ellipse([cx - fw2 / 2 - 34, y2 - 150, cx + fw2 / 2 + 34, y2 + 160], outline=RED, width=8)
    # the box: 0 ÷ 0 = / ERROR!
    bx0, by0, bx1, by1 = 175, 955, 800, 1170
    d.rectangle([bx0, by0, bx1, by1], outline=RED, width=8)
    ox.text(d, ((bx0 + bx1) / 2, by0 + 62), "0 ÷ 0 =", 96, fill=RED)
    ox.text(d, ((bx0 + bx1) / 2, by0 + 156), "ERROR!", 96, fill=RED)
    ox.arrow(d, (cx, by0 - 8), (cx, y2 + 168), fill=RED, width=8, head=30)
    return im


def right_page(vmax=120, v=72, sweep=240.0):
    im, d = ox.paper()
    d.line([(31, 0), (31, H)], fill=(205, 205, 205), width=3)        # the crease the plate's right page has
    ox.title(d, "BUT THE DIAL SAYS", "(RIGHT NOW!)")
    C, R = np.array([462.0, 735.0]), 290.0
    ang = lambda u: np.radians(90 + sweep / 2 - sweep * u / vmax)     # 0 at 210 degrees, vmax at -30 degrees
    pt = lambda u, r: (C[0] + r * np.cos(ang(u)), C[1] - r * np.sin(ang(u)))
    arc = [pt(u, R) for u in np.linspace(0, vmax, 200)]
    d.line(arc, fill=INK, width=9, joint="curve")
    for u in range(0, vmax + 1, 10):
        major = u % 20 == 0
        d.line([pt(u, R), pt(u, R - (44 if major else 24))], fill=INK, width=7 if major else 5)
        if major:
            ox.text(d, pt(u, R - 92), str(u), 60)
    # the needle on v, red, with its hub
    tip, tail = pt(v, R - 40), pt(v + vmax / 2, 34)
    d.line([tail, tip], fill=RED, width=14)
    d.ellipse([C[0] - 26, C[1] - 26, C[0] + 26, C[1] + 26], fill=INK)
    ox.text(d, (C[0], C[1] + 118), "km/h", 70)
    ox.text(d, (712, 410), "?", 185, fill=RED, stroke=10)                # beside the needle tip, outside the scale
    # readout box
    bx0, by0, bx1, by1 = 185, 1025, 740, 1185
    d.rectangle([bx0, by0, bx1, by1], outline=INK, width=7)
    ox.text(d, ((bx0 + bx1) / 2, (by0 + by1) / 2 - 4), "72 km/h", 132)
    return im


def clean_board(img):
    """The 1/x board cleanup, plus the plate's boxed d/dx(ln x) = 1/x on the right board."""
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    h, s, v = [hsv[..., i].astype(np.int32) for i in range(3)]
    skin = (((h <= 17) | (h >= 170)) & (s >= 42) & (v >= 55))
    chalk = ((v > 95) & (s < 120)) | ((h >= 18) & (h <= 40) & (s > 50) & (v > 100))
    m = np.zeros(img.shape[:2], np.uint8)
    m[170:448, 0:300] = 1
    m[180:400, 1000:1280] = 1
    m = (m & chalk & ~skin).astype(np.uint8)
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    m[np.where(skin)] = 0
    return cv2.inpaint(img, m * 255, 9, cv2.INPAINT_TELEA)


def headline(img, s, ref="POWER RULE... FAILS!", width=1240, top=8, stretch=1.3, boost=1.0):
    """The 1/x headline at the same letter size times boost (that headline fills the 1240 px width), capped at the
    frame width: a shorter line keeps the letter size, a longer one shrinks to fit."""
    lw = lambda t: ImageFont.truetype(ox.HEAD, 240).getlength(t)
    w = int(min(width, width * boost * lw(s) / lw(ref)))
    return ox.headline(img, s=s, width=w, top=top, stretch=stretch)


def main(plate, chalk_png, out, which="A"):
    img = np.array(Image.open(plate).convert("RGB").resize((1280, 720), Image.LANCZOS))
    skin, paper_px = ox.masks(img)
    allowed = (1 - skin).astype(np.float32)
    allowed[:, 262:1012] = 0
    allowed = cv2.GaussianBlur(allowed, (0, 0), 1.2)
    img = clean_board(img)
    img = ox.clean_headline(img)
    img = ox.chalk_on(img, chalk_png, allowed)
    img = ox.place_page(img, left_page(), ox.QUAD_L, skin, paper_px)
    img = ox.place_page(img, right_page(), ox.QUAD_R, skin, paper_px)
    words, boost = HEADLINES[which]
    img = headline(img, words, boost=boost)
    Image.fromarray(img).save(out, optimize=True)


if __name__ == "__main__":
    main(*sys.argv[1:5])
