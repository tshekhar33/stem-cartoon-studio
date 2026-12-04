"""Thumbnails for the hub film of the map-of-maths series (series/map_of_maths/OUTLIER-PLAN.md section 4).

Title: "All of Math Explained in 8 Minutes With One Number". The six branches the film visits and the object each
thumbnail tile shows (each is the cold open of a later film in the series, SERIES-PLAN.md section 3):

  Geometry       a street grid with a diamond, the "circle" of a grid city (pi = 4 there)
  Number theory  355/113, the fraction that matches pi to 6 decimals
  Algebra        the five-pad clock (2 x 2 = 4 = -1 there)
  Shapes         a three-cornered roller under a plank (constant width w, perimeter pi w)
  Calculus       a tower of squares of area 1, 1/4, 1/9, ... (total pi^2/6)
  Probability    two dice (two random whole numbers share no factor with chance 6/pi^2)

Three variants for Test & Compare, all showing the same six objects and none repeating the title:

  A  six tiles      the trend's own format (a grid of branches, as the breakout "every branch" videos use), with one
                    twist that reads at 160 px: the same yellow pi in every tile
  B  map + Pip      the series map, six regions meeting at a glowing pi, Pip pointing at it, "IT'S ALL π"
  C  six counters   no headline: six readouts, one per branch (the film's first frame); five stop on 3.14159 and
                    the grid city's stops on 4.00000, because there pi really is 4

Run:  .venv/bin/python projects/all_of_math/covers_all.py
Writes renders/all_of_math_v1/covers/: 4K PNG and JPEG, 1280x720 JPEG, dark and light feed mock-ups with the
title, a 160 px legibility strip, and a search-results mock-up beside the top titles for "all of math explained"
(competitors' thumbnails drawn as grey boxes; no third-party images are stored).
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KIT = ROOT / "projects" / "half_is_three"            # the last film's cover helpers and Pip
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(KIT))
import covers as K                                     # noqa: E402
from covers import col, text, line, dot                # noqa: E402

K.FONTS["rmb"] = K.LM + "lmroman10-bold.otf"
K.FONTS["pib"] = "/usr/share/fonts/opentype/stix/STIXGeneral-Bold.otf"   # Latin Modern has no Greek
OUT = ROOT / "renders" / "all_of_math_v1" / "covers"
TITLE = "All of Math Explained in 8 Minutes With One Number"
DURATION = "7:21"
W, H = 1280, 720

NAVY0, NAVY1, TILE = (0x0B, 0x13, 0x2B), (0x16, 0x24, 0x48), (0x14, 0x20, 0x40)
WHITE, DIM, INK = (0xF4, 0xF6, 0xFA), (0x8A, 0x9B, 0xBF), (0x06, 0x0A, 0x16)
YEL = (0xFF, 0xE0, 0x1B)
ODD = (0xFF, 0x6B, 0x4A)                    # the one counter that does not read 3.14159
LCD_BG = (0x0A, 0x12, 0x10)
# one muted colour per branch (borders and map regions only; yellow stays the single bright accent, on pi)
BR = [("GEOMETRY", (0x2E, 0xC8, 0xE6)), ("NUMBERS", (0xF0, 0x8A, 0x3C)), ("ALGEBRA", (0xA8, 0x86, 0xF0)),
      ("SHAPES", (0x2C, 0xC4, 0x9A)), ("CALCULUS", (0x9C, 0xD8, 0x4A)), ("PROBABILITY", (0xF0, 0x6A, 0x86))]


def paint(rgb, a=1.0, w=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a))
    if w is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def background(c):
    sh = skia.GradientShader.MakeRadial((W * 0.6, H * 0.45), W * 0.8, [col(NAVY1), col(NAVY0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def pi_glyph(c, x, base, size, align="c", glow=True):
    """pi in STIX bold, yellow, with a soft glow"""
    if glow:
        f = K.font("pib", size)
        w = f.measureText("π")
        x0 = x - (w / 2 if align == "c" else w if align == "r" else 0)
        c.drawString("π", x0, base, f, paint(YEL, 0.55, blur=size * 0.12))
    text(c, "π", x, base, "pib", size, YEL, align)


# ---- the six objects (centre cx, cy; s is the size of the box they fit in)

def city(c, cx, cy, s):
    """a grid of streets and the grid city's 'circle': every corner 4 blocks from the fountain, a diamond"""
    n, step = 8, s / 8
    x0, y0 = cx - s / 2, cy - s / 2
    for k in range(n + 1):
        c.drawLine(x0 + k * step, y0, x0 + k * step, y0 + s, paint(DIM, 0.45, s * 0.012))
        c.drawLine(x0, y0 + k * step, x0 + s, y0 + k * step, paint(DIM, 0.45, s * 0.012))
    r = 4 * step
    pth = skia.Path()
    pth.moveTo(cx, cy - r)
    for i in range(1, 5):                       # staircase-free diamond: the set of corners at block distance 4
        a = math.radians(-90 + 90 * i)
        pth.lineTo(cx + r * math.cos(a), cy + r * math.sin(a))
    pth.close()
    c.drawPath(pth, paint(WHITE, 1.0, s * 0.04))
    dot(c, cx, cy, s * 0.035, BR[0][1])


