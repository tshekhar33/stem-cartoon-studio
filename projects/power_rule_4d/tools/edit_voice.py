"""Lossless edits to the owner's recording, made only inside silences (the delivered MP3 is never modified).

    python3 tools/edit_voice.py

Reads public/audio/voiceover_owner_v1.mp3 and analysis/word_timings_v1.json, writes
public/audio/voiceover_owner_v1_edit_v1.wav and analysis/word_timings_v1_edit.json (timings shifted).

PADS: one second of room after each bridge question, placed in the middle of the natural gap:
  after "four-dimensional cube?"   (the 4D build starts after it)
  after "push it past zero?"       (the general rule starts after it)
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
AFTER = ["cube?", "zero?"]          # pad after the last occurrence of the paragraph-final token
PAD = 1.0


def pads(words):
    res = []
    for tok in AFTER:
        i = max(k for k, w in enumerate(words) if w["w"] == tok and (k + 1 == len(words) or words[k + 1]["p"] != w["p"]))
        res.append(((words[i]["e"] + words[i + 1]["s"]) / 2, PAD))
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
