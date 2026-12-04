"""The Atlas kit for the hub film "All of Math Explained in 8 Minutes With One Number" (design/STORYBOARD.md).

One world: a map of maths, a hexagon of six regions (geometry, number theory, algebra, shapes, calculus, probability)
around a glowing pi. The film visits one region per chapter; at the start of each chapter the map grows from the
corner, turns one sixth, lights the next region and shrinks back (the seed the hook plants: "it turns at every stop").
After six stops it has made one full turn, which the "why" chapter pays off (six sixths: 2 pi).

The six region icons are the thumbnails' objects (covers_all.py): the street-grid diamond, 355/113, the five-pad clock,
the three-cornered roller, the tower of squares, two dice. Counters are the thumbnail C readouts. Every number on
screen is checked in verify_hub.py.
"""
import math

import skia

from film_base import *
import kit
import pond as P
from kit import paint, text, hx
from labels_base import chip, pop_chip, word, dot, lerp_col, stamp, question
from pip2 import Pip, POSES

NAVY0, NAVY1, INK0 = P.NAVY0, P.NAVY1, P.INK0
WHITE, DIM, CREAM = P.WHITE, P.DIM, P.CREAM
YEL, ORANGE, RED, TEAL, CORAL, LILAC, SKY = P.YEL, P.ORANGE, P.RED, P.TEAL, P.CORAL, P.LILAC, P.SKY
TILE = hx("#14203F")
ODD = hx("#FF6B4A")                  # the grid city's counter: the one that does not read 3.14159
LCD_BG = hx("#0A1210")
GOOD, BAD = hx("#3DFF6E"), hx("#FF5A6E")
# one muted colour per region, as on the thumbnails; yellow stays the accent for pi
REGIONS = [("Geometry", hx("#2EC8E6")), ("Number theory", hx("#F08A3C")), ("Algebra", hx("#A886F0")),
           ("Shapes", hx("#2CC49A")), ("Calculus", hx("#9CD84A")), ("Probability", hx("#F06A86"))]
RCOL = [c for _, c in REGIONS]
STOPS = ["GEOMETRY", "NUMBERS", "ALGEBRA", "SHAPES", "CALCULUS", "CHANCE"]
SAFE = 940.0

kit.typo.FONT_FILES.update({"pib": "/usr/share/fonts/opentype/stix/STIXGeneral-Bold.otf",
                            "pii": "/usr/share/fonts/opentype/stix/STIXGeneral-Italic.otf"})

_DUST = [(140 + 173 * k % 1700, 90 + 241 * k % 900, 0.6 + (k % 5) * 0.25) for k in range(26)]


# ================================================================================================ background
def bg(c, t):
    sh = skia.GradientShader.MakeRadial((W * 0.5, H * 0.55), W * 0.85,
                                        [skia.Color4f(*NAVY1, 1.0), skia.Color4f(*NAVY0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    # a faint graph-paper map grid that drifts very slowly
    off = (t * 6.0) % 80.0
    p = kit.paint(CREAM, 0.035, 1.2)
    for k in range(-1, 26):
        x = k * 80 - off
        c.drawLine(x, 0, x, H, p)
    for k in range(-1, 15):
        y = k * 80 - off * 0.5
        c.drawLine(0, y, W, y, p)
    for k, (x, y, s) in enumerate(_DUST):
        dx = 18 * math.sin(2 * math.pi * t / (12 + k) + k)
        dy = 14 * math.cos(2 * math.pi * t / (15 + k) + 2 * k)
        tw = 0.5 + 0.5 * math.sin(2 * math.pi * t / (3.3 + 0.37 * k) + k)
        c.drawCircle(x + dx, y + dy, 7 * s, kit.paint(YEL, 0.08 * tw, blur=6))
        c.drawCircle(x + dx, y + dy, 1.8 * s, kit.paint(CREAM, 0.35 * tw))
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.5)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))


