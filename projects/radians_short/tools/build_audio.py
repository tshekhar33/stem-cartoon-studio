"""Build the Short's soundtrack.

    ~/.venv-manim/bin/python tools/build_audio.py OUT_DIR

1. Places the chosen phrases of the long film's recording on the Short's clock
   (src/short_timeline.py), with 8 ms fades at each cut. The recording itself is never modified.
2. Voice chain: 70 Hz high-pass and gentle 3:1 compression (ffmpeg), so it can sit at Shorts
   loudness without heavy limiting.
3. Synthesizes every sound effect from scratch with numpy (no samples, nothing to license):
   impacts, switch and key clicks, whooshes, clock ticks, a riser, a chime, a thud and a drop.
   Levels are set relative to the voice's speech level.
4. Masters the mix to -14 LUFS integrated, true peak <= -1.5 dBTP (static gain plus a
   look-ahead limiter at 192 kHz, gain refined until within 0.2 LU) and writes
   voice.wav, sfx.wav, mix.wav and mix_master.m4a (AAC 48 kHz stereo) to OUT_DIR.
"""
import pathlib
import re
import subprocess
import sys

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from short_timeline import DURATION, SLICES, VOICE, w  # noqa: E402

SR = 48000
TARGET_I, TARGET_TP, LIMIT_DB = -14.0, -1.5, -2.0
RNG = np.random.default_rng(7)


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True)


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def fade(x, ms=8):
    n = min(int(SR * ms / 1000), len(x) // 2)
    r = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))
    x = x.copy()
    x[:n] *= r
    x[-n:] *= r[::-1]
    return x


# ------------------------------------------------------------------ voice
def place_voice():
    src = decode(VOICE)
    out = np.zeros(int(round(DURATION * SR)))
    for s in SLICES:
        seg = fade(src[int(s["src_in"] * SR):int(s["src_out"] * SR)])
        i = int(round(s["at"] * SR))
        out[i:i + len(seg)] += seg[:len(out) - i]
    return out


# ------------------------------------------------------------------ effects
def band(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)


def low(x, f):
    return sosfilt(butter(2, f, btype="low", fs=SR, output="sos"), x)


def high(x, f):
    return sosfilt(butter(2, f, btype="high", fs=SR, output="sos"), x)


def t_axis(dur):
    return np.arange(int(dur * SR)) / SR


def norm(x):
    return x / (np.max(np.abs(x)) + 1e-12)


def impact(dur=1.0):
    t = t_axis(dur)
    f = 36 + (100 - 36) * np.exp(-t / 0.08)                 # pitch falls like a kick drum
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.30) * (1 - np.exp(-t / 0.002))
    n = RNG.standard_normal(len(t))
    crack = band(n, 1800, 7000) * np.exp(-t / 0.015)
    body = low(n, 350) * np.exp(-t / 0.09)
    return norm(np.tanh(1.8 * norm(boom + 0.45 * norm(crack) + 0.5 * norm(body))))


def click(f=2400, dur=0.035):
    t = t_axis(dur)
    n = RNG.standard_normal(len(t))
    return norm(band(n, 2000, 8000) * np.exp(-t / 0.0025) + 0.6 * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.006))


def switch():
    a, b = click(2600), click(1900)
    out = np.zeros(int(0.07 * SR))
    out[:len(a)] += a
    j = int(0.024 * SR)
    out[j:j + len(b)] += 0.8 * b
    return norm(out)


def whoosh(dur=0.45):
    t = t_axis(dur)
    n = RNG.standard_normal(len(t))
    x = t / dur
    env = np.sin(np.pi * x ** 0.7) ** 2                      # swells, then falls away faster
    lo, hi = band(n, 250, 1200), band(n, 1200, 5000)
    return norm((lo * (1 - x) + hi * x) * env)


def tick(f=3200):
    t = t_axis(0.03)
    return norm(np.sin(2 * np.pi * f * t) * np.exp(-t / 0.004) + 0.3 * band(RNG.standard_normal(len(t)), 3000, 9000) * np.exp(-t / 0.002))


def riser(dur):
    t = t_axis(dur)
    x = t / dur
    f = 180 * (6.0 ** x)                                      # 180 Hz up to about 1.1 kHz
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    air = band(RNG.standard_normal(len(t)), 800, 6000)
    return norm((0.6 * tone + 0.7 * norm(air)) * x ** 2.2)


def chime():
    t = t_axis(0.9)
    parts = [(1318.5, 1.0, 0.45), (1975.5, 0.55, 0.32), (2637.0, 0.25, 0.2)]
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in parts)
    return norm(x * (1 - np.exp(-t / 0.003)))


def thud():
    t = t_axis(0.35)
    f = 55 + 45 * np.exp(-t / 0.05)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.11) * (1 - np.exp(-t / 0.002)))


def drop(dur=0.5):
    t = t_axis(dur)
    f = 420 * (90 / 420) ** (t / dur)                         # falls from 420 Hz to 90 Hz
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.25) * (1 - np.exp(-t / 0.004)))


def glitch():
    out = np.zeros(int(0.16 * SR))
    for k, (start, ln) in enumerate([(0.0, 0.018), (0.035, 0.012), (0.06, 0.025), (0.105, 0.01)]):
        n = RNG.standard_normal(int(ln * SR))
        sq = np.sign(np.sin(2 * np.pi * (300 + 260 * k) * np.arange(len(n)) / SR))
        burst = np.round((0.6 * band(n, 500, 6000) + 0.4 * sq) * 6) / 6        # crude bit-crush
        i = int(start * SR)
        out[i:i + len(burst)] += fade(burst, 1)
    return norm(out)


