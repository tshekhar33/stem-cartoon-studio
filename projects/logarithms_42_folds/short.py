"""Vertical Short (1080x1920, about 45 s) built from the hook of "42 Folds to the Moon".

Native vertical staging, not a crop: the desk and the three folds, the bet, the log-zoom ascent up a tall frame to
the Moon at fold 42, the honest 12-fold record, the paper fold-away and log2(Moon / sheet) = 42, ending on "how
many times?". Burned-in word captions sit in a band above the Shorts UI. The last 0.5 s dissolves back into the
opening desk so the Short loops. Timing is the measured hook narration (audio/timing.json, h1-h10)."""
import math, sys, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import skia
from film_base import C, S, E, wt, fmt_height
from mograph.ease import *          # noqa: F401,F403
from pw import *
from puppet import draw_pleat, draw_bit
from sc_hook import (draw_moon, draw_clock, draw_house, draw_tower, draw_buildings, draw_cloud, draw_plane, draw_station,
                     draw_earth, label_card, asc_k, sky_dark, FOLD_T, FOLD_D, T_ASC, T_FOLDAWAY, R_E, MOON_CONTACT)
import pw as _pw

VW, VH = 1080.0, 1920.0
CX, FLOOR = 540.0, 1250.0
PPM0 = 224.0
DESK_TOP = FLOOR - 0.75 * PPM0
SHEET0, SC, TH0 = 360.0, 600.0, 6.0
TOP_Y, MOON_R, EARTH_RMIN, MOON_PIN = 470.0, 54.0, 70.0, 300.0
Z_DESK = 1.45
SHORT_END = 45.2
LOOP = 0.5                                   # the last 0.5 s dissolves into the opening frame
CAP_Y = 1440.0                               # caption baseline (Shorts UI covers below ~1550)


def desk_v(c, a, x0, x1, top, ink=INK):
    th = 22.0
    card(c, x0, top, x1 - x0, th, a, lift=0.2, r=4)
    for lx in (x0 + 40, x1 - 56):
        paper_shape(c, rrect(lx, top + th, 16, FLOOR - top - th, 3), PAPER, a, 0.0)
    c.drawLine(-40, FLOOR, VW + 40, FLOOR, paint(ink, a * 0.85, stroke=2.6))


def caption_chunks():
    """split h1-h10 into short caption chunks (<= 3 words, breaking at punctuation)."""
    out = []
    for sid in [f"h{k}" for k in range(1, 11)]:
        ws = C.s[sid]["words"]
        cur = []
        for i, w_ in enumerate(ws):
            cur.append(w_)
            nxt = ws[i + 1]["w"] if i + 1 < len(ws) else ""
            ends = w_["w"][-1] in ",.:?!" or len(cur) == 4 or len(" ".join(x["w"] for x in cur) + " " + nxt) > 24
            if ends or i == len(ws) - 1:
                out.append(cur); cur = []
    chunks = []
    for i, ch in enumerate(out):
        t0 = ch[0]["t0"]
        t1 = out[i + 1][0]["t0"] if i + 1 < len(out) else 43.9
        t1 = min(t1, ch[-1]["t1"] + 0.7)
        chunks.append((t0, t1, ch))
    return chunks


