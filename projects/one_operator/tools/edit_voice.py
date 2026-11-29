"""Lossless edits to the owner's recording, made only inside silences (delivered WAV is never modified).

    python3 tools/edit_voice.py public/audio/voiceover_owner_v1.wav public/audio/voiceover_owner_v1_edit_v1.wav

EDITS (times in the delivered recording):
  cut 13.22-15.24  the spoken stage direction "Pause for five seconds." (it sits before the question it
                   introduces; the 0.81 s natural gap that remains keeps the rhythm)
  pad 107.20 +3.0  three seconds of room after "Take three seconds." (on-screen 3-2-1 ring)
"""
import sys
import numpy as np
import soundfile as sf

CUTS = [(13.22, 15.24)]
PADS = [(107.20, 3.0)]


def main(src, dst):
    x, sr = sf.read(src, dtype="float32")
    ev = [(a, "cut", b) for a, b in CUTS] + [(t, "pad", d) for t, d in PADS]
    out, pos = [], 0
    for t, kind, v in sorted(ev):
        i = int(round(t * sr))
        out.append(x[pos:i])
        if kind == "cut":
            pos = int(round(v * sr))
        else:
            out.append(np.zeros(int(round(v * sr)), dtype=x.dtype))
            pos = i
    out.append(x[pos:])
    y = np.concatenate(out)
    sf.write(dst, y, sr, subtype="PCM_16")
    print(f"{len(x) / sr:.3f}s -> {len(y) / sr:.3f}s")


def map_time(t):
    """Delivered-recording time -> edited time."""
    s = t
    for a, b in CUTS:
        if t >= b:
            s -= b - a
    for p, d in PADS:
        if t >= p:
            s += d
    return s


if __name__ == "__main__":
    main(*sys.argv[1:3])
