"""Thumbnails for "What Is Calculus, Really?" in the white-board equation style the owner pointed to (2 Nov 2026).

The reference channel's covers that work all share one grammar:
  - a white background, nothing else;
  - a red, heavy serif italic line that provokes ("This is wrong...", "Where does this come from?", "Why is ...?");
  - one large equation set like a textbook (Computer Modern), black or blue, as the hero object;
  - a second red or black line that answers or teases ("...or is it?", "The Simple Proof!");
  - a footnote with an asterisk that adds a twist ("*no piecewise functions", "*requires some Calculus");
  - a small real still from the video where the presenter's face would be, and a teal channel mark bottom right.
We copy the grammar, not the channel: no face, no name, our own mark, our own equations and a still from our film.

Three concepts, one per Test & Compare slot:
  A  "This is wrong... / 0 m / 0 s = 72 km/h / ...or is it?"           (the reference's 7x outlier pattern)
  B  "Where does the 72 come from?" + converging fractions + film still + "*no dividing by zero"
  C  "What is calculus? / The Simplest Answer*" + a giant dial + 72.000... + "*requires one train"

Every number is in FACT-CHECK.md: 20.25 / 1, 2.0025 / 0.1, 0.200025 / 0.01 (window distances over windows, m/s),
20 m/s = 72 km/h.

Run:  PYTHONPATH=src .venv/bin/python projects/calculus_what_is/covers.py
Writes renders/calculus_what_is_v1/covers/: cover_{A,B,C}_*_3840x2160.{png,jpg}, *_1280x720.jpg,
feed_check_light.png (YouTube light theme, with the paired titles) and legibility_160px.png.
"""
import math
import sys
from pathlib import Path

import numpy as np
import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(HERE))
OUT = ROOT / "renders" / "calculus_what_is_v1" / "covers"
W, H = 1280, 720
SCALE = 3
MAX_BYTES = 2_000_000

RED, BLACK, BLUE, TEAL = (0xE5, 0x2B, 0x26), (0x12, 0x12, 0x12), (0x24, 0x3A, 0xC8), (0x22, 0xC9, 0xBD)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
FONTS = {
    "head": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSerif-BoldItalic.ttf",
    "rm": LM + "lmroman10-regular.otf",
    "it": LM + "lmroman10-italic.otf",
    "math": "/usr/share/texmf/fonts/opentype/public/lm-math/latinmodern-math.otf",
}
_TF = {}

# paired titles: the reference titles a video with a short, calm phrase that does not repeat the cover's hook
COVERS = [
    ("cover_A_this_is_wrong", "Speed out of Nothing", "This is wrong... 0 m / 0 s = 72 km/h ...or is it?"),
    ("cover_B_where_72_comes_from", "72 km/h as a Limit (the Derivative)",
     "Where does the 72 come from? 20.25/1 2.0025/0.1 *no dividing by zero"),
    ("cover_C_simplest_answer", "Calculus: the Simplest Explanation",
     "What is calculus? The Simplest Answer* 72.000 *requires one train"),
]


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def font(key, size):
    if key not in _TF:
        _TF[key] = skia.Typeface.MakeFromFile(FONTS[key])
        assert _TF[key] is not None, FONTS[key]
    f = skia.Font(_TF[key], size)
    f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone)
    return f


def width(s, key, size):
    return font(key, size).measureText(s)


def text(c, s, x, y, key, size, rgb, align="l", heavy=0.0):
    """heavy > 0 thickens the glyphs with a same-colour stroke (fraction of the size)"""
    f = font(key, size)
    w = f.measureText(s)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb))
    if heavy > 0:
        p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(heavy * size); p.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawString(s, x0, y, f, p)
    return x0, x0 + w


def head(c, s, x, y, size, rgb=RED, align="c"):
    return text(c, s, x, y, "head", size, rgb, align, heavy=0.045)