def fraction(c, cx, cy, s):
    size = s * 0.36
    text(c, "355", cx, cy - s * 0.06, "rmb", size, WHITE, "c")
    f = K.font("rmb", size)
    w = f.measureText("355") * 1.08
    c.drawLine(cx - w / 2, cy + s * 0.01, cx + w / 2, cy + s * 0.01, paint(WHITE, 1.0, s * 0.03))
    text(c, "113", cx, cy + s * 0.31, "rmb", size, WHITE, "c")


def clock(c, cx, cy, s):
    """five pads 0-4 round a ring; arrows for 'times 2': 1 -> 2 -> 4"""
    r = s * 0.36
    pos = [(cx + r * math.sin(2 * math.pi * k / 5), cy - r * math.cos(2 * math.pi * k / 5)) for k in range(5)]
    c.drawCircle(cx, cy, r, paint(DIM, 0.7, s * 0.02))
    for a_, b_ in ((1, 2), (2, 4)):
        (x0, y0), (x1, y1) = pos[a_], pos[b_]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        k = 0.35                                  # bow the arrow away from the ring's centre
        qx, qy = mx + (mx - cx) * k, my + (my - cy) * k
        pth = skia.Path(); pth.moveTo(x0, y0); pth.quadTo(qx, qy, x1, y1)
        c.drawPath(pth, paint(BR[2][1], 1.0, s * 0.03))
        ang = math.atan2(y1 - qy, x1 - qx)
        tip = (x1 - math.cos(ang) * s * 0.1, y1 - math.sin(ang) * s * 0.1)
        for d in (2.5, -2.5):
            c.drawLine(*tip, tip[0] - math.cos(ang + d / 6) * s * 0.08, tip[1] - math.sin(ang + d / 6) * s * 0.08,
                       paint(BR[2][1], 1.0, s * 0.03))
    for k, (x, y) in enumerate(pos):
        c.drawCircle(x, y, s * 0.105, paint(WHITE))
        text(c, str(k), x, y + s * 0.045, "black", s * 0.13, INK, "c")


def reuleaux_path(cx, cy, w):
    """the three-cornered roller of width w, corner up, centred on its triangle's centroid"""
    v = [(cx, cy - w / math.sqrt(3)), (cx - w / 2, cy + w / (2 * math.sqrt(3))), (cx + w / 2, cy + w / (2 * math.sqrt(3)))]
    pth = skia.Path()
    pth.moveTo(*v[1])
    for centre, start in ((v[0], 120.0), (v[1], 0.0), (v[2], -120.0)):
        pth.arcTo(skia.Rect.MakeXYWH(centre[0] - w, centre[1] - w, 2 * w, 2 * w), start, -60.0, False)
    pth.close()
    return pth


def roller(c, cx, cy, s):
    w = s * 0.62
    oy = cy + s * 0.04                              # centroid; the roller spans oy - 0.577w to oy + 0.423w
    top, bot = oy - w / math.sqrt(3), oy + w - w / math.sqrt(3)
    c.drawPath(reuleaux_path(cx, oy, w), paint(BR[3][1], 0.25))
    c.drawPath(reuleaux_path(cx, oy, w), paint(WHITE, 1.0, s * 0.035))
    plank = skia.Rect.MakeLTRB(cx - s * 0.47, top - s * 0.075, cx + s * 0.47, top)
    c.drawRoundRect(plank, s * 0.015, s * 0.015, paint((0xC8, 0x9B, 0x62)))
    c.drawLine(cx - s * 0.5, bot + s * 0.012, cx + s * 0.5, bot + s * 0.012, paint(DIM, 0.9, s * 0.02))


