"""HOOK (0:00-0:51): one sheet, three folds, the bet, the log-zoom ascent to the Moon, 42, the honest note,
the paper-fold exit, the equation and the three promises. Original staging and drawings."""
import math
import skia
from film_base import *
from pw import *
from puppet import draw_pleat, draw_bit

PPM0 = 224.0                     # px per metre at desk scale (Pleat 1.7 m ~ 380 px at scale 1.15)
FLOOR, DESK_TOP, CX = 1000.0, 1000.0 - 0.75 * PPM0, 960.0
SHEET0 = 400.0                   # px, sheet length on the desk
SC = 1040.0                      # sheet centre on the desk (world x)
Z_DESK = 1.45                    # close-up zoom of the desk shot
TH0 = 6.0                        # exaggerated px per layer on the desk
TOP_Y = 400.0                    # column top during the zoom
MOON_R, EARTH_RMIN = 46.0, 64.0
R_E, MOON_CONTACT = 6.371e6, 376.292e6          # m; contact altitude = 384,400 - 6,371 - 1,737 km

T_ASC = 17.30
ASC_KEYS = [(T_ASC, 3.0), (wt("h5", "twenty-three"), 23.0), (C("f27"), 27.0), (C("f32"), 32.0),
            (C("f42"), 41.0), (C("moonhit"), math.log2(MOON_CONTACT / 1e-4))]
FOLD_T = [C("f1"), C("f2"), C("f3")]
FOLD_D = 0.62
T_FOLDAWAY = (C("arith") + 0.28, C("arith") + 1.45)


def asc_k(t):
    return kf(t, ASC_KEYS, ease=lambda u: u * u * (3 - 2 * u))


def sky_dark(view_h):
    """0 = paper day, 1 = night; by altitude of the view (metres)."""
    return smooth((math.log10(max(view_h, 1.0)) - math.log10(2.0e4)) / (math.log10(2.0e5) - math.log10(2.0e4)))


# ------------------------------------------------------------------ drawings (generic, original line art)
def draw_desk(c, a=1.0, x0=560.0, x1=1360.0, top=DESK_TOP, scale=1.0, ink=INK):
    th = 20 * scale
    card(c, x0, top, x1 - x0, th, a, lift=0.2, r=4 * scale)
    for lx in (x0 + 40 * scale, x1 - 40 * scale - 16 * scale):
        r = rrect(lx, top + th, 16 * scale, FLOOR - top - th if scale == 1.0 else (0.75 * PPM0 * scale - th), 3 * scale)
        paper_shape(c, r, PAPER, a, 0.0)
    c.drawLine(80, FLOOR, 1840, FLOOR, paint(ink, a * 0.85, stroke=2.6))


def draw_moon(c, x, y, r, a=1.0, dark=0.0, rot=0.0):
    p = skia.Path(); p.addCircle(x, y, r)
    shadow(c, p, 0.18 * a * (1 - dark), 3, 5, 6)
    c.drawPath(p, paint(mix(PAPER, (0.97, 0.95, 0.90), dark), a))
    for dx, dy, rr in ((-0.32, -0.18, 0.22), (0.28, 0.22, 0.16), (0.05, -0.45, 0.10), (-0.1, 0.42, 0.12)):
        cc = skia.Path(); cc.addCircle(x + dx * r * math.cos(rot) - dy * r * math.sin(rot), y + dx * r * math.sin(rot) + dy * r * math.cos(rot), rr * r)
        c.drawPath(cc, paint(PAPER_SHADE, a)); c.drawPath(cc, paint(PAPER_EDGE, a, stroke=1.2))
    c.drawPath(p, paint(INK, a, stroke=2.4))


def draw_clock(c, x, y, t, a=1.0, ticking=True):
    face = skia.Path(); face.addCircle(x, y, 30)
    paper_shape(c, face, PAPER, a, 0.2)
    c.drawPath(face, paint(INK, a, stroke=2.4))
    for k in range(12):
        ang = k * math.pi / 6
        c.drawLine(x + 24 * math.sin(ang), y - 24 * math.cos(ang), x + 27 * math.sin(ang), y - 27 * math.cos(ang), paint(INK, a, stroke=1.6))
    sec = math.floor(t * 2) / 2 if ticking else 0.0
    ang = sec * 2 * math.pi / 6
    c.drawLine(x, y, x + 22 * math.sin(ang), y - 22 * math.cos(ang), paint(VERM, a, stroke=2.2))
    c.drawLine(x, y, x, y - 15, paint(INK, a, stroke=3.0))
    c.drawLine(x - 18, y - 34, x - 8, y - 28, paint(INK, a, stroke=3)); c.drawLine(x + 18, y - 34, x + 8, y - 28, paint(INK, a, stroke=3))


