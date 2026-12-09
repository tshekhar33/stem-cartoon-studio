"""Three packagings for the owner's Riemann proof film (rp_master_v1_1080p.mp4, 5:16; built on branch
claude/project-thread-ms1gg5 in projects/riemann_proof/, which this folder only reads from). See PACKAGING.md.

Each thumbnail is drawn in the film's own dark style (near-black ground, teal zeros on the critical line, gold
primes and stamps, green checks, Nu the stick figure), and each uses the method of a set of outliers on this topic:

  P1  SOLVED?        the news family (Numberphile "THE RIEMANN HYPOTHESIS FALLS?", "HOW?"; doktor z tiktoka "AI
                     ROZWIĄZAŁA HIPOTEZĘ RIEMANNA"): the problem's name in giant heavy type plus one verdict word.
                     Ours is the film's first frame, enlarged: THE RIEMANN HYPOTHESIS, the gold SOLVED? stamp, the
                     terminal answering YES ✓, the line of zeros
  P2  17,000,000     the machine family (Fireship "17 million lines…", Hank Green "AI is Proving Things No One
                     Understands", our own "Nobody explained it."): the monster number and the check. Ours: the
                     film's paper tower of the proof, Nu tiny at its foot, 17,000,000 LINES, one glowing check
  P3  Why?           the explainer family (3Blue1Brown "But what is the Riemann hypothesis?", Quanta "The Riemann
                     Hypothesis, Explained", 3Blue1Brown's "Why?" arrow): the mathematical object and one question.
                     Ours: the critical line with its zeros, their waves, the prime staircase, a red "Why?" and arrow

Run:  .venv/bin/python projects/riemann_proof_packaging/covers_rp.py
Writes renders/riemann_proof_packaging/: 4K PNG and JPEG, 1280x720 JPEG, dark and light feed mock-ups, a 160 px strip.
"""
import math
import random
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "projects" / "half_is_three"))
import covers as K                                     # noqa: E402
from covers import col, text                           # noqa: E402

K.FONTS["pib"] = "/usr/share/fonts/opentype/stix/STIXGeneral-Bold.otf"
K.FONTS["stix"] = "/usr/share/fonts/opentype/stix/STIXGeneral-Regular.otf"
K.FONTS["rmb"] = K.LM + "lmroman10-bold.otf"
OUT = ROOT / "renders" / "riemann_proof_packaging"
W, H = 1280, 720

BG = (0x06, 0x08, 0x0C)
TEAL = (0x2F, 0xC8, 0xD8)
TEAL_D = (0x0E, 0x3A, 0x44)
GOLD = (0xF2, 0xC2, 0x3A)
GREEN = (0x3D, 0xE0, 0x9A)
RED = (0xF2, 0x3B, 0x3B)
WHITE = (0xF2, 0xF2, 0xEE)
GREY = (0x9A, 0xA4, 0xB0)
PAPER = (0xEC, 0xE6, 0xD4)


def paint(rgb, a=1.0, w=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a))
    if w is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def ground(c, seed=7):
    """the film's ground: near black, a faint vignette and slow teal dust"""
    sh = skia.GradientShader.MakeRadial((W * 0.5, H * 0.45), W * 0.75, [col((0x10, 0x14, 0x1A)), col(BG)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    rnd = random.Random(seed)
    for _ in range(70):
        c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.8, 1.8), paint(TEAL, rnd.uniform(0.08, 0.25)))


def zeros_column(c, x, y0, y1, n, r=9.0, band=True, a=1.0):
    """the critical line with its zeros: a teal band, a thin line, glowing dots"""
    if band:
        c.drawRect(skia.Rect.MakeLTRB(x - 26, y0, x + 26, y1), paint(TEAL_D, 0.55 * a))
    c.drawLine(x, y0, x, y1, paint(TEAL, 0.55 * a, 2.0))
    rnd = random.Random(3)
    ys = sorted(rnd.uniform(y0 + 20, y1 - 20) for _ in range(n))
    for y in ys:
        c.drawCircle(x, y, r * 2.4, paint(TEAL, 0.35 * a, blur=r * 1.2))
        c.drawCircle(x, y, r, paint(TEAL, a))
        c.drawCircle(x, y, r * 0.45, paint(WHITE, 0.9 * a))
    return ys


