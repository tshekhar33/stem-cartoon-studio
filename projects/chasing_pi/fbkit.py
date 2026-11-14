"""Shared look for the Facebook series (Chasing Pi): full-bleed paper, no flat margins.

Facebook limits reels that look bordered, and a plain cream margin reads as a border (tools/border_check.py fails the
older house masters on the top, bottom and right bands). Every frame here has graph paper to the edges and a soft
vertical tone, drawn as vectors (no image files, so it does not depend on the Pillow version).
Text and key numbers still stay inside the UI-safe area; decorative objects may run off the frame.
"""
from manim import *
import numpy as np
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parents[2] / 'src'))
from characters.delta import DeltaCharacter  # noqa: E402

INK = '#16243A'; TEAL = '#18A6A6'; YELLOW = '#F4C542'; CORAL = '#EF6A67'; GOLD = '#D9A21B'; BG = '#F7F3E8'
PAPER_TOP, PAPER_BOTTOM = '#EFE9DA', '#F7F3E8'
GRID_MINOR, GRID_MAJOR = '#C9D3DC', '#AEBBC7'


def paper(w=9., h=16.):
    """Graph paper filling the whole frame: minor lines every 0.5, major every 2, over a soft top-to-bottom tone."""
    g = VGroup()
    sheet = Rectangle(width=w + .2, height=h + .2, stroke_width=0).set_fill([PAPER_TOP, PAPER_BOTTOM, PAPER_TOP], 1)
    sheet.set_sheen_direction(DOWN)
    g.add(sheet)
    for v in np.arange(-h / 2, h / 2 + .01, .5):
        major = abs(v / 2 - round(v / 2)) < 1e-6
        g.add(Line([-w / 2 - .1, v, 0], [w / 2 + .1, v, 0], color=GRID_MAJOR if major else GRID_MINOR, stroke_width=3 if major else 1.6))
    for u in np.arange(-4.5, 4.51, .5):
        major = abs(u / 2 - round(u / 2)) < 1e-6
        g.add(Line([u, -h / 2 - .1, 0], [u, h / 2 + .1, 0], color=GRID_MAJOR if major else GRID_MINOR, stroke_width=3 if major else 1.6))
    return g


# ---------------------------------------------------------------- shared helpers for every episode
import json, os, re
CX, HY = -.405, 5.1                        # headline centre (house)
CAP_X, CAP_Y, CAP_W = .35, -3.0, 5.4       # captions: right of Delta, above the bottom UI zone
TEXT_ONLY = os.environ.get('FB_TEXT_ONLY') == '1'   # proof pass for the text safe-zone check: hide bleed objects


def load_audio(here):
    tl = json.loads((here / 'audio' / 'timeline.json').read_text()); wt = json.loads((here / 'audio' / 'word_times.json').read_text())
    return tl, wt, {l['id']: l for l in tl['lines']}


def make_w(wt):
    def w(lid, word, nth=1):
        """Start time of the nth word in line lid matching `word`; exact matches win over prefix matches."""
        clean = [(wd.lower().strip(".,?!:'…"), t) for wd, t in wt[lid]]
        hits = [t for wd, t in clean if wd == word.lower()] or [t for wd, t in clean if wd.startswith(word.lower())]
        if len(hits) < nth: raise KeyError((lid, word, nth))
        return hits[nth - 1]
    return w


def unit(v): return v / np.linalg.norm(v)          # (manim exports a module named unit; this shadows it)
def tex(s, size=72, color=INK): return MathTex(s, font_size=size, color=color)
def head(s, size=100, color=INK): return MathTex(r'\text{' + s + '}', font_size=size, color=color)
HEAD_TOP = 6.05                            # headline top cap: stays clear of the top 10% (y > 6.4) even while swap() lifts it .3
def fit(m, wd=7.0, y=HY):
    if m.width > wd: m.scale_to_fit_width(wd)
    if m.height > 2 * (HEAD_TOP - y): m.scale_to_fit_height(2 * (HEAD_TOP - y))
    return m.move_to([CX, y, 0])
