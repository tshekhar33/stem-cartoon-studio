"""Thumbnails for "Determinants Are Way Weirder Than You Think": the owner's chosen design (an AI draft, 27 Nov 2026)
rebuilt from code with the maths made true (research/STUDIO-AI-REVIEW.md, PACKAGING.md).

What the draft got wrong, and the fix:
- its grid bulged and curved; a matrix keeps grid lines straight, parallel and evenly spaced. Here the plane is a
  straight grid seen in perspective (a perspective view keeps lines straight);
- the grid inside the parallelogram ignored its sides; here the shape sits on the grid exactly;
- nothing showed what had flipped. Here the start shape (dashed, det [2 1; 0 2] = 4) sits above the axis, the red
  arrow carries it across, and the glowing shape below is its exact mirror image, det [2 1; 0 −2] = −4, labelled −A.
  The flipped half of the plane is tinted orange (the draft's two-tone grid, now with a meaning).

  A  the owner's design, fixed
  B  the same, with Pip (the channel's character) big at the foot of the sheet, pointing at the flipped shape,
     surprised: a face for the feed

Run:  .venv/bin/python projects/determinants/covers_det.py   (writes renders/determinants_v1/covers/)
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))
import covers as K                                         # noqa: E402
from covers import col, text, W, H                         # noqa: E402

OUT = K.ROOT / "renders" / "determinants_v1" / "covers"
TITLE = "Determinants Are Way Weirder Than You Think"
SLATE0, SLATE1 = (0x12, 0x19, 0x20), (0x2A, 0x36, 0x40)
CYAN, ORANGE, YEL = (0x2E, 0xE6, 0xFF), (0xFF, 0x8A, 0x2A), (0xFF, 0xE0, 0x1B)
RED, WHITE, MINT, INK = (0xFF, 0x2E, 0x3D), (0xF4, 0xF6, 0xFA), (0xDD, 0xF7, 0xE6), (0x06, 0x0A, 0x10)
M0 = (2.0, 1.0, 0.0, 2.0)                                  # [a b; c d]: the start, det 4
M1 = (2.0, 1.0, 0.0, -2.0)                                 # the end, det -4: the start's mirror image in the x-axis
XR, YR = (-0.9, 4.3), (-2.6, 2.75)                         # the part of the plane that is drawn


def plane_matrix():
    """the plane seen in perspective: a straight grid, tilted and receding to the upper right"""
    src = [skia.Point(XR[0], YR[1]), skia.Point(XR[1], YR[1]), skia.Point(XR[1], YR[0]), skia.Point(XR[0], YR[0])]
    dst = [skia.Point(735, 40), skia.Point(1190, 95), skia.Point(1268, 705), skia.Point(545, 712)]
    m = skia.Matrix()
    m.setPolyToPoly(src, dst)
    return m


HM = plane_matrix()


def P(x, y):
    q = HM.mapXY(x, y)
    return q.x(), q.y()


def paint(rgb, a=1.0, w=None, blur=0.0, cap=True):
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a))
    if w:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def seg(c, a, b, rgb, w, alpha=1.0, glow=0.0, dash=None):
    p0, p1 = P(*a), P(*b)
    if glow:
        c.drawLine(*p0, *p1, paint(rgb, 0.55 * alpha, w * 2.6, glow))
    p = paint(rgb, alpha, w)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(dash, 0))
    c.drawLine(*p0, *p1, p)


def background(c):
    sh = skia.GradientShader.MakeRadial((W * 0.55, H * 0.45), W * 0.8, [col(SLATE1), col(SLATE0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    for x, y, r, a in ((70, 600, 34, 0.18), (150, 690, 22, 0.14), (40, 420, 18, 0.12), (1210, 40, 30, 0.16),
                       (1150, 640, 26, 0.12), (960, 30, 20, 0.12), (620, 650, 16, 0.10), (1255, 330, 14, 0.10),
                       (520, 40, 24, 0.10), (300, 700, 28, 0.12)):
        c.drawCircle(x, y, r, paint((0x9F, 0xB4, 0xC0), a, blur=r * 0.35))
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.5)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))


def grid(c):
    for gx in range(math.ceil(XR[0]), math.floor(XR[1]) + 1):
        if gx == 0:
            continue
        seg(c, (gx, 0), (gx, YR[1]), CYAN, 1.6, 0.55, 3)
        seg(c, (gx, YR[0]), (gx, 0), ORANGE, 1.6, 0.6, 3)
    for gy in range(math.ceil(YR[0]), math.floor(YR[1]) + 1):
        if gy == 0:
            continue
        seg(c, (XR[0], gy), (XR[1], gy), CYAN if gy > 0 else ORANGE, 1.6, 0.55 if gy > 0 else 0.6, 3)
    # the axes, with arrow heads
    for a, b in (((XR[0] - 0.1, 0), (XR[1] + 0.25, 0)), ((0, YR[0] - 0.1), (0, YR[1] + 0.25))):
        seg(c, a, b, (0xBF, 0xF4, 0xFF), 2.6, 0.95, 4)
        for tip, back in ((b, a), (a, b)):
            p0, p1 = P(*tip), P(tip[0] + 0.22 * (back[0] - tip[0]) / max(1e-9, abs(back[0] - tip[0]) + abs(back[1] - tip[1])),
                                 tip[1] + 0.22 * (back[1] - tip[1]) / max(1e-9, abs(back[0] - tip[0]) + abs(back[1] - tip[1])))
            dx, dy = p0[0] - p1[0], p0[1] - p1[1]
            L = math.hypot(dx, dy) or 1.0
            ux, uy = dx / L, dy / L
            hd = skia.Path(); hd.moveTo(*p0)
            hd.lineTo(p0[0] - 18 * ux + 8 * uy, p0[1] - 18 * uy - 8 * ux)
            hd.lineTo(p0[0] - 18 * ux - 8 * uy, p0[1] - 18 * uy + 8 * ux)
            hd.close()
            c.drawPath(hd, paint((0xBF, 0xF4, 0xFF)))


def para_pts(M):
    a, b, cc, d = M
    return [(0, 0), (a, cc), (a + b, cc + d), (b, d)]


def para_path(M):
    pth = skia.Path()
    for i, q in enumerate(para_pts(M)):
        x, y = P(*q)
        pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
    pth.close()
    return pth


def shapes(c, hero_alpha=1.0):
    # the start: dashed, above the axis
    p0 = para_path(M0)
    c.drawPath(p0, paint(CYAN, 0.10))
    dp = paint(WHITE, 0.75, 3.2)
    dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
    c.drawPath(p0, dp)
    # the flipped shape: glowing, below
    p1 = para_path(M1)
    c.drawPath(p1, paint(ORANGE, 0.22))
    c.drawPath(p1, paint(CYAN, 0.9, 16, 14))
    c.drawPath(p1, paint(CYAN, 1.0, 9))
    c.drawPath(p1, paint(YEL, 1.0, 5.5))


def flip_arrow(c):
    """the red arrow: from the start shape, round the right, down across the axis to the flipped shape"""
    pts = []
    for i in range(41):
        u = i / 40
        x = 3.1 + 0.95 * math.sin(math.pi * u)
        y = 1.35 - 2.7 * u
        pts.append(P(x, y))
    pth = skia.Path(); pth.moveTo(*pts[0])
    for q in pts[1:-3]:
        pth.lineTo(*q)
    c.drawPath(pth, paint(RED, 0.6, 26, 10))
    c.drawPath(pth, paint((0x8A, 0x08, 0x14), 1.0, 17))
    c.drawPath(pth, paint(RED, 1.0, 11))
    tip, back = pts[-1], pts[-5]
    dx, dy = tip[0] - back[0], tip[1] - back[1]
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    hd = skia.Path(); hd.moveTo(tip[0] + 10 * ux, tip[1] + 10 * uy)
    hd.lineTo(tip[0] - 26 * ux + 22 * uy, tip[1] - 26 * uy - 22 * ux)
    hd.lineTo(tip[0] - 26 * ux - 22 * uy, tip[1] - 26 * uy + 22 * ux)
    hd.close()
    c.drawPath(hd, paint((0x8A, 0x08, 0x14), 1.0, 6))
    c.drawPath(hd, paint(RED))


def minus_a(c, inside=True):
    """−A: inside the flipped shape (A), or in the bottom-right corner when Flat Pip is in it (B)"""
    if inside:
        x, y = P(1.55, -1.05)
        text(c, "−A", x, y + 42, "black", 124, MINT, "c", outline=11, shadow=True)
    else:
        text(c, "−A", 1266, 700, "black", 112, MINT, "r", outline=10, shadow=True)


def headline(c):
    text(c, "IT FLIPS", 36, 178, "black", 158, WHITE, "l", sx=0.86, outline=17, shadow=True)
    box = skia.Rect.MakeLTRB(44, 214, 520, 388)
    c.drawRect(skia.Rect.MakeLTRB(box.left() + 7, box.top() + 9, box.right() + 7, box.bottom() + 9),
               paint(INK, 0.6, blur=6))
    c.drawRect(box, paint(YEL))
    text(c, "INSIDE", 58, 366, "black", 176, INK, "l", sx=0.82)
    text(c, "OUT", 40, 576, "black", 200, YEL, "l", sx=0.86, outline=20, shadow=True)


def flat_pip(c, M, alpha, expr="surprised"):
    """Flat Pip printed on the sheet: drawn in a 100 × 100 box mapped to the unit square, then through M and the view"""
    from pip2 import Pip, POSES
    p = Pip(84.0, 50.0, 94.0, 1.0, scarf=True, seed=3.3)
    p.key(0.0, POSES["cheer"]); p.expr(0.0, expr)
    p.bake(t_end=2.0)
    c.save()
    c.concat(HM)
    a, b, cc, d = M
    c.concat(skia.Matrix.MakeAll(a, b, 0, cc, d, 0, 0, 0, 1))
    c.concat(skia.Matrix.MakeAll(0.01, 0, 0, 0, -0.01, 1.0, 0, 0, 1))
    if alpha < 0.999:
        c.saveLayerAlpha(None, int(alpha * 255))
    p.draw(c, 1.2, shadow=False, marks=False)
    if alpha < 0.999:
        c.restore()
    c.restore()


def cover_a(c):
    background(c)
    grid(c)
    shapes(c)
    flip_arrow(c)
    minus_a(c)
    headline(c)


def host_pip(c):
    """Pip, big, at the foot of the sheet: points at the flipped shape, surprised"""
    from pip2 import Pip, POSES
    p = Pip(300.0, 640.0, 742.0, 1.0, seed=2.9)
    p.key(0.0, POSES["point"]); p.expr(0.0, "surprised")
    p.look_w(0.0, 5.0, P(1.5, -1.0))
    p.mark(0.9, "!", 1.0)
    p.bake(t_end=3.0)
    p.draw(c, 1.25)


def cover_b(c):
    background(c)
    grid(c)
    shapes(c)
    flip_arrow(c)
    minus_a(c)
    host_pip(c)
    headline(c)


COVERS = [("cover_A_it_flips_inside_out", cover_a, "IT FLIPS INSIDE OUT"),
          ("cover_B_it_flips_with_pip", cover_b, "IT FLIPS INSIDE OUT")]


def main():
    sys.path.insert(0, str(K.ROOT / "courses" / "calculus_visual_intuition" / "tools"))
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION = TITLE, "3:05"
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
    labels = ["A  your design, fixed", "B  with Pip reacting"]
    K.feed(imgs, True, OUT / "feed_check_dark.png", labels)
    K.feed(imgs, False, OUT / "feed_check_light.png", labels)
    K.search_page(imgs[0], OUT / "search_results_mock.png")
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
