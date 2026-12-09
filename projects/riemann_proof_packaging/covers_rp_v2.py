"""Riemann proof film packagings, v2: redrawn in the owner's own thumbnail hand (STYLE-NOTES.md).

v1 (covers_rp.py) took the film's pictures but set them in Inter Black, used a plain stick figure, and gave P3
3Blue1Brown's red "Why?". The owner's own thumbnails for the dark-style films (2-BUTTON CALCULATOR, 4 PIECES = 1/4,
WHERE IS DU?, WHICH IS IT?) share one hand:
  - a headline in Anton, white, with its key line in yellow, two to four words, often a question or an equation;
  - one neon hero object on black or a dark grid, a dashed yellow circle on the spot that matters;
  - Nu (ring head, tilted teal orbit, neutron dot, dot eyes, mono-line limbs) reacting at the edge;
  - maths in serif, labels in the hand font (Gaegu), device labels in tracked caps (Montserrat).
The film's own title lettering is Montserrat Black, and its palette is the dark kit's
(projects/style_kit/src/kit.py on branch claude/project-thread-qokpvj).

  P1  SOLVED?                 the film's first frame: THE RIEMANN HYPOTHESIS (Montserrat Black), the gold SOLVED?
                              stamp, the terminal's YES ✓, the line of zeros; Nu points at the answer, eyes wide
  P2  17,000,000 LINES        the owner's equation headline: 17,000,000 LINES / = 1 SENTENCE (the hook: "17 million
                              lines … what it proves fits in one sentence"); the paper tower; Nu at its foot; a check
  P3  WHY THIS LINE?          the owner's question headline; the neon critical line with a dashed yellow circle on a
                              zero; its waves; the gold prime staircase; Nu thinking

Run:  .venv/bin/python projects/riemann_proof_packaging/covers_rp_v2.py
Fonts (OFL, in fonts/): Anton, Montserrat Black and ExtraBold, Gaegu Bold.
"""
import math
import sys
from pathlib import Path

import numpy as np
import skia

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import covers_rp as V1                                   # noqa: E402  (ground, zeros, stamp, check, tower, feed)
from covers_rp import K, col, text, paint, W, H, BG, GOLD, GREEN, GREY, WHITE   # noqa: E402

FONTS = HERE / "fonts"
K.FONTS["anton"] = str(FONTS / "Anton-Regular.ttf")
K.FONTS["mont"] = str(FONTS / "Montserrat-Black.ttf")
K.FONTS["montxb"] = str(FONTS / "Montserrat-ExtraBold.ttf")
K.FONTS["hand"] = str(FONTS / "Gaegu-Bold.ttf")
OUT = V1.OUT

# the dark kit's palette (style_kit/src/kit.py) and the film's colour code (riemann_proof/src/rh.py)
CHALK = (0xEC, 0xE8, 0xDF)
DIM = (0x7E, 0x88, 0x8E)
TEAL = (0x4D, 0xB6, 0xC6)
CYAN = (0x3F, 0xD8, 0xF0)          # zeros and their waves
KGOLD = (0xE9, 0xB9, 0x49)         # primes
KGREEN = (0x3F, 0xCC, 0xA4)        # checked
YEL = (0xFF, 0xD8, 0x1A)           # the owner's headline yellow


# ---------------------------------------------------------------- Nu, from the kit's rig (y up there, y down here)
POSES = {
    "stand":   dict(torso=0, head=0, sh_b=-8, el_b=6, sh_f=8, el_f=6, hip_b=-5, kn_b=0, hip_f=5, kn_f=0, eyes="neutral"),
    "point":   dict(torso=4, head=0, sh_b=-10, el_b=10, sh_f=88, el_f=4, hip_b=-8, kn_b=0, hip_f=8, kn_f=0, eyes="wide"),
    "think":   dict(torso=-4, head=12, sh_b=-25, el_b=95, sh_f=18, el_f=158, hip_b=-4, kn_b=0, hip_f=6, kn_f=0, eyes="up"),
    "shock":   dict(torso=-12, head=-6, sh_b=-105, el_b=-45, sh_f=105, el_f=45, hip_b=-14, kn_b=-8, hip_f=12, kn_f=-4,
                    eyes="wide"),
    "lean_in": dict(torso=20, head=8, sh_b=25, el_b=25, sh_f=45, el_f=35, hip_b=-6, kn_b=-6, hip_f=10, kn_f=-4, eyes="wide"),
}
HEAD_R, NECK, TORSO, UPPER, FORE, THIGH, SHIN = 0.27, 0.07, 0.86, 0.44, 0.42, 0.5, 0.52