def two(a, b, ca=INK, cb=CORAL, sa=104, sb=116):
    l1 = a if isinstance(a, Mobject) else head(a, sa, ca); l2 = b if isinstance(b, Mobject) else head(b, sb, cb)
    return fit(VGroup(l1, l2).arrange(DOWN, buff=.1))
def swap(old, new, mode='shift'):
    if mode == 'scale' and new.width * 1.35 > 6.9: mode = 'shift'
    kw = dict(shift=UP * .3) if mode == 'shift' else dict(scale=1.35)
    return Succession(FadeOut(old, shift=UP * .3, run_time=.14), FadeIn(new, run_time=.22, **kw))


def bleed(m):
    """Decorative object allowed to run off the frame; hidden in the text-only safe-zone proof."""
    if TEXT_ONLY: m.set_opacity(0)
    return m


def series_tag(n, total=7):
    t = Text(f'CHASING π  ·  {n}/{total}', font='Inter', weight=BOLD, font_size=22, color=INK)
    box = RoundedRectangle(corner_radius=.16, width=t.width + .45, height=t.height + .28, stroke_width=0).set_fill(YELLOW, .9)
    return VGroup(box, t).move_to([3.15 - (t.width + .45) / 2, -3.72, 0])     # bottom-right, under the captions


# ---------------------------------------------------------------- burned-in captions from exact word times
NUM = {'three': '3', 'one': '1', 'two': '2', 'four': '4', 'six': '6', 'seven': '7', 'ninety': '90'}


def caption_tokens(wt, ids):
    """[(text, t)] for the given lines, with spoken numbers turned into numerals and 'pi' into π."""
    out = []
    for lid in ids:
        ws = [(w, t) for w, t in wt[lid]]; i = 0
        while i < len(ws):
            w, t = ws[i]; low = w.lower().strip(".,?!…"); tail = w[len(w.rstrip('.,?!…')):]
            nxt = [x[0].lower().strip('.,?!…') for x in ws[i + 1:i + 4]]
            if low == 'three' and nxt[:3] == ['point', 'one', 'four']:
                last = ws[i + 3][0]; out.append(('3.14' + last[len(last.rstrip('.,?!…')):], t)); i += 4; continue
            if low == 'pi': out.append(('π' + tail, t)); i += 1; continue
            prev = out[-1][0].lower() if out else ''
            if low in NUM and (nxt[:1] and nxt[0] in ('diameters', 'metre', 'metres', 'sides', 'times') or prev in ('than', 'exactly', 'part', 'is')):
                out.append((NUM[low] + tail, t)); i += 1; continue
            out.append((w, t)); i += 1
    return out


def caption_chunks(wt, line_by_id, ids, max_words=3):
    """[(t0, t1, text)]: up to max_words per chunk, breaking at punctuation; shown until the next chunk or line end."""
    chunks = []
    for lid in ids:
        toks = caption_tokens(wt, [lid]); cur = []
        for w, t in toks:
            cur.append((w, t))
            if len(cur) == max_words or re.search(r'[.,?!…]$', w):
                chunks.append([cur[0][1], None, ' '.join(x[0] for x in cur), lid]); cur = []
        if cur: chunks.append([cur[0][1], None, ' '.join(x[0] for x in cur), lid])
    merged = []
    for c in chunks:                                   # a lone last word ('it?') joins the chunk before it
        if merged and len(c[2].split()) == 1 and merged[-1][3] == c[3] and not re.search(r'[.,?!…]$', merged[-1][2]) \
                and len(merged[-1][2].split()) <= 3:
            merged[-1][2] += ' ' + c[2]
        else: merged.append(c)
    chunks = merged
    for i, c in enumerate(chunks):
        end_line = line_by_id[c[3]]['end'] + .25
        c[1] = min(chunks[i + 1][0], end_line) if i + 1 < len(chunks) else end_line
    return [(a, b, s) for a, b, s, _ in chunks]