# ================================================================================================ maths text
_OPS = set("π−×÷=+·√≈≠→²")


def fm(ctx, s, x, y, size, rgb=WHITE, a=1.0, align="c", glow=0.0, cols=None):
    """a formula from a plain string: digits and letters in Latin Modern bold, pi and operators in STIX bold (Latin
    Modern has no Greek). cols: {character index: rgb}. Returns (x0, x1)."""
    if a <= 0.003:
        return (x, x)
    runs, cur, key0, col0 = [], "", None, None
    for i, ch in enumerate(s):
        key = "pib" if ch in _OPS else "lmb"
        col = (cols or {}).get(i, rgb)
        if key != key0 or col != col0:
            if cur:
                runs.append((cur, col0, key0))
            cur, key0, col0 = ch, key, col
        else:
            cur += ch
    if cur:
        runs.append((cur, col0, key0))
    tot = sum(kit.width(r_, size, k) for r_, _, k in runs)
    x0 = x - (tot if align == "r" else tot / 2 if align == "c" else 0)
    xx = x0
    for r_, col, k in runs:
        text(ctx, r_, xx, y, size, col, a, "l", k, glow)
        xx += kit.width(r_, size, k)
    return (x0, xx)


def fm_width(s, size):
    return sum(kit.width(ch, size, "pib" if ch in _OPS else "lmb") for ch in s)


def pi_glyph(ctx, x, y, size, a=1.0, glow=0.7, rgb=None):
    text(ctx, "π", x, y, size, rgb or YEL, a, "c", "pib", glow)


def card(ctx, x, y, w, h, a=1.0, border=None, fill=None, r=22.0, bw=4.0):
    if a <= 0.003:
        return
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    ctx.c.drawRRect(rr, paint(fill or TILE, 0.92 * a))
    if border is not None:
        ctx.c.drawRRect(rr, paint(border, a, bw))


def name_card(ctx, name, year, x, y, t, t0, t1, rgb=CREAM, a=1.0):
    """a small name-and-year card (never read aloud as history)"""
    ca = vis(t, t0, t1, 0.3, 0.4) * a
    if ca <= 0.003:
        return
    w = max(kit.width(name, 40, "disp_sb"), kit.width(year, 30, "disp_m")) + 56
    card(ctx, x - w / 2, y - 52, w, 104, ca, rgb, INK0, 16, 3)
    text(ctx, name, x, y - 6, 40, WHITE, ca, "c", "disp_sb")
    text(ctx, year, x, y + 34, 30, rgb, ca, "c", "disp_m")


# ================================================================================================ counters
def counter(ctx, x, y, w, s, rgb=YEL, a=1.0, label=None, h=None, size=None, label_rgb=None, frame=None):
    """an LCD readout centred at (x, y): the series' pi counter"""
    if a <= 0.003:
        return
    h = h or w * 0.28
    size = size or h * 0.66
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), h * 0.16, h * 0.16)
    ctx.c.drawRRect(rr, paint(LCD_BG, 0.95 * a))
    ctx.c.drawRRect(rr, paint(frame or DIM, 0.7 * a, 3))
    text(ctx, s, x, y + size * 0.36, size, rgb, a, "c", "mono_sb", glow=0.8)
    if label:
        text(ctx, label, x, y - h / 2 - 14, max(30.0, h * 0.3), label_rgb or DIM, a, "c", "disp_sb")


def settle(t, t0, t1, target, start, jitter=0.0, seed=0.0):
    """a value that wanders from start and settles on target between t0 and t1"""
    u = clamp((t - t0) / max(1e-3, t1 - t0))
    v = lerp(start, target, smoother(u))
    if jitter and u < 1:
        v += jitter * (1 - u) ** 1.5 * math.sin(37.0 * t + seed) * math.sin(11.0 * t + 2 * seed)
    return v