def frac(c, num, den, x, axis, size, rgb, key="rm"):
    """a textbook fraction with its bar on `axis`; returns the width"""
    wn, wd = width(num, key, size), width(den, key, size)
    w = max(wn, wd) + 0.25 * size
    text(c, num, x + w / 2, axis - 0.22 * size, key, size, rgb, "c")
    text(c, den, x + w / 2, axis + 0.22 * size + 0.69 * size, key, size, rgb, "c")
    c.drawRect(skia.Rect.MakeXYWH(x + 0.04 * size, axis - 0.03 * size, w - 0.08 * size, 0.06 * size),
               skia.Paint(AntiAlias=True, Color4f=col(rgb)))
    return w


def mark(c):
    """our channel mark, where the reference keeps its own"""
    head(c, "N&N", W - 128, H - 26, 66, TEAL, "r")


# ---------------------------------------------------------------------------------------------- the film still
def film_still(wpx, hpx):
    """A still in the film's world: the frozen train, Pip looking up at the glowing 72. Rendered with the film's own
    kit and bloom, so the inset is an honest preview of the video."""
    from mograph.ctx import Ctx
    import kit
    from mograph.stickrig3 import POSES
    sc = wpx / 960.0
    ctx = Ctx(sc, 960, int(round(hpx / sc)))
    ctx.bloom = (0.30, 0.22)
    ctx.begin(1.0)
    c = ctx.c
    for cv in (ctx.c, ctx.g):                      # a tight, face-cam-like crop of the world
        cv.save(); cv.scale(1.5, 1.5); cv.translate(-380.0, -262.0)
    kit.sky(c, 720, 0.13, 1.0, 3.0)
    kit.catenary(c, 0.0, 1.0)
    kit.rails(c, 0.0, 1.0)
    kit.train(ctx, 1150.0, 1.0, coaches=2)
    kit.platform(c, 1.0, 760.0, edge_line=False)
    pip = kit.make_pip(300.0, 875.0, 752.0, -1.0)
    pip.key(0.0, POSES["look_up"])
    pip.look(0.0, 5.0, (560.0, 400.0))
    pip.bake(t_end=3.0)
    pip.draw(c, 1.5)
    kit.speed_dial(ctx, 560.0, 400.0, 112.0, 72.0, 1.0)
    kit.glow_ring(ctx, 560.0, 400.0, 112.0, kit.YELLOW, 0.9)
    for cv in (ctx.c, ctx.g):
        cv.restore()
    arr = ctx.finish()
    arr = np.ascontiguousarray(arr[:, :, :4].copy()); arr[:, :, 3] = 255
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType)


_STILL = {}


def inset(c, x, y, w, h):
    key = (w, h)
    if key not in _STILL:
        _STILL[key] = film_still(w * SCALE, h * SCALE)
    c.drawImageRect(_STILL[key], skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.CubicResampler.Mitchell()))


# ---------------------------------------------------------------------------------------------- the covers
def cover_a(c):
    head(c, "This is wrong...", W / 2, 150, 112)
    S = 150
    axis = 392
    parts_w = 0
    wf = width("0 m", "rm", S) + 0.25 * S
    tail = "  =  72 km/h"
    total = wf + width(tail, "rm", S)
    x0 = W / 2 - total / 2
    frac(c, "0 m", "0 s", x0, axis, S, BLACK)
    text(c, tail, x0 + wf, axis + 0.25 * S, "rm", S, BLACK)
    head(c, "...or is it?", W / 2, 650, 112)
    mark(c)


def cover_b(c):
    head(c, "Where does the 72 come from?", W / 2, 98, 84)
    S = 72
    axis = 236
    x = 70
    for num, den in (("20.25", "1"), ("2.0025", "0.1"), ("0.200025", "0.01")):
        x += frac(c, num, den, x, axis, S, BLUE)
        text(c, ",", x + 2, axis + 0.95 * S, "rm", S, BLUE)
        x += 0.55 * S
    text(c, "…", x, axis + 0.25 * S, "math", S, BLUE)
    text(c, "→ 20 m/s = 72 km/h", 70, 470, "math", 62, BLUE)
    text(c, "*no dividing by zero", 70, 620, "head", 54, BLACK, "l", heavy=0.04)
    inset(c, 800, 352, 420, 315)
    mark(c)