def draw_house(c, x, base, h, ink, a):
    w = h * 1.1
    p = skia.Path(); p.moveTo(x - w / 2, base); p.lineTo(x - w / 2, base - h * 0.6); p.lineTo(x, base - h); p.lineTo(x + w / 2, base - h * 0.6)
    p.lineTo(x + w / 2, base); p.close()
    c.drawPath(p, paint(PAPER, a)); c.drawPath(p, paint(ink, a, stroke=2.0))
    c.drawRect(skia.Rect.MakeXYWH(x - w * 0.08, base - h * 0.32, w * 0.16, h * 0.32), paint(ink, a, stroke=1.6))


def draw_tower(c, x, base, h, ink, a, fill=PAPER):
    """generic stepped super-tall tower with a spire."""
    p = skia.Path()
    steps = [(0.0, 0.11), (0.35, 0.085), (0.6, 0.06), (0.78, 0.04), (0.88, 0.022)]
    for i, (y0, hw) in enumerate(steps):
        y1 = steps[i + 1][0] if i + 1 < len(steps) else 0.93
        p.addRect(skia.Rect.MakeLTRB(x - hw * h * 0.5, base - y1 * h, x + hw * h * 0.5, base - y0 * h))
    c.drawPath(p, paint(fill, a)); c.drawPath(p, paint(ink, a, stroke=1.8))
    c.drawLine(x, base - 0.93 * h, x, base - h, paint(ink, a, stroke=2.0))


def draw_buildings(c, x, base, s, ink, a):
    for dx, hh, ww in ((-120, 46, 22), (-90, 30, 24), (-60, 58, 18), (60, 38, 26), (90, 52, 20), (122, 26, 28)):
        r = skia.Rect.MakeXYWH(x + dx * s * 0.08, base - hh * s, ww * s, hh * s)
        c.drawRect(r, paint(PAPER, a)); c.drawRect(r, paint(ink, a, stroke=1.6))


def draw_cloud(c, x, y, s, ink, a):
    p = skia.Path()
    for dx, dy, r in ((-0.5, 0.1, 0.36), (-0.15, -0.12, 0.46), (0.25, -0.02, 0.4), (0.6, 0.12, 0.3)):
        p.addCircle(x + dx * s, y + dy * s, r * s)
    p.setFillType(skia.PathFillType.kWinding)
    c.drawPath(p, paint(PAPER, a))
    c.drawPath(p, paint(ink, a * 0.7, stroke=1.6))


def draw_plane(c, x, y, s, ink, a, dark=0.0):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 0.5 * s, y - 0.06 * s, s, 0.12 * s), 0.06 * s, 0.06 * s))
    c.drawPath(p, paint(mix(PAPER, WHITE, dark), a)); c.drawPath(p, paint(ink, a, stroke=1.6))
    w = skia.Path(); w.moveTo(x - 0.05 * s, y); w.lineTo(x - 0.25 * s, y + 0.32 * s); w.lineTo(x - 0.12 * s, y + 0.32 * s); w.lineTo(x + 0.12 * s, y); w.close()
    c.drawPath(w, paint(mix(PAPER, WHITE, dark), a)); c.drawPath(w, paint(ink, a, stroke=1.4))
    tl = skia.Path(); tl.moveTo(x - 0.42 * s, y - 0.04 * s); tl.lineTo(x - 0.52 * s, y - 0.25 * s); tl.lineTo(x - 0.44 * s, y - 0.25 * s); tl.lineTo(x - 0.3 * s, y - 0.04 * s); tl.close()
    c.drawPath(tl, paint(mix(PAPER, WHITE, dark), a)); c.drawPath(tl, paint(ink, a, stroke=1.4))


def draw_station(c, x, y, s, ink, a):
    """generic space station: truss, modules, four solar wings."""
    c.drawLine(x - 0.6 * s, y, x + 0.6 * s, y, paint(ink, a, stroke=2.0))
    for side in (-1, 1):
        for k in (0.35, 0.55):
            r = skia.Rect.MakeXYWH(x + side * k * s - 0.07 * s, y - 0.32 * s, 0.14 * s, 0.64 * s)
            c.drawRect(r, paint(PAPER_SHADE, a)); c.drawRect(r, paint(ink, a, stroke=1.4))
            c.drawLine(r.left(), y, r.right(), y, paint(ink, a, stroke=1.0))
    m = skia.Rect.MakeXYWH(x - 0.12 * s, y - 0.06 * s, 0.24 * s, 0.12 * s)
    c.drawRect(m, paint(PAPER, a)); c.drawRect(m, paint(ink, a, stroke=1.6))