def stamp(c, s, x, y, size, rgb, rot):
    f = K.font("black", size)
    w = f.measureText(s)
    c.save(); c.translate(x, y); c.rotate(rot)
    pad = size * 0.22
    r = skia.Rect.MakeXYWH(-w / 2 - pad, -size * 0.92, w + 2 * pad, size * 1.18)
    c.drawRoundRect(r, size * 0.1, size * 0.1, paint(BG, 0.85))
    c.drawRoundRect(r, size * 0.1, size * 0.1, paint(rgb, 0.45, w=size * 0.09, blur=size * 0.06))
    c.drawRoundRect(r, size * 0.1, size * 0.1, paint(rgb, 1.0, w=size * 0.06))
    c.drawString(s, -w / 2, 0, f, paint(rgb, 0.5, blur=size * 0.06))
    c.drawString(s, -w / 2, 0, f, paint(rgb))
    c.restore()


def check(c, cx, cy, s, rgb=GREEN, glow=True):
    pth = skia.Path()
    pth.moveTo(cx - s * 0.5, cy); pth.lineTo(cx - s * 0.12, cy + s * 0.38); pth.lineTo(cx + s * 0.55, cy - s * 0.45)
    if glow:
        c.drawPath(pth, paint(rgb, 0.55, w=s * 0.3, blur=s * 0.18))
    c.drawPath(pth, paint(rgb, 1.0, w=s * 0.17))


def nu(c, x, ground_y, h, look=(0, -1), arm_up=False, rgb=(0xE8, 0xE8, 0xE8)):
    """Nu, the film's thin-line stick figure: head, body, arms, legs"""
    lw = max(1.5, h * 0.035)
    p = paint(rgb, 1.0, w=lw)
    hr = h * 0.12
    hip = (x, ground_y - h * 0.45)
    neck = (x, ground_y - h * 0.76)
    head = (x + look[0] * hr * 0.15, ground_y - h * 0.76 - hr * 1.05)
    c.drawCircle(*head, hr, p)
    c.drawCircle(head[0] + hr * 0.3 * look[0] - hr * 0.2, head[1] + hr * 0.35 * look[1] + 0.0, hr * 0.12, paint(rgb))
    c.drawCircle(head[0] + hr * 0.3 * look[0] + hr * 0.2, head[1] + hr * 0.35 * look[1] + 0.0, hr * 0.12, paint(rgb))
    c.drawLine(*neck, *hip, p)
    c.drawLine(*hip, x - h * 0.13, ground_y, p); c.drawLine(*hip, x + h * 0.13, ground_y, p)
    sh = (x, ground_y - h * 0.68)
    if arm_up:
        c.drawLine(*sh, x + h * 0.2, ground_y - h * 1.02, p); c.drawLine(*sh, x - h * 0.2, ground_y - h * 0.5, p)
    else:
        c.drawLine(*sh, x - h * 0.17, ground_y - h * 0.42, p); c.drawLine(*sh, x + h * 0.17, ground_y - h * 0.42, p)


# ---- P1: SOLVED? (the news family)

def cover_p1(c):
    ground(c, 11)
    zeros_column(c, 36, -10, H + 10, 12, r=8, band=False, a=0.75)
    zeros_column(c, 1170, -10, H + 10, 13, r=11)
    f = K.font("black", 100, 0.9)
    size = 100 * 840 / f.measureText("HYPOTHESIS")
    text(c, "THE RIEMANN", 84, 70 + size * 0.86, "black", size, WHITE, "l", sx=0.9, outline=0, shadow=True)
    text(c, "HYPOTHESIS", 84, 70 + size * 1.86, "black", size, WHITE, "l", sx=0.9, outline=0, shadow=True)
    stamp(c, "SOLVED?", 865, 445, 112, GOLD, -7)
    # the terminal's answer
    r = skia.Rect.MakeXYWH(84, 470, 470, 200)
    c.drawRoundRect(r, 16, 16, paint((0x0A, 0x12, 0x14)))
    c.drawRoundRect(r, 16, 16, paint(GREEN, 0.4, w=9, blur=8))
    c.drawRoundRect(r, 16, 16, paint(GREEN, 0.9, w=3.5))
    text(c, "> check proof", 112, 528, "mono", 34, GREY, "l")
    x0, x1 = text(c, "YES", 112, 640, "black", 104, GREEN, "l")
    c.drawString("YES", x0, 640, K.font("black", 104), paint(GREEN, 0.5, blur=10))
    check(c, x1 + 70, 600, 80)