def tower(c, cx, cy, s):
    """squares of side 1, 1/2, 1/3, ... stacked: areas 1, 1/4, 1/9, ..."""
    a0 = s * 0.33
    sides = [a0 / k for k in range(1, 9)]
    y = cy + sum(sides) / 2
    for k, a in enumerate(sides):
        r = skia.Rect.MakeXYWH(cx - a / 2, y - a, a, a)
        c.drawRect(r, paint(BR[4][1], 0.30 if k else 0.4))
        c.drawRect(r, paint(WHITE, 1.0, max(1.2, s * 0.022)))
        y -= a


def die(c, cx, cy, a, n, rot):
    c.save(); c.translate(cx, cy); c.rotate(rot)
    r = skia.Rect.MakeXYWH(-a / 2, -a / 2, a, a)
    c.drawRoundRect(r, a * 0.18, a * 0.18, paint(WHITE))
    spots = {2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
             5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}[n]
    for u, v in spots:
        c.drawCircle(u * a * 0.25, v * a * 0.25, a * 0.085, paint(INK))
    c.restore()


def dice(c, cx, cy, s):
    die(c, cx - s * 0.2, cy + s * 0.06, s * 0.36, 4, -12)
    die(c, cx + s * 0.2, cy - s * 0.06, s * 0.36, 3, 10)


OBJECTS = [city, fraction, clock, roller, tower, dice]


def hex_pts(cx, cy, r):
    return [(cx + r * math.cos(math.radians(-90 + 60 * k)), cy + r * math.sin(math.radians(-90 + 60 * k)))
            for k in range(6)]


def mini_map(c, cx, cy, r):
    """the series mark: the six-region map, all regions lit (the hub visits every one)"""
    v = hex_pts(cx, cy, r)
    for k in range(6):
        pth = skia.Path(); pth.moveTo(cx, cy); pth.lineTo(*v[k]); pth.lineTo(*v[(k + 1) % 6]); pth.close()
        c.drawPath(pth, paint(BR[k][1], 0.9))
        c.drawPath(pth, paint(NAVY0, 1.0, 2.0))
    dot(c, cx, cy, r * 0.16, YEL)


# ---- A: six tiles

