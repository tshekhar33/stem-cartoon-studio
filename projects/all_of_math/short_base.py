"""Shared parts of the vertical Shorts cut from the hub film (1080x1920, 30 fps).

A Short is a list of segments of the hub's timeline (hub seconds, measured word times in audio/timing.json). Short time
s maps to hub time through the segments in order, so every value on screen is still a pure function of the hub's word
times, and the audio (tools/make_short_audio.py) cuts the hub's own mix at the same seconds. Each Short stages the hub's
objects natively for 9:16 (not a crop of the 16:9 frame): it calls the hub shot's drawing functions under its own
transforms and redraws the panels for a tall frame.

Shared here: the vertical background, the title band, burned-in word captions (current word in yellow) in a band above
the Shorts UI, a 0.3 s dissolve at each join, and a 0.5 s dissolve from the last frame into the first so the Short loops.
"""
import math
import re

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, CREAM, INK0

VW, VH = 1080.0, 1920.0
CAP_Y = 1440.0                 # caption baseline; the Shorts UI covers the frame below about 1550
JOIN = 0.3                     # dissolve at each join between segments
LOOP = 0.5                     # the last 0.5 s dissolves into the opening frame


class Timeline:
    def __init__(self, segments):
        self.seg = segments
        self.starts = []
        s = 0.0
        for a, b in segments:
            self.starts.append(s)
            s += b - a
        self.duration = s

    def hub(self, s):
        """(hub time, segment index) for Short time s"""
        k = 0
        for i, s0 in enumerate(self.starts):
            if s >= s0:
                k = i
        a, b = self.seg[k]
        return min(b, a + (s - self.starts[k])), k

    def to_short(self, th):
        """Short time of hub time th (the first segment that holds it), or None"""
        for (a, b), s0 in zip(self.seg, self.starts):
            if a <= th <= b:
                return s0 + th - a
        return None


# ---- the background: the hub's (navy, faint map grid, drifting dust), redrawn for a tall frame
_DUST = [((k * 397) % 1080, (k * 811) % 1920, 0.6 + 0.5 * ((k * 7) % 5) / 4) for k in range(26)]


def bg(c, t):
    sh = skia.GradientShader.MakeRadial((VW * 0.5, VH * 0.48), VH * 0.62, [skia.Color4f(*A.NAVY1, 1.0),
                                                                          skia.Color4f(*A.NAVY0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(VW, VH), skia.Paint(Shader=sh))
    off = (t * 6.0) % 80.0
    p = kit.paint(CREAM, 0.035, 1.2)
    for k in range(-1, 16):
        c.drawLine(k * 80 - off, 0, k * 80 - off, VH, p)
    for k in range(-1, 26):
        c.drawLine(0, k * 80 - off * 0.5, VW, k * 80 - off * 0.5, p)
    for k, (x, y, s) in enumerate(_DUST):
        dx = 18 * math.sin(2 * math.pi * t / (12 + k) + k)
        dy = 14 * math.cos(2 * math.pi * t / (15 + k) + 2 * k)
        tw = 0.5 + 0.5 * math.sin(2 * math.pi * t / (3.3 + 0.37 * k) + k)
        c.drawCircle(x + dx, y + dy, 7 * s, kit.paint(YEL, 0.08 * tw, blur=6))
        c.drawCircle(x + dx, y + dy, 1.8 * s, kit.paint(CREAM, 0.35 * tw))
    vg = skia.GradientShader.MakeRadial((VW / 2, VH / 2), VH * 0.62, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.45)])
    c.drawRect(skia.Rect.MakeWH(VW, VH), skia.Paint(Shader=vg))


def rich(ctx, parts, x, y, size, a=1.0, align="c"):
    """one line of mixed text: parts = [(text, rgb, key)]; returns the line's width"""
    ws = [kit.width(s, size, key) for s, _, key in parts]
    tot = sum(ws)
    x0 = x - (tot / 2 if align == "c" else 0.0)
    for (s, rgb, key), w_ in zip(parts, ws):
        kit.text(ctx, s, x0, y, size, rgb, a, "l", key, 0.6 if rgb == YEL else 0.0)
        x0 += w_
    return tot


def title_band(ctx, lines, a=1.0, y0=190.0, size=74.0, gap=88.0):
    """the Short's hook, top of frame: lines of (text, rgb, key) parts; pi in STIX yellow"""
    for k, parts in enumerate(lines):
        rich(ctx, parts, VW / 2, y0 + gap * k, size, a)


def T(s, rgb=WHITE):
    return (s, rgb, "black")


def PI(rgb=YEL):
    return ("π", rgb, "pib")


# ---- captions: the hub's measured words, numbers shown as figures and pi as π
WORD_SHOW = {"pi": "π", "thirty-two": "32", "eight": "8", "four": "4", "six": "6", "ten": "10", "two": "2",
             "nine": "9", "fifteen": "15", "three": "3", "seven": "7", "equals": "="}
PHRASES = [(("six", "over", "pi", "squared"), "6/π²"), (("divided", "by"), "÷"), (("sixty-one", "percent"), "61%")]