# ================================================================================================ the six icons
def city(ctx, cx, cy, s, a=1.0, draw=1.0, rgb=None):
    """a street grid and the grid city's 'circle': the corners 4 blocks from the fountain, a diamond"""
    if a <= 0.003:
        return
    c = ctx.c
    n, step = 8, s / 8
    x0, y0 = cx - s / 2, cy - s / 2
    for k in range(n + 1):
        c.drawLine(x0 + k * step, y0, x0 + k * step, y0 + s, paint(DIM, 0.45 * a, max(1.0, s * 0.012)))
        c.drawLine(x0, y0 + k * step, x0 + s, y0 + k * step, paint(DIM, 0.45 * a, max(1.0, s * 0.012)))
    r = 4 * step
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy), (cx, cy - r)]
    pth = skia.Path()
    pth.moveTo(*pts[0])
    tot = draw * 4
    for i in range(4):
        if tot <= i:
            break
        u = min(1.0, tot - i)
        pth.lineTo(lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u))
    c.drawPath(pth, paint(rgb or WHITE, a, max(2.0, s * 0.04)))
    dot(ctx, cx, cy, max(3.0, s * 0.035), RCOL[0], a)


def fraction(ctx, cx, cy, s, a=1.0, num="355", den="113", rgb=None):
    if a <= 0.003:
        return
    size = s * 0.36
    fm(ctx, num, cx, cy - s * 0.06, size, rgb or WHITE, a)
    w = fm_width(num, size) * 1.08
    ctx.c.drawLine(cx - w / 2, cy + s * 0.01, cx + w / 2, cy + s * 0.01, paint(rgb or WHITE, a, max(2.0, s * 0.03)))
    fm(ctx, den, cx, cy + s * 0.31, size, rgb or WHITE, a)


def clock(ctx, cx, cy, s, a=1.0, hot=None, arrows=1.0):
    """five pads 0-4 round a ring, and the 'times 2' hops 1 -> 2 -> 4"""
    if a <= 0.003:
        return
    c = ctx.c
    r = s * 0.36
    pos = [(cx + r * math.sin(2 * math.pi * k / 5), cy - r * math.cos(2 * math.pi * k / 5)) for k in range(5)]
    c.drawCircle(cx, cy, r, paint(DIM, 0.7 * a, max(1.5, s * 0.02)))
    if arrows > 0.003:
        for a_, b_ in ((1, 2), (2, 4)):
            (xa, ya), (xb, yb) = pos[a_], pos[b_]
            mx, my = (xa + xb) / 2, (ya + yb) / 2
            qx, qy = mx + (mx - cx) * 0.35, my + (my - cy) * 0.35
            pth = skia.Path(); pth.moveTo(xa, ya); pth.quadTo(qx, qy, xb, yb)
            c.drawPath(pth, paint(RCOL[2], a * arrows, max(2.0, s * 0.03)))
    for k, (x, y) in enumerate(pos):
        lit = hot is not None and k == hot
        c.drawCircle(x, y, s * 0.105, paint(YEL if lit else WHITE, a))
        text(ctx, str(k), x, y + s * 0.045, s * 0.13, INK0, a, "c", "black")


def reuleaux_vertices(cx, cy, w, rot=0.0):
    return [(cx + w / math.sqrt(3) * math.cos(math.radians(-90 + rot + 120 * k)),
             cy + w / math.sqrt(3) * math.sin(math.radians(-90 + rot + 120 * k))) for k in range(3)]


def _arcs(cx, cy, w, rot):
    """the three arcs: (centre, start angle, sweep) in degrees, each from corner k+1 to corner k+2 round corner k"""
    v = reuleaux_vertices(cx, cy, w, rot)
    out = []
    for k in range(3):
        cen, p0, p1 = v[k], v[(k + 1) % 3], v[(k + 2) % 3]
        a0 = math.degrees(math.atan2(p0[1] - cen[1], p0[0] - cen[0]))
        a1 = math.degrees(math.atan2(p1[1] - cen[1], p1[0] - cen[0]))
        out.append((cen, a0, ((a1 - a0 + 180) % 360) - 180))
    return out


