"""Narration-locked chapter base (from projects/stair_calculus): every cue is an absolute
voiceover time, frames are integers on the 30 fps clock, so each chapter renders exactly
round(END*30) - round(START*30) frames."""
import json
import sys
from pathlib import Path

from manim import *

from timeline import w as _w, WORDS, AUDIO_DURATION

FPS = 30
SOFT = 1.6
SOFT_MARGIN = 0.35
BG = "#08080B"
DEBUG = bool(__import__("os").environ.get("RP_DEBUG"))
CUE_DIR = Path(__file__).resolve().parent.parent / "analysis" / "cues"


def gap(phrase, after=0.0):
    t = _w(phrase, after)
    prev = max(x["e"] for x in WORDS if x["e"] <= t + 1e-6)
    return round((prev + t) / 2 * FPS) / FPS


TAIL = 12.0
FILM_END = round((AUDIO_DURATION + TAIL) * FPS) / FPS
LAST_WORD = WORDS[-1]["e"]

_CUTS = [0.0, gap("Prime numbers look"), gap("Then, Riemann sharpened"), gap("So what is a zero?"),
         gap("But 12 trillion"), gap("Keep every zero"), gap("And it isn't the only"), gap("So, how do you"),
         gap("So does anyone"), gap("The Clay Institute"), FILM_END]
NAMES = ["S01Hook", "S02Primes", "S03Waves", "S04Zero", "S05OffLine", "S06Ceiling", "S07Lanes", "S08Lean",
         "S09Order", "S10Prize"]
BOUNDS = {n: (a, b) for n, a, b in zip(NAMES, _CUTS, _CUTS[1:])}


def _flatten(anims):
    out = []
    for a in anims:
        out.append(a)
        if hasattr(a, "animations"):
            out.extend(_flatten(a.animations))
    return out


class Chapter(Scene):
    def setup(self):
        self.START, self.END = BOUNDS[type(self).__name__]
        self.camera.background_color = BG
        self.f = round(self.START * FPS)
        self.f_end = round(self.END * FPS)
        self._clock_started = False
        self._cues = []
        f = CUE_DIR / f"{type(self).__name__}.json"
        # cue times seen on the last render: soft() never stretches a move past the next one
        self._known = sorted(json.loads(f.read_text())) if f.exists() else []

    def update_to_time(self, t):
        if t == 0 and self._clock_started:
            self.last_t = -1 / FPS
        self._clock_started = True
        super().update_to_time(t)

    @property
    def now(self):
        return self.f / FPS

    def w(self, phrase, after=None, end=False):
        return _w(phrase, self.START - 0.3 if after is None else after, end)

    def at(self, t):
        target = round(t * FPS)
        self._cues.append(target / FPS)
        n = target - self.f
        if n < -1:
            print(f"CUE-OVERRUN {type(self).__name__} cue={t:.2f} late_by={-n / FPS:.2f}s", file=sys.stderr)
        if n > 0:
            self.wait(n / FPS - 1e-4, frozen_frame=False)
            self.f = target

    def sfx(self, t, kind, gain=0.0):
        print(f"SFX-CUE {round(t * FPS) / FPS:.4f} {kind} {gain:.1f}", file=sys.stderr)

    def soft(self, rt, kw):
        """Paced v2 (owner 2026-12-07: animations felt abrupt): stretch a short move by up to SOFT when the voice
        leaves room, ending at least SOFT_MARGIN before the next spoken word after its original end. Moves that set
        their own rate_func (trackers timed to a word span, Nu's rig tweens) keep their length."""
        if "rate_func" in kw or rt > 1.0:
            return rt
        t0 = self.now
        nxt = next((x["s"] for x in WORDS if x["s"] > t0 + rt - 1e-3), self.END)
        cue = next((c for c in self._known if c > t0 + 1e-3), self.END)
        cap = min(nxt - SOFT_MARGIN - t0, cue - t0, self.END - 0.75 - t0)
        return max(rt, min(rt * SOFT, cap))

    def go(self, t, *anims, rt=0.5, sfx=None, gain=0.0, hard=False, **kw):
        self.at(t)
        if sfx:
            self.sfx(self.now, sfx, gain)
        if not hard:
            rt = self.soft(rt, kw)
        n = max(1, round(rt * FPS))
        if DEBUG:
            print(f"GO {type(self).__name__} t={t:.2f} now={self.now:.2f} rt={rt:.2f} end={self.now + n / FPS:.2f}",
                  file=sys.stderr)
        self.play(*anims, run_time=n / FPS - 1e-4, **kw)
        self.f += n
        for a in _flatten(anims):
            if isinstance(a, FadeOut):
                self.remove(*a.mobject.get_family())

    def snap(self, t, *mobs_add, remove=(), sfx=None, gain=0.0):
        self.at(t)
        if sfx:
            self.sfx(self.now, sfx, gain)
        if remove:
            self.remove(*remove)
        if mobs_add:
            self.add(*mobs_add)

    def finish(self):
        if self.f > self.f_end:
            print(f"CHAPTER-OVERRUN {type(self).__name__} by {(self.f - self.f_end) / FPS:.2f}s", file=sys.stderr)
        self.at(self.END)
        CUE_DIR.mkdir(exist_ok=True)
        (CUE_DIR / f"{type(self).__name__}.json").write_text(json.dumps(sorted(set(self._cues))))
        print(f"CHAPTER-FRAMES {type(self).__name__} {self.f - round(self.START * FPS)} "
              f"expected {self.f_end - round(self.START * FPS)}", file=sys.stderr)
