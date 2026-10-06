"""Thumbnail covers A, B, C (PACKAGING.md), drawn with the film's own kit. Render one still per cover:
python -m mograph.render --film projects/logarithms_42_folds/covers.py --stills 0.5,1.5,2.5 --still-dir <dir>"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import skia
from film_base import *
from pw import *
from puppet import draw_pleat
from sc_hook import draw_moon, draw_desk


def sky(c, x0, y0, x1, y1, a=1.0):
    sh = skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [sk(PAPER), sk(mix(PAPER, SKY_LOW, 0.6)), sk(SKY_TOP)], [0.0, 0.45, 1.0])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def stars(c, n, seed, region, a=1.0):
    import random
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.uniform(*region[0]), r.uniform(*region[1])
        c.drawCircle(x, y, r.uniform(1.0, 2.6), paint(WHITE, a * r.uniform(0.4, 0.95)))


def big_number(c, s, x, y, size, rgb=VERM, outline=INK, shadow_a=0.35):
    f = typo.font("ch_b", size)
    sp = skia.Paint(AntiAlias=True, Color=sk(INK, shadow_a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawString(s, x + 14, y + 22, f, sp)
    c.drawString(s, x, y, f, paint(rgb))
    c.drawString(s, x, y, f, paint(outline, 1.0, stroke=size * 0.022))


class Film:
    fps = 30
    duration = 3.0
    def __init__(self, scale=1.0): self.scale = scale
    def blur_samples(self, t): return [(0.0, 1.0)]
    def bloom(self, t): return (0.0, 0.0)
    def post_params(self, t): return dict(grain=0.004, chroma=0.0, vignette=0.45)

    def draw(self, ctx, t):
        draw_stage(ctx, 0.0, sweep=False)
        [self.cover_a, self.cover_b, self.cover_c][min(2, int(t))](ctx.c)

    def cover_a(self, c):
        sky(c, 300, 1080, 1700, 0)
        stars(c, 120, 3, ((900, 1920), (0, 520)), 0.9)
        stars(c, 40, 4, ((1300, 1920), (500, 800)), 0.6)
        # desk bottom-left and the column rising to the Moon
        c.save(); c.translate(-180, 140); c.scale(1.0, 1.0)
        draw_desk(c, 1.0, x0=260, x1=860, top=860)
        c.restore()
        mx, my, mr = 1600.0, 250.0, 130.0
        bx, by = 520.0, 1000.0 - 12
        ang = math.atan2(my + mr * 0.55 - by, mx - mr * 0.45 - bx)
        L = math.hypot(mx - mr * 0.45 - bx, my + mr * 0.55 - by)
        c.save(); c.translate(bx, by); c.rotate(math.degrees(ang))
        wcol = 70.0
        col = rrect(0, -wcol / 2, L, wcol, 6)
        shadow(c, col, 0.35, 8, 14, 16)
        sh = skia.GradientShader.MakeLinear([(0, 0), (L, 0)], [sk(SHEET), sk(mix(SHEET, hx("#C9D3E6"), 0.6))])
        c.drawPath(col, skia.Paint(AntiAlias=True, Shader=sh))
        for k in range(1, 90):
            xx = L * (1 - (1 - k / 90) ** 1.6)
            c.drawLine(xx, -wcol / 2 + 3, xx, wcol / 2 - 3, paint(INK, 0.22, stroke=1.2))
        c.drawPath(col, paint(INK, 0.9, stroke=3))
        c.restore()
        # thin vermilion line touching the Moon
        tx, ty = mx - mr * 0.45, my + mr * 0.55
        c.drawLine(tx - 70 * math.cos(ang), ty - 70 * math.sin(ang), tx + 8, ty - 6, paint(VERM, 1.0, stroke=7))
        glow = skia.Paint(AntiAlias=True, Color=sk((1.0, 0.97, 0.85), 0.25), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
        c.drawCircle(mx, my, mr * 1.25, glow)
        draw_moon(c, mx, my, mr, 1.0, dark=0.6)
        draw_pleat(c, dict(x=330, y=1000, scale=0.9, face=1, look=(8, -10), mouth="o", brow=1.0, hand_r=(430, 700)), 0.0, 1.0)
        big_number(c, "42", 120, 640, 470)

    def cover_b(self, c):
        c.drawRect(skia.Rect.MakeWH(W, H), paint(SKY_TOP))
        stars(c, 160, 7, ((0, 1920), (0, 1080)), 0.7)
        blur = skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(18, 18))
        c.saveLayer(None, blur)
        draw_moon(c, 1420, 460, 360, 1.0, dark=0.7)
        c.restore()
        # two paper hands hold one sheet edge-on
        y = 640.0
        sheet = rrect(360, y - 9, 1200, 18, 4)
        shadow(c, sheet, 0.5, 6, 12, 14)
        c.drawPath(sheet, paint(SHEET)); c.drawPath(sheet, paint(INK, 1.0, stroke=3))
        for hx_, s_ in ((360, -1), (1560, 1)):
            arm = skia.Path(); arm.moveTo(hx_ + s_ * 260, 1100); arm.quadTo(hx_ + s_ * 120, 860, hx_ + s_ * 10, y + 40)
            c.drawPath(arm, paint(INK, 1.0, stroke=34)); c.drawPath(arm, paint(PAPER_SHADE, 1.0, stroke=22))
            hand = skia.Path(); hand.addCircle(hx_, y, 70)
            shadow(c, hand, 0.4, 6, 10, 12)
            c.drawPath(hand, paint(PAPER)); c.drawPath(hand, paint(INK, 1.0, stroke=6))
        text(c, "0.1 mm", 960, y + 90, "ch_b", 64, WHITE, 0.95, "c")
        big_number(c, "42?", 110, 400, 300)

    def cover_c(self, c):
        x = 160.0; y = 650.0
        text(c, "log(", x, y, "stx_r", 330, INK)
        x += typo.width("log(", "stx_r", 330) + 20
        draw_moon(c, x + 150, y - 110, 150, 1.0)
        x += 320
        text(c, ")", x, y, "stx_r", 330, INK)
        x += typo.width(")", "stx_r", 330) + 40
        text(c, "=", x, y, "stx_r", 300, INK)
        x += typo.width("=", "stx_r", 300) + 50
        big_number(c, "42", x, y + 10, 360)
        eyebrow(c, "how many times?", 960, 900, 1.0, size=48, rgb=VERM)