def reuleaux_path(cx, cy, w, rot=0.0):
    """the three-cornered roller of width w centred on its triangle's centroid, turned by rot degrees"""
    v = reuleaux_vertices(cx, cy, w, rot)
    pth = skia.Path()
    pth.moveTo(*v[1])
    for cen, a0, sw in _arcs(cx, cy, w, rot):
        pth.arcTo(skia.Rect.MakeXYWH(cen[0] - w, cen[1] - w, 2 * w, 2 * w), a0, sw, False)
    pth.close()
    return pth


def reuleaux_extent(w, rot):
    """(top, bottom) of the roller relative to its centroid, sampled along its three arcs (bottom - top = w)"""
    ys = []
    for cen, a0, sw in _arcs(0.0, 0.0, w, rot):
        for i in range(61):
            ang = math.radians(a0 + sw * i / 60)
            ys.append(cen[1] + w * math.sin(ang))
    return min(ys), max(ys)


def reuleaux_low(w, rot):
    return reuleaux_extent(w, rot)[1]


def roller(ctx, cx, cy, s, a=1.0, rot=0.0, plank=True):
    if a <= 0.003:
        return
    c = ctx.c
    w = s * 0.62
    low = reuleaux_low(w, rot)
    oy = cy + s * 0.04 + (0.4226 * w - low)            # keep the bottom on the same ground line
    top, bot = oy + low - w, oy + low
    c.drawPath(reuleaux_path(cx, oy, w, rot), paint(RCOL[3], 0.25 * a))
    c.drawPath(reuleaux_path(cx, oy, w, rot), paint(WHITE, a, max(2.0, s * 0.035)))
    if plank:
        r_ = skia.Rect.MakeLTRB(cx - s * 0.47, top - s * 0.075, cx + s * 0.47, top)
        c.drawRoundRect(r_, s * 0.015, s * 0.015, paint(hx("#C89B62"), a))
    c.drawLine(cx - s * 0.5, bot + s * 0.012, cx + s * 0.5, bot + s * 0.012, paint(DIM, 0.9 * a, max(1.5, s * 0.02)))


def tower(ctx, cx, cy, s, a=1.0, n=8, grow=1.0):
    """squares of side 1, 1/2, 1/3 ... stacked: areas 1, 1/4, 1/9 ..."""
    if a <= 0.003:
        return
    a0 = s * 0.33
    sides = [a0 / k for k in range(1, n + 1)]
    y = cy + sum(sides) / 2
    shown = grow * n
    for k, sd in enumerate(sides):
        if shown <= k:
            break
        al = a * clamp(shown - k)
        r_ = skia.Rect.MakeXYWH(cx - sd / 2, y - sd, sd, sd)
        ctx.c.drawRect(r_, paint(RCOL[4], (0.30 if k else 0.4) * al))
        ctx.c.drawRect(r_, paint(WHITE, al, max(1.2, s * 0.022)))
        y -= sd


def die(ctx, cx, cy, side, n, rot, a=1.0):
    c = ctx.c
    c.save(); c.translate(cx, cy); c.rotate(rot)
    r_ = skia.Rect.MakeXYWH(-side / 2, -side / 2, side, side)
    c.drawRoundRect(r_, side * 0.18, side * 0.18, paint(WHITE, a))
    spots = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
             4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
             6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    for u, v in spots:
        c.drawCircle(u * side * 0.25, v * side * 0.25, side * 0.085, paint(INK0, a))
    c.restore()