def draw_earth(c, cx, cy, r, a, ink):
    p = skia.Path(); p.addCircle(cx, cy, r)
    halo = skia.Paint(AntiAlias=True, Color=sk((0.75, 0.85, 1.0), 0.22 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(4.0, r * 0.08)))
    c.drawCircle(cx, cy, r * 1.04, halo)
    c.drawPath(p, paint(hx("#DCE3E2"), a))
    c.save(); c.clipPath(p, doAntiAlias=True)
    for dx, dy, rx, ry in ((-0.35, -0.45, 0.32, 0.18), (0.25, -0.62, 0.22, 0.14), (0.05, -0.15, 0.25, 0.16), (-0.55, 0.1, 0.2, 0.25)):
        c.drawOval(skia.Rect.MakeXYWH(cx + (dx - rx) * r, cy + (dy - ry) * r, 2 * rx * r, 2 * ry * r), paint(PAPER_SHADE, a))
    c.restore()
    c.drawPath(p, paint(ink, a, stroke=2.2))


def label_card(c, txt, sub, x, y, a, dark=0.0, align="l"):
    if a <= 0.01: return
    tw = max(typo.width(txt, "ch_b", 30), typo.width(sub, "pc_m", 20, 2)) + 30
    x0 = x if align == "l" else x - tw
    card(c, x0, y - 40, tw, 74, a, lift=0.2, r=8)
    text(c, txt, x0 + 15, y - 4, "ch_b", 30, INK, a)
    text(c, sub.upper(), x0 + 15, y + 24, "pc_m", 18, INK, a * 0.7, tracking=2)