def caption_mob(s):
    s = s.replace('...', '…')
    t = Text(s, font='Inter', weight=BOLD, font_size=46, color=INK, t2c={'3.14': CORAL, 'π': CORAL})
    if t.width > CAP_W - .5: t.scale_to_fit_width(CAP_W - .5)
    box = RoundedRectangle(corner_radius=.2, width=t.width + .5, height=t.height + .34, stroke_width=0).set_fill('#FFFDF7', .93)
    return VGroup(box, t).move_to([CAP_X, CAP_Y, 0])


def captions(scene, chunks):
    """An always-updating caption: the chunk for the current time pops in (0.12 s), hidden between lines."""
    mobs = [caption_mob(s) for _, _, s in chunks]; empty = VGroup()
    def f():
        t = scene.renderer.time
        for (a, b, _), m in zip(chunks, mobs):
            if a <= t < b:
                k = min(1, (t - a) / .12); return m.copy().scale(1.12 - .12 * k).set_opacity(.35 + .65 * k)
        return empty.copy()
    return always_redraw(f)


# ---------------------------------------------------------------- phrase-level caption numerals (episodes 2+)
def apply_phrases(tokens, phrases):
    """Merge spoken phrases into display tokens, e.g. ('sixty degrees', '60°'); keeps the last word's punctuation."""
    if not phrases: return tokens
    plist = sorted(((p.lower().split(), d) for p, d in phrases), key=lambda x: -len(x[0]))
    out, i = [], 0
    while i < len(tokens):
        for words, disp in plist:
            n = len(words); seg = tokens[i:i + n]
            if len(seg) == n and [s[0].lower().strip('.,?!…') for s in seg] == words:
                last = seg[-1][0]; core = last.rstrip('.,?!…'); tail = last[len(core):]
                if '.' in core and tail.startswith('.'): tail = tail[1:]          # abbreviation: 'B.C.,' -> '212 BC,'
                if seg[0][0][:1].isupper() and disp[:1].islower(): disp = disp[0].upper() + disp[1:]   # keep a sentence's capital
                out.append((disp + tail, seg[0][1])); i += n; break
        else:
            out.append(tokens[i]); i += 1
    return out


_caption_tokens_base = caption_tokens


def caption_tokens(wt, ids, phrases=()):
    """Episode phrases first (so 'three point one four zero eight' beats the generic 3.14 rule), then the generic rules."""
    out = []
    for lid in ids:
        long_ = [p for p in phrases if len(p[0].split()) >= 3]; short = [p for p in phrases if len(p[0].split()) < 3]
        merged = apply_phrases(apply_phrases([(w_, t) for w_, t in wt[lid]], long_), short)   # long numbers first
        out += _caption_tokens_base({lid: merged}, [lid])
    return out


def caption_chunks(wt, line_by_id, ids, max_words=3, phrases=()):
    """[(t0, t1, text)]: up to max_words per chunk, breaking at punctuation; shown until the next chunk or line end."""
    chunks = []
    for lid in ids:
        toks = caption_tokens(wt, [lid], phrases); cur = []
        for w_, t in toks:
            cur.append((w_, t))
            if len(cur) == max_words or re.search(r'[.,?!…]$', w_):
                chunks.append([cur[0][1], None, ' '.join(x[0] for x in cur), lid]); cur = []
        if cur: chunks.append([cur[0][1], None, ' '.join(x[0] for x in cur), lid])
    merged = []
    for c in chunks:
        if merged and len(c[2].split()) == 1 and merged[-1][3] == c[3] and not re.search(r'[.,?!…]$', merged[-1][2]) \
                and len(merged[-1][2].split()) <= 3:
            merged[-1][2] += ' ' + c[2]
        else: merged.append(c)
    for i, c in enumerate(merged):
        end_line = line_by_id[c[3]]['end'] + .25
        c[1] = min(merged[i + 1][0], end_line) if i + 1 < len(merged) else end_line
    return [(a, b, s) for a, b, s, _ in merged]


