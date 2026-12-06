"""Thumbnails for film 2 of the map-of-maths series: "This Fraction Fakes π to 6 Decimal Places".

The search for "355/113" (vidIQ, 6 Dec 2026) is history and admiration: "The Most Accurate Pi Value In Ancient Times",
"The (Nearly) Perfect Pi Approximation", "The Pi Fraction Nobody Talks About", "Why 355/113 is Almost Equal to Pi". This
film's angle is the fake: the fraction is caught, one digit gives it away, and the machine that made it jams. Every
variant shows that catch, drawn with the film's own kit (the first frame of the film is variant A, moving), so the click
is confirmed at once:

  A  the fake        355/113 ≠ π, big, with the two decimal rows under it: seven digits lit green, the eighth red
  B  the jam         the fraction machine with 355/113 in its window, its lamp red and JAMMED; Pip at the crank; the
                     fraction's decimals, seven green and one red
  C  the magnifier   the two decimal rows, huge, and a magnifier on the first digit that differs; Pip points at it

Series mark: the small map top right, its numbers region lit (one more sixth of a turn than film 1's).

Run:  PYTHONPATH=src .venv/bin/python projects/pi_fraction/covers_fraction.py
Writes renders/pi_fraction_v1/covers/: 4K PNG and JPEG, 1280x720 JPEG, dark and light feed mock-ups with the title, a
160 px legibility strip, and a search-results mock-up beside the top titles for "355/113" (competitors' thumbnails drawn
as grey boxes; no third-party images are stored).
"""
import math
import sys
from pathlib import Path

import numpy as np
import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(ROOT / "projects" / "half_is_three"))
from mograph.ctx import Ctx                              # noqa: E402
import kit                                               # noqa: E402
import atlas as A                                        # noqa: E402
from atlas import WHITE, DIM, YEL, INK0, CREAM, POSES, GOOD, BAD   # noqa: E402
import world as Wd                                       # noqa: E402
import covers as K                                       # noqa: E402

OUT = ROOT / "renders" / "pi_fraction_v1" / "covers"
TITLE = "This Fraction Fakes π to 6 Decimal Places"      # vidIQ 91 (6 Dec 2026)
DURATION = "3:20"
SCALE = 2.0                                              # drawn on the film's 1920x1080 grid, saved at 3840x2160

PI_ROW = Wd.PI_S[:10]                                    # 3.14159265
FR_ROW = Wd.decimals(355, 113, 10)                       # 3.14159292
K_SAME = Wd.matching(FR_ROW)                             # characters that match pi: "3.141592" (8)


def series_mark(ctx, t=0.0):
    A.draw_map(ctx, 1838, 84, 62, -120.0, t, 1.0, {1: 1.0}, {0: 1.0})


def rows(ctx, x, y0, gap, size, pi_label=True, ring=False, handle=45.0):
    """the two decimal rows, lined up: the matching block lit green behind both, the first different digit red"""
    c = ctx.c
    w_same = kit.width(PI_ROW[:K_SAME], size, "mono_sb")
    w_dig = kit.width(PI_ROW[K_SAME], size, "mono_sb")
    pad = size * 0.16
    box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - pad, y0 - size * 0.95, w_same + 2 * pad, gap + size * 1.35),
                                size * 0.18, size * 0.18)
    c.drawRRect(box, kit.paint(GOOD, 0.14))
    c.drawRRect(box, kit.paint(GOOD, 0.9, max(3.0, size * 0.04)))
    for k, (s, lab) in enumerate(((PI_ROW, "π"), (FR_ROW, "355/113"))):
        y = y0 + k * gap
        if pi_label:
            if lab == "π":
                A.text(ctx, lab, x - size * 0.45, y, size * 1.05, YEL, 1.0, "r", "pib")
            else:
                A.text(ctx, lab, x - size * 0.45, y - size * 0.08, size * 0.62, WHITE, 1.0, "r", "lmb")
        A.text(ctx, s[:K_SAME], x, y, size, GOOD, 1.0, "l", "mono_sb")
        A.text(ctx, s[K_SAME], x + w_same, y, size, BAD, 1.0, "l", "mono_sb", glow=0.5)
        A.text(ctx, s[K_SAME + 1:] + "…", x + w_same + w_dig, y, size, DIM, 1.0, "l", "mono_sb")
    if ring:
        cx, cy = x + w_same + w_dig / 2, y0 + gap / 2 - size * 0.32
        r = gap * 0.5 + size * 0.75
        c.drawCircle(cx, cy, r, kit.paint(YEL, 1.0, size * 0.09))
        ctx.g.drawCircle(cx, cy, r, kit.paint(YEL, 0.6, size * 0.2))
        ang = math.radians(handle)
        c.drawLine(cx + r * math.cos(ang), cy + r * math.sin(ang), cx + 1.55 * r * math.cos(ang),
                   cy + 1.55 * r * math.sin(ang), kit.paint(YEL, 1.0, size * 0.2))
    return w_same, w_dig


