"""Narration-locked chapter base: every cue is an absolute narration time.

Frames are counted as integers on the 30 fps master clock, so each chapter renders exactly
round(END*30) - round(START*30) frames (proof and master share one temporal model; resolution is
the only difference).

The soundtrack is the live video's own voice-and-music track (analysis/transcript_v1.txt) with
one edit: the sign-off "Neutron and Numbers. Making the complex simple." is cut out. The film
keeps the track's timeline up to VOICE_CUT, then the music resumes from MUSIC_RESUME (after the
sign-off) with a short crossfade and carries the end-screen tail to the track's own fade.
"""
import sys

from manim import *

from theme import *
from timeline import w as _w, AUDIO_DURATION

VOICE_CUT = 212.79        # in the gap after "...its constant back." (212.58) and before "Neutron" (213.00)
MUSIC_RESUME = 216.98     # after "...complex simple." (216.91)
XFADE = 0.40
FILM_END = round((VOICE_CUT + (AUDIO_DURATION - MUSIC_RESUME) - XFADE) * FPS) / FPS


def q(t):
    return round(t * FPS) / FPS


# chapter cuts sit in the gaps between sentences (analysis/word_timings_v1.json)
CUTS = [14.49, 31.99, 41.88, 54.16, 77.74, 99.62, 118.71, 143.40, 155.94, 175.80, 192.41]
NAMES = ["S01Rule", "S02Except", "S03Exists", "S04PinDown", "S05Squash", "S06Doublings",
         "S07AnyFactor", "S08FindE", "S09PlusC", "S10Slide", "S11Constant", "S12Gap"]
_E = [0.0] + [q(c) for c in CUTS] + [FILM_END]
BOUNDS = {n: (_E[i], _E[i + 1]) for i, n in enumerate(NAMES)}


class Rings(VGroup):
    """Faint wavefronts leaving the area under the curve. Driven by absolute time, so consecutive
    chapter renders join without a jump."""

    def __init__(self, t0, center=None, r0=1.2, r1=7.5, n=4, period=16.0, peak=0.55, **kw):
        super().__init__(**kw)
        self.t = t0
        self.center_pt = PLOT.p(1.5, 0.35) if center is None else np.array(center)
        self.r0, self.r1, self.n, self.period, self.peak = r0, r1, n, period, peak
        self.rings = VGroup(*[Circle(radius=1, stroke_color=FAINT, stroke_width=2.4).move_to(self.center_pt)
                              for _ in range(n)])
        self.add(self.rings)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        for i, ring in enumerate(self.rings):
            ph = (self.t / self.period + i / self.n) % 1.0
            r = self.r0 + (self.r1 - self.r0) * ph
            ring.set(width=2 * r).move_to(self.center_pt)
            ring.set_stroke(opacity=self.peak * np.sin(np.pi * ph) ** 1.5)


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
        self.bg = Rings(self.START)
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

    def sfx(self, t, kind, gain=0.0):
        """Log a sound effect at absolute film time t; tools/assemble_preview.py mixes it in."""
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