def write_srt(here, phrases=()):
    """captions.srt: one cue per spoken line, with the same numerals as the burned-in captions."""
    tl, wt, _ = load_audio(here)
    def ts(t):
        ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"
    out = []
    for i, l in enumerate(tl['lines']):
        text = ' '.join(w_ for w_, _ in caption_tokens(wt, [l['id']], phrases)).replace('...', '…')
        end = min(l['end'] + .25, tl['lines'][i + 1]['start']) if i + 1 < len(tl['lines']) else l['end'] + .6
        out.append(f"{i+1}\n{ts(l['start'])} --> {ts(end)}\n{text}\n")
    (here / 'captions.srt').write_text('\n'.join(out)); return len(out)


# ---------------------------------------------------------------- rolling circle and diameter bars (from Ep 1)
def roller(xt, x0, r, gy, kind='wheel', paint=CORAL):
    """A circle rolling right along y = gy from centre x0; the rim's paint is laid on the ground as it turns."""
    def f():
        if TEXT_ONLY: return VGroup()
        x = xt.get_value(); c = np.array([x, gy + r, 0]); turn = (x - x0) / r; g = VGroup()
        g.add(Circle(radius=r, color=INK, stroke_width=9).set_fill(BG, 1).move_to(c))
        left = TAU - turn
        if left > 1e-3:
            g.add(Arc(radius=r, start_angle=-PI / 2, angle=-left, arc_center=c, color=paint, stroke_width=12 if r < .8 else 15).rotate(-turn, about_point=c))
        for k in range(6):
            a = -turn + k * TAU / 6; g.add(Line(c, c + r * .93 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=5))
        g.add(Dot(c, radius=.08, color=INK))
        if x - x0 > 1e-3: g.add(Line([x0, gy, 0], [x, gy, 0], color=paint, stroke_width=12 if r < .8 else 15))
        return g
    return always_redraw(f)


# ---------------------------------------------------------------- base scene for every episode
class FBScene(Scene):
    EP = 1
    PHRASES = ()
    TAIL = .9                                    # end-card hold after the last word

    def setup_fb(self, here):
        self.drift = []
        self.always_update_mobjects = True       # captions and redraws must update during waits too
        self.here = here
        self.TL, self.WT, self.LINE = load_audio(here); self.w = make_w(self.WT); self.TOTAL = self.TL['duration'] + self.TAIL
        self.add(paper())
        self.floor = Line([-4.0, -3.72, 0], [-2.75, -3.72, 0], color=INK, stroke_width=16)
        d = DeltaCharacter().scale(.95); d.move_to([-3.35, 0, 0]); d.shift(UP * (-3.72 + .1 - d.get_bottom()[1])); self.delta = d
        eyes_h = [e.height for e in d.eyes]
        def blink(m):
            t = self.renderer.time % 3.3
            for e, h in zip(m, eyes_h): e.stretch_to_fit_height(h * (.15 if 3.14 < t < 3.26 else 1.))
        d.eyes.add_updater(blink)
        self.add(self.floor, d)
        self.caps = captions(self, caption_chunks(self.WT, self.LINE, [l['id'] for l in self.TL['lines'] if l['id'] != 'h1'], phrases=self.PHRASES))
        self.tag = series_tag(self.EP)

    def start_captions(self):
        self.add(self.caps, self.tag)

    def front(self, *extra):
        self.bring_to_front(*extra, self.caps, self.tag)

    def gesture(self, kind='up'):
        d = self.delta
        if kind == 'surprised':
            self.play(d.arm_to(d.get_top() + UP * .5 + RIGHT * .35), d.surprised(), run_time=.3); self.play(d.arm_rest(), run_time=.3)
        else:
            self.play(d.arm_to(d.get_top() + UP * .7 + RIGHT * .3), d.smile(), run_time=.3); self.play(d.arm_rest(), run_time=.3)

    def countdown(self, t0, pos=(1.2, 2.6, 0)):
        for k, n in enumerate(('3', '2', '1')):
            self.at(t0 + .02 + k)
            num = tex(n, 230, CORAL).move_to(pos)
            self.play(FadeIn(num, scale=1.6), run_time=.25); self.play(FadeOut(num, scale=.6), run_time=.6)

    def next_card(self, n):
        ct_ = Text(f'PART {n}  ·  TOMORROW', font='Inter', weight=BOLD, font_size=34, color='#FFFDF7')
        card = VGroup(RoundedRectangle(corner_radius=.25, width=ct_.width + .7, height=ct_.height + .45, stroke_width=0).set_fill(CORAL, 1), ct_)
        card.move_to([CX, -1.6, 0]); card[1].move_to(card[0]); return card

    def finish(self):
        self.wait(max(.1, self.TOTAL - self.t))
        (self.here / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.3, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))


