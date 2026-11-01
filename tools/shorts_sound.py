"""Shorts sound, v2 (owner review 2026-10-24: "sound effects are too hectic and loud").

Replaces the per-project Shorts mix (about 30 hits on a 100 BPM kick-and-hat bed) with:
- A curated cue sheet, audio/sfx_cues.json. It holds only the sounds a moment needs: a cut, a lock-in, a guess, an
  answer, the payoff. Aim for about one cue per 4 s or fewer.
- A small palette of soft, synthesized sounds (no samples), each sent through a stereo room reverb, sitting 14-20 dB
  under the voice.
- A calm pad bed (no drums): slow chords, low-passed out of the voice's range, ducked under speech and lifted a little
  in pauses.

Usage: python tools/shorts_sound.py projects/<short>            writes <short>/audio/mix_premaster.wav
       python tools/shorts_sound.py --palette out.wav            writes every sound once, 1.5 s apart (for review)

Cue sheet: {"cues": [[time_s, kind, gain], ...]}. The kinds are swish, tock, tick, chime and reveal. Gain 1.0 is the
house level; keep it at 1.0 or below.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
rng = np.random.default_rng(7)
T = lambda d: np.arange(int(d * SR)) / SR
db = lambda x: 10 ** (x / 20)


def band(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'bandpass', fs=SR, output='sos'), x)


def lowp(x, f, order=2):
    return sosfilt(butter(order, f, 'lowpass', fs=SR, output='sos'), x)


def highp(x, f, order=2):
    return sosfilt(butter(order, f, 'highpass', fs=SR, output='sos'), x)


def norm_peak(x, peak_db):
    m = np.abs(x).max()
    return x if m == 0 else x / m * db(peak_db)


# ---------------- the palette (peak levels in dBFS before the final loudness normalisation) ----------------
def swish():
    """Air moving past: band-passed noise that sweeps up, eased in and out (cuts, a big turn)."""
    d = .5; t = T(d); n = rng.standard_normal(len(t))
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2 * (1 - .35 * t / d)
    lo = band(n, 350, 1400); hi = band(n, 1400, 4200)
    mix = (1 - t / d) * lo + (t / d) * hi                    # the body rises from low to high
    return norm_peak(lowp(mix * env, 5000), -24)


def tock():
    """A soft wooden lock-in click: a short pitched body with a damped transient (something lands or closes)."""
    d = .18; t = T(d)
    body = np.sin(2 * np.pi * 720 * t) * np.exp(-t / .035) + .35 * np.sin(2 * np.pi * 1450 * t) * np.exp(-t / .018)
    click = lowp(rng.standard_normal(len(t)), 3500) * np.exp(-t / .003) * .4
    att = np.minimum(t / .0015, 1)
    return norm_peak((body + click) * att, -22)


def tick():
    """A quiet clock tick (the guess pause)."""
    d = .08; t = T(d)
    s = np.sin(2 * np.pi * 1900 * t) * np.exp(-t / .009) + .5 * lowp(rng.standard_normal(len(t)), 5000) * np.exp(-t / .002)
    return norm_peak(s * np.minimum(t / .001, 1), -28)


def chime():
    """A small glass bell (an answer appears): inharmonic partials with staggered decays."""
    d = 1.6; t = T(d); f = 1046.5
    parts = ((1., 1., .55), (2.0, .35, .30), (2.76, .22, .22), (5.4, .07, .10))
    s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / dec) for r, a, dec in parts)
    return norm_peak(s * np.minimum(t / .004, 1), -21)


def reveal():
    """The payoff bloom: a soft major chord with a slow attack and a long tail (once per Short)."""
    d = 2.6; t = T(d)
    notes = (523.25, 659.25, 783.99, 1046.5)                # C5 E5 G5 C6
    s = sum((1 / (k + 1)) * (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t + .4)) for k, f in enumerate(notes))
    env = np.minimum(t / .09, 1) * np.exp(-t / .9)
    shimmer = band(rng.standard_normal(len(t)), 3000, 7000) * np.minimum(t / .2, 1) * np.exp(-t / .5) * .05
    return norm_peak(s * env + shimmer, -19)


PALETTE = dict(swish=swish, tock=tock, tick=tick, chime=chime, reveal=reveal)


def room(x, rt60=1.1, wet=.22, pre=.015):
    """A small stereo room: decaying noise impulse responses (decorrelated L/R), damped highs, a short pre-delay."""
    n = int(rt60 * SR); t = np.arange(n) / SR; tau = rt60 / 6.9
    out = []
    for seed in (1, 2):
        ir = np.random.default_rng(seed).standard_normal(n) * np.exp(-t / tau)
        ir = lowp(ir, 4500); ir = np.concatenate([np.zeros(int(pre * SR)), ir]); ir /= np.sqrt((ir ** 2).sum())
        out.append(fftconvolve(x, ir)[:len(x)])
    return np.stack([(1 - wet) * x + wet * out[0], (1 - wet) * x + wet * out[1]], 1)


def pad(dur):
    """A calm bed: four slow chords (8 s each), soft detuned sines, low-passed under 1.6 kHz; no drums."""
    t = T(dur); out = np.zeros((len(t), 2))
    chords = [(220.0, 261.63, 329.63, 392.0), (174.61, 220.0, 261.63, 329.63),
              (196.0, 246.94, 293.66, 392.0), (164.81, 207.65, 246.94, 329.63)]   # Am7  Fmaj7  G  E7sus-ish
    seg = 8.0
    for i in range(int(dur / seg) + 1):
        a = int(i * seg * SR); n = min(int((seg + 2) * SR), len(t) - a)
        if n <= 0: break
        tt = np.arange(n) / SR
        env = np.minimum(tt / 1.5, 1) * np.clip((seg + 2 - tt) / 2.0, 0, 1)
        for ch, det in ((0, -1.5), (1, 1.5)):
            s = sum(np.sin(2 * np.pi * (f + det * f / 440) * tt) + .15 * np.sin(2 * np.pi * 2 * f * tt) for f in chords[i % 4])
            out[a:a + n, ch] += s * env
    out = np.stack([lowp(out[:, c], 1600) for c in (0, 1)], 1)
    return out / np.abs(out).max() * db(-30)


def mix(project):
    A = Path(project) / 'audio'
    v, vsr = sf.read(A / 'narration.wav')
    if v.ndim > 1: v = v.mean(1)
    if vsr != SR: v = np.interp(np.arange(int(len(v) * SR / vsr)) * vsr / SR, np.arange(len(v)), v)
    sheet = json.loads((A / 'sfx_cues.json').read_text()); cues = sheet['cues']
    if 'voice_rms_db' in sheet:          # optional: level the voice by RMS (for a take with one stray peak); the final
        nz = v[np.abs(v) > 1e-4]          # peak guard below scales the whole mix, so voice/cue/pad ratios are kept
        v = v / np.sqrt(np.mean(nz ** 2)) * db(sheet['voice_rms_db'])
    else:
        v = v / np.abs(v).max() * db(-3)
    ev = json.loads((A / 'sfx_events.json').read_text()) if (A / 'sfx_events.json').exists() else {}
    dur = max(len(v) / SR, ev.get('end', 0)) + .3; N = int(dur * SR)
    fx = np.zeros(N)
    for t0, kind, gain in cues:
        s = PALETTE[kind]() * gain; i = int(t0 * SR); j = min(N, i + len(s)); fx[i:j] += s[:j - i]
    fx = room(fx)
    vv = np.zeros(N); vv[:len(v)] = v
    act = np.convolve(np.abs(vv) > .02, np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
    act = np.clip(act * 3, 0, 1)
    bed = pad(dur)[:N] * (db(-9) + (1 - db(-9)) * (1 - act))[:, None]           # 9 dB under speech
    fade = np.minimum(1, np.minimum(np.arange(N) / (.6 * SR), (N - np.arange(N)) / (1.0 * SR)))[:, None]
    out = vv[:, None] + fx + bed * fade
    out /= max(1, np.abs(out).max() / .97)
    sf.write(A / 'mix_premaster.wav', out, SR)
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
    print(f'ok {dur:.2f}s cues={len(cues)} voice_rms={rms(vv[vv != 0]):.1f} fx_peak={20*np.log10(np.abs(fx).max()+1e-12):.1f} '
          f'bed_rms={rms(bed):.1f} dBFS')


def palette(out):
    gap = 1.5; names = list(PALETTE); N = int((gap * len(names) + 2.5) * SR); x = np.zeros(N)
    for k, name in enumerate(names):
        s = PALETTE[name](); i = int(k * gap * SR); x[i:i + len(s)] += s[:N - i]
    sf.write(out, room(x), SR); print('palette', names)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('project', nargs='?'); ap.add_argument('--palette')
    a = ap.parse_args()
    palette(a.palette) if a.palette else mix(a.project)