def dice(ctx, cx, cy, s, a=1.0, t=0.0, tumble=0.0):
    if a <= 0.003:
        return
    k1 = 4 if tumble < 0.5 else 1 + int(t * 9) % 6
    k2 = 3 if tumble < 0.5 else 1 + int(t * 7 + 3) % 6
    die(ctx, cx - s * 0.2, cy + s * 0.06, s * 0.36, k1, -12 + 40 * tumble * math.sin(9 * t), a)
    die(ctx, cx + s * 0.2, cy - s * 0.06, s * 0.36, k2, 10 + 40 * tumble * math.sin(7 * t + 1), a)


def icon(ctx, k, cx, cy, s, a=1.0, t=0.0):
    [lambda: city(ctx, cx, cy, s, a), lambda: fraction(ctx, cx, cy, s, a), lambda: clock(ctx, cx, cy, s, a),
     lambda: roller(ctx, cx, cy, s, a), lambda: tower(ctx, cx, cy, s, a), lambda: dice(ctx, cx, cy, s, a, t)][k]()


# ================================================================================================ the map
BIG = (960.0, 560.0, 330.0)            # the big map: centre and radius
HUD = (1800.0, 118.0, 78.0)            # the corner map during the stops


def hex_pts(cx, cy, r, rot=0.0):
    return [(cx + r * math.cos(math.radians(-90 + rot + 60 * k)), cy + r * math.sin(math.radians(-90 + rot + 60 * k)))
            for k in range(6)]


def region_centre(cx, cy, r, rot, k, f=0.6):
    v = hex_pts(cx, cy, r, rot)
    mx, my = (v[k][0] + v[(k + 1) % 6][0]) / 2, (v[k][1] + v[(k + 1) % 6][1]) / 2
    return (cx + (mx - cx) * f, cy + (my - cy) * f)


def draw_map(ctx, cx, cy, r, rot, t, a=1.0, lit=None, visited=None, icons=1.0, pi_a=1.0, dim_rest=0.0, labels=0.0,
             icon_t=None):
    """the map of maths: six wedges round a glowing pi. lit / visited: {region: amount}. Icons stay upright."""
    if a <= 0.003:
        return
    c = ctx.c
    lit, visited = lit or {}, visited or {}
    v = hex_pts(cx, cy, r, rot)
    c.drawPath(skia.Path.Polygon(v, True), paint(INK0, 0.55 * a, blur=r * 0.06))
    for k in range(6):
        pth = skia.Path(); pth.moveTo(cx, cy); pth.lineTo(*v[k]); pth.lineTo(*v[(k + 1) % 6]); pth.close()
        L_ = lit.get(k, 0.0)
        dimk = dim_rest * (1 - L_)
        c.drawPath(pth, paint(TILE, a))
        c.drawPath(pth, paint(RCOL[k], a * (0.16 + 0.10 * visited.get(k, 0.0) + 0.30 * L_) * (1 - 0.6 * dimk)))
        c.drawPath(pth, paint(RCOL[k], a * (1 - 0.55 * dimk), max(2.0, r * 0.016)))
        if L_ > 0.003:
            ctx.g.drawPath(pth, paint(RCOL[k], 0.55 * a * L_, max(4.0, r * 0.04)))
    if icons > 0.003:
        for k in range(6):
            x, y = region_centre(cx, cy, r, rot, k, 0.6)
            dimk = dim_rest * (1 - lit.get(k, 0.0))
            icon(ctx, k, x, y, r * 0.42, a * icons * (1 - 0.6 * dimk), icon_t if icon_t is not None else t)
    if labels > 0.003:
        for k in range(6):
            x, y = region_centre(cx, cy, r, rot, k, 1.22)
            text(ctx, REGIONS[k][0], x, y + 12, max(30.0, r * 0.1), RCOL[k], a * labels, "c", "disp_sb")
    if pi_a > 0.003:
        pulse = 1.0 + 0.04 * math.sin(2 * math.pi * t / 2.3)
        ctx.g.drawCircle(cx, cy, r * 0.27 * pulse, paint(YEL, 0.45 * a * pi_a, blur=r * 0.08))
        c.drawCircle(cx, cy, r * 0.25, paint(NAVY0, a * pi_a))
        c.drawCircle(cx, cy, r * 0.25, paint(YEL, a * pi_a, max(2.0, r * 0.018)))
        pi_glyph(ctx, cx, cy + r * 0.13, r * 0.42, a * pi_a)