def cover_a(c):
    background(c)
    m, g = 34, 20
    tw, th = (W - 2 * m - 2 * g) / 3, (H - 2 * m - g) / 2
    for k, (fn, (name, rgb)) in enumerate(zip(OBJECTS, BR)):
        x, y = m + (k % 3) * (tw + g), m + (k // 3) * (th + g)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 22, 22)
        c.drawRRect(rr, paint(TILE))
        c.drawRRect(rr, paint(rgb, 1.0, 4))
        fn(c, x + tw * 0.34, y + th * 0.44, th * 0.62)
        pi_glyph(c, x + tw * 0.78, y + th * 0.6, 150)
        text(c, name, x + 22, y + th - 22, "black", 30, WHITE, "l")


# ---- B: the map, Pip and "IT'S ALL π"

def pip_pointing(c, x, ground, height, target):
    from pip2 import Pip, POSES
    p = Pip(height, x, ground, 1.0, seed=2.7)
    p.key(0.0, POSES["point"]); p.expr(0.0, "surprised")
    p.look_w(0.0, 5.0, target)
    # no "!" mark: the face carries the surprise, and yellow stays the one accent (pi)
    p.bake(t_end=3.0)
    p.draw(c, 1.25)


def big_map(c, cx, cy, r):
    v = hex_pts(cx, cy, r)
    c.drawPath(skia.Path.Polygon(v, True), paint(INK, 0.6, blur=18))
    for k in range(6):
        pth = skia.Path(); pth.moveTo(cx, cy); pth.lineTo(*v[k]); pth.lineTo(*v[(k + 1) % 6]); pth.close()
        c.drawPath(pth, paint(TILE))
        c.drawPath(pth, paint(BR[k][1], 0.22))
        c.drawPath(pth, paint(BR[k][1], 1.0, 5))
        mx = (v[k][0] + v[(k + 1) % 6][0]) / 2
        my = (v[k][1] + v[(k + 1) % 6][1]) / 2
        OBJECTS[k](c, cx + (mx - cx) * 0.6, cy + (my - cy) * 0.6, r * 0.42)
    c.drawCircle(cx, cy, r * 0.27, paint(YEL, 0.45, blur=26))
    c.drawCircle(cx, cy, r * 0.25, paint(NAVY0))
    c.drawCircle(cx, cy, r * 0.25, paint(YEL, 1.0, 6))
    pi_glyph(c, cx, cy + r * 0.13, r * 0.42)


def cover_b(c):
    background(c)
    cx, cy, r = 905, 360, 318
    big_map(c, cx, cy, r)
    pip_pointing(c, 300, 840, 640, (cx, cy))         # big and cropped at the waist: the face reads in the feed
    x0, x1 = text(c, "IT'S ALL ", 46, 668, "black", 104, WHITE, "l", outline=10, shadow=True)
    pi_glyph(c, x1, 668, 150, "l")


# ---- C: six counters, no headline

def cover_c(c):
    background(c)
    m, g, mb = 34, 20, 66                       # a deeper bottom margin keeps the duration badge off the last readout
    tw, th = (W - 2 * m - 2 * g) / 3, (H - m - mb - g) / 2
    for k, (fn, (name, rgb)) in enumerate(zip(OBJECTS, BR)):
        x, y = m + (k % 3) * (tw + g), m + (k // 3) * (th + g)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 22, 22)
        c.drawRRect(rr, paint(TILE))
        c.drawRRect(rr, paint(rgb, 1.0, 4))
        fn(c, x + tw / 2, y + th * 0.31, th * 0.44)
        lcd = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 20, y + th * 0.6, tw - 40, th * 0.32), 12, 12)
        c.drawRRect(lcd, paint(LCD_BG))
        c.drawRRect(lcd, paint(DIM, 0.6, 2.5))
        f = K.font("mono", 74)
        # the grid city's counter reads 4: around / across for the diamond is 8r / 2r (verify_hub.py). The odd one
        # out is true, and it is the question the film opens on.
        s, rgb = ("4.00000", ODD) if k == 0 else ("3.14159", YEL)
        sw = f.measureText(s)
        bx, by = x + tw / 2 - sw / 2, y + th * 0.6 + th * 0.16 + 26
        c.drawString(s, bx, by, f, paint(rgb, 0.5, blur=9))
        c.drawString(s, bx, by, f, paint(rgb))


COVERS = [("cover_A_six_tiles", cover_a, ""),
          ("cover_B_map_pip", cover_b, "IT'S ALL π"),
          ("cover_C_six_counters", cover_c, "")]

# the top results for "all of math explained" / "branches of mathematics" (vidIQ, 4 Dec 2026): titles only
COMPETITORS = [("ALL OF MATH explained without the boring stuff", "Catenius · 740K views · 2 months ago"),
               ("Every Type of Math Explained in 9 Minutes.", "Mentor Mike · 819K views · 2 years ago"),
               ("Every Branch of Mathematics Explained", "Mr Space Explainer · 242K views · 2 weeks ago"),
               ("6 Pillars of Mathematics | Everything Is Connected", "Aion · 189K views · 10 days ago")]


def main():
    sys.path.insert(0, str(ROOT / "courses" / "calculus_visual_intuition" / "tools"))
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION, K.COMPETITORS = TITLE, DURATION, COMPETITORS
    imgs = []
    for stem, fn, thumb in COVERS:
        img = K.render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = K.save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = K.resized(img, 1280, 720)
        q1, n1 = K.save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        lvl, _, msg = title_lint.lint(TITLE, thumb)
        print(f"{stem}: 4K q{q4} {n4 / 1e6:.2f} MB, 720p q{q1} {n1 / 1e6:.2f} MB; title_lint {lvl} {msg}")
        imgs.append(small)
    labels = ["A  six tiles", "B  map + Pip", "C  six counters"]
    K.feed(imgs, True, OUT / "feed_check_dark.png", labels)
    K.feed(imgs, False, OUT / "feed_check_light.png", labels)
    K.search_page(imgs[0], OUT / "search_check_A.png")
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(col((0x0F, 0x0F, 0x0F)))
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90),
                         skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