def dial_icon(c, cx, cy, r, kmh):
    """the speedometer as heavy black line art (the reference's giant black letter)"""
    p = skia.Paint(AntiAlias=True, Color4f=col(BLACK), Style=skia.Paint.kStroke_Style, StrokeWidth=0.10 * r)
    c.drawCircle(cx, cy, r, p)
    a0, a1 = math.radians(140), math.radians(400)
    for k in range(13):
        an = a0 + (a1 - a0) * k / 12
        ri = r * (0.70 if k % 3 == 0 else 0.80)
        q = skia.Paint(AntiAlias=True, Color4f=col(BLACK), Style=skia.Paint.kStroke_Style,
                       StrokeWidth=(0.06 if k % 3 == 0 else 0.035) * r, StrokeCap=skia.Paint.kRound_Cap)
        c.drawLine(cx + ri * math.cos(an), cy + ri * math.sin(an), cx + 0.9 * r * math.cos(an), cy + 0.9 * r * math.sin(an), q)
    an = a0 + (a1 - a0) * kmh / 120.0
    q = skia.Paint(AntiAlias=True, Color4f=col(RED), Style=skia.Paint.kStroke_Style, StrokeWidth=0.075 * r,
                   StrokeCap=skia.Paint.kRound_Cap)
    c.drawLine(cx, cy, cx + 0.78 * r * math.cos(an), cy + 0.78 * r * math.sin(an), q)
    c.drawCircle(cx, cy, 0.11 * r, skia.Paint(AntiAlias=True, Color4f=col(BLACK)))


def cover_c(c):
    head(c, "What is calculus?", W / 2, 118, 104)
    head(c, "The Simplest Answer*", W / 2, 206, 66, BLACK)
    dial_icon(c, 300, 470, 205, 72)
    text(c, "72.000000000", 560, 500, "rm", 150, RED)          # runs off the edge, like the reference's 2.71828...
    text(c, "*requires one train", 840, 612, "head", 52, BLACK, "c", heavy=0.04)
    mark(c)


FNS = {"cover_A_this_is_wrong": cover_a, "cover_B_where_72_comes_from": cover_b, "cover_C_simplest_answer": cover_c}


def render(fn):
    surf = skia.Surface(W * SCALE, H * SCALE)
    c = surf.getCanvas()
    c.clear(skia.ColorWHITE)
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
    for stem, title, _ in COVERS:
        img = render(FNS[stem])
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = resized(img, 1280, 720)
        q1, n1 = save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K jpg q{q4} {n4 / 1e6:.2f} MB, 720p jpg q{q1} {n1 / 1e6:.2f} MB | title: {title}")
        imgs.append(small)
    # light-theme feed check (as in the owner's screenshots) with the paired titles
    tw, th, gx, top = 420, 236, 28, 28
    feed = skia.Surface(gx + len(imgs) * (tw + gx), top + th + 96)
    fc = feed.getCanvas()
    fc.clear(skia.ColorWHITE)
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Medium.otf"), 19)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 16)
    for i, (img, (_, title, _)) in enumerate(zip(imgs, COVERS)):
        x = gx + i * (tw + gx)
        fc.save()
        fc.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, top, tw, th), 12, 12), skia.ClipOp.kIntersect, True)
        fc.drawImageRect(img, skia.Rect.MakeXYWH(x, top, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        fc.restore()
        fc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, top, tw, th), 12, 12),
                     skia.Paint(AntiAlias=True, Color4f=col((0xDD, 0xDD, 0xDD)), Style=skia.Paint.kStroke_Style, StrokeWidth=1))
        bx = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + tw - 58, top + th - 30, 50, 22), 4, 4)
        fc.drawRRect(bx, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8)))
        fc.drawString("7:15", x + tw - 51, top + th - 13, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        fc.drawString(title, x, top + th + 32, tf, skia.Paint(AntiAlias=True, Color4f=col((0x0F, 0x0F, 0x0F))))
        fc.drawString("Neutron & Numbers", x, top + th + 58, cf, skia.Paint(AntiAlias=True, Color4f=col((0x60, 0x60, 0x60))))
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