class Film:
    fps = 30
    frame = (1080, 1920)

    def __init__(self, scale=1.0):
        self.scale = scale
        self.duration = SHORT_END
        self.chunks = caption_chunks()

    def blur_samples(self, t): return [(0.0, 1.0)]
    def bloom(self, t): return (0.0, 0.0)
    def post_params(self, t): return dict(grain=0.006, chroma=0.0, vignette=0.5)

    # ------------------------------------------------------------------ frame
    def draw(self, ctx, t):
        _pw.REG["list"] = ctx.bounds
        draw_stage(ctx, t, float_=True)
        c = ctx.c
        dx, dy, s = drift(t)
        c.save(); c.translate(VW / 2 + dx * 0.6, VH / 2 + dy * 0.6); c.scale(s, s); c.translate(-VW / 2, -VH / 2)
        self.draw_scene(ctx, c, t)
        c.restore()
        lp = clamp((t - (SHORT_END - LOOP)) / LOOP)
        if lp > 0:                                            # dissolve into the opening frame for a seamless loop
            c.saveLayerAlpha(None, int(255 * smooth(lp)))
            draw_stage(ctx, 0.0, float_=True)
            c.save(); dx, dy, s = drift(0.0); c.translate(VW / 2 + dx * 0.6, VH / 2 + dy * 0.6); c.scale(s, s); c.translate(-VW / 2, -VH / 2)
            self.desk_scene(c, 0.0)
            c.restore()
            c.restore()
        self.captions(c, t)

    def draw_scene(self, ctx, c, t):
        if t < T_ASC:
            self.desk_scene(c, t)
            ti = 1 - smooth((t - (C("f1") - 0.4)) / 0.5)
            if ti > 0.01: tag(c, "can paper reach the Moon?", CX, -400 * (1 - ti), max(t, 0.25), 0.0, length=120, size=40, key="ch_b", tracking=0.5, h=86)
            return
        if t < T_FOLDAWAY[0]:
            self.ascent(c, t); self.overlay_42(c, t); self.record_inset(c, t); return
        if t < T_FOLDAWAY[1] + 0.05:
            rec = skia.PictureRecorder(); pc = rec.beginRecording(skia.Rect.MakeWH(VW, VH))
            self.ascent(pc, T_FOLDAWAY[0])
            pic = rec.finishRecordingAsPicture()
            u = clamp((t - T_FOLDAWAY[0]) / (T_FOLDAWAY[1] - T_FOLDAWAY[0]))
            f1 = in_out_cubic(clamp(u / 0.6)); f2 = in_out_cubic(clamp((u - 0.55) / 0.45))
            c.save(); c.translate(0, -VH * 1.1 * f2); c.rotate(-5 * f2)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, VW / 2, VH)); c.drawPicture(pic); c.restore()
            cosv = math.cos(math.pi * f1)
            c.save(); c.translate(VW / 2, 0); c.scale(cosv if abs(cosv) > 1e-3 else 1e-3, 1.0); c.translate(-VW / 2, 0)
            if cosv > 0:
                c.clipRect(skia.Rect.MakeLTRB(VW / 2, 0, VW, VH)); c.drawPicture(pic)
                c.drawRect(skia.Rect.MakeLTRB(VW / 2, 0, VW, VH), paint(INK, 0.35 * f1))
            else:
                c.drawRect(skia.Rect.MakeLTRB(VW / 2, 0, VW, VH), paint(PAPER_SHADE, 1.0))
                c.drawLine(VW / 2, 0, VW / 2, VH, paint(PAPER_EDGE, 1.0, stroke=3))
            c.restore(); c.restore()
            self.overlay_42(c, t)
            return
        self.equation(c, t)

    # ------------------------------------------------------------------ the desk: one sheet, three folds, the bet
    def stack_state(self, t):
        layers, length, fold = 1, SHEET0, 0.0
        for tf in FOLD_T:
            u = (t - tf) / FOLD_D
            if u >= 1: layers *= 2; length /= 2
            elif u > 0: fold = u; break
        cx = lerp(SC, CX, smooth((t - (T_ASC - 0.9)) / 0.8))
        if fold > 0: return layers, fold, length, cx - length / 2
        last = max([tf for tf in FOLD_T if t >= tf + FOLD_D] or [-1e9])
        sl = smooth((t - last - FOLD_D) / 0.3)
        xl = lerp(cx - length, cx - length / 2, sl) if last > 0 else cx - length / 2
        return layers, 0.0, length, xl

    def desk_scene(self, c, t):
        z = lerp(Z_DESK, 1.0, smooth((t - (T_ASC - 0.9)) / 0.85))
        Zp = lambda x, y: (CX + (x - CX) * z, FLOOR + (y - FLOOR) * z)
        layers, fold, length, xl = self.stack_state(t)
        Hs = layers * TH0
        c.save(); c.translate(CX, FLOOR); c.scale(z, z); c.translate(-CX, -FLOOR)
        px = lerp(285.0, CX - 210.0, smooth((t - (T_ASC - 0.9)) / 0.8))
        conduct = max([math.sin(math.pi * clamp((t - tf + 0.08) / (FOLD_D + 0.1))) for tf in FOLD_T] + [0.0])
        sx, sy = px + 30, FLOOR - 1.15 * 230
        look_up = smooth((t - C("moon") + 0.4) / 0.5) * (1 - smooth((t - C("thousand")) / 0.5))
        pose = dict(x=px, y=FLOOR, scale=1.15, face=1, seed=0.2,
                    hand_r=(sx + 70 + 40 * conduct, sy + 40 - 170 * conduct), hand_l=(sx - 10, sy + 120),
                    look=(8 * (1 - look_up) + 5 * look_up, 2 - 9 * look_up - 4 * conduct),
                    mouth="o" if conduct > 0.6 else "smile", brow=0.6 * conduct + (0.5 if t > C("thousand") else 0.0))
        if t > T_ASC - 0.9: pose.update(hand_r=(px + 120, FLOOR - 250), hand_l=None, look=(6, -9), mouth="o", brow=1.0)
        draw_pleat(c, pose, t, 1.0)
        desk_v(c, 1.0, 280, 920, DESK_TOP)
        stack_side(c, xl, DESK_TOP, length, layers, TH0, fold=fold, a=1.0)
        clk = window(t, C("guess") + 0.25, T_ASC + 0.6, 0.25, 0.3)
        if clk > 0.01: draw_clock(c, 450, DESK_TOP - 34, t, clk)
        c.restore()
        # screen layer
        mg = smooth((t - (T_ASC - 0.2)) / 0.9)
        mx, my = lerp(850, CX, mg), lerp(330, MOON_PIN - MOON_R, mg)
        draw_moon(c, mx, my + 4 * math.sin(t * 1.3), lerp(64, MOON_R, mg), 1.0)
        scx, top_y = Zp(xl + length / 2, DESK_TOP - Hs)
        for i, word in enumerate(("two", "four", "eight")):
            tw0 = wt("h2", word)
            nxt = wt("h2", ("four", "eight", "eight")[i]) if i < 2 else C("moon")
            vis = window(t, tw0 - 0.02, nxt + 0.05, 0.02, 0.2)
            if vis > 0.01:
                stamp_text(c, str(2 ** (i + 1)), scx, top_y - 130, "ch_b", 150, VERM, t, tw0, vis, shadow_a=0.15)
                eyebrow(c, "layers", scx, top_y - 76, vis * clamp((t - tw0) / 0.3), size=26)
        mag = window(t, C("tenth") - 0.05, C("moon") - 0.3, 0.35, 0.4)
        if mag > 0.01:
            mxx, myy, mr = 760.0, 640.0, 150.0 * out_back(clamp((t - C("tenth")) / 0.45))
            ex, ey = Zp(xl + length, DESK_TOP - Hs / 2)
            pencil_path(c, [(ex + 4, ey - 8), (mxx - mr * 0.6, myy + mr * 0.8)], mag, rgb=INK, w=2.0, a=0.6)
            ring = skia.Path(); ring.addCircle(mxx, myy, mr)
            paper_shape(c, ring, PAPER, mag, 0.35)
            c.save(); c.clipPath(ring, doAntiAlias=True)
            bar_h = min(50.0 * layers, 230.0); th = bar_h / layers
            c.drawRect(skia.Rect.MakeXYWH(mxx - mr, myy - bar_h / 2, mr * 1.25, bar_h), paint(SHEET, mag))
            for kk in range(layers + 1):
                yy = myy - bar_h / 2 + kk * th
                c.drawLine(mxx - mr, yy, mxx + mr * 0.25, yy, paint(INK if kk in (0, layers) else PAPER_EDGE, mag, stroke=2.0))
            c.drawLine(mxx + mr * 0.25, myy - bar_h / 2, mxx + mr * 0.25, myy + bar_h / 2, paint(INK, mag, stroke=2.0))
            if layers == 1:
                c.drawLine(mxx + 52, myy - 25, mxx + 52, myy + 25, paint(VERM, mag, stroke=2.6))
                for yy in (myy - 25, myy + 25): c.drawLine(mxx + 42, yy, mxx + 62, yy, paint(VERM, mag, stroke=2.6))
            c.restore()
            c.drawPath(ring, paint(INK, mag, stroke=3.6))
            if layers == 1: text(c, "0.1 mm", mxx, myy + mr + 60, "ch_b", 52, VERM, mag, "c")
        q = window(t, C("moon") - 0.1, T_ASC - 0.4, 0.3, 0.4)
        if q > 0.01:
            p0 = (scx, top_y - 8); p1 = (mx - 30, my + 56)
            u = out_cubic(clamp((t - C("moon") + 0.1) / 0.7))
            dp = paint(INK, q * 0.75, stroke=3.0); dp.setPathEffect(skia.DashPathEffect.Make([16, 12], -t * 30))
            c.drawLine(p0[0], p0[1], lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u), dp)
            la = q * clamp((t - wt("h3", "moon") + 0.1) / 0.3)
            if la > 0.01:
                lx, ly = 470.0, 640.0
                card(c, lx, ly - 46, 290, 80, la, lift=0.3, r=8)
                text(c, "384,400 km", lx + 145, ly + 10, "ch_b", 44, INK, la, "c")
        up = smooth((t - T_ASC + 0.6) / 0.6)
        for word, lab, x, L in (("thousand", "1,000?", 280, 470), ("million", "1,000,000?", 640, 400)):
            if t > C(word) and up < 1:
                tag(c, lab, x, -760 * up, t, C(word), length=L, size=58, key="ch_b", tracking=1.0, swing_amp=12, h=84)
        bit_in = out_back(clamp((t - C("guess") + 0.15) / 0.45)) * (1 - smooth((t - T_ASC + 0.5) / 0.5))
        if bit_in > 0.01:
            bx, by0 = 820.0, Zp(0, DESK_TOP)[1]
            by = by0 + (1 - bit_in) * 400
            draw_bit(c, dict(x=bx, y=by, scale=1.1, face=-1, hand_l=(bx - 44, by - 196), hand_r=(bx + 14, by - 200),
                             mouth="smile", look=(-3, -4)), t, 1.0)
            card(c, bx - 70, by - 300, 100, 100, bit_in, lift=0.4, r=10)
            text(c, "?", bx - 20, by - 222, "ch_b", 80, VERM, bit_in, "c")

    # ------------------------------------------------------------------ the ascent
    def ascent(self, c, t):
        k = asc_k(t)
        h = 1e-4 * 2 ** k
        ppm = min(PPM0, (FLOOR - TOP_Y) / h)
        view_h = FLOOR / ppm
        dk = sky_dark(view_h)
        ink = mix(INK, (0.93, 0.91, 0.86), dk)
        if dk > 0.001:
            sh = skia.GradientShader.MakeLinear([(0, 0), (0, VH)], [sk(SKY_TOP, dk), sk(SKY_LOW, dk)], [0, 1])
            c.drawRect(skia.Rect.MakeLTRB(-60, -60, VW + 60, VH + 60), skia.Paint(Shader=sh))
            if dk > 0.4:
                rnd = random.Random(11)
                for _ in range(170):
                    sx, sy, sr = rnd.uniform(0, VW), rnd.uniform(0, VH * 0.75), rnd.uniform(0.7, 2.0)
                    tw = 0.5 + 0.5 * math.sin(t * rnd.uniform(1, 3) + sx)
                    c.drawCircle(sx, sy, sr, paint(WHITE, (dk - 0.4) / 0.6 * (0.35 + 0.5 * tw)))
        Y = lambda alt: FLOOR - alt * ppm
        re_true = R_E * ppm
        if re_true < 2.0e5:
            re = max(re_true, EARTH_RMIN)
            draw_earth(c, CX, FLOOR + re, re, 1.0, ink)
            if re_true < 900: eyebrow(c, "earth", CX + 110, FLOOR - 30, clamp((900 - re_true) / 400), "l", rgb=ink)
        else:
            c.drawLine(-40, FLOOR, VW + 40, FLOOR, paint(ink, 0.85, stroke=2.6))
        def vis(px, lo=6, hi=2600): return clamp((px - lo) / (lo * 2)) * clamp((hi - px) / (hi * 0.5))
        a_desk = vis(1.7 * ppm, 10, 900)
        if a_desk > 0.01:
            s = ppm / PPM0
            c.save(); c.translate(CX, FLOOR); c.scale(s, s); c.translate(-CX, -FLOOR)
            draw_pleat(c, dict(x=CX - 210, y=FLOOR, scale=1.15, face=1, look=(6, -9), mouth="o", brow=1.0, hand_r=(CX - 90, FLOOR - 250)), t, a_desk)
            desk_v(c, a_desk, 280, 920, DESK_TOP, ink)
            draw_bit(c, dict(x=820, y=DESK_TOP, scale=1.1, face=-1, look=(-2, -8), mouth="o"), t, a_desk)
            c.restore()
        for dx, hgt in ((-330, 8.0), (300, 7.0), (-470, 9.0)):
            ah = vis(hgt * ppm, 8, 1400)
            if ah > 0.01: draw_house(c, CX + dx * min(1.0, ppm / 30) + dx * 0.4, FLOOR, hgt * ppm, ink, ah)
        ab = vis(50 * ppm, 10, 1500)
        if ab > 0.01: draw_buildings(c, CX - 260, FLOOR, ppm, ink, ab); draw_buildings(c, CX + 200, FLOOR, ppm * 0.8, ink, ab)
        at = vis(828 * ppm, 12, 2600)
        if at > 0.01:
            draw_tower(c, CX + 150, FLOOR, 828 * ppm, ink, at)
            la = clamp((t - wt("h5", "twenty-three")) / 0.3) * at
            if la > 0.01: label_card(c, "828 m", "tallest building", CX + 172, Y(828) - 10, la)
        for cx_, alt, sz in ((CX - 300, 2500, 900), (CX + 260, 3800, 1200), (CX - 120, 6000, 800), (CX + 360, 1800, 700)):
            ac = vis(sz * ppm, 14, 1600) * (1 - dk)
            if ac > 0.01: draw_cloud(c, cx_, Y(alt), sz * ppm, ink, ac)
        ae = vis(8849 * ppm, 14, 2600)
        if ae > 0.01:
            m = skia.Path(); base = FLOOR; hh = 8849 * ppm; mx = CX - 330
            m.moveTo(mx - hh * 1.2, base); m.lineTo(mx - hh * 0.2, base - hh * 0.92); m.lineTo(mx, base - hh)
            m.lineTo(mx + hh * 0.35, base - hh * 0.7); m.lineTo(mx + hh * 1.3, base); m.close()
            c.drawPath(m, paint(PAPER_SHADE, ae)); c.drawPath(m, paint(ink, ae, stroke=1.8))
        ap = vis(60 * ppm * 40, 10, 2000)
        if ap > 0.01:
            px = CX - 140 - (t - 20.0) * 14
            draw_plane(c, px, Y(11000), max(60 * ppm * 40, 30), ink, ap, dk)
            la = clamp((t - C("f27")) / 0.3) * ap
            if la > 0.01: label_card(c, "11 km", "airliners", px - max(60 * ppm * 40, 30) * 0.6 - 14, Y(11000) - 6, la, align="r")
        sy = Y(4.2e5)
        ai = clamp((sy + 60) / 120) * clamp((FLOOR - 40 - sy) / 120) * clamp((2.0e7 - view_h) / 1.0e7)
        if ai > 0.01:
            draw_station(c, CX + 190, sy, max(110 * ppm * 50, 80), ink, ai)
            la = clamp((t - C("f32")) / 0.3) * ai
            if la > 0.01: label_card(c, "420 km", "space station", CX - 60, sy + 90, la, align="r")
        top = min(FLOOR - h * ppm, FLOOR - 8 * TH0 * max(0.0, 1 - (k - 3) / 7))
        colw = 54.0
        col = rrect(CX - colw / 2, top, colw, FLOOR - top, 3)
        shadow(c, col, 0.2 * (1 - dk), 3, 4, 5)
        c.drawPath(col, paint(mix(SHEET, (1, 0.99, 0.96), dk), 1.0))
        c.drawPath(col, paint(ink, 1.0, stroke=2.0))
        if k < 6:
            n = int(2 ** math.floor(k)); hh = FLOOR - top
            for i in range(1, min(n, 64)):
                c.drawLine(CX - colw / 2 + 2, top + hh * i / n, CX + colw / 2 - 2, top + hh * i / n, paint(PAPER_EDGE, 0.8, stroke=0.8))
        mb = max(Y(MOON_CONTACT), MOON_PIN)
        draw_moon(c, CX, mb - MOON_R, MOON_R, 1.0, dk, rot=t * 0.05)
        if re_true < EARTH_RMIN and dk > 0.5:
            text(c, "SIZES NOT TO SCALE", VW - 70, 230, "pc_m", 20, ink, 0.55 * (dk - 0.5) * 2, "r", tracking=2)
        n = int(math.floor(k + 1e-6))
        if t >= C("moonhit"): n = 42
        eyebrow(c, "folds", 70, 250, 1.0, "l", size=26, rgb=ink)
        pop = 1.0 + 0.10 * max(0.0, 1 - (k - math.floor(k)) * 6) if k < 41.5 else 1.0
        c.save(); c.translate(70, 380); c.scale(pop, pop)
        text(c, str(n), 0, 0, "ch_b", 130, VERM, 1.0)
        c.restore()
        eyebrow(c, "height", 70, 446, 1.0, "l", size=26, rgb=ink)
        text(c, fmt_height(1e-4 * 2 ** min(n, 42)) if n < 42 else "439,805 km", 70, 506, "ch_b", 52, ink, 1.0)

    def overlay_42(self, c, t):
        th = C("moonhit")
        if t < th: return
        g = smooth((t - T_FOLDAWAY[0]) / (T_FOLDAWAY[1] - T_FOLDAWAY[0]))
        x = lerp(790, CX, g); y = lerp(820, 940, g); sz = lerp(230, 210, g)
        flash = math.exp(-((t - th) / 0.25) ** 2)
        if flash > 0.02:
            c.drawCircle(CX, TOP_Y, 40 + 130 * (t - th), paint(WHITE, 0.5 * flash, stroke=4))
        stamp_text(c, "42", x, y, "ch_b", sz, VERM, t, th + 0.05, shadow_a=0.25)

    def record_inset(self, c, t):
        t0, t1 = C("real") - 0.05, C("arith") + 0.25
        if not (t0 < t < t1 + 0.3): return
        u_in = out_back(clamp((t - t0) / 0.4)); u_out = in_out_cubic(clamp((t - t1) / 0.3))
        sy = max(0.02, 1 - u_out)
        x, y, w_, h_ = 110.0, 920.0, 640.0, 300.0
        c.save(); c.translate(x + w_ / 2, y + h_ / 2); c.scale(u_in, u_in * sy); c.translate(-(x + w_ / 2), -(y + h_ / 2))
        card(c, x, y, w_, h_, 1.0, lift=0.6, r=14)
        if u_out > 0: c.drawRect(skia.Rect.MakeXYWH(x, y, w_, h_), paint(PAPER_SHADE, u_out))
        eyebrow(c, "real record", x + w_ / 2, y + 52, 1.0, size=24)
        text(c, "12 folds", x + w_ / 2, y + 130, "ch_b", 66, VERM, 1.0, "c")
        zz = skia.Path(); zz.moveTo(x + 80, y + 236)
        for i in range(12):
            zz.lineTo(x + 80 + (i + 1) * 40, y + (196 if i % 2 == 0 else 236))
        c.drawPath(zz, paint(INK, 1.0, stroke=2.6))
        text(c, "a 1.2 km strip of tissue", x + w_ / 2, y + 280, "pc_m", 24, INK, 0.75, "c")
        c.restore()

    # ------------------------------------------------------------------ the equation and the question
    def equation(self, c, t):
        t_eq = C("islog")
        row = getattr(self, "_row", None)
        if row is None:
            tl = wt("h10", "logarithm")
            self._row = row = MathRow([
                dict(text="log", key="stx_r", size=100, rgb=INK, t0=tl - 0.2, style="ink", dur=0.4),
                dict(text="2", key="stx_r", size=60, rgb=TEAL, t0=tl + 0.1, dy=22, gb=2, style="pop"),
                dict(text="(", key="stx_r", size=100, rgb=INK, t0=tl + 0.25, gb=6, style="pop"),
                dict(text="Moon", key="ch_i", size=86, rgb=INK, t0=tl + 0.35, gb=6, style="ink", dur=0.4),
                dict(text="÷", key="stx_r", size=86, rgb=INK, t0=tl + 0.6, gb=14, style="pop"),
                dict(text="sheet", key="ch_i", size=86, rgb=INK, t0=tl + 0.7, gb=14, style="ink", dur=0.4),
                dict(text=")", key="stx_r", size=100, rgb=INK, t0=tl + 0.95, gb=6, style="pop")], gap=10)
        y1, y2 = 760.0, 1010.0
        row.draw(c, CX, y1, t, 1.0, align="c")
        g = smooth((t - t_eq) / 0.55)
        text(c, "=", CX - 120, y2, "stx_r", 130, INK, clamp((t - t_eq - 0.15) / 0.2), "c")
        stamp_text(c, "42", lerp(CX, CX + 80, g), lerp(940, y2 + 12, g), "ch_b", 210, VERM, t, 0.0, shadow_a=0.25)
        if t > C("howmany") - 0.05:
            ya = 560.0
            eyebrow(c, "how many times?", CX, ya, clamp((t - C("howmany")) / 0.3), size=40, rgb=VERM)
            pencil_path(c, [(CX - 230, ya + 24), (CX, ya + 32), (CX + 230, ya + 24)], clamp((t - wt("h10", "times") + 0.1) / 0.4), w=4)
        tin = wt("h10", "answers")
        c.drawLine(-40, FLOOR, VW + 40, FLOOR, paint(INK, 0.6, stroke=2.4))
        if t > tin:
            u = clamp((t - tin) / 1.6)
            px = lerp(-140, 175, out_cubic(u))
            walking = u < 1
            pose = dict(x=px, y=FLOOR, scale=1.05, face=1, walk=(t * 1.6) if walking else None, look=(6, -10), seed=0.4)
            if t > C("howmany") - 0.1: pose.update(hand_r=(px + 30, FLOOR - 350), look=(4, -12), brow=1.0, mouth="o")
            draw_pleat(c, pose, t, 1.0)
            if t > C("howmany"):
                draw_bit(c, dict(x=830, y=FLOOR, scale=1.15, face=-1, look=(-4, -10), mouth="o",
                                 hand_l=(780, FLOOR - 170), hand_r=(880, FLOOR - 170)), t, clamp((t - C("howmany")) / 0.3))

    # ------------------------------------------------------------------ burned-in captions (current word in vermilion)
    def captions(self, c, t):
        for t0, t1, ch in self.chunks:
            if not (t0 - 0.05 <= t < t1): continue
            a = clamp((t - t0 + 0.05) / 0.12) * clamp((t1 - t) / 0.12)
            size = 74
            words = [w_["w"] for w_ in ch]
            widths = [typo.width(s_, "pc_sb", size) for s_ in words]
            gap = 22.0
            tot = sum(widths) + gap * (len(words) - 1)
            x = CX - tot / 2
            card(c, x - 34, CAP_Y - 74, tot + 68, 104, a * 0.92, lift=0.35, r=18, fill=SHEET)
            for (w_, s_, wd) in zip(ch, words, widths):
                on = w_["t0"] - 0.03 <= t
                cur = on and t < w_["t1"] + 0.08
                rgb = VERM if cur else (INK if on else dim(INK, 0.45))
                sc = 1.0 + 0.06 * math.sin(math.pi * clamp((t - w_["t0"] + 0.03) / 0.18)) if on else 1.0
                c.save(); c.translate(x + wd / 2, CAP_Y - size * 0.3); c.scale(sc, sc); c.translate(-(x + wd / 2), -(CAP_Y - size * 0.3))
                text(c, s_, x, CAP_Y, "pc_sb", size, rgb, a)
                c.restore()
                x += wd + gap
