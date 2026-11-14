"""Tower thumbnail for the hyperbolic-functions film (2026-11-14), in the pattern of HBar's "The ACTUAL Difficulty of
Geometry Dash VISUALIZED" (494K views), which the owner sent: a saturated blue tiled ground, a thing the viewer already
knows shrunk to a tiny pillar with a white label and a red curved arrow, and a giant red pillar beside it with a
yellow word on its face. No headline: the scale contrast is the whole message.

Here the familiar thing is cos and the giant is cosh, at the same input, 2 pi, with exact heights:
cos 2 pi = 1 (one unit, the most cos ever reaches) and cosh 2 pi = 267.75. One unit is 24 px, so the cosh pillar
would be 6,426 px tall; it runs off the top of the frame, which is the true picture (cos is bounded, cosh is not).
The tiny pillar wears a unit circle with its point at angle 2 pi, i.e. (1, 0).

A: numbers ("cos 2π = 1", "cosh 2π", "267.7").  B: names only ("cos x", "cosh x").

    ~/.venv-manim/bin/python -I tower.py OUT.png A|B
"""
import math
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                                   # draw at 2x, downsample at the end
WF, HF = 1280 * S, 720 * S
FONT = "/root/.fonts/Montserrat-800.ttf"
BASE = 640                              # common baseline of both pillars (y, 1280x720 px)
UNIT = 24                               # px per unit of height
RED_F, RED_S, RED_T = (206, 58, 54), (140, 30, 32), (236, 112, 100)
YEL = (255, 222, 36)
WHITE = (255, 255, 255)
LABELS = {"A": ("cos 2π = 1", ("cosh 2π", "267.7")), "B": ("cos x", ("cosh x",))}


def s(v):
    return int(round(v * S))


def background():
    rng = np.random.default_rng(11)
    y, x = np.mgrid[0:HF, 0:WF].astype(np.float32)
    r = np.hypot((x - WF * 0.55) / WF, (y - HF * 0.45) / HF)
    k = np.clip(1 - 0.75 * r, 0, 1)[..., None]
    img = (np.array([20, 40, 168]) + (np.array([44, 86, 236]) - np.array([20, 40, 168])) * k).astype(np.float32)
    im = Image.fromarray(img.astype(np.uint8))
    tiles = Image.new("RGBA", (WF, HF), (0, 0, 0, 0))
    d = ImageDraw.Draw(tiles)
    step, gap = 168, 16
    for i in range(-1, 9):
        for j in range(-1, 6):
            x0, y0 = i * step + 30 + (j % 2) * 40, j * step + 10
            a = int(rng.uniform(14, 34))
            d.rounded_rectangle([s(x0), s(y0), s(x0 + step - gap), s(y0 + step - gap)], radius=s(10),
                                fill=(120, 150, 255, a), outline=(10, 22, 120, 70), width=s(3))
    im = Image.alpha_composite(im.convert("RGBA"), tiles.filter(ImageFilter.GaussianBlur(s(1.2))))
    # floor below the baseline, a touch darker, so both pillars plainly stand on the same ground
    floor = Image.new("RGBA", (WF, HF), (0, 0, 0, 0))
    fa = np.zeros((HF, WF), np.uint8)
    rows = np.arange(HF)
    fa[rows >= s(BASE)] = np.clip(60 + (rows[rows >= s(BASE)] - s(BASE)) * 0.25, 0, 110).astype(np.uint8)[:, None]
    floor.putalpha(Image.fromarray(fa))
    floor = Image.composite(Image.new("RGBA", (WF, HF), (8, 16, 80, 255)), floor, Image.fromarray(fa))
    return Image.alpha_composite(im, floor)


def shadow(im, cx, w, h=14, op=150, blur=10):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([s(cx - w / 2), s(BASE - h / 2), s(cx + w / 2), s(BASE + h / 2)], fill=(0, 0, 30, op))
    return Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(s(blur))))


def pillar(im, x0, w, top, depth):
    """A 3/4-view pillar: front face x0..x0+w from BASE up to top, a side face receding up-right by depth."""
    d = ImageDraw.Draw(im)
    dx, dy = depth, -depth * 0.62
    x1 = x0 + w
    d.polygon([(s(x1), s(BASE)), (s(x1 + dx), s(BASE + dy)), (s(x1 + dx), s(top + dy)), (s(x1), s(top))], fill=RED_S)
    d.polygon([(s(x0), s(top)), (s(x1), s(top)), (s(x1 + dx), s(top + dy)), (s(x0 + dx), s(top + dy))], fill=RED_T)
    face = np.zeros((s(BASE) - s(top), s(w), 3), np.float32)
    u = np.linspace(0, 1, face.shape[1])[None, :, None]
    v = np.linspace(0, 1, face.shape[0])[:, None, None]
    face[:] = np.array(RED_F) * (1.08 - 0.22 * u) * (1.0 - 0.10 * v)
    im.paste(Image.fromarray(np.clip(face, 0, 255).astype(np.uint8)), (s(x0), s(top)))
    d.line([(s(x0) + S, s(top)), (s(x0) + S, s(BASE))], fill=(240, 120, 110), width=S * 2)     # lit edge
    return im


