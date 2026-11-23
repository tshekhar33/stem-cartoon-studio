"""Thumbnails for the π/4 film (tan⁻¹(1/2) + tan⁻¹(1/3) = π/4): the owner's two AI drafts (24 Nov 2026), kept in
layout and colour, with the maths made true (PACKAGING.md section 8).

The construction, checked in research/compute_inverse_trig.py:
  - the orange triangle has legs 3 (along the angle) and 1 (facing it), so its angle θ₂ at O is tan⁻¹(1/3) = 18.434…°;
  - the cyan triangle stands on the orange hypotenuse, with legs in the ratio 2 : 1, so its angle θ₁ at O is
    tan⁻¹(1/2) = 26.565…°; scaled by 2 the corners are O(0, 0), A(6, 2) and C(5, 5);
  - C lies on the diagonal y = x of a square, so θ₁ + θ₂ = 45° = π/4.

  A  (the owner's second draft) small triangles on the left flow into the merged one; π/4, tan⁻¹(½) + tan⁻¹(⅓), ?
     Fixed: θ₁ and θ₂ now sit at the vertex where tan = 1/2 and 1/3 (the draft's labels gave tan⁻¹2 and tan⁻¹3, which
     add to 135°); sides drawn to scale; the merged shape is the real construction with the 45° diagonal.
  B  (the owner's first draft) π/4 on top, the triangles below merging. Fixed: "2 = 1" (false) becomes the two
     angles' decimals, 26.565…° + 18.434…°, with the red accent on the "+"; the triangles are 2 : 1 and 3 : 1 and
     merge into the real construction.

Run:  .venv/bin/python projects/inverse_trig/covers_pi4.py   (writes renders/inverse_trig_v1/covers_pi4/)
"""
import math
from pathlib import Path

import skia

import covers as K
from covers import col, font, text, line, arc, dot, W, H

OUT = K.ROOT / "renders" / "inverse_trig_v1" / "covers_pi4"
TITLE = "Inverse Trig: Two Messy Angles That Add Up to Exactly 45°"
CYAN, ORANGE, YEL, WHITE, RED = (0x2E, 0xE6, 0xFF), (0xFF, 0x9A, 0x1F), (0xFF, 0xEE, 0x10), (0xF6, 0xF7, 0xFA), (0xFF, 0x2E, 0x3A)
FONTS = {"bi": "/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf", "lmi": K.LM + "lmroman10-italic.otf",
         "sbi": "/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf"}
K.FONTS.update(FONTS)
T1, T2 = math.degrees(math.atan(1 / 2)), math.degrees(math.atan(1 / 3))


def grid(c, step, rgb, a):
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a), StrokeWidth=1.2)
    for x in range(0, W + 1, step):
        c.drawLine(x, 0, x, H, p)
    for y in range(0, H + 1, step):
        c.drawLine(0, y, W, y, p)


def doodle_circle(c, cx, cy, r, a, labels=False):
    p = skia.Paint(AntiAlias=True, Color4f=col((0x9A, 0xAE, 0xD0), a), Style=skia.Paint.kStroke_Style, StrokeWidth=2.2)
    c.drawCircle(cx, cy, r, p)
    c.drawLine(cx - r - 30, cy, cx + r + 30, cy, p)
    c.drawLine(cx, cy + r + 30, cx, cy - r - 30, p)
    if labels:
        text(c, "x", cx + r + 40, cy + 10, "lmi", 34, (0x9A, 0xAE, 0xD0), a=a)
        text(c, "y", cx + 10, cy - r - 30, "lmi", 34, (0x9A, 0xAE, 0xD0), a=a)


def tri(c, pts, rgb, fill_a=0.28, w=5.5):
    pth = skia.Path()
    pth.moveTo(*pts[0])
    for q in pts[1:]:
        pth.lineTo(*q)
    pth.close()
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, fill_a)))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.55), Style=skia.Paint.kStroke_Style, StrokeWidth=w * 2.6,
                               StrokeJoin=skia.Paint.kRound_Join,
                               MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                               StrokeJoin=skia.Paint.kRound_Join))


def right_mark(c, corner, d1, d2, rgb, s=16):
    """the small square at a right angle; d1, d2 unit directions along the two legs"""
    x, y = corner
    p1 = (x + d1[0] * s, y + d1[1] * s)
    p3 = (x + d2[0] * s, y + d2[1] * s)
    p2 = (p1[0] + d2[0] * s, p1[1] + d2[1] * s)
    pth = skia.Path(); pth.moveTo(*p1); pth.lineTo(*p2); pth.lineTo(*p3)
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb), Style=skia.Paint.kStroke_Style, StrokeWidth=3))


