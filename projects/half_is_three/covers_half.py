"""Thumbnails for "1/2 = 3 (And It's Not A Trick)": package 4 ("The Verified Paradox") rebuilt from code, plus two
alternatives for Test & Compare (PACKAGING.md).

The owner chose a Studio-generated cover for package 4; the image did not reach this session, so cover A is built from
the package's own description: a pitch-black background, one white equation 1/2 = 3 across the middle, the equals sign
underlined twice in glowing orange, and an emerald "100% PROVEN" badge. The equation is true on a 5-hour clock
(2 x 3 = 6 = 1; tools/verify_math.py), which the film shows by 0:20.

  A  package 4 as described
  B  the same, with Pip big on the right, pointing at the 3, surprised: a face for the feed (the determinants test)
  C  the clue instead of the badge: the five-mark dial with its needle on 3, and 0.5 crossed out in red; no words

Run:  .venv/bin/python projects/half_is_three/covers_half.py   (writes renders/half_is_three_v1/covers/)
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))
import covers as K                                         # noqa: E402
from covers import col, text                               # noqa: E402

K.FONTS["rmb"] = K.LM + "lmroman10-bold.otf"
OUT = K.ROOT / "renders" / "half_is_three_v1" / "covers"
TITLE = "1/2 = 3 (And It's Not A Trick)"
BLACK0, BLACK1 = (0x0D, 0x0D, 0x0D), (0x1C, 0x1F, 0x24)
WHITE, ORANGE, EMERALD, RED = (0xF6, 0xF7, 0xF9), (0xFF, 0x7A, 0x1A), (0x12, 0xC7, 0x6E), (0xFF, 0x2E, 0x3D)
INK, DIM, YEL = (0x06, 0x0A, 0x10), (0x8A, 0x93, 0xA3), (0xFF, 0xE0, 0x1B)


def paint(rgb, a=1.0, w=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a))
    if w is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def background(c):
    c.clear(col(BLACK0))
    sh = skia.GradientShader.MakeRadial((640, 360), 700, [col(BLACK1), col(BLACK0)])
    c.drawRect(skia.Rect.MakeWH(1280, 720), skia.Paint(Shader=sh))


def equation(c, cx, base, size, glow=True):
    """1/2 = 3 in Latin Modern bold, centred on cx; the '=' underlined twice in orange. Returns the 3's box."""
    f = K.font("rmb", size)
    parts = ["1/2", "=", "3"]
    gap = size * 0.2
    widths = [f.measureText(p) for p in parts]
    x = cx - (sum(widths) + 2 * gap) / 2
    boxes = []
    for p, w in zip(parts, widths):
        if glow:
            text(c, p, x, base, "rmb", size, WHITE, "l", a=0.35, outline=0.0, shadow=True)
        text(c, p, x, base, "rmb", size, WHITE, "l")
        boxes.append((x, w))
        x += w + gap
    ex0, eq_w = boxes[1]
    for dy in (0.04, 0.11):
        y = base + size * dy
        for blur, a, w in ((14, 0.7, size * 0.045), (0, 1.0, size * 0.03)):
            c.drawLine(ex0 - size * 0.02, y, ex0 + eq_w + size * 0.02, y, paint(ORANGE, a, w, blur))
    x3, w3 = boxes[2]
    return x3, w3


def badge(c, x, y, size=62, rot=-5.0):
    f = K.font("black", size)
    s = "100% PROVEN"
    w = f.measureText(s)
    c.save()
    c.translate(x, y); c.rotate(rot)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-24, -size * 0.92, w + 48, size * 1.28), 16, 16)
    c.drawRRect(rr.makeOffset(6, 8) if hasattr(rr, "makeOffset") else rr, paint(INK, 0.6, blur=6))
    c.drawRRect(rr, paint(EMERALD))
    c.drawRRect(rr, paint(WHITE, 0.9, 4))
    text(c, s, 0, 0, "black", size, WHITE, "l")
    c.restore()


def pip_pointing(c, x, ground, H, target):
    from pip2 import Pip, POSES
    p = Pip(H, x, ground, -1.0, seed=4.1)
    p.key(0.0, POSES["point"]); p.expr(0.0, "surprised")
    p.look_w(0.0, 5.0, target)
    p.mark(0.9, "!", 1.0)
    p.bake(t_end=3.0)
    p.draw(c, 1.25)


def dial(c, cx, cy, r, needle_to=3, n=5):
    """the hook's dial scale: n marks 0..n-1 round a circle, 0 at the top, the needle on needle_to"""
    c.drawCircle(cx, cy, r + 18, paint((0x24, 0x28, 0x30)))
    c.drawCircle(cx, cy, r + 18, paint(DIM, 1.0, 5))
    for k in range(n):
        a = math.radians(-90 + 360 * k / n)
        px, py = cx + r * 0.78 * math.cos(a), cy + r * 0.78 * math.sin(a)
        c.drawLine(cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a), cx + r * 1.05 * math.cos(a),
                   cy + r * 1.05 * math.sin(a), paint(WHITE, 1.0, 6))
        hot = k == needle_to
        text(c, str(k), px, py + r * 0.11, "black", r * 0.3, YEL if hot else WHITE, "c")
    a = math.radians(-90 + 360 * needle_to / n)
    tip = (cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a))
    c.drawLine(cx, cy, *tip, paint(ORANGE, 0.7, 18, 10))
    c.drawLine(cx, cy, *tip, paint(ORANGE, 1.0, 10))
    c.drawCircle(cx, cy, 16, paint(ORANGE))


def crossed(c, s, x, base, size, rgb=DIM):
    f = K.font("rmb", size)
    w = f.measureText(s)
    text(c, s, x, base, "rmb", size, rgb, "l")
    for blur, a, wd in ((10, 0.6, 22), (0, 1.0, 13)):
        c.drawLine(x - 12, base - size * 0.05, x + w + 12, base - size * 0.62, paint(RED, a, wd, blur))


def cover_a(c):
    background(c)
    equation(c, 640, 480, 330)
    badge(c, 70, 150)


def cover_b(c):
    background(c)
    x3, w3 = equation(c, 470, 470, 260)
    badge(c, 60, 145)
    pip_pointing(c, 1135, 655, 330, (x3 + w3 / 2, 380))


def cover_c(c):
    background(c)
    equation(c, 425, 330, 212)
    crossed(c, "0.5", 150, 600, 160, WHITE)
    dial(c, 1050, 390, 180)


COVERS = [("cover_A_proven", cover_a, "100% PROVEN"),
          ("cover_B_proven_with_pip", cover_b, "100% PROVEN"),
          ("cover_C_dial_clue", cover_c, "")]


def main():
    sys.path.insert(0, str(K.ROOT / "courses" / "calculus_visual_intuition" / "tools"))
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION = TITLE, "3:50"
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
    labels = ["A  package 4 as described", "B  with Pip reacting", "C  the dial clue"]
    K.feed(imgs, True, OUT / "feed_check_dark.png", labels)
    K.feed(imgs, False, OUT / "feed_check_light.png", labels)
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
