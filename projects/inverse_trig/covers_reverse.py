"""Thumbnails for the broad inverse-trig film: the pick from the outside report (PACKAGING.md section 10), pair 1's
picture with pair 6's title.

The picture, checked in research/compute_inverse_trig.py: a bead at height 0.5 on the y-axis sends a beam to the unit
circle; it meets the circle at angle 30° (sin 30° = 0.5); the arc from (1, 0) to that point glows. Its length is
π/6 = arcsin(0.5): input a height, get back an arc. That is inverse trig, and the reason for the name.

  A  navy, "TRIG IN / REVERSE"    (our palette)
  B  black, the same              (the colour test: pure black against navy in YouTube's dark feed)
  C  navy, no headline            (the picture alone)

Run:  .venv/bin/python projects/inverse_trig/covers_reverse.py   (writes renders/inverse_trig_v1/covers_reverse/)
"""
import math

import skia

import covers as K
from covers import col, text, line, arc, dot, W, H

OUT = K.ROOT / "renders" / "inverse_trig_v1" / "covers_reverse"
TITLE = "The Visual Proof That Makes Inverse Trig Obvious"
CYAN, MAGENTA, WHITE, DIM = (0x00, 0xE5, 0xFF), (0xE0, 0x40, 0xFF), (0xF4, 0xF6, 0xFA), (0x8A, 0x9B, 0xBF)


def bg_navy(c):
    K.background(c)


def bg_black(c):
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color4f=skia.Color4f(0, 0, 0, 1)))


def hero(c, cx, cy, r, label_size=56):
    """the unit circle, the bead at 0.5, the beam, and the glowing arc arcsin(0.5) = 30°"""
    line(c, cx - r - 46, cy, cx + r + 46, cy, WHITE, 2.4, a=0.55)
    line(c, cx, cy + r + 40, cx, cy - r - 40, WHITE, 2.4, a=0.55)
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color4f=col(WHITE, 0.9), Style=skia.Paint.kStroke_Style,
                                       StrokeWidth=5.5))
    yb = cy - r * 0.5                                    # height 0.5
    px = cx + r * math.cos(math.radians(30))             # where sin = 0.5 on the right half
    # the sector, faintly, and its two radii
    sector = skia.Path()
    sector.moveTo(cx, cy)
    sector.arcTo(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), 0, -30, False)
    sector.close()
    c.drawPath(sector, skia.Paint(AntiAlias=True, Color4f=col(MAGENTA, 0.16)))
    line(c, cx, cy, px, yb, WHITE, 2.5, a=0.45)
    # the beam from the bead to the circle
    line(c, cx, yb, px - 18, yb, CYAN, 9, glow=9, dash=[22, 13])
    head = skia.Path(); head.moveTo(px - 4, yb); head.lineTo(px - 30, yb - 15); head.lineTo(px - 30, yb + 15); head.close()
    c.drawPath(head, skia.Paint(AntiAlias=True, Color4f=col(CYAN)))
    # the answer: the arc from (1, 0) up to the point
    arc(c, cx, cy, r, 0, 30, MAGENTA, 22, glow=18)
    dot(c, cx + r, cy, 9, MAGENTA)
    dot(c, px, yb, 15, MAGENTA, glow=14)
    dot(c, cx, yb, 17, CYAN, glow=16)
    text(c, "0.5", cx - 24, yb + label_size * 0.36, "black", label_size, WHITE, "r", outline=label_size * 0.12, shadow=True)


def headline(c):
    K.headline(c, [("TRIG IN", WHITE)], 40, 500, 120)
    K.headline(c, [("REVERSE", CYAN)], 34, 660, 168)


def cover_a(c):
    bg_navy(c)
    hero(c, 905.0, 380.0, 270.0)
    headline(c)
    K.mark(c)


def cover_b(c):
    bg_black(c)
    hero(c, 905.0, 380.0, 270.0)
    headline(c)
    K.mark(c)


def cover_c(c):
    bg_navy(c)
    hero(c, 640.0, 372.0, 300.0, 64)
    K.mark(c)


COVERS = [("cover_A_trig_in_reverse_navy", cover_a, "TRIG IN REVERSE"),
          ("cover_B_trig_in_reverse_black", cover_b, "TRIG IN REVERSE"),
          ("cover_C_reverse_no_headline", cover_c, "0.5")]


def main():
    import sys
    sys.path.insert(0, str(K.ROOT / "courses" / "calculus_visual_intuition" / "tools"))
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION = TITLE, "5:00"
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
    labels = ["A  navy", "B  black", "C  no headline"]
    K.feed(imgs, True, OUT / "feed_check_dark.png", labels)
    K.feed(imgs, False, OUT / "feed_check_light.png", labels)
    K.search_page(imgs[0], OUT / "search_results_mock.png")
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(col((0x0F, 0x0F, 0x0F)))
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