# ---- P2: 17,000,000 LINES (the machine family)

def paper_tower(c, x, w, y_top, y_bot, seed=5):
    rnd = random.Random(seed)
    y = y_bot
    while y > y_top:
        th = rnd.uniform(9, 13)
        dx = rnd.uniform(-7, 7)
        ww = w + rnd.uniform(-6, 10)
        r = skia.Rect.MakeXYWH(x + dx - ww / 2, y - th, ww, th - 1.6)
        c.drawRect(r, paint(PAPER, 0.97))
        c.drawLine(x + dx - ww / 2, y - 0.8, x + dx + ww / 2, y - 0.8, paint((0x8A, 0x84, 0x74), 0.9, 1.4))
        y -= th


def cover_p2(c):
    ground(c, 21)
    # a faint wall of Lean behind everything
    lines = ["theorem riemann_hypothesis : RiemannHypothesis := by", "  intro s hs htriv", "  have h := zero_free_region s",
             "  exact critical_line h hs", "lemma step_4417 : ∀ x ≥ 2, …", "  nlinarith [sq_nonneg (x - 1)]", "  field_simp",
             "  ring_nf", "  linarith", "  rcases h with ⟨t, ht⟩", "  apply le_antisymm", "  exact bound_left h1 ht"]
    for k in range(17):
        text(c, lines[k % len(lines)], 470, 40 + k * 41, "mono", 24, TEAL, "l", a=0.13)
    c.drawRect(skia.Rect.MakeXYWH(420, 150, 820, 330), paint(BG, 0.85, blur=40))      # quiet behind the number
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, 0), (W, 0)], [col(BG, 0.0), col(BG, 0.0), col(BG, 0.55)], [0.0, 0.6, 1.0])))
    c.drawRect(skia.Rect.MakeXYWH(240 - 150, 0, 300, H), paint(PAPER, 0.10, blur=40))
    paper_tower(c, 240, 230, -20, 676)
    c.drawLine(40, 678, 520, 678, paint(GREY, 0.6, 2))
    nu(c, 420, 677, 128, look=(-0.6, -1), arm_up=True)
    # the monster number
    f = K.font("black", 100, 0.86)
    size = 100 * 760 / f.measureText("17,000,000")
    text(c, "17,000,000", 445, 285, "black", size, GOLD, "l", sx=0.86, shadow=True)
    text(c, "LINES", 448, 285 + size * 0.95, "black", size * 0.88, WHITE, "l", sx=0.86, shadow=True)
    # every step checked
    check(c, 1035, 560, 170)


# ---- P3: Why? (the explainer family)

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]