def outlined(im, xy, text, size, fill, angle=0.0, stroke=10, shadow_off=7, anchor="mm"):
    f = ImageFont.truetype(FONT, s(size))
    pad = s(size)
    w = int(f.getlength(text)) + 2 * pad
    h = s(size) * 2 + 2 * pad
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((w / 2, h / 2 + s(shadow_off)), text, font=f, fill=(0, 0, 25, 200), anchor="mm",
                            stroke_width=s(stroke), stroke_fill=(0, 0, 25, 200))
    layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(s(4))))
    ImageDraw.Draw(layer).text((w / 2, h / 2), text, font=f, fill=fill, anchor="mm", stroke_width=s(stroke),
                               stroke_fill=(12, 12, 20))
    if angle:
        layer = layer.rotate(angle, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(layer, (s(xy[0]) - layer.width // 2, s(xy[1]) - layer.height // 2))
    return im


def curved_arrow(im, p0, c1, c2, p1, w0=16, w1=34, head=60, head_w=88):
    """A tapering cubic-Bezier arrow drawn as one filled shape, with a dark outline and a soft highlight."""
    t = np.linspace(0, 1, 300)[:, None]
    P = np.array([p0, c1, c2, p1], float)
    pts = ((1 - t) ** 3) * P[0] + 3 * ((1 - t) ** 2) * t * P[1] + 3 * (1 - t) * t ** 2 * P[2] + t ** 3 * P[3]
    seg = np.diff(pts, axis=0)
    seg = np.vstack([seg, seg[-1:]])
    tang = seg / np.linalg.norm(seg, axis=1)[:, None]
    nrm = np.stack([-tang[:, 1], tang[:, 0]], axis=1)
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    keep = L <= L[-1] - head * 0.8
    wv = (w0 + (w1 - w0) * (L / L[-1]))[keep][:, None] / 2
    left, right = pts[keep] + nrm[keep] * wv, pts[keep] - nrm[keep] * wv
    b = pts[keep][-1]
    tg = tang[keep][-1]
    nr = np.array([-tg[1], tg[0]])
    tip = b + tg * head
    shape = list(left) + [b + nr * head_w / 2, tip, b - nr * head_w / 2] + list(right[::-1])
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).polygon([(s(x), s(y)) for x, y in shape], fill=255)
    out = mask.filter(ImageFilter.MaxFilter(s(9) | 1))
    sh = out.filter(ImageFilter.GaussianBlur(s(4)))
    im.alpha_composite(Image.composite(Image.new("RGBA", im.size, (0, 0, 25, 170)), Image.new("RGBA", im.size, (0, 0, 0, 0)),
                                       sh.transform(sh.size, Image.AFFINE, (1, 0, 0, 0, 1, -s(6)))))
    im.alpha_composite(Image.composite(Image.new("RGBA", im.size, (70, 10, 12, 255)), Image.new("RGBA", im.size, (0, 0, 0, 0)), out))
    im.alpha_composite(Image.composite(Image.new("RGBA", im.size, (218, 50, 42, 255)), Image.new("RGBA", im.size, (0, 0, 0, 0)), mask))
    hl = Image.new("L", im.size, 0)
    hp = pts[keep][8:-6] + nrm[keep][8:-6] * wv[8:-6] * 0.45
    ImageDraw.Draw(hl).line([(s(x), s(y)) for x, y in hp], fill=150, width=s(5))
    hl = Image.fromarray((np.array(hl.filter(ImageFilter.GaussianBlur(s(2)))) * (np.array(mask) > 0)).astype(np.uint8))
    im.alpha_composite(Image.composite(Image.new("RGBA", im.size, (255, 150, 130, 255)), Image.new("RGBA", im.size, (0, 0, 0, 0)), hl))
    return im


def ring_icon(im, cx, cy, r=13):
    d = ImageDraw.Draw(im)
    d.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], outline=(12, 12, 20), width=s(7))
    d.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], outline=WHITE, width=s(3.5))
    a = 2 * math.pi                                     # the point at angle 2 pi: (1, 0)
    px, py = cx + r * math.cos(a), cy - r * math.sin(a)
    d.ellipse([s(px - 6), s(py - 6), s(px + 6), s(py + 6)], fill=YEL, outline=(12, 12, 20), width=S * 2)
    return im


def main(out, which="A"):
    small_label, tower_words = LABELS[which]
    im = background()
    # the giant: cosh 2 pi = 267.75 units = 6,426 px, far past the top of the frame
    tx0, tw = 742, 296
    top = BASE - UNIT * math.cosh(2 * math.pi)
    assert top < -40
    im = shadow(im, tx0 + tw / 2 + 24, tw + 120, h=30, op=170, blur=16)
    im = pillar(im, tx0, tw, -60, depth=58)
    # the familiar one: cos 2 pi = 1 unit = 24 px
    px0, pw = 438, 30
    im = shadow(im, px0 + pw / 2 + 4, 64, h=10, op=170, blur=5)
    im = pillar(im, px0, pw, BASE - UNIT * math.cos(2 * math.pi), depth=8)
    im = ring_icon(im, px0 + pw / 2 + 4, BASE - UNIT - 4 - 20, r=19)
    im = curved_arrow(im, (236, 258), (200, 470), (262, 600), (414, 606))
    if which == "A":
        im = outlined(im, (300, 196), small_label, 82, WHITE)
        im = outlined(im, (tx0 + tw / 2 + 4, 226), tower_words[0], 84, WHITE, angle=4)
        im = outlined(im, (tx0 + tw / 2 + 4, 340), tower_words[1], 116, YEL, angle=4, stroke=12)
    else:
        im = outlined(im, (300, 196), small_label, 104, WHITE)
        im = outlined(im, (tx0 + tw / 2 + 4, 300), tower_words[0], 104, YEL, angle=4, stroke=12)
    im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, optimize=True)


if __name__ == "__main__":
    main(*sys.argv[1:3])
