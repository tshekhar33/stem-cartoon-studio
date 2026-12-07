"""Hub thumbnails built with the methods of the niche's outliers (REVIVAL-PLAN.md, THUMBNAIL-TEARDOWN.md).

The hub's title sits in two families on YouTube, and each has its own proven way of drawing the topic:

  "All of math" family (Catenius 821K on 3.2K subs; Science Box 1.33M; Not Your Classroom 229K on 6K; Mentor Mike
  820K on 12K; Yuzu 39K in a week on 214 subs; Mr Space Explainer 268K; Domain of Science 16M):
    one giant word ("MATHEMATICS") over a wall of glowing school formulas, or a grid/ladder of every branch, often
    with faces whose emotion escalates.
  "π everywhere" family (3Blue1Brown 6.7M and 7.5M; Perhaps Barksley 67K on 2.9K subs; STEM in Motion 97K):
    black ground, serif maths type, π as the answer to something with no circle in it, a red "Why?" or "HOW?", and an
    arrow from the thing to π.

  O1  MATHEMATICS wall   Catenius / Science Box: a wall of glowing formulas from every branch, every π in them lit
                         yellow; the giant word; "= π" under it; Pip's face, big, as the human element
  O2  Why π?             3Blue1Brown / Barksley: six objects with no circle in them (dice, a clock, a grid city, a
                         fraction, a tower of squares, a roller) and one arrow each into a giant white π; a red "Why?"
  O3  Levels             Yuzu / Mentor Mike: six coloured columns, LEVEL 1 to 6, π in a stranger place at each level
                         (a circle, a fraction, a sum, a turn, dice, a city where it is 4), and Pip's face going from
                         calm to dizzy

Run:  .venv/bin/python projects/all_of_math/covers_outlier.py
Writes renders/all_of_math_v1/covers_outlier/: 4K PNG and JPEG, 1280x720 JPEG per variant, feed mock-ups and a
160 px strip. The side-by-side sheets with the competitors' thumbnails are made by tools/side_by_side.py into the
scratchpad only (third-party images are not stored in the repository).
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import covers_all as CA                                  # noqa: E402
import covers_revival as RV                              # noqa: E402
from covers_all import K, col, paint, text, W, H, BR, WHITE, INK, YEL   # noqa: E402
sys.path.insert(0, str(HERE))                            # this film's Pip (with the dizzy face) before the kit's

K.FONTS["stix"] = "/usr/share/fonts/opentype/stix/STIXGeneral-Regular.otf"
K.FONTS["stixi"] = "/usr/share/fonts/opentype/stix/STIXGeneral-Italic.otf"
OUT = ROOT / "renders" / "all_of_math_v1" / "covers_outlier"
TITLE = "All of Math Explained in 8 Minutes with One Number"
DURATION = "7:43"
RED = (0xF2, 0x2B, 0x2B)
NEON = (0xA9, 0xC4, 0xFF)


def formula(c, x, y, size, toks, rgb=WHITE, a=1.0, align="l", glow=0.0, pi_rgb=YEL, font="stix"):
    """a one-line formula from tokens: (text, kind), kind n normal, p pi (lit), s superscript, sp superscript pi"""
    def piece(t, k):
        sup = k in ("s", "sp")
        f = K.font("stixi" if t.isalpha() and len(t) == 1 and t not in "πΓ" and not sup and font == "stix" else font,
                   size * (0.62 if sup else 1.0))
        return f, sup
    total = 0.0
    for t, k in toks:
        f, _ = piece(t, k)
        total += f.measureText(t)
    x0 = x - (total if align == "r" else total / 2 if align == "c" else 0)
    xx = x0
    for t, k in toks:
        f, sup = piece(t, k)
        yy = y - (size * 0.42 if sup else 0)
        is_pi = k in ("p", "sp")
        cc = pi_rgb if is_pi else rgb
        if is_pi or glow:
            c.drawString(t, xx, yy, f, paint(cc, (0.9 if is_pi else glow) * a, blur=size * (0.14 if is_pi else 0.08)))
        c.drawString(t, xx, yy, f, paint(cc, a))
        xx += f.measureText(t)
    return x0, xx


def P(s):
    """split a plain string into tokens, every π lit"""
    out, buf = [], ""
    for ch in s:
        if ch == "π":
            if buf:
                out.append((buf, "n")); buf = ""
            out.append(("π", "p"))
        else:
            buf += ch
    if buf:
        out.append((buf, "n"))
    return out


def black(c, grid_rgb=(0x6A, 0x5A, 0xB8), grid_a=0.0):
    c.drawRect(skia.Rect.MakeWH(W, H), paint((0x04, 0x04, 0x07)))
    if grid_a:
        p = paint(grid_rgb, grid_a, w=1.2)
        for x in range(0, W + 1, 44):
            c.drawLine(x, 0, x, H, p)
        for y in range(0, H + 1, 44):
            c.drawLine(0, y, W, y, p)


def pip_face(c, x, ground, height, expr, target, pose="stand", face=1.0, seed=2.7):
    from pip2 import Pip, POSES
    p = Pip(height, x, ground, face, seed=seed)
    p.key(0.0, POSES[pose]); p.expr(0.0, expr)
    p.look_w(0.0, 5.0, target)
    p.bake(t_end=3.0)
    p.draw(c, 1.25)


# ---- O1: the MATHEMATICS wall (Catenius / Science Box method)

WALL = [
    (30, 70, 58, P("A = πr²")), (360, 64, 50, P("C = 2πr")), (650, 74, 60, [("e", "n"), ("i", "s"), ("π", "sp"), (" + 1 = 0", "n")]),
    (1010, 66, 50, P("sin π = 0")),
    (24, 178, 46, P("355/113 ≈ π")), (330, 186, 46, P("1 + 1/4 + 1/9 + … = ") + [("π", "p"), ("2", "s"), ("/6", "n")]),
    (930, 180, 48, P("V = 4/3 πr³")),
    (560, 470, 52, P("∫ e") + [("−x²", "s")] + P(" dx = √π")), (1010, 470, 46, P("Γ(½) = √π")),
    (560, 690, 46, P("P(coprime) = 6/") + [("π", "p"), ("2", "s")]), (1020, 690, 48, P("θ = π/2")),
]
WALL_RGB = (0x6F, 0xE0, 0xFF)


def wall_drawings(c):
    """the school drawings the family scatters between the formulas: a circle with its radius, a sine wave, a bell"""
    p = paint(WALL_RGB, 0.8, w=4); g = paint(WALL_RGB, 0.45, w=10, blur=6)
    for pp in (g, p):
        c.drawCircle(1210, 560, 52, pp); c.drawLine(1210, 560, 1262, 560, pp)
        sw = skia.Path(); sw.moveTo(470, 590)
        for i in range(1, 61):
            x = 470 + i * 3.2
            sw.lineTo(x, 590 - 32 * math.sin(i / 60 * 2 * math.pi))
        c.drawPath(sw, pp)
        bell = skia.Path(); bell.moveTo(780, 620)
        for i in range(1, 81):
            u = -3 + 6 * i / 80
            bell.lineTo(780 + i * 2.6, 620 - 70 * math.exp(-u * u / 2))
        c.drawPath(bell, pp)
    text(c, "r", 1236, 552, "stixi", 30, WALL_RGB, "c")


def cover_o1(c):
    black(c)
    for x, y, s_, toks in WALL:
        formula(c, x, y, s_, toks, WALL_RGB, 0.95, "l", glow=0.9)
    wall_drawings(c)
    # the giant word, narrowed so it stands tall across the full width (the family's condensed headline)
    sx = 0.80
    f = K.font("black", 100, sx)
    size = 100 * 1230 / f.measureText("MATHEMATICS")
    text(c, "MATHEMATICS", W / 2, 400, "black", size, WHITE, "c", sx=sx, outline=16, shadow=True)
    # "= π", lit, under the word
    text(c, "=", 640, 640, "black", 170, YEL, "c", outline=10)
    pth = RV.centred(RV.glyph_path("π", 270), 812, 580)
    c.drawPath(pth, paint(YEL, 0.6, blur=28))
    c.drawPath(pth, paint(YEL))
    # Pip, big and amazed, bottom left, looking up at the word (the face the family uses)
    pip_face(c, 200, H + 880, 1060, "surprised", (640, 250), pose="gasp", face=1.0)


# ---- O2: Why π? (3Blue1Brown / Barksley method)

def arrow(c, x0, y0, x1, y1, rgb, w=6.0, bow=0.18):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    nx, ny = -(y1 - y0), (x1 - x0)
    qx, qy = mx + nx * bow, my + ny * bow
    pth = skia.Path(); pth.moveTo(x0, y0); pth.quadTo(qx, qy, x1, y1)
    c.drawPath(pth, paint(rgb, 1.0, w))
    ang = math.atan2(y1 - qy, x1 - qx)
    for d in (0.5, -0.5):
        c.drawLine(x1, y1, x1 - math.cos(ang + d) * w * 4.2, y1 - math.sin(ang + d) * w * 4.2, paint(rgb, 1.0, w))


def cover_o2(c):
    black(c)
    px, py = 1010, 430
    pth = RV.centred(RV.glyph_path("π", 640, "stix"), px, py)
    b = pth.computeTightBounds()
    # four things with no circle in them: dice, the five-hour clock, 355/113, the grid city
    spots = [(190, 210), (470, 170), (170, 540), (460, 560)]
    order = [5, 2, 1, 0]
    for (x, y), k in zip(spots, order):
        CA.OBJECTS[k](c, x, y, 205)
    for (x, y), k in zip(spots, order):
        tx = b.left() + 12
        ty = py + (y - 380) * 0.42
        dx, dy = tx - x, ty - y
        d = math.hypot(dx, dy)
        arrow(c, x + dx / d * 125, y + dy / d * 125, tx - dx / d * 18, ty - dy / d * 18, YEL, 6.0, 0.05)
    c.drawPath(pth, paint(WHITE, 0.25, blur=30))
    c.drawPath(pth, paint(WHITE))
    text(c, "Why?", 1250, 150, "rmb", 150, RED, "r")
    arrow(c, 1258, 100, b.right() - 30, b.top() + 30, RED, 8.0, 0.4)


# ---- O3: six levels (Yuzu / Mentor Mike method)

LEVELS = [((0xE0, 0x2F, 0x3C), P("πr²"), "happy"),
          ((0xF0, 0x7A, 0x1E), P("355/113"), "grin"),
          ((0x2F, 0xA8, 0x4F), [("π", "p"), ("2", "s"), ("/6", "n")], "think"),
          ((0x14, 0x9C, 0xC8), [("e", "n"), ("i", "s"), ("π", "sp")], "surprised"),
          ((0x3A, 0x5B, 0xE0), P("6/") + [("π", "p"), ("2", "s")], "worried"),
          ((0x8A, 0x3C, 0xD8), P("π = 4"), "dizzy")]


def cover_o3(c):
    n = len(LEVELS)
    cw = W / n
    for k, (rgb, toks, expr) in enumerate(LEVELS):
        x0 = k * cw
        c.drawRect(skia.Rect.MakeXYWH(x0, 0, cw + 1, H), paint(rgb))
        sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(WHITE, 0.10), col((0, 0, 0), 0.22)])
        c.drawRect(skia.Rect.MakeXYWH(x0, 0, cw + 1, H), skia.Paint(Shader=sh))
        text(c, f"LEVEL {k + 1}", x0 + cw / 2, 58, "black", 38, WHITE, "c", outline=8)
        cx = x0 + cw / 2
        # where π turns up, stranger at every level: a circle, a fraction, a sum, a turn, dice, a city
        if k == 0:
            c.drawCircle(cx, 150, 52, paint(WHITE, 1.0, 6)); c.drawLine(cx, 150, cx + 52, 150, paint(WHITE, 1.0, 5))
        elif k == 2:
            CA.tower(c, cx, 150, 120)
        elif k == 3:
            CA.clock(c, cx, 150, 130)
        elif k == 4:
            CA.die(c, cx - 36, 152, 60, 4, -12); CA.die(c, cx + 36, 144, 60, 3, 10)
        elif k == 5:
            CA.city(c, cx, 150, 110)
        size = 74 if k != 1 else 60
        formula(c, cx, 300 if k != 1 else 222, size, toks, WHITE, 1.0, "c", pi_rgb=WHITE)
        if k == 1:
            formula(c, cx, 304, 60, P("≈ π"), WHITE, 1.0, "c", pi_rgb=WHITE)
        pip_face(c, cx, H + 760, 1060, expr, (cx, 200) if k < 5 else (cx + 60, 120), pose="stand", seed=2.7 + k)
        hy = 520                                         # about where Pip's face sits
        if k in (3, 4):                                  # sweat, as the ladder's faces crack
            for j, (ox, oy) in enumerate(((-62, -40), (64, -20)) if k == 4 else ((60, -46),)):
                drop = skia.Path(); x_, y_ = cx + ox, hy + oy
                drop.moveTo(x_, y_ - 22); drop.quadTo(x_ + 13, y_ + 2, x_, y_ + 9); drop.quadTo(x_ - 13, y_ + 2, x_, y_ - 22)
                c.drawPath(drop, paint((0x8F, 0xD8, 0xFF))); c.drawPath(drop, paint(INK, 1.0, 2))
        if k == 5:                                       # dizzy: stars round the head
            for j, (ox, oy) in enumerate(((-70, -95), (0, -120), (70, -95))):
                st = skia.Path()
                for q in range(10):
                    r_ = 17 if q % 2 == 0 else 7
                    ang = math.radians(-90 + 36 * q)
                    (st.moveTo if q == 0 else st.lineTo)(cx + ox + r_ * math.cos(ang), hy + oy + r_ * math.sin(ang))
                st.close()
                c.drawPath(st, paint(YEL)); c.drawPath(st, paint(INK, 1.0, 2))


COVERS = [("cover_O1_mathematics_wall", cover_o1), ("cover_O2_why_pi", cover_o2), ("cover_O3_levels", cover_o3)]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION, K.COMPETITORS = TITLE, DURATION, CA.COMPETITORS
    imgs = []
    for stem, fn in COVERS:
        img = K.render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = K.save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = K.resized(img, 1280, 720)
        q1, n1 = K.save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K q{q4} {n4 / 1e6:.2f} MB, 720p q{q1} {n1 / 1e6:.2f} MB")
        imgs.append(small)
    rev = ROOT / "renders" / "all_of_math_v1" / "covers_revival"
    imgs.append(skia.Image.open(str(rev / "cover_T1_glass_pi_1280x720.jpg")))
    imgs.append(skia.Image.open(str(ROOT / "renders" / "all_of_math_v1" / "covers" / "cover_C_six_counters_1280x720.jpg")))
    labels = ["O1  MATHEMATICS wall", "O2  Why π?", "O3  Levels", "T1  glass π", "C  live now"]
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