def _dir(deg):
    a = math.radians(deg)
    return np.array([math.sin(a), -math.cos(a)])


def nu(c, x, ground_y, height, pose="stand", facing=1, width=None, look_up=0.0):
    """Nu: a chalk ring head with a tilted teal orbit and a neutron dot, dot eyes, mono-line limbs (back limbs dim)"""
    p = POSES[pose]
    f = facing
    P = np.zeros(2)
    tdir = np.array([math.sin(math.radians(p["torso"])) * f, math.cos(math.radians(p["torso"]))])
    N = P + TORSO * tdir
    hd = p["torso"] + p["head"]
    hdir = np.array([math.sin(math.radians(hd)) * f, math.cos(math.radians(hd))])
    Hc = N + (NECK + HEAD_R) * hdir
    S = N - 0.12 * tdir

    def arm(sh, el):
        a1 = p["torso"] + sh
        d1 = _dir(a1); E = S + UPPER * np.array([d1[0] * f, d1[1]])
        d2 = _dir(a1 + el); Wr = E + FORE * np.array([d2[0] * f, d2[1]])
        return [S, E, Wr]

    def leg(hip, kn):
        d1 = _dir(hip); Kn = P + THIGH * np.array([d1[0] * f, d1[1]])
        d2 = _dir(hip + kn); Fo = Kn + SHIN * np.array([d2[0] * f, d2[1]])
        return [P, Kn, Fo]

    legs = [leg(p["hip_b"], p["kn_b"]), leg(p["hip_f"], p["kn_f"])]
    low = min(pt[1] for lg in legs for pt in lg)
    top = Hc[1] + HEAD_R
    k = height / (top - low)
    lw = width or max(2.0, 7.0 * k / 115.0)

    def to(pt):
        return (x + (pt[0] - P[0]) * k, ground_y - (pt[1] - low) * k)

    def limb(pts, a=1.0):
        pth = skia.Path(); pth.moveTo(*to(pts[0]))
        for q in pts[1:]:
            pth.lineTo(*to(q))
        c.drawPath(pth, paint(CHALK, a, w=lw))

    limb(arm(p["sh_b"], p["el_b"]), 0.62); limb(legs[0], 0.62)
    limb([P, N])
    limb(legs[1]); limb(arm(p["sh_f"], p["el_f"]))
    hx, hy = to(Hc)
    r = HEAD_R * k
    c.drawCircle(hx, hy, r, paint(BG))
    c.drawCircle(hx, hy, r, paint(CHALK, 1.0, w=lw * 0.9))
    # eyes
    ex, ey = hx + 0.09 * f * k, hy - 0.02 * k - (0.04 * k if p["eyes"] == "up" or look_up else 0)
    rad = (0.034 if p["eyes"] == "wide" else 0.026) * k
    for dx in (-0.075, 0.075):
        c.drawCircle(ex + dx * k, ey, rad, paint(CHALK))
    # the neutron: a faint tilted orbit and a bright dot
    c.save(); c.translate(hx, hy); c.rotate(-math.degrees(0.42) * f)
    c.drawOval(skia.Rect.MakeXYWH(-HEAD_R * 1.55 * k, -HEAD_R * 0.5 * k, HEAD_R * 3.1 * k, HEAD_R * 1.0 * k),
               paint(TEAL, 0.85, w=max(1.6, lw * 0.45)))
    ang = 0.6 * 2 * math.pi
    nx, ny = math.cos(ang) * HEAD_R * 1.55 * k, -math.sin(ang) * HEAD_R * 0.5 * k
    c.drawCircle(nx, ny, max(2.0, 0.045 * k) * 1.8, paint(TEAL, 0.5, blur=3))
    c.drawCircle(nx, ny, max(2.0, 0.045 * k), paint(TEAL))
    c.restore()


