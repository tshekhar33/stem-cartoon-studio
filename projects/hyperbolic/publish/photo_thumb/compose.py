"""Photo-style thumbnail for the hyperbolic-functions film (2026-11-12), in the style of the 1/x and speedometer photo
thumbnails, on the same vidIQ plate. Everything written is the film's own and exact:

- headline A "COSINE... WITHOUT A CIRCLE?!" or B "WHERE'S THE CIRCLE?!" (the film's opening question: why is
  (e^x + e^-x)/2 called a cosine?);
- left diary "HYPERBOLIC COSINE (THEY SAY)": cosh x = (e^x + e^-x)/2, "cosh" circled, box "NO CIRCLE? / NO ANGLE?";
- right diary "BUT IT LIVES HERE (A HYPERBOLA!)": the unit circle (dashed) inside x^2 - y^2 = 1, the asymptotes, the
  point (cosh a, sinh a) at a = 1.14 (the film's value), the sector of area a/2 hatched with a red "?", and a box
  "x² − y² = 1";
- board: chalk.py.

    ~/.venv-manim/bin/manim -s -t -r 1280,720 --disable_caching --media_dir MEDIA chalk.py ChalkLayer
    ~/.venv-manim/bin/python -I compose.py PLATE.jpg MEDIA/images/chalk/ChalkLayer_ManimCE_v0.21.0.png OUT.png A|B
"""
import importlib.util
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "sc_compose", os.path.join(HERE, "../../../speedometer_calculus/publish/photo_thumb/compose.py"))
sc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sc)        # the speedometer compositor (board cleanup incl. the right-board box, headline sizing)
ox = sc.ox                          # the 1/x compositor (paper, masks, page placement, chalk, headline style)

W, H, INK, RED = ox.W, ox.H, ox.INK, ox.RED
BLUE = (64, 118, 186)
HEADLINES = {"A": ("COSINE... WITHOUT A CIRCLE?!", 1.0), "B": ("WHERE'S THE CIRCLE?!", 1.0)}


def runs(d, x, y, parts):
    """Draw text runs left to right on a baseline: parts = [(text, size, raise_px)]. Returns the end x."""
    for s, size, up in parts:
        f = ox.font(size)
        d.text((x, y - up), s, font=f, fill=INK, anchor="ls")
        x += f.getlength(s)
    return x


def runs_w(parts):
    return sum(ox.font(size).getlength(s) for s, size, _ in parts)


def left_page():
    im, d = ox.paper()
    ox.title(d, "HYPERBOLIC COSINE", "(THEY SAY)")
    big, sup = 112, 68
    y = 600                                        # fraction bar
    head = [("cosh x =", big, 0)]
    num = [("e", big, 0), ("x", sup, 50), (" + e", big, 0), ("−x", sup, 50)]
    fw = runs_w(num) + 30
    x0 = (W - runs_w(head) - 26 - fw) / 2 + 28                 # nudged right, clear of the thumb
    runs(d, x0, y + 40, head)
    cosh_w = ox.font(big).getlength("cosh")
    fx = x0 + runs_w(head) + 26
    d.line([(fx, y), (fx + fw, y)], fill=INK, width=8)
    runs(d, fx + 15, y - 22, num)
    d.text((fx + fw / 2, y + 22), "2", font=ox.font(big), fill=INK, anchor="mt")
    cx = x0 + cosh_w / 2
    d.ellipse([x0 - 22, y - 70, x0 + cosh_w + 22, y + 70], outline=RED, width=8)
    bx0, by0, bx1, by1 = 175, 905, 760, 1150
    d.rectangle([bx0, by0, bx1, by1], outline=RED, width=8)
    ox.text(d, ((bx0 + bx1) / 2, by0 + 70), "NO CIRCLE?", 96, fill=RED)
    ox.text(d, ((bx0 + bx1) / 2, by0 + 172), "NO ANGLE?", 96, fill=RED)
    ox.arrow(d, (cx, by0 - 8), (cx, y + 80), fill=RED, width=8, head=30)
    return im


def dashed(d, pts, fill, width=5, on=3, off=3):
    pts = list(pts)
    for i in range(0, len(pts) - 1, on + off):
        seg = pts[i:i + on + 1]
        if len(seg) > 1:
            d.line(seg, fill=fill, width=width)


