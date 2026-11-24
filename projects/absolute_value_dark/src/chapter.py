"""Narration-locked chapter base: every cue is an absolute voiceover time.

Frames are counted as integers on the 30 fps master clock, so each chapter
renders exactly round(END*30) - round(START*30) frames (proof and master
share one temporal model; resolution is the only difference).
"""
import sys

from manim import *

from theme import *
from timeline import w as _w, WORDS, AUDIO_DURATION
from components import PhaseRipples


def gap(phrase, after=0.0):
    """Frame-quantised boundary in the silence before the spoken phrase."""
    t = _w(phrase, after)
    prev = max(x["e"] for x in WORDS if x["e"] <= t + 1e-6)
    return round((prev + t) / 2 * FPS) / FPS


TAIL = 12.0   # end-screen tail after the last word (YouTube end screens need 5-20 s)
FILM_END = round((AUDIO_DURATION + TAIL) * FPS) / FPS

_CUTS = [0.0, gap("Negative one lands"), gap("No, wait."), gap("And this V is hiding"),
         gap("But so far we've"), gap("And here's something beautiful"), gap("But remember something"),
         gap("And all of this began"), FILM_END]
_NAMES = ["S01Hook", "S02Fold", "S03Graph", "S04Shift", "S05Steps", "S06Circle", "S07Triangle",
          "S08Ruler"]
BOUNDS = {n: (a, b) for n, a, b in zip(_NAMES, _CUTS, _CUTS[1:])}

# Frame changes (start time, run time, from, to). The scenes play them; the ripples follow the
# zero through them on the same clock.
MOVES = [
    (_w("This simple line"), 1.2, LINE, GRAPH),
    (_w("Suppose I give you"), 1.0, GRAPH, SHIFT),
    (_w("What happens when we can move"), 1.2, SHIFT, GRID),
    (_w("And here's something beautiful"), 1.2, GRID, PLANE),
    (_w("But remember something"), 1.0, PLANE, TRI),
    (_w("And all of this began"), 1.2, TRI, LINE),
]


def zero_at(t):
    """Screen position of the zero on screen at film time t."""
    c = LINE.o
    for t0, rt, a, b in MOVES:
        if t < t0:
            break
        c = a.o + (b.o - a.o) * smooth(min(1.0, (t - t0) / rt))
    return c


def _flatten(anims):
    out = []
    for a in anims:
        out.append(a)
        if hasattr(a, "animations"):
            out.extend(_flatten(a.animations))
    return out


SFX_KEEP = ("bell", "chime", "whoosh")


class Chapter(Scene):
    START = 0.0
    END = 0.0

    def setup(self):
        self.START, self.END = BOUNDS[type(self).__name__]
        self.camera.background_color = BG
        self.f = round(self.START * FPS)
        self.f_end = round(self.END * FPS)
        # dark-style test: no ambient layer. The frame rests between narration beats ("build then
        # rest", style_study/STYLE_GUIDE.md 2.5).
        self.bg = VGroup()
        self.overruns = []
        self._clock_started = False

    def update_to_time(self, t):
        # Manim restarts every play at t = 0 with last_t = 0, so the first frame of each play hands
        # dt = 0 to updaters and every dt-driven clock (the ripples, Delta's hops) would lose one
        # frame per play. That frame really is 1/FPS after the previous one; only the chapter's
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

    def sfx(self, t, kind, gain=0.0):
        """Log a sound effect at absolute film time t; tools/assemble_preview.py mixes it in.
        Dark-style test: only reveals (bells, chimes) and big moves (whoosh) make a sound."""
        if not kind.startswith(SFX_KEEP):
            return
        print(f"SFX-CUE {round(t * FPS) / FPS:.4f} {kind} {gain:.1f}", file=sys.stderr)

    def go(self, t, *anims, rt=0.5, sfx=None, gain=0.0, **kw):
        """Start `anims` at absolute narration time t, lasting rt seconds (with an optional sound)."""
        self.at(t)
        if sfx:
            self.sfx(self.now, sfx, gain)
        n = max(1, round(rt * FPS))
        self.play(*anims, run_time=n / FPS - 1e-4, **kw)
        self.f += n
        # FadeOut resets its mobject after removal; purge every family member so
        # a retired object can never reappear through another parent.
        for a in _flatten(anims):
            if isinstance(a, FadeOut):
                self.remove(*a.mobject.get_family())

    def snap(self, t, *mobs_add, remove=(), sfx=None, gain=0.0):
        """Instant state change at time t (used for atomic swaps)."""
        self.at(t)
        if sfx:
            self.sfx(self.now, sfx, gain)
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