# ---------------------------------------------------------------- solids, side-on with ellipses (Episodes 6-7; Ep 5 keeps its own copy)
SQ = .24                                     # ellipse squash: vertical semi-axis / radius
WATER = '#5CC6C4'


def ell(cx, y, r, **kw): return Ellipse(width=2 * r, height=2 * r * SQ, **kw).move_to([cx, y, 0])


def can_mob(cx, yb, r, h, color=INK, sw=8):
    back = DashedVMobject(Arc(radius=1, start_angle=0, angle=PI, color=color, stroke_width=sw * .5).stretch(r, 0).stretch(r * SQ, 1)
                          .move_to([cx, yb + r * SQ / 2, 0]), num_dashes=14)
    front = Arc(radius=1, start_angle=PI, angle=PI, color=color, stroke_width=sw).stretch(r, 0).stretch(r * SQ, 1).move_to([cx, yb - r * SQ / 2, 0])
    return VGroup(back, front, Line([cx - r, yb, 0], [cx - r, yb + h, 0], color=color, stroke_width=sw),
                  Line([cx + r, yb, 0], [cx + r, yb + h, 0], color=color, stroke_width=sw), ell(cx, yb + h, r, color=color, stroke_width=sw))


def cone_mob(cx, yb, r, h, color=CORAL, sw=8, fill=.25):
    return VGroup(Polygon([cx - r, yb, 0], [cx + r, yb, 0], [cx, yb + h, 0], stroke_width=0).set_fill(color, fill),
                  ell(cx, yb, r, color=color, stroke_width=sw).set_fill(color, fill * .6),
                  Line([cx - r, yb, 0], [cx, yb + h, 0], color=color, stroke_width=sw), Line([cx + r, yb, 0], [cx, yb + h, 0], color=color, stroke_width=sw))


def ball_mob(cx, cy, r, color=GOLD):
    return VGroup(Circle(radius=r, color='#B9861A', stroke_width=7).set_fill(color, .55).move_to([cx, cy, 0]),
                  Arc(radius=1, start_angle=PI, angle=PI, color='#B9861A', stroke_width=4).stretch(r, 0).stretch(r * SQ, 1).move_to([cx, cy - r * SQ / 2, 0]),
                  Circle(radius=r * .18, stroke_width=0).set_fill('#FFF6D8', .8).move_to([cx - r * .38, cy + r * .42, 0]))


def can_water(level, cx, yb, r, h):
    if level < .005: return VGroup()
    y = yb + level * h
    return VGroup(ell(cx, yb, r, stroke_width=0).set_fill(WATER, .55), Rectangle(width=2 * r, height=y - yb, stroke_width=0).set_fill(WATER, .55).move_to([cx, (yb + y) / 2, 0]),
                  ell(cx, y, r, color=TEAL, stroke_width=4).set_fill('#9ADCDA', .9))