def right_page(a=1.14):
    im, d = ox.paper()
    d.line([(31, 0), (31, H)], fill=(205, 205, 205), width=3)
    ox.title(d, "BUT IT LIVES HERE", "(A HYPERBOLA!)")
    O, u = np.array([300.0, 735.0]), 190.0
    Gp = lambda x, y: (O[0] + u * x, O[1] - u * y)
    ymax = 1.7
    # hatched sector: O -> (1, 0) -> along the hyperbola to (cosh a, sinh a) -> O; its area is a/2
    ts = np.linspace(0, a, 200)
    poly = [Gp(0, 0)] + [Gp(np.cosh(t), np.sinh(t)) for t in ts]
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    hatch = Image.new("L", (W, H), 0)
    hd = ImageDraw.Draw(hatch)
    for c in range(-H, W + H, 30):
        hd.line([(c, H), (c + H, 0)], fill=255, width=4)
    hatch = Image.fromarray((np.array(hatch) * (np.array(mask) > 0)).astype(np.uint8))
    im.paste(Image.new("RGB", (W, H), (255, 222, 110)), (0, 0), mask)      # the area itself, highlighted
    im.paste(Image.new("RGB", (W, H), INK), (0, 0), hatch)
    d = ImageDraw.Draw(im)
    # asymptotes y = +-x, dashed and light
    for sgn in (1, -1):
        dashed(d, [Gp(x, sgn * x) for x in np.linspace(-1.95, ymax, 160)], fill=(150, 150, 150), width=4)
    # axes
    ox.arrow(d, (14, O[1]), (870, O[1]), width=6, head=26)
    ox.arrow(d, (O[0], O[1] + u * ymax + 10), (O[0], O[1] - u * ymax - 30), width=6, head=26)
    # unit circle, dashed blue
    th = np.linspace(0, 2 * np.pi, 400)
    dashed(d, [Gp(np.cos(t), np.sin(t)) for t in th], fill=BLUE, width=6, on=4, off=3)
    # hyperbola, both branches, |y| <= ymax and x on the page
    tm = np.arcsinh(ymax)
    for sgn in (1, -1):
        pts = [Gp(sgn * np.cosh(t), np.sinh(t)) for t in np.linspace(-tm, tm, 300)]
        pts = [p for p in pts if 14 < p[0] < 880]
        d.line(pts, fill=INK, width=9, joint="curve")
    # the ray and the point (cosh a, sinh a)
    Pp = Gp(np.cosh(a), np.sinh(a))
    d.line([Gp(0, 0), Pp], fill=INK, width=6)
    d.ellipse([Pp[0] - 15, Pp[1] - 15, Pp[0] + 15, Pp[1] + 15], fill=RED)
    for i, s in enumerate(("(cosh a,", " sinh a)")):                 # right of the branch, under the point
        d.text((Pp[0] + 30, Pp[1] + 70 + 62 * i), s, font=ox.font(62), fill=INK, anchor="ls",
               stroke_width=8, stroke_fill=ox.PAPER)
    # red ? on the sector
    q = np.array(poly)
    r = np.roll(q, -1, axis=0)
    cr = q[:, 0] * r[:, 1] - r[:, 0] * q[:, 1]                         # area centroid of the sector
    cxs, cys = (q + r).T @ cr / (3 * cr.sum())
    ox.text(d, (cxs + 14, cys + 2), "?", 128, fill=RED, stroke=10)
    # box x^2 - y^2 = 1
    bx0, by0, bx1, by1 = 470, 1088, 860, 1196
    d.rectangle([bx0, by0, bx1, by1], fill=ox.PAPER, outline=INK, width=6)
    runs(d, bx0 + 32, by1 - 30, [("x", 86, 0), ("2", 54, 36), (" − y", 86, 0), ("2", 54, 36), (" = 1", 86, 0)])
    return im


def main(plate, chalk_png, out, which="A"):
    import cv2
    img = np.array(Image.open(plate).convert("RGB").resize((1280, 720), Image.LANCZOS))
    skin, paper_px = ox.masks(img)
    allowed = (1 - skin).astype(np.float32)
    allowed[:, 262:1012] = 0
    allowed = cv2.GaussianBlur(allowed, (0, 0), 1.2)
    img = sc.clean_board(img)
    img = ox.clean_headline(img)
    img = ox.chalk_on(img, chalk_png, allowed)
    img = ox.place_page(img, left_page(), ox.QUAD_L, skin, paper_px)
    img = ox.place_page(img, right_page(), ox.QUAD_R, skin, paper_px)
    words, boost = HEADLINES[which]
    img = sc.headline(img, words, boost=boost)
    Image.fromarray(img).save(out, optimize=True)


if __name__ == "__main__":
    main(*sys.argv[1:5])
