"""Narration-locked chapter base (from projects/one_operator): every cue is an absolute
voiceover time, frames are integers on the 30 fps clock, so each chapter renders exactly
round(END*30) - round(START*30) frames."""
import sys

from manim import *

from timeline import w as _w, WORDS, AUDIO_DURATION

FPS = 30
BG = "#08080B"


def gap(phrase, after=0.0):
    t = _w(phrase, after)
    prev = max(x["e"] for x in WORDS if x["e"] <= t + 1e-6)
    return round((prev + t) / 2 * FPS) / FPS


TAIL = 8.0
FILM_END = round((AUDIO_DURATION + TAIL) * FPS) / FPS
LAST_WORD = WORDS[-1]["e"]

_CUTS = [0.0, gap("In ordinary calculus"), gap("So here's the question"), gap("In smooth calculus"),
         gap("So let's build the staircase"), gap("And that's no coincidence"), gap("Most math videos"),
         gap("Here's why that solves"), gap("Now look back at our"), gap("What about the second"),
         gap("Put these staircases"), gap("Copy the stair you stand"), gap("Copy three stairs back"), FILM_END]
NAMES = ["S01Hook", "S02Area", "S03Graphics", "S04SuperE", "S05Doubling", "S06Limit", "S07Fibonacci", "S08Climb",
         "S09SumOne", "S10SumTwo", "S11Golden", "S12Narayana", "S13Family"]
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
        n = target - self.f
        if n < -1:
            print(f"CUE-OVERRUN {type(self).__name__} cue={t:.2f} late_by={-n / FPS:.2f}s", file=sys.stderr)
        if n > 0:
            self.wait(n / FPS - 1e-4, frozen_frame=False)
            self.f = target

    def sfx(self, t, kind, gain=0.0):
        print(f"SFX-CUE {round(t * FPS) / FPS:.4f} {kind} {gain:.1f}", file=sys.stderr)

    def go(self, t, *anims, rt=0.5, sfx=None, gain=0.0, **kw):
        self.at(t)
        if sfx:
            self.sfx(self.now, sfx, gain)
        n = max(1, round(rt * FPS))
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
        print(f"CHAPTER-FRAMES {type(self).__name__} {self.f - round(self.START * FPS)} "
              f"expected {self.f_end - round(self.START * FPS)}", file=sys.stderr)