# ---------------------------------------------------------------- the owner's hand: headline, dashed circle, neon
def headline(c, lines, x, y0, size, gap=1.0, align="l"):
    """Anton lines, white or yellow, with the dark drop shadow the owner's thumbnails use"""
    y = y0
    for s, rgb in lines:
        f = K.font("anton", size)
        w = f.measureText(s)
        xx = x - (w if align == "r" else w / 2 if align == "c" else 0)
        c.drawString(s, xx + size * 0.03, y + size * 0.05, f, paint((0, 0, 0), 0.85, blur=size * 0.05))
        c.drawString(s, xx, y, f, paint(rgb))
        y += size * gap


def dashed_circle(c, cx, cy, r, rgb=YEL, w=6.0):
    p = paint(rgb, 1.0, w=w)
    p.setPathEffect(skia.DashPathEffect.Make([18.0, 12.0], 0.0))
    c.drawCircle(cx, cy, r, paint(rgb, 0.35, w=w * 2.2, blur=6))
    c.drawCircle(cx, cy, r, p)


def neon_line(c, x0, y0, x1, y1, rgb, w):
    c.drawLine(x0, y0, x1, y1, paint(rgb, 0.35, w=w * 3.5, blur=w * 2))
    c.drawLine(x0, y0, x1, y1, paint(rgb, 1.0, w=w))
    c.drawLine(x0, y0, x1, y1, paint(WHITE, 0.6, w=w * 0.35))


# ---------------------------------------------------------------- P1
def cover_p1(c):
    V1.ground(c, 11)
    V1.zeros_column(c, 36, -10, H + 10, 12, r=8, band=False, a=0.7)
    V1.zeros_column(c, 1172, -10, H + 10, 13, r=11)
    f = K.font("mont", 100)
    size = 100 * 900 / f.measureText("HYPOTHESIS")
    for k, s in enumerate(("THE RIEMANN", "HYPOTHESIS")):
        y = 60 + size * (0.86 + k * 1.0)
        c.drawString(s, 84 + 3, y + 5, K.font("mont", size), paint((0, 0, 0), 0.8, blur=5))
        c.drawString(s, 84, y, K.font("mont", size), paint(CHALK))
    V1.stamp(c, "SOLVED?", 875, 440, 108, KGOLD, -7)
    r = skia.Rect.MakeXYWH(84, 478, 450, 196)
    c.drawRoundRect(r, 16, 16, paint((0x0A, 0x12, 0x14)))
    c.drawRoundRect(r, 16, 16, paint(KGREEN, 0.45, w=9, blur=8))
    c.drawRoundRect(r, 16, 16, paint(KGREEN, 0.9, w=3.5))
    text(c, "> check proof", 110, 534, "mono", 32, GREY, "l")
    x0, x1 = text(c, "YES", 110, 642, "mont", 100, KGREEN, "l")
    c.drawString("YES", x0, 642, K.font("mont", 100), paint(KGREEN, 0.5, blur=10))
    V1.check(c, x1 + 66, 605, 76, KGREEN)
    nu(c, 690, 694, 176, "point", facing=-1)


# ---------------------------------------------------------------- P2
def cover_p2(c):
    V1.ground(c, 21)
    for k in range(16):
        text(c, ["theorem riemann_hypothesis : RiemannHypothesis := by", "  intro s hs htriv",
                 "  have h := zero_free_region s", "  exact critical_line h hs", "  nlinarith [sq_nonneg (x - 1)]",
                 "  field_simp", "  ring_nf", "  linarith"][k % 8], 60, 40 + k * 44, "mono", 24, TEAL, "l", a=0.10)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 760, H), paint(BG, 0.75, blur=60))
    c.drawRect(skia.Rect.MakeXYWH(1010 - 170, 0, 340, H), paint((0xEC, 0xE6, 0xD4), 0.08, blur=50))
    V1.paper_tower(c, 1010, 240, -20, 676)
    c.drawLine(760, 678, 1280, 678, paint(DIM, 0.6, 2))
    nu(c, 1185, 677, 150, "shock", facing=-1)
    headline(c, [("17,000,000 LINES", WHITE), ("= 1 SENTENCE", YEL)], 56, 210, 124, gap=1.1)
    V1.check(c, 300, 560, 150, KGREEN)
    text(c, "every step checked", 400, 590, "hand", 44, KGREEN, "l")