def caption_tokens(sid):
    ws = C.s[sid]["words"]
    out, i = [], 0
    while i < len(ws):
        low = [re.sub(r"[^\w\-]", "", w["w"]).lower() for w in ws[i:i + 4]]
        hit = None
        for pat, show in PHRASES:
            if pat == ("divided", "by") and sid != "g7":        # "32 ÷ 8 = 4" only; elsewhere the words read better
                continue
            if tuple(low[:len(pat)]) == pat:
                hit = (pat, show)
                break
        if hit:
            n = len(hit[0])
            tail = re.findall(r"[^\w\-']*$", ws[i + n - 1]["w"])[0]
            out.append((ws[i]["t0"], ws[i + n - 1]["t1"], hit[1] + tail))
            i += n
            continue
        w = ws[i]["w"]
        m = re.match(r"^([\w\-']+)(.*)$", w)
        core, punct = (m.group(1), m.group(2)) if m else (w, "")
        show = WORD_SHOW.get(core.lower())
        if sid == "g7" and core.lower() == "is":
            show = "="
        if show is not None and not (core.lower() == "two" and sid == "p1"):
            w = show + punct
        out.append((ws[i]["t0"], ws[i]["t1"], w))
        i += 1
    return out


def caption_chunks(tl, sids, end_pad=0.7):
    """chunks of up to 5 words (breaking at punctuation and at 22 characters), in Short time"""
    chunks = []
    for sid in sids:
        toks = caption_tokens(sid)
        cur = []
        for i, tok in enumerate(toks):
            cur.append(tok)
            nxt = toks[i + 1][2] if i + 1 < len(toks) else ""
            ends = tok[2][-1] in ",.:?!" or len(cur) == 5 or len(" ".join(x[2] for x in cur) + " " + nxt) > 22
            if ends or i == len(toks) - 1:
                chunks.append(cur)
                cur = []
    out = []
    for i, ch in enumerate(chunks):
        t0 = tl.to_short(ch[0][0])
        t1 = tl.to_short(chunks[i + 1][0][0]) if i + 1 < len(chunks) else tl.duration
        last = tl.to_short(ch[-1][1])
        if t0 is None or last is None:
            continue
        if t1 is None or t1 < t0:
            t1 = last + end_pad
        out.append((t0, min(t1 - 0.1, last + end_pad), [(tl.to_short(a), tl.to_short(b), w) for a, b, w in ch]))
    return out


def captions(ctx, chunks, s):
    for t0, t1, ch in chunks:
        if not (t0 - 0.05 <= s < t1):
            continue
        a = clamp((s - t0 + 0.05) / 0.12) * clamp((t1 - s) / 0.12)
        size = 70.0
        key = "black"
        words = [w for _, _, w in ch]
        widths = [kit.width(w, size, "pib" if w.startswith(("π", "÷", "=")) else key) for w in words]
        gap = 22.0
        tot = sum(widths) + gap * (len(words) - 1)
        x = VW / 2 - tot / 2
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 34, CAP_Y - 74, tot + 68, 104), 22, 22)
        ctx.c.drawRRect(rr, kit.paint(INK0, 0.82 * a))
        for (w0, w1, w), wd in zip(ch, widths):
            on = w0 - 0.03 <= s
            cur = on and s < w1 + 0.08
            rgb = YEL if cur else (WHITE if on else DIM)
            sc = 1.0 + 0.06 * math.sin(math.pi * clamp((s - w0 + 0.03) / 0.18)) if on else 1.0
            c = ctx.c
            c.save(); c.translate(x + wd / 2, CAP_Y - size * 0.3); c.scale(sc, sc)
            c.translate(-(x + wd / 2), -(CAP_Y - size * 0.3))
            kit.text(ctx, w, x, CAP_Y, size, rgb, a, "l", "pib" if w.startswith(("π", "÷", "=")) else key)
            c.restore()
            x += wd + gap


class ShortFilm:
    """subclass and set SEGMENTS, CAPTION_SIDS, TITLE; implement scene(ctx, th, k) for hub time th in segment k"""
    fps = 30
    frame = (1080, 1920)
    SEGMENTS = []
    CAPTION_SIDS = []
    TITLE = []

    def __init__(self, scale=1.0):
        self.scale = scale
        self.tl = Timeline(self.SEGMENTS)
        self.duration = self.tl.duration
        self.chunks = caption_chunks(self.tl, self.CAPTION_SIDS)

    def blur_samples(self, t):
        return [(-1 / 120, 0.25), (0.0, 0.5), (1 / 120, 0.25)]

    def bloom(self, t):
        return (0.34, 0.24)

    def post_params(self, t):
        return dict(grain=0.008, chroma=0.0, vignette=0.6)

    def frame_at(self, ctx, s):
        th, k = self.tl.hub(s)
        u = (s - self.tl.starts[k]) / JOIN
        if k > 0 and u < 1.0:                      # dissolve from the end of the previous segment
            with kit.layer(ctx, 1.0 - smooth(u)):
                self.scene(ctx, self.SEGMENTS[k - 1][1], k - 1)
            with kit.layer(ctx, smooth(u)):
                self.scene(ctx, th, k)
        else:
            self.scene(ctx, th, k)

    def draw(self, ctx, t):
        s = clamp(t, 0.0, self.duration - 1e-3)
        bg(ctx.c, s)
        lp = clamp((s - (self.duration - LOOP)) / LOOP)
        if lp > 0:
            with kit.layer(ctx, 1.0 - smooth(lp)):
                self.frame_at(ctx, s)
            with kit.layer(ctx, smooth(lp)):
                self.frame_at(ctx, 0.0)
        else:
            self.frame_at(ctx, s)
        title_band(ctx, self.TITLE)
        captions(ctx, self.chunks, s)
