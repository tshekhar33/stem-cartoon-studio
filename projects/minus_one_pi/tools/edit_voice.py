"""Edit the delivered voiceover into the film's narration track, and shift the word timings to match.

    ~/.venv-manim/bin/python tools/edit_voice.py VOICEOVER.mp3 OUT.wav
    ~/.venv-manim/bin/python tools/edit_voice.py --timings RAW.json OUT.json

Two kinds of edit, each at the quietest 5 ms point of a gap between words (-62 to -107 dBFS there):

- one cut. In the recording, the line after "becomes e to the power of pi times i pi" says
  "equals e to the power of minus pi squared times e to the power of pi times zero, which
  simplifies to e to the power of minus pi squared times cosine zero plus i sine zero". That is
  wrong: e^(pi * i pi) = e^(i pi^2) = cos pi^2 + i sin pi^2, and e^(-pi^2) (cos 0 + i sin 0) is the
  real number 0.0000517. The cut removes exactly that span (the words after it, "Numerically,
  that's about -0.9027 - 0.4303 i", are right), and the silence put in its place is where the film
  shows e^(i pi^2) = cos pi^2 + i sin pi^2 without narration;
- short pauses, so a few visual results have time to land.

The voice samples themselves are untouched apart from 4 ms fades at the two cut edges; the result
is lossless 16-bit WAV. With --timings, the word timings of the delivered file are shifted by the
same edits and the cut words are dropped, so the edited voice never needs a second alignment.
"""
import json
import subprocess
import sys
import wave

import numpy as np

SR = 44100
FADE = 0.004
CUT = (110.310, 121.515)   # from just after "...times i pi," to just before "Numerically"
CUT_FILL = 3.00            # silence in place of the cut line: the film shows e^(i pi^2) here
PAUSES = [   # (quiet point in the delivered file, seconds of silence added)
    (48.058, 0.60),    # after "...isn't unique in the complex plane." (the second lap to -1 finishes)
    (91.430, 0.60),    # after "...the expression is ambiguous." (the values fill the circle)
    (128.664, 0.50),   # after "...minus zero point four three zero three i."
    (142.774, 0.40),   # after "...you get nonsense."
]


def edits():
    """(time in the delivered file, samples removed up to, seconds of silence added), in order."""
    ops = [(t, t, d) for t, d in PAUSES] + [(CUT[0], CUT[1], CUT_FILL)]
    return sorted(ops)


def main(src, out):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float64)
    nf = int(FADE * SR)
    pieces, last = [], 0
    for t0, t1, fill in edits():
        a, b = int(round(t0 * SR)), int(round(t1 * SR))
        seg = x[last:a].copy()
        if b > a:                       # a cut: fade out into the silence, and in again after it
            seg[-nf:] *= np.linspace(1, 0, nf)
        pieces += [seg, np.zeros(int(round(fill * SR)))]
        last = b
        if b > a:
            x = x.copy()
            x[b:b + nf] *= np.linspace(0, 1, nf)
    pieces.append(x[last:])
    y = np.concatenate(pieces).round().astype(np.int16)
    with wave.open(out, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(y.tobytes())
    print(f"{len(x) / SR:.3f} s -> {len(y) / SR:.3f} s, wrote {out}")


def shift(t):
    """Time in the edited track of time t in the delivered file (t outside any cut)."""
    add = 0.0
    for t0, t1, fill in edits():
        if t >= t1:
            add += fill - (t1 - t0)
    return t + add


def shift_timings(src, out):
    data = json.load(open(src))
    kept = [x for x in data["words"] if not (CUT[0] <= x["s"] < CUT[1])]
    dropped = len(data["words"]) - len(kept)
    for x in kept:
        x["s"], x["e"] = round(shift(x["s"]), 2), round(shift(x["e"]), 2)
    data["words"] = kept
    data["duration"] = round(shift(data["duration"]), 2)
    data["source"] += " + tools/edit_voice.py"
    json.dump(data, open(out, "w"), indent=0)
    print(f"dropped {dropped} cut words, shifted {len(kept)} -> {out} ({data['duration']} s)")


if __name__ == "__main__":
    if sys.argv[1] == "--timings":
        shift_timings(*sys.argv[2:4])
    else:
        main(*sys.argv[1:3])