def cover_p3(c):
    ground(c, 31)
    lx = 175
    ys = zeros_column(c, lx, -10, H + 10, 11, r=12)
    text(c, "½", lx + 40, 702, "stix", 50, TEAL, "c")
    # each zero sends out a wave (the film's picture at 0:33)
    x0, x1, yb, yt = 470, 1215, 640, 175
    for k, y in enumerate(ys):
        if not 60 < y < 660:
            continue
        wv = skia.Path(); wv.moveTo(lx + 16, y)
        for i in range(1, 161):
            u = i / 160
            wv.lineTo(lx + 16 + u * (x0 - lx + 40), y + 13 * math.sin(u * (10 + 2.5 * k)) * (1 - 0.5 * u))
        c.drawPath(wv, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0,
                                  Shader=skia.GradientShader.MakeLinear([(lx, 0), (x0 + 40, 0)],
                                                                        [col(TEAL, 0.85), col(TEAL, 0.0)])))
    # the prime staircase: one step at every prime
    sx = (x1 - x0) / 72.0
    sy = (yb - yt) / len(PRIMES)
    pth = skia.Path(); pth.moveTo(x0, yb)
    n = 0
    for p in PRIMES:
        x = x0 + p * sx
        pth.lineTo(x, yb - n * sy)
        n += 1
        pth.lineTo(x, yb - n * sy)
    pth.lineTo(x1, yb - n * sy)
    c.drawPath(pth, paint(GOLD, 0.45, w=12, blur=8))
    c.drawPath(pth, paint(GOLD, 1.0, w=6))
    text(c, "2, 3, 5, 7, 11, 13, 17 …", x0 - 10, 700, "black", 34, GOLD, "l")
    # the question, and its arrow into the zeros
    text(c, "Why?", 300, 150, "rmb", 156, RED, "l")
    ty = min(ys, key=lambda y: abs(y - 360))                  # the zero the arrow lands on
    arr = skia.Path(); arr.moveTo(360, 180); arr.quadTo(380, ty - 10, lx + 38, ty)
    c.drawPath(arr, paint(RED, 1.0, w=9))
    ang = math.atan2(ty - (ty - 10), lx + 38 - 380)
    tip = (lx + 38, ty)
    for d in (0.5, -0.5):
        c.drawLine(*tip, tip[0] - math.cos(ang + d) * 34, tip[1] - math.sin(ang + d) * 34, paint(RED, 1.0, w=9))


def lerp(a, b, u):
    return a + (b - a) * u


def smooth(u):
    return u * u * (3 - 2 * u)


def feed(imgs, titles, dark, path, labels):
    """the phone feed, as covers.feed, but each card with its own title"""
    tw, th, gx, top = 520, 292, 30, 56
    bg, fg, sub = ((0x0F, 0x0F, 0x0F), (0xF1, 0xF1, 0xF1), (0xAA, 0xAA, 0xAA)) if dark else \
        ((0xFF, 0xFF, 0xFF), (0x0F, 0x0F, 0x0F), (0x60, 0x60, 0x60))
    surf = skia.Surface(gx + len(imgs) * (tw + gx), top + th + 130)
    c = surf.getCanvas()
    c.clear(col(bg))
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"), 21)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 17)
    for i, (img, t, lab) in enumerate(zip(imgs, titles, labels)):
        x, y = gx + i * (tw + gx), top
        c.drawString(lab, x, 34, cf, skia.Paint(AntiAlias=True, Color4f=col(sub)))
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 12, 12)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        c.restore()
        bx = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + tw - 58, y + th - 32, 50, 24), 5, 5)
        c.drawRRect(bx, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8)))
        c.drawString(K.DURATION, x + tw - 50, y + th - 14, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        for k, ln in enumerate(K.wrap(t, tf, tw - 10)[:2]):
            c.drawString(ln, x, y + th + 32 + 26 * k, tf, skia.Paint(AntiAlias=True, Color4f=col(fg)))
        c.drawString("Neutron & Numbers", x, y + th + 90, cf, skia.Paint(AntiAlias=True, Color4f=col(sub)))
    surf.makeImageSnapshot().save(str(path), skia.kPNG)


TITLES = {
    "P1": "Is the Riemann Hypothesis Solved? A Machine Says Yes",
    "P2": "17 Million Lines Just Proved the Riemann Hypothesis. What Did They Prove?",
    "P3": "Why Dots on One Line Decide Where Every Prime Falls",
}
COVERS = [("cover_P1_solved", cover_p1, "P1"), ("cover_P2_17_million_lines", cover_p2, "P2"), ("cover_P3_why", cover_p3, "P3")]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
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
    # feed mock-ups: each thumbnail with its own title
    titles = [TITLES[k] for _, _, k in COVERS]
    feed(imgs, titles, True, OUT / "feed_check_dark.png", [k for _, _, k in COVERS])
    feed(imgs, titles, False, OUT / "feed_check_light.png", [k for _, _, k in COVERS])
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
