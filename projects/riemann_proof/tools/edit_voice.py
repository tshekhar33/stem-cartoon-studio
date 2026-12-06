"""Lossless edits to the owner's recording, made only inside silences (the delivered MP3 is never modified).

    python3 tools/edit_voice.py

Reads public/audio/voiceover_owner_v1.mp3 and analysis/word_timings_v1.json, writes
public/audio/voiceover_owner_v1_edit_v1.wav and analysis/word_timings_v1_edit.json (timings shifted).

PADS: room placed in the middle of natural gaps, so the big visual beats can land and breathe:
  after "...where the prime numbers fall?" (end of hook), "One zero, one wave.", "That is a zero.",
  "Every step checks." and "the certificate came first."
"""
import json
import pathlib
import subprocess

import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "public/audio/voiceover_owner_v1.mp3"
DST = ROOT / "public/audio/voiceover_owner_v1_edit_v1.wav"
TIM = ROOT / "analysis/word_timings_v1.json"
OUT = ROOT / "analysis/word_timings_v1_edit.json"
AFTER = [("fall?", "Prime", 0.5), ("wave.", "So", 0.8), ("zero.", "Climb", 0.6), ("checks.", "So", 0.6),
         ("first.", "No", 0.7)]   # pad between these two consecutive tokens


def pads(words):
    res = []
    for a, b, pad in AFTER:
        i = next(k for k, w in enumerate(words[:-1]) if w["w"] == a and words[k + 1]["w"] == b)
        res.append(((words[i]["e"] + words[i + 1]["s"]) / 2, pad))
    return res


def main():
    d = json.loads(TIM.read_text())
    words = d["words"]
    P = pads(words)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(SRC), "-f", "f32le", "-ac", "1", "-ar", "44100", "-"],
                         check=True, capture_output=True).stdout
    sr = 44100
    x = np.frombuffer(raw, np.float32)
    out, pos = [], 0
    for t, dur in sorted(P):
        i = int(round(t * sr))
        out += [x[pos:i], np.zeros(int(round(dur * sr)), np.float32)]
        pos = i
    out.append(x[pos:])
    y = np.concatenate(out)
    sf.write(DST, y, sr, subtype="PCM_16")

    def m(t):
        return t + sum(dur for p, dur in P if t >= p)

    for w in words:
        w["s"], w["e"] = round(m(w["s"]), 3), round(m(w["e"]), 3)
    d["duration"] = round(len(y) / sr, 3)
    d["pads"] = [[round(p, 3), dur] for p, dur in P]
    OUT.write_text(json.dumps(d, indent=1))
    print(f"{len(x) / sr:.3f}s -> {len(y) / sr:.3f}s, pads at {[round(p, 2) for p, _ in P]}")


if __name__ == "__main__":
    main()
