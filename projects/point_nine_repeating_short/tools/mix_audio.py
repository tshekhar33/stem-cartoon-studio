"""Mix narration with locally synthesized, scene-timed sound effects.

Reads audio/narration.wav and audio/sfx_events.json (written by the scene render),
writes audio/sfx.wav and audio/mix_premaster.wav (48 kHz stereo). Loudness
normalisation is done by ffmpeg in the mux step (see README).
No external samples or music are used.
"""
import json
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
AUDIO = HERE.parent / "audio"
SR = 48000
rng = np.random.default_rng(7)


def env(n, attack, decay):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-t / decay)


def tick():
    n = int(.04 * SR); t = np.arange(n) / SR
    s = .6 * np.sin(2 * np.pi * 2600 * t) + .4 * rng.standard_normal(n) * np.exp(-t / .003)
    return .16 * s * env(n, .0005, .012)


def pop():
    n = int(.09 * SR); t = np.arange(n) / SR
    f = 520 + 520 * t / t[-1]
    return .22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03)


def stamp():
    n = int(.28 * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t / .12) + 52
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .09)
    click = rng.standard_normal(n) * np.exp(-t / .006)
    return .55 * body + .12 * click


def whoosh():
    n = int(.6 * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    # one-pole low-pass with a sweeping cutoff
    y = np.zeros(n); a = 0.
    for i in range(n):
        c = .02 + .25 * np.sin(np.pi * t[i] / t[-1]) ** 2
        a += c * (x[i] - a); y[i] = a
    return .35 * y * np.sin(np.pi * t / t[-1]) ** 2


def chime():
    n = int(1.1 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 880 * t) + .5 * np.sin(2 * np.pi * 1318.5 * t) + .2 * np.sin(2 * np.pi * 1760 * t)
    return .1 * s * env(n, .004, .35)


BANK = {"tick": tick, "pop": pop, "stamp": stamp, "whoosh": whoosh, "chime": chime}


def main():
    voice, vsr = sf.read(AUDIO / "narration.wav")
    if vsr != SR:
        idx = np.arange(int(len(voice) * SR / vsr)) * vsr / SR
        voice = np.interp(idx, np.arange(len(voice)), voice)
    ev = json.loads((AUDIO / "sfx_events.json").read_text())
    total = max(len(voice) / SR, ev["end"]) + .2
    sfx = np.zeros(int(total * SR))
    for t, kind in ev["events"]:
        clip = BANK[kind]()
        i = int(t * SR)
        j = min(len(sfx), i + len(clip))
        sfx[i:j] += clip[: j - i]
    v = np.zeros_like(sfx); v[: len(voice)] = voice
    # gentle duck: SFX sit ~6 dB lower while the voice is active
    act = np.convolve(np.abs(v) > .02, np.ones(int(.08 * SR)) / int(.08 * SR), mode="same")
    duck = 1 - .5 * np.clip(act * 4, 0, 1)
    mix = v + sfx * duck
    mix /= max(1., np.max(np.abs(mix)) / .95)
    sf.write(AUDIO / "sfx.wav", sfx, SR)
    sf.write(AUDIO / "mix_premaster.wav", np.stack([mix, mix], 1), SR)
    print(json.dumps({"seconds": round(len(mix) / SR, 3), "events": len(ev["events"])}))


if __name__ == "__main__":
    main()