def pop():
    t = t_axis(0.07)
    f = 520 + 420 * (t / 0.07)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.02))


def cues():
    """(time, sound, level in dB relative to the voice's speech RMS, pan -1..1)."""
    c = []
    add = lambda t, s, db, pan=0.0: c.append((t, s, db, pan))
    add(0.0, impact(), 4)
    add(0.0, switch(), -4)
    add(w("breaks") - 0.03, glitch(), -12)
    add(w("breaks") - 0.03, impact(0.6), -6)
    add(w("Grab"), whoosh(0.35), -12, -0.3)
    add(w("Radian"), switch(), -6)
    t_point = w("point")
    keys = [w("Sine"), w("of", after=w("Sine")), w("zero", after=w("Sine")), t_point,
            w("zero", after=t_point), w("one", after=t_point), w("one", after=t_point) + 0.2]
    for t in keys:
        add(t, click(), -8, 0.1)
    add(w("You get"), click(2000), -8, 0.1)
    add(w("You get") + 0.05, pop(), -16)
    add(w("exactly"), chime(), -14)
    add(w("Now"), whoosh(0.4), -12, 0.3)
    add(w("degrees"), switch(), -6)
    t0, t1 = w("type the"), w("thing", after=w("type the"), end=True)
    for k in range(7):
        add(t0 + k * (t1 - t0) / 6.5, click(2300 + 60 * k), -10, 0.1)
    for k, t in enumerate(np.arange(w("guess"), w("Fifty-seven") - 0.2, 0.5)):
        add(t, tick(3200 if k % 2 == 0 else 2600), -16)
    t_hit = w("Fifty-seven") - 0.08
    t_ans = w("answer", end=True)
    add(t_ans, riser(t_hit - t_ans), -10)
    add(t_hit, impact(1.1), 6)
    add(t_hit, click(2000), -6)
    add(w("smaller"), thud(), -6)
    add(w("That", after=w("smaller")) - 0.12, whoosh(0.4), -12, -0.3)
    add(w("not the other"), drop(), -10)
    add(w("And", after=w("not the other")) - 0.12, whoosh(0.4), -12, 0.3)
    t_where, t_from = w("where"), w("from", after=w("where"), end=True)
    add(t_where, riser(t_from - t_where), -18)
    add(t_from, pop(), -12)
    t_end = w("again", end=True)
    add(t_end + 0.05, impact(0.7), -4)
    add(t_end + 0.05, whoosh(0.4), -12, -0.2)
    return sorted(c, key=lambda x: x[0])


def speech_rms_db(x):
    win = int(0.05 * SR)
    frames = x[:len(x) // win * win].reshape(-1, win)
    r = np.sqrt(np.mean(frames ** 2, axis=1))
    r = r[r > np.max(r) * 0.05]                               # speech windows only
    return 20 * np.log10(np.sqrt(np.mean(r ** 2)))


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true",
             "-f", "null", "-"]).stderr
    i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    lra = float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
    return i, tp, lra


def master(mix_wav, out, gain_db):
    af = (f"aresample=192000,volume={gain_db:.2f}dB,"
          f"alimiter=limit={10 ** (LIMIT_DB / 20):.4f}:attack=5:release=60:level=false:latency=true,"
          f"aresample=48000")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mix_wav), "-af", af, "-c:a", "aac",
         "-b:a", "192k", "-t", f"{DURATION:.4f}", str(out)])
    return loudness(out)


def main(out_dir):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    voice = place_voice()
    wavfile.write(out / "voice_raw.wav", SR, voice.astype(np.float32))
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out / "voice_raw.wav"), "-af",
         "highpass=f=70,acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=1",
         "-c:a", "pcm_f32le", str(out / "voice.wav")])
    sr, v = wavfile.read(out / "voice.wav")
    v = v.astype(np.float64)
    ref = speech_rms_db(v)
    n = len(v)
    sfx = np.zeros((n, 2))
    cue_list = cues()
    print("effects at:", " ".join(f"{t:.2f}" for t, *_ in cue_list))
    for t, s, db, pan in cue_list:
        i = int(round(t * SR))
        if i >= n:
            continue
        s = s[:n - i] * 10 ** ((ref + db) / 20)
        gl, gr = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)   # constant-power pan
        sfx[i:i + len(s), 0] += s * gl * np.sqrt(2)
        sfx[i:i + len(s), 1] += s * gr * np.sqrt(2)
    wavfile.write(out / "sfx.wav", SR, sfx.astype(np.float32))
    mix = sfx + v[:, None]
    wavfile.write(out / "mix.wav", SR, mix.astype(np.float32))
    print(f"voice speech level {ref:.1f} dBFS; mix peak {20 * np.log10(np.max(np.abs(mix))):.1f} dBFS")
    print("voice only: %.1f LUFS, %.1f dBTP" % loudness(out / "voice.wav")[:2])
    print("effects only: %.1f LUFS, %.1f dBTP" % loudness(out / "sfx.wav")[:2])
    i0 = loudness(out / "mix.wav")[0]
    gain = TARGET_I - i0
    for _ in range(6):
        i, tp, lra = master(out / "mix.wav", out / "mix_master.m4a", gain)
        print(f"  gain {gain:+.2f} dB -> {i:.1f} LUFS, true peak {tp:.1f} dBTP, LRA {lra:.1f} LU")
        if abs(i - TARGET_I) <= 0.2 and tp <= TARGET_TP:
            break
        gain += TARGET_I - i
    print(f"final mix: {i:.1f} LUFS integrated, true peak {tp:.1f} dBTP, LRA {lra:.1f} LU")


if __name__ == "__main__":
    main(sys.argv[1])