# ================================================================================================ the turning map
def _acts():
    import json
    if not hasattr(_acts, "m"):
        tm = json.loads((HERE / "audio" / "timing.json").read_text())
        _acts.m = {a["id"]: (a["start"], a["end"]) for a in tm["acts"]}
    return _acts.m


def interlude(k):
    """the chapter break before stop k: (i0, turn0, i1). The map grows at i0, turns from turn0, is back in the
    corner at i1."""
    names = ["MAP"] + STOPS
    prev_end = _acts()[names[k]][1]
    start = _acts()[STOPS[k]][0]
    i0 = prev_end + 0.15
    return i0, i0 + 0.45, max(start + 0.5, i0 + 2.6)


def turns_done(t):
    return sum(smooth(clamp((t - interlude(k)[1]) / 0.9)) for k in range(6))


def map_rot(t):
    """the thumbnail's orientation at the start, minus a sixth at every stop: a full turn by the last stop"""
    return -60.0 * turns_done(t)


def stop_index(t):
    k = -1
    for i in range(6):
        if t >= interlude(i)[1]:
            k = i
    return k


def map_state(t):
    """lit and visited for the corner and the chapter breaks"""
    k = stop_index(t)
    lit = {k: smooth(clamp((t - interlude(k)[1] - 0.5) / 0.5))} if k >= 0 else {}
    visited = {j: 1.0 for j in range(max(0, k))}
    return lit, visited


CHAPTERS = [("1", "Geometry"), ("2", "Number theory"), ("3", "Algebra"), ("4", "Shapes"), ("5", "Calculus"),
            ("6", "Probability")]


def overlay(ctx, t):
    """the corner map during the stops, and the chapter breaks (grow, turn, light, shrink)"""
    why0 = _acts()["WHY"][0]
    i00 = interlude(0)[0]
    if t < i00 or t > why0 + 1.2:
        return
    lit, visited = map_state(t)
    rot = map_rot(t)
    # which break are we in?
    for k in range(6):
        i0, tt, i1 = interlude(k)
        if i0 - 0.05 <= t <= i1:
            if k == 0:
                g = 1.0 - smooth(clamp((t - (i1 - 0.7)) / 0.7))          # the MAP shot hands over the big map
            else:
                g = smooth(clamp((t - i0) / 0.5)) * (1 - smooth(clamp((t - (i1 - 0.7)) / 0.7)))
            cx, cy, r = (lerp(HUD[i], BIG[i], g) for i in range(3))
            if k > 0 or g > 0.0:
                ctx.c.drawRect(skia.Rect.MakeWH(W, H), paint(INK0, 0.55 * g))
            draw_map(ctx, cx, cy, r, rot, t, 1.0, lit, visited, icons=1.0)
            P.chapter_band(ctx, t, i0 + 0.3, i1 - 0.1, *CHAPTERS[k])
            return
    # between breaks: the corner map (until the WHY chapter grows it back)
    g = smooth(clamp((t - why0 + 0.2) / 0.9))
    cx, cy, r = (lerp(HUD[i], BIG[i], g) for i in range(3))
    a = 1.0 if t < why0 + 0.7 else 1.0 - smooth(clamp((t - why0 - 0.7) / 0.4))
    draw_map(ctx, cx, cy, r, rot, t, a, lit, visited, icons=1.0 if g > 0.3 else 0.0)


# ================================================================================================ Pip
host = P.host
draw_pip = P.draw_pip
Hopper = P.Hopper


def end_slots():
    return (150.0, 260.0, 870.0, 665.0), (1050.0, 260.0, 1770.0, 665.0)