def host(h, x, ground, face, pose, expr, look):
    p = A.host(h, x, ground, face, seed=3.9)
    p.key(-1.0, POSES[pose]); p.expr(-1.0, expr)
    p.look_w(-1.0, 5.0, look)
    p.bake(t_end=3.0)
    return p


# ---- A: the fake

def cover_a(ctx):
    x0, x1 = A.fm(ctx, "355/113", 90, 420, 200, WHITE, 1.0, "l")
    A.text(ctx, "≠", x1 + 130, 410, 250, BAD, 1.0, "c", "pib", glow=0.8)
    A.pi_glyph(ctx, x1 + 440, 455, 400, 1.0, glow=0.8)
    rows(ctx, 500, 720, 150, 118)
    pip = host(320, 1590, 1062, -1.0, "gasp", "surprised", (1090, 380))
    A.draw_pip(ctx, pip, 0.5, 1.0)
    series_mark(ctx)


# ---- B: the jam

def cover_b(ctx):
    ctx.t = 0.08
    s = 1.2
    x, y = 70.0, 250.0
    Wd.machine(ctx, 0.08, 1.0, (355, 113), 1.0, 30.0, jam=1.0, x=x, y=y, s=s)
    cx = x + (Wd.CRANK[0] - Wd.MX) * s
    gy = y + Wd.MH * s + 6
    pip = host(430, cx + 170, gy + 40, -1.0, "gasp", "surprised", (x + Wd.MW * s / 2, y + 120))
    A.draw_pip(ctx, pip, 0.5, 1.0)
    # the fraction's decimals, big: seven digits right, then one wrong
    size = 116
    A.text(ctx, "355/113 =", 1150, 470, 72, WHITE, 1.0, "l", "lmb")
    w_same = kit.width(FR_ROW[:K_SAME], size, "mono_sb")
    bx = 1150.0
    box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 18, 520, w_same + 36, 170), 22, 22)
    ctx.c.drawRRect(box, kit.paint(GOOD, 0.14)); ctx.c.drawRRect(box, kit.paint(GOOD, 0.9, 5))
    A.text(ctx, FR_ROW[:K_SAME], bx, 650, size, GOOD, 1.0, "l", "mono_sb")
    A.text(ctx, FR_ROW[K_SAME], bx + w_same + 8, 650, size, BAD, 1.0, "l", "mono_sb", glow=0.6)
    A.text(ctx, "…", bx + w_same + kit.width("9", size, "mono_sb") + 8, 650, size, DIM, 1.0, "l", "mono_sb")
    series_mark(ctx)


# ---- C: the magnifier

def cover_c(ctx):
    rows(ctx, 470, 430, 230, 160, ring=True, handle=70.0)
    pip = host(520, 1700, 1080, -1.0, "point_up", "surprised", (1250, 400))
    A.draw_pip(ctx, pip, 0.5, 1.0)
    series_mark(ctx)


def render(fn):
    ctx = Ctx(scale=SCALE)
    ctx.begin(0.0)
    ctx.bloom = (0.34, 0.24)
    A.bg(ctx.c, 0.0)
    fn(ctx)
    arr = np.ascontiguousarray(ctx.finish())
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType)
    return img


COVERS = [("cover_A_the_fake", cover_a, "355/113 ≠ π 3.14159265 3.14159292"),
          ("cover_B_the_jam", cover_b, "FRACTION MACHINE 355/113 JAMMED 3.1415929"),
          ("cover_C_magnifier", cover_c, "π 3.14159265 3.14159292")]

# the top results for "355/113" (vidIQ, 6 Dec 2026): titles only
COMPETITORS = [("The Most Accurate Pi Value In Ancient Times", "MindYourDecisions · 514K views · 1 year ago"),
               ("The (Nearly) Perfect Pi Approximation #shorts", "Vsauce2 · 4.4M views · 4 years ago"),
               ("The Pi Fraction Nobody Talks About", "Euclidea · 6.5K views · 2 months ago"),
               ("Why 355/113 is Almost Equal to Pi (Continued Fractions Explained).", "Math Insights · 41 views · 3 weeks ago")]


def main():
    sys.path.insert(0, str(ROOT / "courses" / "calculus_visual_intuition" / "tools"))
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION, K.COMPETITORS = TITLE, DURATION, COMPETITORS
    imgs = []
    for stem, fn, thumb in COVERS:
        img = render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = K.save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = K.resized(img, 1280, 720)
        q1, n1 = K.save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        lvl, _, msg = title_lint.lint(TITLE, thumb)
        print(f"{stem}: 4K q{q4} {n4 / 1e6:.2f} MB, 720p q{q1} {n1 / 1e6:.2f} MB; title_lint {lvl} {msg}")
        imgs.append(small)
    labels = ["A  the fake", "B  the jam", "C  the magnifier"]
    K.feed(imgs, True, OUT / "feed_check_dark.png", labels)
    K.feed(imgs, False, OUT / "feed_check_light.png", labels)
    K.search_page(imgs[0], OUT / "search_check_A.png")
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(K.col((0x0F, 0x0F, 0x0F)))
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90),
                         skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