def source(c, x0, y0, run, rise, rgb, name, size=36, label_k=1.0):
    """a right triangle with the angle at its left vertex: run along the angle, rise facing it"""
    O, B, T = (x0, y0), (x0 + run, y0), (x0 + run, y0 - rise)
    tri(c, [O, B, T], rgb)
    right_mark(c, B, (-1, 0), (0, -1), rgb, 14)
    ang = math.degrees(math.atan2(rise, run))
    arc(c, x0, y0, run * 0.42, 0, ang, rgb, 3.5)
    text(c, name, x0 + run * 0.5, y0 - rise * 0.18 - 4, "sbi", size * 0.86, rgb, "l", outline=5)
    return O, B, T


def merged(c, ox, oy, s, show_square=True, diag_len=7.1):
    """the real construction, orange underneath: O(0,0), the orange triangle to A(6,2) (tan = 1/3), the cyan one on
    its hypotenuse to C(5,5) (legs √40 and √40/2, tan = 1/2); C is on the diagonal y = x"""
    P = lambda u, v: (ox + s * u, oy - s * v)
    if show_square:
        sq = skia.Paint(AntiAlias=True, Color4f=col(WHITE, 0.3), Style=skia.Paint.kStroke_Style, StrokeWidth=2.2)
        sq.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        c.drawRect(skia.Rect.MakeLTRB(P(0, 5)[0], P(0, 5)[1], P(5, 0)[0], P(5, 0)[1]), sq)
    tri(c, [P(0, 0), P(6, 0), P(6, 2)], ORANGE, 0.30)
    tri(c, [P(0, 0), P(6, 2), P(5, 5)], CYAN, 0.30)
    right_mark(c, P(6, 0), (-1, 0), (0, -1), ORANGE, 15)
    a_ = P(6, 2)
    d1 = (-6 / math.hypot(6, 2), 2 / math.hypot(6, 2))       # A towards O, screen y down
    d2 = (-1 / math.hypot(1, 3), -3 / math.hypot(1, 3))      # A towards C
    right_mark(c, a_, d1, d2, CYAN, 15)
    diag = skia.Paint(AntiAlias=True, Color4f=col(YEL, 0.9), Style=skia.Paint.kStroke_Style, StrokeWidth=3.5)
    diag.setPathEffect(skia.DashPathEffect.Make([14, 9], 0))
    c.drawLine(*P(0, 0), *P(diag_len, diag_len), diag)
    arc(c, *P(0, 0), s * 1.9, 0, T2, ORANGE, 4.5)
    arc(c, *P(0, 0), s * 1.5, T2, 45, CYAN, 4.5)
    dot(c, *P(5, 5), 9, YEL, glow=12)
    return P


def curve_arrow(c, p0, p1, bend, rgb=WHITE, w=4.5):
    mx, my = (p0[0] + p1[0]) / 2 + bend[0], (p0[1] + p1[1]) / 2 + bend[1]
    pth = skia.Path(); pth.moveTo(*p0); pth.quadTo(mx, my, *p1)
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.95), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                               StrokeCap=skia.Paint.kRound_Cap))
    ang = math.atan2(p1[1] - my, p1[0] - mx)
    head = skia.Path(); head.moveTo(*p1)
    for sg in (1, -1):
        head.lineTo(p1[0] - 20 * math.cos(ang + sg * 0.45), p1[1] - 20 * math.sin(ang + sg * 0.45))
    head.close()
    c.drawPath(head, skia.Paint(AntiAlias=True, Color4f=col(rgb)))


def fit(s, key, size, max_w, sx=1.0):
    while font(key, size, sx).measureText(s) > max_w and size > 10:
        size -= 1
    return size


def glow_text(c, s, x, y, key, size, rgb, align="c", sx=1.0):
    f = font(key, size, sx)
    w = f.measureText(s)
    x0 = x - (w / 2 if align == "c" else 0)
    g = skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.55), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.08))
    c.drawString(s, x0, y, f, g)
    text(c, s, x, y, key, size, rgb, align, sx=sx, outline=size * 0.07, shadow=True)


