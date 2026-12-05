#!/usr/bin/env python3
"""Audio for a vertical Short cut from the hub: the hub's own mix before make-up (audio/final_mix_raw.wav: voice,
music and effects already balanced) cut at the Short's segments (hub seconds, from the Short's module), joined with
40 ms equal-power crossfades at quiet points between sentences, faded over the last 0.5 s (the picture dissolves into
its opening there, so the Short loops), then make-up gain to -14 LUFS and the same limiter as the hub (true peak at or
below -1 dBTP).

usage: .venv/bin/python projects/all_of_math/tools/make_short_audio.py short_city   ->  audio/short_city_mix.wav
"""
import importlib
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(PROJ))
sys.path.insert(0, str(HERE))
from make_audio import ffmpeg_measure, write_wav, SR, TARGET_LUFS   # noqa: E402

XF, TAIL = 0.040, 0.5


def read_f32(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


def main():
    name = sys.argv[1]
    mod = importlib.import_module(name)
    segs = mod.Film.SEGMENTS
    src = read_f32(PROJ / "audio" / "final_mix_raw.wav")
    nx = int(XF * SR)
    out = None
    for a, b in segs:
        i0, i1 = int(round(a * SR)), int(round(b * SR))
        piece = src[i0 - nx // 2:i1 + nx // 2].copy()
        if out is None:
            out = piece[nx // 2:]
            continue
        u = np.linspace(0, 1, nx, dtype=np.float32)[:, None]
        fo, fi = np.cos(u * np.pi / 2), np.sin(u * np.pi / 2)
        out[-nx:] = out[-nx:] * fo + piece[:nx] * fi
        out = np.concatenate([out, piece[nx:]])
    n = int(round(sum(b - a for a, b in segs) * SR))
    out = out[:n]
    nt = int(TAIL * SR)
    out[-nt:] *= (np.linspace(1, 0, nt, dtype=np.float32) ** 1.5)[:, None]
    raw = PROJ / "audio" / f"{name}_mix_raw.wav"
    fin = PROJ / "audio" / f"{name}_mix.wav"
    write_wav(raw, out)
    raw_I, _ = ffmpeg_measure(raw)
    makeup = TARGET_LUFS - raw_I
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af",
                    f"volume={makeup:.2f}dB,alimiter=limit=0.84:attack=2:release=50:level=disabled", str(fin)], check=True)
    I, tp = ffmpeg_measure(fin)
    if tp > -1.0:
        x = read_f32(fin) * 10 ** ((-1.2 - tp) / 20)
        write_wav(fin, x)
        I, tp = ffmpeg_measure(fin)
    print(f"{name}: {len(segs)} segments, {n / SR:.2f} s; make-up {makeup:+.1f} dB; {I:.1f} LUFS / {tp:.1f} dBTP")
    print("PASS loudness" if (-15.0 <= I <= -13.0 and tp <= -1.0) else "FAIL loudness")


if __name__ == "__main__":
    main()