# ---------------------------------------------------------------- P3
def cover_p3(c):
    V1.ground(c, 31)
    lx = 690
    ys = V1.zeros_column(c, lx, -10, H + 10, 11, r=12)
    text(c, "½", lx + 44, 704, "stix", 48, CYAN, "c")
    # waves from the zeros into the prime staircase
    x0, x1, yb, yt = 790, 1220, 640, 240
    for k, y in enumerate(ys):
        if not 60 < y < 660:
            continue
        wv = skia.Path(); wv.moveTo(lx + 16, y)
        for i in range(1, 121):
            u = i / 120
            wv.lineTo(lx + 16 + u * 230, y + 11 * math.sin(u * (9 + 2.5 * k)) * (1 - 0.5 * u))
        c.drawPath(wv, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0,
                                  Shader=skia.GradientShader.MakeLinear([(lx, 0), (lx + 250, 0)],
                                                                        [col(CYAN, 0.85), col(CYAN, 0.0)])))
    sx = (x1 - x0) / 72.0
    sy = (yb - yt) / len(V1.PRIMES)
    pth = skia.Path(); pth.moveTo(x0, yb)
    n = 0
    for p in V1.PRIMES:
        xx = x0 + p * sx
        pth.lineTo(xx, yb - n * sy); n += 1; pth.lineTo(xx, yb - n * sy)
    pth.lineTo(x1, yb - n * sy)
    c.drawPath(pth, paint(KGOLD, 0.45, w=12, blur=8))
    c.drawPath(pth, paint(KGOLD, 1.0, w=6))
    text(c, "primes", 1060, 690, "hand", 46, KGOLD, "c")
    # the zero that matters, circled
    zy = min(ys, key=lambda y: abs(y - 400))
    dashed_circle(c, lx, zy, 46)
    headline(c, [("WHY THIS", WHITE), ("LINE?", YEL)], 60, 220, 190, gap=1.02)
    # the owner's curved arrow from the question to the line
    arr = skia.Path(); arr.moveTo(470, 360); arr.quadTo(600, 330, lx - 52, zy)
    c.drawPath(arr, paint(YEL, 1.0, w=8))
    ang = math.atan2(zy - 330, lx - 52 - 600)
    for d in (0.5, -0.5):
        c.drawLine(lx - 52, zy, lx - 52 - math.cos(ang + d) * 30, zy - math.sin(ang + d) * 30, paint(YEL, 1.0, w=8))
    nu(c, 360, 690, 200, "think", facing=1)


TITLES = {
    "P1": "Is the Riemann Hypothesis Solved? A Machine Says Yes",
    "P2": "17 Million Lines Proved the Riemann Hypothesis. What Did They Prove?",
    "P3": "Why Dots on One Line Decide Where Every Prime Falls",
}
COVERS = [("cover_P1_solved_v2", cover_p1, "P1"), ("cover_P2_17_million_lines_v2", cover_p2, "P2"),
          ("cover_P3_why_this_line_v2", cover_p3, "P3")]


def main():
    K.DURATION = "5:17"
    imgs = []
    for stem, fn, key in COVERS:
        img = K.render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = K.save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = K.resized(img, 1280, 720)
        q1, n1 = K.save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K q{q4} {n4 / 1e6:.2f} MB, 720p q{q1} {n1 / 1e6:.2f} MB")
        imgs.append(small)
    titles = [TITLES[k] for _, _, k in COVERS]
    V1.feed(imgs, titles, True, OUT / "feed_check_dark_v2.png", [k + " v2" for _, _, k in COVERS])
    V1.feed(imgs, titles, False, OUT / "feed_check_light_v2.png", [k + " v2" for _, _, k in COVERS])
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas(); sc.clear(col((0x0F, 0x0F, 0x0F)))
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90),
                         skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px_v2.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