# ------------------------------------------------------------------------------------------------- A: the owner's second draft
def cover_a(c):
    sh = skia.GradientShader.MakeRadial((W * 0.45, H * 0.45), W * 0.8, [col((0x14, 0x18, 0x21)), col((0x06, 0x08, 0x0C))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    grid(c, 40, (0x8A, 0x9B, 0xBF), 0.05)
    text(c, "sin x", 236, 96, "lmi", 44, (0x9A, 0xAE, 0xD0), a=0.12)
    doodle_circle(c, 520, 110, 70, 0.10)
    text(c, "cos x", 1120, 340, "lmi", 40, (0x9A, 0xAE, 0xD0), a=0.12)
    doodle_circle(c, 1150, 600, 78, 0.10)
    # the two triangles, then the merged construction
    source(c, 40, 222, 176, 88, CYAN, "θ₁", 40)
    text(c, "2", 40 + 88, 270, "black", 42, WHITE, "c", outline=5)
    text(c, "1", 40 + 176 + 14, 196, "black", 42, WHITE, "l", outline=5)
    source(c, 40, 445, 255, 85, ORANGE, "θ₂", 40)
    text(c, "3", 40 + 128, 492, "black", 42, WHITE, "c", outline=5)
    text(c, "1", 40 + 255 + 14, 420, "black", 42, WHITE, "l", outline=5)
    P = merged(c, 330, 668, 46, diag_len=6.6)
    curve_arrow(c, (268, 150), (482, 552), (80, -40))
    curve_arrow(c, (318, 452), (468, 640), (-30, 40))
    text(c, "45°", P(6.6, 6.6)[0] + 6, P(6.6, 6.6)[1] + 8, "black", 42, YEL, "l", outline=6)
    # the right-hand text, as in the draft
    glow_text(c, "π/4", 958, 330, "bi", 262, YEL)
    eq = "tan⁻¹(½) + tan⁻¹(⅓)"
    text(c, eq, 958, 458, "black", fit(eq, "black", 78, 600, 0.82), WHITE, "c", sx=0.82, outline=8, shadow=True)
    glow_text(c, "?", 958, 690, "black", 200, YEL)
    K.mark(c)


# ------------------------------------------------------------------------------------------------- B: the owner's first draft
def cover_b(c):
    sh = skia.GradientShader.MakeRadial((W * 0.5, H * 0.4), W * 0.8, [col((0x12, 0x1E, 0x34)), col((0x07, 0x0E, 0x1C))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    grid(c, 48, (0x6E, 0x86, 0xB8), 0.07)
    doodle_circle(c, 138, 228, 92, 0.22, labels=True)
    text(c, "a² + b² = c²", 990, 140, "lmi", 50, (0x9A, 0xAE, 0xD0), a=0.22)
    text(c, "sin²θ + cos²θ = 1", 900, 262, "sbi", 38, (0x9A, 0xAE, 0xD0), a=0.2)
    glow_text(c, "π/4", 640, 236, "bi", 236, YEL)
    # the two decimals, red "+" as the accent
    size = 96
    parts = [("26.565…°", WHITE), ("+", RED), ("18.434…°", WHITE)]
    widths = [font("black", size, 0.84).measureText(s) for s, _ in parts]
    gap = 26
    x = 640 - (sum(widths) + 2 * gap) / 2
    for (s, rgb), w_ in zip(parts, widths):
        text(c, s, x, 392, "black", size, rgb, "l", sx=0.84, outline=10, shadow=True)
        x += w_ + gap
    # the triangles merging (bottom), as in the draft
    source(c, 52, 640, 176, 88, CYAN, "θ₁", 34)
    source(c, 262, 640, 228, 76, ORANGE, "θ₂", 34)
    a = skia.Paint(AntiAlias=True, Color4f=col(WHITE), StrokeWidth=16, StrokeCap=skia.Paint.kButt_Cap,
                   Style=skia.Paint.kStroke_Style)
    c.drawLine(540, 588, 610, 588, a)
    head = skia.Path(); head.moveTo(640, 588); head.lineTo(604, 562); head.lineTo(604, 614); head.close()
    c.drawPath(head, skia.Paint(AntiAlias=True, Color4f=col(WHITE)))
    P = merged(c, 700, 668, 37, diag_len=6.2)
    K.mark(c)


COVERS = [("cover_A_pi4_equation", cover_a, "π/4 tan⁻¹(½) + tan⁻¹(⅓) ?"),
          ("cover_B_pi4_decimals", cover_b, "π/4 26.565…° + 18.434…°")]


def main():
    import sys
    sys.path.insert(0, str(K.ROOT / "courses" / "calculus_visual_intuition" / "tools"))
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION = TITLE, "4:30"
    K.COMPETITORS = [("How to evaluate arctan(1/2)+arctan(1/3)=?", "blackpenredpen · 51K views"),
                     ("Pi From Three Arctangents", "Mathematical Visual Proofs · 59K views"),
                     ("No Trigonometry no Problem!", "Math Olympiad Insight · 1.7K views"),
                     ("Trigonometric Identity involving arctan and pi", "Exploring Mathematics · 58 views")]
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
    K.feed(imgs, True, OUT / "feed_check_dark.png", ["A  the equation (draft 2, fixed)", "B  the decimals (draft 1, fixed)"])
    K.feed(imgs, False, OUT / "feed_check_light.png", ["A", "B"])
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