class HookMixin:
    # -------------------------------------------------------------- shot A/B: desk, folds, bet
    def hook_stack_state(self, t):
        """(layers, fold progress, length, x_left) for the desk stack; centred on SC, pushed to CX before the ascent."""
        layers, length, fold = 1, SHEET0, 0.0
        for tf in FOLD_T:
            u = (t - tf) / FOLD_D
            if u >= 1: layers *= 2; length /= 2
            elif u > 0: fold = u; break
        cx = lerp(SC, CX, smooth((t - (T_ASC - 0.9)) / 0.8))
        if fold > 0:
            return layers, fold, length, cx - length / 2          # fold about the current stack's centre
        # after a fold the half-length stack sits on the left half; it slides back to centre
        last = max([tf for tf in FOLD_T if t >= tf + FOLD_D] or [-1e9])
        sl = smooth((t - last - FOLD_D) / 0.3)
        xl = lerp(cx - length, cx - length / 2, sl) if last > 0 else cx - length / 2
        return layers, 0.0, length, xl

    def desk_zoom(self, t):
        return lerp(Z_DESK, 1.0, smooth((t - (T_ASC - 0.9)) / 0.85))

    def draw_desk_scene(self, ctx, t, a=1.0):
        c = ctx.c
        z = self.desk_zoom(t)
        Zp = lambda x, y: (CX + (x - CX) * z, FLOOR + (y - FLOOR) * z)       # world -> screen
        layers, fold, length, xl = self.hook_stack_state(t)
        H = layers * TH0
        # ---- world layer (zoomed): Pleat, desk, stack
        c.save(); c.translate(CX, FLOOR); c.scale(z, z); c.translate(-CX, -FLOOR)
        px = lerp(640.0, CX - 230.0, smooth((t - (T_ASC - 0.9)) / 0.8))
        conduct = 0.0
        for tf in FOLD_T:
            conduct = max(conduct, math.sin(math.pi * clamp((t - tf + 0.08) / (FOLD_D + 0.1))))
        sx, sy = px + 30, FLOOR - 1.15 * 230
        look_up = smooth((t - C("moon") + 0.4) / 0.5) * (1 - smooth((t - C("thousand")) / 0.5))
        pose = dict(x=px, y=FLOOR, scale=1.15, face=1, seed=0.2,
                    hand_r=(sx + 70 + 40 * conduct, sy + 40 - 170 * conduct), hand_l=(sx - 10, sy + 120),
                    look=(8 * (1 - look_up) + 5 * look_up, 2 - 9 * look_up - 4 * conduct),
                    mouth="o" if conduct > 0.6 else "smile", brow=0.6 * conduct + (0.5 if t > C("thousand") else 0.0))
        if t > T_ASC - 0.9:
            pose.update(hand_r=(px + 120, FLOOR - 250), hand_l=None, look=(6, -9), mouth="o", brow=1.0)
        draw_pleat(c, pose, t, a)
        draw_desk(c, a)
        stack_side(c, xl, DESK_TOP, length, layers, TH0, fold=fold, a=a)
        clk = window(t, C("guess") + 0.25, T_ASC + 0.6, 0.25, 0.3)
        if clk > 0.01: draw_clock(c, 1290, DESK_TOP - 34, t, clk)
        c.restore()
        # ---- screen layer: Moon, stamps, magnifier, dashed question, bet tags, Bit
        mg = smooth((t - (T_ASC - 0.2)) / 0.9)
        mx, my = lerp(1640, CX, mg), lerp(190, 150, mg)
        draw_moon(c, mx, my + 4 * math.sin(t * 1.3), lerp(58, MOON_R, mg), a)
        scx, top_y = Zp(xl + length / 2, DESK_TOP - H)
        for i, (word, n) in enumerate((("two", 2), ("four", 4), ("eight", 8))):
            tw0 = wt("h2", word)
            nxt = wt("h2", ("four", "eight", "eight")[i]) if i < 2 else C("moon")
            vis = window(t, tw0 - 0.02, nxt + 0.05, 0.02, 0.2)
            if vis > 0.01:
                stamp_text(c, str(n), scx, top_y - 120, "ch_b", 130, VERM, t, tw0, vis, shadow_a=0.15)
                eyebrow(c, "layers", scx, top_y - 72, vis * clamp((t - tw0) / 0.3), size=24)
        mag = window(t, C("tenth") - 0.05, C("moon") - 0.3, 0.35, 0.4)
        if mag > 0.01:
            mxx, myy, mr = 1480.0, 470.0, 128.0 * out_back(clamp((t - C("tenth")) / 0.45))
            ex, ey = Zp(xl + length, DESK_TOP - H / 2)
            pencil_path(c, [(ex + 6, ey - 6), (mxx - mr * 0.72, myy + mr * 0.72)], mag, rgb=INK, w=1.8, a=0.6)
            ring = skia.Path(); ring.addCircle(mxx, myy, mr)
            paper_shape(c, ring, PAPER, mag, 0.35)
            c.save(); c.clipPath(ring, doAntiAlias=True)
            bar_h = min(46.0 * layers, 200.0); th = bar_h / layers
            c.drawRect(skia.Rect.MakeXYWH(mxx - mr, myy - bar_h / 2, mr * 1.25, bar_h), paint(PAPER, mag))
            for kk in range(layers + 1):
                yy = myy - bar_h / 2 + kk * th
                c.drawLine(mxx - mr, yy, mxx + mr * 0.25, yy, paint(INK if kk in (0, layers) else PAPER_EDGE, mag, stroke=1.8))
            c.drawLine(mxx + mr * 0.25, myy - bar_h / 2, mxx + mr * 0.25, myy + bar_h / 2, paint(INK, mag, stroke=1.8))
            if layers == 1:
                c.drawLine(mxx + 44, myy - 23, mxx + 44, myy + 23, paint(VERM, mag, stroke=2.2))
                for yy in (myy - 23, myy + 23): c.drawLine(mxx + 36, yy, mxx + 52, yy, paint(VERM, mag, stroke=2.2))
            c.restore()
            c.drawPath(ring, paint(INK, mag, stroke=3.2))
            if layers == 1: text(c, "0.1 mm", mxx, myy + mr + 50, "ch_b", 42, VERM, mag, "c")
        q = window(t, C("moon") - 0.1, T_ASC - 0.4, 0.3, 0.4)
        if q > 0.01:
            p0 = (scx, top_y - 6); p1 = (mx - 44, my + 40)
            u = out_cubic(clamp((t - C("moon") + 0.1) / 0.7))
            dp = paint(INK, q * 0.75, stroke=2.6); dp.setPathEffect(skia.DashPathEffect.Make([14, 11], -t * 30))
            c.drawLine(p0[0], p0[1], lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u), dp)
            la = q * clamp((t - wt("h3", "moon") + 0.1) / 0.3)
            if la > 0.01:
                lx, ly = lerp(p0[0], p1[0], 0.55) + 40, lerp(p0[1], p1[1], 0.55)
                card(c, lx, ly - 40, 250, 70, la, lift=0.3, r=8)
                text(c, "384,400 km", lx + 125, ly + 8, "ch_b", 38, INK, la, "c")
        up = smooth((t - T_ASC + 0.6) / 0.6)
        for word, lab, x, L in (("thousand", "1,000", 330, 300), ("million", "1,000,000", 760, 210)):
            tw0 = C(word)
            if t > tw0 and up < 1:
                tag(c, lab, x, -620 * up, t, tw0, length=L, size=54, key="ch_b", tracking=1.0, a=a, swing_amp=12, h=78)
        bit_in = out_back(clamp((t - C("guess") + 0.15) / 0.45)) * (1 - smooth((t - T_ASC + 0.5) / 0.5))
        if bit_in > 0.01:
            bx = 1700.0; by = FLOOR + (1 - bit_in) * 320
            draw_bit(c, dict(x=bx, y=by, scale=1.3, face=-1, hand_l=(bx - 50, by - 232), hand_r=(bx + 20, by - 236),
                             look=(-3, -3) if t < 16.2 else (0, 0), mouth="smile"), t, a)
            card(c, bx - 80, by - 330, 110, 110, a * bit_in, lift=0.4, r=10)
            text(c, "?", bx - 25, by - 245, "ch_b", 84, VERM, a * bit_in, "c")


    # -------------------------------------------------------------- shot C: the log-zoom ascent
    def draw_ascent(self, ctx, t, c=None):
        c = c or ctx.c
        k = asc_k(t)
        h = 1e-4 * 2 ** k                                   # true stack height (m)
        ppm = min(PPM0, (FLOOR - TOP_Y) / h)
        view_h = FLOOR / ppm
        dk = sky_dark(view_h)
        ink = mix(INK, (0.93, 0.91, 0.86), dk)
        # sky
        if dk > 0.001:
            sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [sk(SKY_TOP, dk), sk(SKY_LOW, dk)], [0, 1])
            c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
            if dk > 0.4:
                import random
                rnd = random.Random(7)
                for _ in range(140):
                    sx, sy, sr = rnd.uniform(0, W), rnd.uniform(0, H * 0.85), rnd.uniform(0.6, 1.8)
                    tw = 0.5 + 0.5 * math.sin(t * rnd.uniform(1, 3) + sx)
                    c.drawCircle(sx, sy, sr, paint(WHITE, (dk - 0.4) / 0.6 * (0.35 + 0.5 * tw)))
        Y = lambda alt: FLOOR - alt * ppm
        # ground / Earth
        re_true = R_E * ppm
        if re_true < 2.0e5:
            re = max(re_true, EARTH_RMIN)
            draw_earth(c, CX, FLOOR + re, re, 1.0, ink)
            if re_true < 900: eyebrow(c, "earth", CX + 150, FLOOR + 44, clamp((900 - re_true) / 400), "l", rgb=ink)
        else:
            c.drawLine(0, FLOOR, W, FLOOR, paint(ink, 0.85, stroke=2.6))
        # milestones (alpha by apparent size)
        def vis(px, lo=6, hi=2600): return clamp((px - lo) / (lo * 2)) * clamp((hi - px) / (hi * 0.5))
        a_desk = vis(1.7 * ppm, 10, 900)
        if a_desk > 0.01:
            s = ppm / PPM0
            c.save(); c.translate(CX, FLOOR); c.scale(s, s); c.translate(-CX, -FLOOR)
            draw_pleat(c, dict(x=CX - 10, y=FLOOR, scale=1.15, face=1, look=(0, -9), mouth="o", brow=1.0), t, a_desk)
            draw_desk(c, a_desk)
            draw_bit(c, dict(x=1250, y=FLOOR, face=-1, look=(-2, -8), mouth="o", hand_l=(1200, 820), hand_r=(1300, 820)), t, a_desk)
            c.restore()
        for dx, hgt in ((-520, 8.0), (430, 7.0), (-760, 9.0)):
            ah = vis(hgt * ppm, 8, 1400)
            if ah > 0.01: draw_house(c, CX + dx * min(1.0, ppm / 30) + dx, FLOOR, hgt * ppm, ink, ah)
        ab = vis(50 * ppm, 10, 1500)
        if ab > 0.01: draw_buildings(c, CX - 300, FLOOR, ppm, ink, ab); draw_buildings(c, CX + 330, FLOOR, ppm * 0.8, ink, ab)
        at = vis(828 * ppm, 12, 2400)
        if at > 0.01:
            draw_tower(c, CX + 160 + 0.0, FLOOR, 828 * ppm, ink, at)
            la = clamp((t - wt("h5", "twenty-three")) / 0.3) * at
            if la > 0.01: label_card(c, "828 m", "tallest building", CX + 190, Y(828) - 10, la)
        for cx_, alt, sz in ((CX - 420, 2500, 900), (CX + 380, 3800, 1200), (CX - 150, 6000, 800), (CX + 600, 1800, 700)):
            ac = vis(sz * ppm, 14, 1600) * (1 - dk)
            if ac > 0.01: draw_cloud(c, cx_, Y(alt), sz * ppm, ink, ac)
        ae = vis(8849 * ppm, 14, 2600)
        if ae > 0.01:
            m = skia.Path(); base = FLOOR; hh = 8849 * ppm; mx = CX - 560
            m.moveTo(mx - hh * 1.4, base); m.lineTo(mx - hh * 0.2, base - hh * 0.92); m.lineTo(mx, base - hh)
            m.lineTo(mx + hh * 0.35, base - hh * 0.7); m.lineTo(mx + hh * 1.5, base); m.close()
            c.drawPath(m, paint(PAPER_SHADE, ae)); c.drawPath(m, paint(ink, ae, stroke=1.8))
        ap = vis(60 * ppm * 40, 10, 2000)
        if ap > 0.01:
            px = CX + 260 + (t - 20.0) * 18
            draw_plane(c, px, Y(11000), max(60 * ppm * 40, 30), ink, ap, dk)
            la = clamp((t - C("f27")) / 0.3) * ap
            if la > 0.01: label_card(c, "11 km", "airliners", px + max(60 * ppm * 40, 30) * 0.6 + 14, Y(11000) - 6, la)
        sy = Y(4.2e5)
        ai = clamp((sy + 60) / 120) * clamp((FLOOR - 40 - sy) / 120) * clamp((2.0e7 - view_h) / 1.0e7)
        if ai > 0.01:
            draw_station(c, CX + 210, sy, max(110 * ppm * 50, 70), ink, ai)
            la = clamp((t - C("f32")) / 0.3) * ai
            if la > 0.01: label_card(c, "420 km", "space station", CX + 300, sy + 70, la)
        # the column
        top = min(FLOOR - h * ppm, FLOOR - 8 * TH0 * max(0.0, 1 - (k - 3) / 7))
        colw = 46.0
        col = rrect(CX - colw / 2, top, colw, FLOOR - top, 3)
        shadow(c, col, 0.2 * (1 - dk), 3, 4, 5)
        c.drawPath(col, paint(mix(PAPER, (1, 0.99, 0.96), dk), 1.0))
        c.drawPath(col, paint(ink, 1.0, stroke=1.8))
        if k < 6:
            n = int(2 ** math.floor(k)); hh = FLOOR - top
            for i in range(1, min(n, 64)):
                c.drawLine(CX - colw / 2 + 2, top + hh * i / n, CX + colw / 2 - 2, top + hh * i / n, paint(PAPER_EDGE, 0.8, stroke=0.8))
        # the Moon: pinned at the top until its true position comes into view
        mb_true = Y(MOON_CONTACT)
        mb = max(mb_true, 150 + MOON_R)
        draw_moon(c, CX, mb - MOON_R, MOON_R, 1.0, dk, rot=t * 0.05)
        if re_true < EARTH_RMIN and dk > 0.5:
            text(c, "SIZES NOT TO SCALE", W - 60, H - 40, "pc_m", 18, ink, 0.55 * (dk - 0.5) * 2, "r", tracking=2)
        # HUD: fold counter and height
        n = int(math.floor(k + 1e-6))
        if t >= C("moonhit"): n = 42
        hud_ink = ink
        eyebrow(c, "folds", 120, 118, 1.0, "l", rgb=hud_ink)
        pop = 1.0 + 0.10 * max(0.0, 1 - (k - math.floor(k)) * 6) if k < 41.5 else 1.0
        c.save(); c.translate(120, 230); c.scale(pop, pop)
        text(c, str(n), 0, 0, "ch_b", 112, VERM, 1.0)
        c.restore()
        eyebrow(c, "height", 120, 290, 1.0, "l", rgb=hud_ink)
        text(c, fmt_height(1e-4 * 2 ** min(n, 42)) if n < 42 else "439,805 km", 120, 342, "ch_b", 44, hud_ink, 1.0)
        return dk

    # -------------------------------------------------------------- the act
    def draw_HOOK(self, ctx, t):
        c = ctx.c
        if t < T_ASC:
            self.draw_desk_scene(ctx, t, 1.0)
            return
        if t < T_FOLDAWAY[0]:
            self.draw_ascent(ctx, t)
            self.hook_overlay_42(ctx, t)
            self.hook_record_inset(ctx, t)
            return
        if t < T_FOLDAWAY[1] + 0.05:
            # fold the space scene away like a closing card, revealing the paper world
            rec = skia.PictureRecorder(); pc = rec.beginRecording(skia.Rect.MakeWH(W, H))
            self.draw_ascent(ctx, T_FOLDAWAY[0], c=pc)
            pic = rec.finishRecordingAsPicture()
            u = clamp((t - T_FOLDAWAY[0]) / (T_FOLDAWAY[1] - T_FOLDAWAY[0]))
            f1 = in_out_cubic(clamp(u / 0.6)); f2 = in_out_cubic(clamp((u - 0.55) / 0.45))
            c.save(); c.translate(0, -H * 1.1 * f2); c.rotate(-6 * f2)
            # left half static
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W / 2, H)); c.drawPicture(pic); c.restore()
            # right half folds over the centre line
            cosv = math.cos(math.pi * f1)
            c.save(); c.translate(W / 2, 0); c.scale(cosv if abs(cosv) > 1e-3 else 1e-3, 1.0); c.translate(-W / 2, 0)
            if cosv > 0:
                c.clipRect(skia.Rect.MakeLTRB(W / 2, 0, W, H)); c.drawPicture(pic)
                c.drawRect(skia.Rect.MakeLTRB(W / 2, 0, W, H), paint(INK, 0.35 * f1))
            else:
                c.drawRect(skia.Rect.MakeLTRB(W / 2, 0, W, H), paint(PAPER_SHADE, 1.0))
                c.drawLine(W / 2, 0, W / 2, H, paint(PAPER_EDGE, 1.0, stroke=3))
            c.restore()
            c.restore()
            self.hook_overlay_42(ctx, t)
            return
        self.hook_equation(ctx, t)

    def hook_overlay_42(self, ctx, t):
        c = ctx.c
        th = C("moonhit")
        if t < th: return
        # 42 stamp beside the contact, then glides to the page centre during the fold-away
        g = smooth((t - T_FOLDAWAY[0]) / (T_FOLDAWAY[1] - T_FOLDAWAY[0]))
        x = lerp(1330, CX, g); y = lerp(560, 600, g); sz = lerp(200, 170, g)
        flash = math.exp(-((t - th) / 0.25) ** 2)
        if flash > 0.02:
            c.drawCircle(CX, TOP_Y, 40 + 120 * (t - th), paint(WHITE, 0.5 * flash, stroke=4))
        stamp_text(c, "42", x, y, "ch_b", sz, VERM, t, th + 0.05, shadow_a=0.25)

    def hook_record_inset(self, ctx, t):
        c = ctx.c
        t0, t1 = C("real") - 0.05, C("arith") + 0.25
        if not (t0 < t < t1 + 0.3): return
        u_in = out_back(clamp((t - t0) / 0.4)); u_out = in_out_cubic(clamp((t - t1) / 0.3))
        sy = max(0.02, 1 - u_out)
        x, y, w_, h_ = 120.0, 640.0, 560.0, 300.0
        c.save(); c.translate(x + w_ / 2, y + h_ / 2); c.scale(u_in, u_in * sy); c.translate(-(x + w_ / 2), -(y + h_ / 2))
        card(c, x, y, w_, h_, 1.0, lift=0.6, r=12)
        if u_out > 0: c.drawRect(skia.Rect.MakeXYWH(x, y, w_, h_), paint(PAPER_SHADE, u_out))
        eyebrow(c, "real record", x + w_ / 2, y + 48, 1.0)
        text(c, "12 folds", x + w_ / 2, y + 120, "ch_b", 58, VERM, 1.0, "c")
        # a long strip folded in a zigzag
        zz = skia.Path(); zz.moveTo(x + 60, y + 230)
        for i in range(12):
            zz.lineTo(x + 60 + (i + 1) * 36, y + (190 if i % 2 == 0 else 230))
        c.drawPath(zz, paint(INK, 1.0, stroke=2.4))
        text(c, "a 1.2 km strip of tissue", x + w_ / 2, y + 276, "pc_m", 22, INK, 0.75, "c")
        c.restore()

    def hook_equation(self, ctx, t):
        c = ctx.c
        t_eq = C("islog")
        # 42 sits at the centre, then slides into the equation's answer slot
        row = getattr(self, "_hrow", None)
        if row is None:
            self._hrow = row = MathRow([
                dict(text="log", key="stx_r", size=96, rgb=INK, t0=wt("h10", "logarithm") - 0.2, style="ink", dur=0.4),
                dict(text="2", key="stx_r", size=56, rgb=TEAL, t0=wt("h10", "logarithm") + 0.1, dy=20, gb=2, style="pop"),
                dict(text="(", key="stx_r", size=96, rgb=INK, t0=wt("h10", "logarithm") + 0.25, gb=6, style="pop"),
                dict(text="Moon", key="ch_i", size=80, rgb=INK, t0=wt("h10", "logarithm") + 0.35, gb=6, style="ink", dur=0.4),
                dict(text="÷", key="stx_r", size=80, rgb=INK, t0=wt("h10", "logarithm") + 0.6, gb=14, style="pop"),
                dict(text="sheet", key="ch_i", size=80, rgb=INK, t0=wt("h10", "logarithm") + 0.7, gb=14, style="ink", dur=0.4),
                dict(text=")", key="stx_r", size=96, rgb=INK, t0=wt("h10", "logarithm") + 0.95, gb=6, style="pop"),
                dict(text="=", key="stx_r", size=96, rgb=INK, t0=t_eq + 0.2, gb=22, style="pop"),
                dict(text="42", key="ch_b", size=104, rgb=VERM, t0=1e9, gb=22, style="pop")], gap=10)
        y_eq = 600.0
        x0 = CX - row.width / 2 + 60
        ans_x = x0 + row.x[-1]
        g = smooth((t - t_eq) / 0.55)
        row.draw(c, x0, y_eq, t, 1.0, align="l")
        stamp_text(c, "42", lerp(CX, ans_x + row.w[-1] / 2, g), lerp(600, y_eq, g), "ch_b", lerp(170, 104, g), VERM, t, 0.0, shadow_a=0.25 * (1 - g))
        if t > C("howmany") - 0.05:
            eyebrow(c, "how many times?", x0 + row.width / 2, y_eq - 170, clamp((t - C("howmany")) / 0.3), size=30)
            pencil_path(c, [(x0 + row.width / 2 - 170, y_eq - 152), (x0 + row.width / 2, y_eq - 146), (x0 + row.width / 2 + 170, y_eq - 152)],
                        clamp((t - wt("h10", "times") + 0.1) / 0.4), w=3.4)
        # Pleat walks in for the promise
        tin = wt("h10", "answers")
        if t > tin:
            u = clamp((t - tin) / 1.6)
            px = lerp(-120, 330, out_cubic(u))
            walking = u < 1
            pose = dict(x=px, y=1000, scale=1.0, face=1, walk=(t * 1.6) if walking else None, look=(4, -4))
            hb = C("head")
            if t > hb: pose.update(hand_r=(px + 40, 1000 - 330), look=(2, -10))
            draw_pleat(c, pose, t, 1.0)
            c.drawLine(80, 1000, 1840, 1000, paint(INK, 0.6, stroke=2.2))
            if t > hb:
                bu = out_back(clamp((t - hb) / 0.4))
                bx, by = px + 150, 1000 - 470
                bub = skia.Path()
                for dx, dy, r in ((-40, 0, 46), (0, -20, 56), (46, 2, 44), (6, 26, 40)):
                    bub.addCircle(bx + dx * bu, by + dy * bu, r * bu)
                bub.setFillType(skia.PathFillType.kWinding)
                paper_shape(c, bub, PAPER, 1.0, 0.3)
                for (dx, dy, r) in ((-60, 80, 9), (-82, 108, 6)):
                    cp = skia.Path(); cp.addCircle(bx + dx, by + dy, r * bu); paper_shape(c, cp, PAPER, 1.0, 0.2)
                text(c, "42", bx + 4, by + 18, "ch_b", 52 * bu, VERM, bu, "c")
        # the three promises (open loops), pulled up out of frame before the pan
        pull = smooth((t - (S("c1") - 0.75)) / 0.5)
        for word, lab, x, L in (("quake", "earthquakes", 1180, 230), ("ears", "your ears", 1440, 300), ("money", "your savings", 1700, 250)):
            if t > C(word):
                tag(c, lab, x, -700 * pull, t, C(word), length=L, size=26)
