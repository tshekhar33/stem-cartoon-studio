"""Covers for "The Chain Rule Is Way Weirder Than You Think", rebuilt from gears.py so every ratio is true.

  A  Studio's package 3 ("THEY MULTIPLY?!", the owner's chosen package): three cyan gears on a matte black canvas,
     the x2 and x5 badges on the two meshes and the orange ring on the final gear's x10. Studio's design put x2, x5
     and x10 on the three gears as if each were that gear's own speed; here the badges sit on the meshes (the stage
     ratios), the ringed x10 is the final gear's speed, and the gear sizes follow the teeth (60, 30, 6), so the
     fastest gear is the smallest, as in a real train.
  B  Studio's package 2 design ("IT'S JUST GEARS"): the Leibniz chain rule set large, the two du terms looped in green
     and joined, amber gears behind, the stage ratios x5 and x2 under their fractions. Its first-20-seconds payoff (the
     formula over the gears at 0:07) is in the chosen hook, which package 1's "NEVER USE ALGEBRA" is not.

One title for both (Test & Compare tests thumbnails under one title). Values checked in tools/verify_math.py.
Run:  PYTHONPATH=src .venv/bin/python projects/chain_rule_gears/covers.py   ->  renders/chain_rule_gears_v1/covers/
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "renders" / "chain_rule_gears_v1" / "covers"
sys.path.insert(0, str(HERE))
import gears as Gm  # noqa: E402

TITLE = "The Chain Rule Is Way Weirder Than You Think"
W, H, SCALE = 1280, 720, 3
MAX_BYTES = 2_000_000
INK0, INK1 = (0x07, 0x08, 0x0B), (0x16, 0x19, 0x20)
YELLOW, WHITE, CYAN, ORANGE = (0xFF, 0xE0, 0x1B), (0xF4, 0xF6, 0xFA), (0x2E, 0xE6, 0xFF), (0xFF, 0x7A, 0x1A)
GREEN, AMBER, TEAL = (0x3D, 0xFF, 0x6E), (0xFF, 0xB3, 0x30), (0x22, 0xC9, 0xBD)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
FONTS = {"black": "/usr/share/fonts/opentype/inter/Inter-Black.otf", "rm": LM + "lmroman10-regular.otf",
         "it": LM + "lmroman10-italic.otf"}
_TF = {}


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def font(key, size, sx=1.0):
    if key not in _TF:
        _TF[key] = skia.Typeface.MakeFromFile(FONTS[key])
        assert _TF[key] is not None, FONTS[key]
    f = skia.Font(_TF[key], size)
    f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone)
    f.setScaleX(sx)
    return f


def text(c, s, x, y, key, size, rgb, align="l", a=1.0, sx=1.0, outline=0.0, shadow=False):
    f = font(key, size, sx)
    w = f.measureText(s)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    if shadow:
        sp = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8),
                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.06))
        c.drawString(s, x0 + size * 0.03, y + size * 0.05, f, sp)
    if outline > 0:
        op = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.01, 0.01, 0.02, 1), Style=skia.Paint.kStroke_Style,
                        StrokeWidth=outline, StrokeJoin=skia.Paint.kRound_Join)
        c.drawString(s, x0, y, f, op)
    c.drawString(s, x0, y, f, skia.Paint(AntiAlias=True, Color4f=col(rgb, a)))
    return x0, x0 + w


def background(c, cx=0.6, cy=0.55):
    sh = skia.GradientShader.MakeRadial((W * cx, H * cy), W * 0.75, [col(INK1), col(INK0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def mark(c):
    """our channel mark, left of the spot where YouTube draws the duration badge"""
    text(c, "N&N", W - 150, H - 22, "black", 40, TEAL, "r", sx=0.9)


def headline(c, parts, y, size):
    gap = size * 0.22
    tot = sum(font("black", size, 0.82).measureText(t) for t, _ in parts) + gap * (len(parts) - 1)
    x = (W - tot) / 2
    for t, rgb in parts:
        _, x = text(c, t, x, y, "black", size, rgb, sx=0.82, outline=size * 0.12, shadow=True)
        x += gap


def gear_path(cx, cy, n, m, phase, holes=0):
    """a spur gear of n teeth, module m (pitch radius m n / 2), a tooth centred at angle `phase`"""
    r = m * n / 2
    rt, rr = r + m, r - 1.25 * m
    p = skia.Path()
    pitch = 2 * math.pi / n
    pts = []
    for k in range(n):
        a = phase + k * pitch
        for (rad, da) in ((rr, -0.5), (rr, -0.3), (rt, -0.15), (rt, 0.15), (rr, 0.3)):
            pts.append((cx + rad * math.cos(a + da * pitch), cy + rad * math.sin(a + da * pitch)))
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    hub = max(6.0, 0.16 * r)
    p.addCircle(cx, cy, hub)
    if holes:
        ring = (hub + rr) / 2
        hr = min(0.34 * (rr - hub), 0.9 * ring * math.sin(math.pi / holes))
        for k in range(holes):
            a = phase + (k + 0.5) * 2 * math.pi / holes
            p.addCircle(cx + ring * math.cos(a), cy + ring * math.sin(a), hr)
    p.setFillType(skia.PathFillType.kEvenOdd)
    return p, r


def draw_gear(c, cx, cy, n, m, phase, rgb, holes=0, a=1.0, glow=10.0, blur_copies=0, spin=0.0):
    for k in range(blur_copies):                     # a spin blur: fading copies behind the turn
        pth, _ = gear_path(cx, cy, n, m, phase - spin * (k + 1) / blur_copies, holes)
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.18 * a * (1 - k / blur_copies))))
    pth, r = gear_path(cx, cy, n, m, phase, holes)
    if glow:
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.5 * a), Style=skia.Paint.kStroke_Style,
                                   StrokeWidth=8, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow)))
    sh = skia.GradientShader.MakeRadial((cx - 0.3 * r, cy - 0.35 * r), 1.5 * r + m,
                                        [col(rgb, 0.85 * a), col(tuple(int(v * 0.32) for v in rgb), 0.95 * a)])
    c.drawPath(pth, skia.Paint(AntiAlias=True, Shader=sh))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, a), Style=skia.Paint.kStroke_Style, StrokeWidth=3,
                               StrokeJoin=skia.Paint.kRound_Join))
    return r


def mesh_phase(phase_a, n_a, n_b, theta):
    """phase for gear b so that its gaps take gear a's teeth, b's centre in direction theta from a's: a tooth of a
    at angle theta + d meets b at theta + pi - d (n_a / n_b), where b has a gap"""
    pa, pb = 2 * math.pi / n_a, 2 * math.pi / n_b
    delta = ((theta - phase_a) / pa) % 1.0
    return theta + math.pi + (0.5 - delta) * pb


def train_layout(x1, y1, m, th12, th23):
    n1, n2, n3 = Gm.TEETH
    r1, r2, r3 = (Gm.pitch_r(n, m) for n in Gm.TEETH)
    x2, y2 = x1 + (r1 + r2) * math.cos(th12), y1 + (r1 + r2) * math.sin(th12)
    x3, y3 = x2 + (r2 + r3) * math.cos(th23), y2 + (r2 + r3) * math.sin(th23)
    p1 = th12
    p2 = mesh_phase(p1, n1, n2, th12)
    p3 = mesh_phase(p2, n2, n3, th23)
    return [(x1, y1, n1, p1, r1), (x2, y2, n2, p2, r2), (x3, y3, n3, p3, r3)]


def chip(c, s, x, y, size, rgb, border):
    f = font("black", size, 0.9)
    w = f.measureText(s) + size * 0.7
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.95, w, size * 1.3), size * 0.3, size * 0.3)
    c.drawRRect(rr, skia.Paint(AntiAlias=True, Color4f=col((0x05, 0x06, 0x09), 0.92)))
    c.drawRRect(rr, skia.Paint(AntiAlias=True, Color4f=col(border), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    text(c, s, x, y, "black", size, rgb, "c", sx=0.9)


def loop(c, cx, cy, rx, ry, rgb, w, a=1.0, glow=8.0):
    p = skia.Path()
    n = 200
    for i in range(n + 1):
        t = 2 * math.pi * 1.06 * i / n - 0.5
        k = 1 + 0.03 * math.sin(3 * t) + 0.04 * i / n
        q = (cx + rx * k * math.cos(t), cy + ry * k * math.sin(t))
        (p.lineTo if i else p.moveTo)(*q)
    if glow:
        c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.6 * a), Style=skia.Paint.kStroke_Style,
                                 StrokeWidth=w * 2.4, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow)))
    c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=col(rgb, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                             StrokeCap=skia.Paint.kRound_Cap))


def speed_arcs(c, cx, cy, r, rgb, n=3, a=0.8, start=-0.6):
    for k in range(n):
        rad = r + 18 + 14 * k
        p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(cx - rad, cy - rad, cx + rad, cy + rad), math.degrees(start) + 40 * k, 70)
        c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=col(rgb, a * (1 - 0.25 * k)), Style=skia.Paint.kStroke_Style,
                                 StrokeWidth=5 - k, StrokeCap=skia.Paint.kRound_Cap))


def cover_a(c):
    background(c, 0.55, 0.6)
    m, t12, t23 = 10.0, math.radians(-20), math.radians(-32)
    g = train_layout(120.0, 660.0, m, t12, t23)
    holes = (6, 5, 0)
    for k, (x, y, n, ph, r) in enumerate(g):
        draw_gear(c, x, y, n, m, ph, CYAN, holes[k], glow=12, blur_copies=6 if k == 2 else 0, spin=0.7)
    (x1, y1, _, _, r1), (x2, y2, _, _, r2), (x3, y3, _, _, r3) = g
    speed_arcs(c, x2, y2, r2 + 8, WHITE, 2, 0.4, -2.1)
    speed_arcs(c, x3, y3, r3 + 6, WHITE, 3, 0.85, -1.5)
    # the badges on the two meshes
    mx, my = x1 + r1 * math.cos(t12), y1 + r1 * math.sin(t12)
    chip(c, "×2", mx - 40, my - 62, 64, WHITE, CYAN)
    nx, ny = x2 + r2 * math.cos(t23), y2 + r2 * math.sin(t23)
    chip(c, "×5", nx + 70, ny + 150, 64, WHITE, CYAN)
    # the ring on the final gear and its x10
    loop(c, x3, y3, r3 + 72, r3 + 64, ORANGE, 10, glow=10)
    text(c, "×10", x3 + r3 + 104, y3 + 58, "black", 176, ORANGE, "l", sx=0.86, outline=14, shadow=True)
    headline(c, [("THEY", WHITE), ("MULTIPLY?!", YELLOW)], 168, 136)
    mark(c)


def frac(c, num, den, x, y, size, rgb, a=1.0):
    """an upright fraction bar at baseline y - 0.32 size; returns (x_end, num_box, den_box)"""
    f = font("it", size)
    wn, wd = f.measureText(num), f.measureText(den)
    w = max(wn, wd) + size * 0.18
    bar = y - 0.32 * size
    c.drawRect(skia.Rect.MakeLTRB(x, bar - size * 0.03, x + w, bar + size * 0.03), skia.Paint(AntiAlias=True, Color4f=col(rgb, a)))
    xn, xd = x + (w - wn) / 2, x + (w - wd) / 2
    yn, yd = bar - size * 0.14, bar + size * 0.72
    pnt = skia.Paint(AntiAlias=True, Color4f=col(rgb, a))
    c.drawString(num, xn, yn, f, pnt)
    c.drawString(den, xd, yd, f, pnt)
    return x + w, (xn + wn / 2, yn - size * 0.3), (xd + wd / 2, yd - size * 0.3)


def cover_b(c):
    background(c, 0.5, 0.5)
    # amber gears behind the formula: the same train, faint
    m = 7.0
    g = train_layout(1110.0, 730.0, m, math.radians(-165), math.radians(-160))
    for k, (x, y, n, ph, r) in enumerate(g):
        draw_gear(c, x, y, n, m, ph, AMBER, (6, 5, 0)[k], a=0.24, glow=0)
    size = 122
    rf = font("rm", size)
    pieces = [("frac", "dy", "dx"), ("op", " = "), ("frac", "dy", "du"), ("op", " · "), ("frac", "du", "dx")]
    widths = []
    for p in pieces:
        if p[0] == "op":
            widths.append(rf.measureText(p[1]))
        else:
            widths.append(max(font("it", size).measureText(p[1]), font("it", size).measureText(p[2])) + size * 0.18)
    x = (W - sum(widths)) / 2
    y = 415.0
    boxes = []
    for p, w in zip(pieces, widths):
        if p[0] == "op":
            c.drawString(p[1], x, y, rf, skia.Paint(AntiAlias=True, Color4f=col(WHITE)))
            x += w
        else:
            x_end, nb, db = frac(c, p[1], p[2], x, y, size, WHITE)
            boxes.append(((x + x_end) / 2, nb, db))
            x = x_end
    # the two du terms, looped in green and joined
    du1 = boxes[1][2]
    du2 = boxes[2][1]
    loop(c, du1[0], du1[1] + 8, 82, 58, GREEN, 7)
    loop(c, du2[0], du2[1] + 8, 82, 58, GREEN, 7)
    c.drawLine(du1[0] + 70, du1[1] - 30, du2[0] - 70, du2[1] + 40,
               skia.Paint(AntiAlias=True, Color4f=col(GREEN), StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap))
    chip(c, "×5", boxes[1][0], 615, 54, AMBER, AMBER)
    chip(c, "×2", boxes[2][0], 615, 54, AMBER, AMBER)
    headline(c, [("IT'S JUST", WHITE), ("GEARS", AMBER)], 150, 132)
    mark(c)


COVERS = [("cover_A_they_multiply", cover_a), ("cover_B_its_just_gears", cover_b)]


def render(fn):
    surf = skia.Surface(W * SCALE, H * SCALE)
    c = surf.getCanvas()
    c.scale(SCALE, SCALE)
    fn(c)
    return surf.makeImageSnapshot()


def save_jpeg(img, path):
    for q in (92, 88, 84, 80, 76, 72):
        data = bytes(img.encodeToData(skia.kJPEG, q))
        if len(data) < MAX_BYTES:
            path.write_bytes(data)
            return q, len(data)
    raise SystemExit(f"{path}: cannot get under {MAX_BYTES} bytes")


def resized(img, w, h):
    s = skia.Surface(w, h)
    s.getCanvas().drawImageRect(img, skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    return s.makeImageSnapshot()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    imgs = []
    for stem, fn in COVERS:
        img = render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = resized(img, 1280, 720)
        q1, n1 = save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K jpg q{q4} {n4 / 1e6:.2f} MB, 720p jpg q{q1} {n1 / 1e6:.2f} MB")
        imgs.append(small)
    # light-theme feed check with the title, and a 160 px legibility strip
    tw, th, gx, top = 560, 315, 32, 28
    feed = skia.Surface(gx + len(imgs) * (tw + gx), top + th + 110)
    fc = feed.getCanvas()
    fc.clear(skia.ColorWHITE)
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Medium.otf"), 22)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 18)
    for i, img in enumerate(imgs):
        x, y = gx + i * (tw + gx), top
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 14, 14)
        fc.save(); fc.clipRRect(rr, skia.ClipOp.kIntersect, True)
        fc.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        fc.restore()
        bx = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + tw - 62, y + th - 34, 54, 26), 5, 5)
        fc.drawRRect(bx, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8)))
        fc.drawString("3:14", x + tw - 54, y + th - 15, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        fc.drawString(TITLE, x, y + th + 34, tf, skia.Paint(AntiAlias=True, Color4f=col((0x0F, 0x0F, 0x0F))))
        fc.drawString("Neutron & Numbers", x, y + th + 62, cf, skia.Paint(AntiAlias=True, Color4f=col((0x60, 0x60, 0x60))))
    feed.makeImageSnapshot().save(str(OUT / "feed_check_light.png"), skia.kPNG)
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(skia.ColorWHITE)
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
