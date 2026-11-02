"""Thumbnails v2 for "What Is Calculus, Really?" (2 Nov 2026), after the owner found v1 not clickworthy.

What v1 got wrong:
- Its hero objects were ours (0 m / 0 s with units, a run of decimals, a dial icon). The reference's covers work
  because the hero is a formula every calculus student already knows, shown broken or questioned: the power rule
  giving x^0/0, the Leibniz series, "is e irrational?". Recognition in a fraction of a second, then a conflict.
- It had too many small elements. The reference uses one huge formula and two short lines.

v2 rules: one famous formula, set huge in Computer Modern (Latin Modern); one red provocation above; one short
answer or tease below or as an asterisk footnote; at most one inset; nothing else.

  A  "This is wrong... / 0/0 = 72 / ...or is it?"                          (lead; the film's own hook)
  B  "Where does this come from?" / f'(x) = lim (f(x+h) - f(x))/h / film still / "*no dividing by zero"
  C  "Why do these undo each other? / The Simplest Proof*" / huge ∫ and d/dx / "*requires one train"
  D  "Motion is impossible.*" / a frozen arrow / "*Zeno, 450 BC" / "...calculus disagrees"

Facts: 72 km/h is the needle at the frozen instant, where the train covers 0 m in 0 s (FACT-CHECK.md). The film shows
the limit definition (the shrinking windows), the fundamental theorem (the lantern and the sliver) and Zeno's arrow.

Run:  PYTHONPATH=src .venv/bin/python projects/calculus_what_is/covers_v2.py
Writes renders/calculus_what_is_v1/covers_v2/ (v1 covers stay in covers/).
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(HERE))
import covers as V1                                     # noqa: E402  (fonts, film still, save helpers)

OUT = ROOT / "renders" / "calculus_what_is_v1" / "covers_v2"
W, H, SCALE = V1.W, V1.H, V1.SCALE
RED, BLACK, BLUE, TEAL = V1.RED, V1.BLACK, V1.BLUE, V1.TEAL

COVERS = [
    ("cover_A_zero_over_zero", "Something out of Nothing", "This is wrong... 0/0 = 72 ...or is it?"),
    ("cover_B_limit_definition", "The Derivative from a Speedometer (Limit Definition)",
     "Where does this come from? f'(x) = lim (f(x+h) - f(x))/h *no dividing by zero"),
    ("cover_C_ftc_simplest_proof", "The Fundamental Theorem of Calculus: the Simplest Proof",
     "Why do these undo each other? The Simplest Proof* ∫ d/dx *requires one train"),
    ("cover_D_zeno_arrow", "Zeno's Arrow: the Paradox Calculus Was Built to Solve",
     "Motion is impossible.* *Zeno, 450 BC ...calculus disagrees"),
]


def head(c, s, x, y, size, rgb=RED, align="c", heavy=0.06):
    return V1.text(c, s, x, y, "head", size, rgb, align, heavy=heavy)


def run(c, toks, x, base, size, rgb, draw=True):
    """draw tokens [(text, font key, scale, dy)] left to right; returns the end x"""
    for t in toks:
        s, key = t[0], t[1]
        k = t[2] if len(t) > 2 else 1.0
        dy = t[3] if len(t) > 3 else 0.0
        if draw:
            V1.text(c, s, x, base + dy * size, key, size * k, rgb)
        x += V1.width(s, key, size * k)
    return x


def run_w(toks, size):
    return run(None, toks, 0.0, 0.0, size, BLACK, draw=False)


def bar(c, x0, x1, axis, size, rgb):
    c.drawRect(skia.Rect.MakeLTRB(x0, axis - 0.032 * size, x1, axis + 0.032 * size),
               skia.Paint(AntiAlias=True, Color4f=V1.col(rgb)))


def mark(c):
    head(c, "N&N", W - 128, H - 26, 66, TEAL, "r", heavy=0.05)


# ---------------------------------------------------------------------------------------------------- A
def cover_a(c):
    head(c, "This is wrong...", W / 2, 136, 124)
    S = 228
    axis = 412
    wz = V1.width("0", "rm", S)
    fw = wz + 0.5 * S
    eq = [("  =  ", "rm"), ("72", "rm")]
    total = fw + run_w(eq, S)
    x0 = W / 2 - total / 2
    V1.text(c, "0", x0 + fw / 2, axis - 0.20 * S, "rm", S, BLACK, "c")
    V1.text(c, "0", x0 + fw / 2, axis + 0.20 * S + 0.68 * S, "rm", S, BLACK, "c")
    bar(c, x0, x0 + fw, axis, S, BLACK)
    run(c, eq, x0 + fw, axis + 0.25 * S, S, BLACK)
    head(c, "...or is it?", W / 2, 690, 118)
    mark(c)


# ---------------------------------------------------------------------------------------------------- B
def cover_b(c):
    head(c, "Where does this come from?", W / 2, 104, 92)
    S = 86
    axis = 262
    base = axis + 0.25 * S
    lhs = [("f", "it"), ("′", "math"), ("(", "rm"), ("x", "it"), (")", "rm"), ("  =  ", "rm")]
    num = [("f", "it"), ("(", "rm"), ("x", "it"), (" + ", "rm"), ("h", "it"), (")", "rm"), (" − ", "math"),
           ("f", "it"), ("(", "rm"), ("x", "it"), (")", "rm")]
    den = [("h", "it")]
    w_lim = V1.width("lim", "rm", S)
    wn, wd = run_w(num, S), run_w(den, S)
    fw = max(wn, wd) + 0.3 * S
    total = run_w(lhs, S) + w_lim + 0.25 * S + fw
    x = W / 2 - total / 2
    x = run(c, lhs, x, base, S, BLUE)
    V1.text(c, "lim", x, base, "rm", S, BLUE)
    sub = [("h", "it"), ("→", "math"), ("0", "rm")]
    sw = run_w(sub, 0.62 * S)
    run(c, sub, x + w_lim / 2 - sw / 2, base + 0.62 * S, 0.62 * S, BLUE)
    x += w_lim + 0.25 * S
    run(c, num, x + fw / 2 - wn / 2, axis - 0.22 * S, S, BLUE)
    run(c, den, x + fw / 2 - wd / 2, axis + 0.22 * S + 0.69 * S, S, BLUE)
    bar(c, x, x + fw, axis, S, BLUE)
    V1.text(c, "*no dividing", 70, 520, "head", 70, BLACK, "l", heavy=0.05)
    V1.text(c, "  by zero", 70, 600, "head", 70, BLACK, "l", heavy=0.05)
    V1.inset(c, 760, 380, 440, 300)
    mark(c)


# ---------------------------------------------------------------------------------------------------- C
def curved_arrow(c, p0, p1, bulge, rgb, w=11, hl=34):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + bulge
    t_end = 0.86                                       # stop the shaft under the head
    q = lambda u: ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * mx + u * u * p1[0],
                   (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * my + u * u * p1[1])
    path = skia.Path(); path.moveTo(*p0)
    for i in range(1, 41):
        path.lineTo(*q(t_end * i / 40))
    c.drawPath(path, skia.Paint(AntiAlias=True, Color4f=V1.col(rgb), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                                StrokeCap=skia.Paint.kRound_Cap))
    tx, ty = p1[0] - mx, p1[1] - my
    n = math.hypot(tx, ty); tx, ty = tx / n, ty / n
    hp = skia.Path()
    hp.moveTo(*p1); hp.lineTo(p1[0] - hl * tx - 0.6 * hl * ty, p1[1] - hl * ty + 0.6 * hl * tx)
    hp.lineTo(p1[0] - hl * tx + 0.6 * hl * ty, p1[1] - hl * ty - 0.6 * hl * tx); hp.close()
    c.drawPath(hp, skia.Paint(AntiAlias=True, Color4f=V1.col(rgb)))



def cover_c(c):
    head(c, "Why do these undo each other?", W / 2, 100, 80)
    head(c, "The Simplest Proof*", W / 2, 186, 72, BLACK)
    # the integral sign, huge, and d/dx as a fraction; a red two-way loop between them
    V1.text(c, "∫", 250, 600, "math", 420, RED, "c")
    S = 150
    axis = 430
    wd = V1.width("dx", "it", S)
    fw = wd + 0.3 * S
    x0 = 560
    V1.text(c, "d", x0 + fw / 2, axis - 0.22 * S, "it", S, RED, "c")
    V1.text(c, "dx", x0 + fw / 2, axis + 0.22 * S + 0.69 * S, "it", S, RED, "c")
    bar(c, x0, x0 + fw, axis, S, RED)
    curved_arrow(c, (375, axis - 60), (540, axis - 60), -95, BLACK)
    curved_arrow(c, (540, axis + 70), (375, axis + 70), 95, BLACK)
    for i, line in enumerate(("*requires", "one", "train")):
        V1.text(c, line, 1070, 400 + 76 * i, "head", 70, BLACK, "c", heavy=0.05)
    mark(c)


# ---------------------------------------------------------------------------------------------------- D
def cover_d(c):
    head(c, "Motion is impossible.*", W / 2, 140, 118)
    # the frozen arrow
    y = 380
    p = skia.Paint(AntiAlias=True, Color4f=V1.col(BLACK), Style=skia.Paint.kStroke_Style, StrokeWidth=16,
                   StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.drawLine(230, y, 1000, y, p)
    head_ = skia.Path(); head_.moveTo(1060, y); head_.lineTo(975, y - 46); head_.lineTo(990, y); head_.lineTo(975, y + 46)
    head_.close()
    c.drawPath(head_, skia.Paint(AntiAlias=True, Color4f=V1.col(BLACK)))
    q = skia.Paint(AntiAlias=True, Color4f=V1.col(RED), Style=skia.Paint.kStroke_Style, StrokeWidth=12,
                   StrokeCap=skia.Paint.kRound_Cap)
    for k in range(3):
        x = 250 + 38 * k
        c.drawLine(x, y, x - 50, y - 50, q); c.drawLine(x, y, x - 50, y + 50, q)
    for k in range(1, 4):                               # the arrow is frozen: stopped-motion ticks behind it
        gp = skia.Paint(AntiAlias=True, Color4f=V1.col(BLACK, 0.55 - 0.15 * k), Style=skia.Paint.kStroke_Style,
                        StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap)
        c.drawLine(200 - 34 * k, y - 34, 200 - 34 * k, y + 34, gp)
    V1.text(c, "*Zeno, 450 BC", 230, 545, "head", 66, BLACK, "l", heavy=0.05)
    head(c, "...calculus disagrees", 600, 672, 84)
    mark(c)


FNS = {"cover_A_zero_over_zero": cover_a, "cover_B_limit_definition": cover_b,
       "cover_C_ftc_simplest_proof": cover_c, "cover_D_zeno_arrow": cover_d}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    imgs = []
    for stem, title, _ in COVERS:
        img = V1.render(FNS[stem])
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = V1.save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = V1.resized(img, 1280, 720)
        q1, n1 = V1.save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K jpg q{q4} {n4 / 1e6:.2f} MB, 720p jpg q{q1} {n1 / 1e6:.2f} MB | {title}")
        imgs.append(small)
    # light-theme feed check, two rows of two, as in the owner's screenshots
    tw, th, gx, gy, top = 560, 315, 32, 124, 28
    feed = skia.Surface(gx + 2 * (tw + gx), top + 2 * (th + gy))
    fc = feed.getCanvas()
    fc.clear(skia.ColorWHITE)
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Medium.otf"), 22)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 18)
    for i, (img, (_, title, _)) in enumerate(zip(imgs, COVERS)):
        x = gx + (i % 2) * (tw + gx)
        y = top + (i // 2) * (th + gy)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 14, 14)
        fc.save(); fc.clipRRect(rr, skia.ClipOp.kIntersect, True)
        fc.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        fc.restore()
        fc.drawRRect(rr, skia.Paint(AntiAlias=True, Color4f=V1.col((0xDD, 0xDD, 0xDD)), Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=1))
        bx = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + tw - 62, y + th - 34, 54, 26), 5, 5)
        fc.drawRRect(bx, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8)))
        fc.drawString("7:15", x + tw - 54, y + th - 15, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        lines, cur = [], ""
        for word in title.split():
            trial = (cur + " " + word).strip()
            if tf.measureText(trial) > tw - 10 and cur:
                lines.append(cur); cur = word
            else:
                cur = trial
        lines.append(cur)
        for k, line in enumerate(lines[:2]):
            fc.drawString(line, x, y + th + 34 + 27 * k, tf, skia.Paint(AntiAlias=True, Color4f=V1.col((0x0F, 0x0F, 0x0F))))
        fc.drawString("Neutron & Numbers", x, y + th + 36 + 27 * min(2, len(lines)), cf,
                      skia.Paint(AntiAlias=True, Color4f=V1.col((0x60, 0x60, 0x60))))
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
