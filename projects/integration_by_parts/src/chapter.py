"""Narration-locked chapter base: every cue is an absolute voiceover time.

Frames are counted as integers on the 30 fps master clock, so each chapter
renders exactly round(END*30) - round(START*30) frames (proof and master
share one temporal model; resolution is the only difference).
"""
import sys

from manim import *

from theme import *
from timeline import w as _w, paragraph_bounds, AUDIO_DURATION
from components import GrowingFrames

_PB = paragraph_bounds()


def cut(p):
    """Frame-quantised boundary in the silence before paragraph p."""
    mid = (_PB[p - 1][1] + _PB[p][0]) / 2
    return round(mid * FPS) / FPS


TAIL = 12.0   # end-screen tail after the last word (YouTube end screens need 5-20 s)
FILM_END = round((AUDIO_DURATION + TAIL) * FPS) / FPS

BOUNDS = {
    "S01Hook": (0.0, cut(3)),
    "S02Promise": (cut(3), cut(4)),
    "S03Grow": (cut(4), cut(5)),
    "S04Sum": (cut(5), cut(6)),
    "S05Formula": (cut(6), cut(7)),
    "S06Picture": (cut(7), cut(9)),
    "S07Log": (cut(9), cut(10)),
    "S08Mirror": (cut(10), cut(12)),
    "S09Trade": (cut(12), cut(14)),
    "S10Table": (cut(14), cut(15)),
    "S11Loop": (cut(15), cut(17)),
    "S12Next": (cut(17), FILM_END),
}


def _flatten(anims):
    out = []
    for a in anims:
        out.append(a)
        if hasattr(a, "animations"):
            out.extend(_flatten(a.animations))
    return out


class Chapter(Scene):
    START = 0.0
    END = 0.0

    def setup(self):
        self.START, self.END = BOUNDS[type(self).__name__]
        self.camera.background_color = BG
        self.f = round(self.START * FPS)
        self.f_end = round(self.END * FPS)
        self.bg = GrowingFrames(self.START)
        self.add(self.bg)
        self.overruns = []
        self._clock_started = False

    def update_to_time(self, t):
        # Manim restarts every play at t = 0 with last_t = 0, so the first frame of each play hands
        # dt = 0 to updaters and every dt-driven clock (background frames, Delta's walk) would lose
        # one frame per play. That frame really is 1/FPS after the previous one; only the chapter's
        # very first frame has dt = 0.
        if t == 0 and self._clock_started:
            self.last_t = -1 / FPS
        self._clock_started = True
        super().update_to_time(t)

    # ---- clock -----------------------------------------------------------
    @property
    def now(self):
        return self.f / FPS

    def w(self, phrase, after=None, end=False):
        return _w(phrase, self.START - 0.3 if after is None else after, end)

    def at(self, t):
        target = round(t * FPS)
        n = target - self.f
        if n < -1:
            self.overruns.append((t, -n / FPS))
            print(f"CUE-OVERRUN {type(self).__name__} cue={t:.2f} late_by={-n / FPS:.2f}s",
                  file=sys.stderr)
        if n > 0:
            self.wait(n / FPS - 1e-4, frozen_frame=False)
            self.f = target

    def go(self, t, *anims, rt=0.5, **kw):
        """Start `anims` at absolute narration time t, lasting rt seconds."""
        self.at(t)
        n = max(1, round(rt * FPS))
        self.play(*anims, run_time=n / FPS - 1e-4, **kw)
        self.f += n
        # FadeOut resets its mobject after removal; purge every family member so
        # a retired object can never reappear through another parent.
        for a in _flatten(anims):
            if isinstance(a, FadeOut):
                self.remove(*a.mobject.get_family())

    def snap(self, t, *mobs_add, remove=()):
        """Instant state change at time t (used for atomic swaps)."""
        self.at(t)
        if remove:
            self.remove(*remove)
        if mobs_add:
            self.add(*mobs_add)

    def finish(self):
        if self.f > self.f_end:
            print(f"CHAPTER-OVERRUN {type(self).__name__} by {(self.f - self.f_end) / FPS:.2f}s",
                  file=sys.stderr)
        self.at(self.END)
        print(f"CHAPTER-FRAMES {type(self).__name__} {self.f - round(self.START * FPS)} "
              f"expected {self.f_end - round(self.START * FPS)}", file=sys.stderr)
