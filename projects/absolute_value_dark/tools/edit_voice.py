"""Build the film's narration track from the delivered voiceover, and shift the word timings to match.

    ~/.venv-manim/bin/python tools/edit_voice.py VOICEOVER.mp3 OUT.wav
    ~/.venv-manim/bin/python tools/edit_voice.py --timings RAW.json OUT.json

The recording is used as delivered, with no cuts. Three short pauses go in after the narration's
three real questions, so the viewer has a beat to guess before the picture answers. Each pause is
inserted at a point of exact digital silence in the gap between two words, so no voice sample
changes. The result is lossless 16-bit WAV. With --timings, the word timings of the delivered
file are shifted by the same pauses, so the edited voice never needs a second alignment.
"""
import json
import subprocess
import sys
import wave

import numpy as np

SR = 44100
PAUSES = [   # (silent point in the delivered file, seconds of silence added)
    (82.949, 0.60),    # after "...exactly three units away from two?" (before the hops)
    (143.795, 0.60),   # after "What shape would those points make?" (before "A circle")
    (162.675, 0.50),   # after "...longer than the two movements combined?"
]


def main(src, out):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.int16)
    pieces, last = [], 0
    for t, d in sorted(PAUSES):
        a = int(round(t * SR))
        pieces += [x[last:a], np.zeros(int(round(d * SR)), np.int16)]
        last = a
    pieces.append(x[last:])
    y = np.concatenate(pieces)
    with wave.open(out, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(y.tobytes())
    print(f"{len(x) / SR:.3f} s -> {len(y) / SR:.3f} s, wrote {out}")


def shift(t):
    """Time in the edited track of time t in the delivered file."""
    return t + sum(d for p, d in PAUSES if t >= p)


def shift_timings(src, out):
    data = json.load(open(src))
    for x in data["words"]:
        x["s"], x["e"] = round(shift(x["s"]), 2), round(shift(x["e"]), 2)
    data["duration"] = round(shift(data["duration"]), 2)
    data["source"] += " + tools/edit_voice.py"
    json.dump(data, open(out, "w"), indent=0)
    print(f"shifted {len(data['words'])} words -> {out} ({data['duration']} s)")


if __name__ == "__main__":
    if sys.argv[1] == "--timings":
        shift_timings(*sys.argv[2:4])
    else:
        main(*sys.argv[1:3])
