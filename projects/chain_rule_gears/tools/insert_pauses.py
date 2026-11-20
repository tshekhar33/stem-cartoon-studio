#!/usr/bin/env python3
"""Insert the payoff silences the script plans (STUDIO-PLAYBOOK.md section 10) into the recorded narration, and shift
every measured word time to match.

For each sentence boundary whose planned pause (script_source.py) is 1.4 s or more, the gap is lengthened to
TARGET_LONG; for a planned pause of 0.9-1.4 s, to TARGET_MID. The cut is made at the middle of the measured gap,
which is silence, so no word is touched. A short lead-in lets the first frame (the cover) land before the voice.

in:  audio/narration_v1.mp3, audio/timing.forced.json
out: audio/narration_edit.wav (48 kHz mono), audio/timing.json, audio/pause_edits.json
Run: .venv/bin/python projects/trig_shortcut/tools/insert_pauses.py
"""
import importlib.util
import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

SR = 48000
LEAD = 0.4
TARGET_LONG, TARGET_MID = 1.8, 1.0


def main():
    planned = {sid: p for _, _, items in S.ACTS for sid, _, p, _ in items}
    T = json.loads((HERE / "audio" / "timing.forced.json").read_text())
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "audio" / "narration_v1.mp3"), "-ar", str(SR),
                          "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    sents = T["sentences"]
    edits = [{"at": 0.0, "insert": LEAD, "why": "lead-in"}]
    for a, b in zip(sents, sents[1:]):
        p = planned[b["id"]]
        tgt = TARGET_LONG if p >= 1.4 else TARGET_MID if p >= 0.9 else None
        gap = b["start"] - a["end"]
        if tgt and gap < tgt:
            edits.append({"at": round((a["end"] + b["start"]) / 2, 3), "insert": round(tgt - gap, 3),
                          "why": f"{a['id']}->{b['id']} planned {p} s, measured {gap:.2f} s"})
    # build the audio
    parts, last = [], 0
    for e in edits:
        k = int(round(e["at"] * SR))
        parts += [x[last:k], np.zeros(int(round(e["insert"] * SR)), np.float32)]
        last = k
    parts.append(x[last:])
    y = np.concatenate(parts)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    str(HERE / "audio" / "narration_edit.wav")], input=y.tobytes(), check=True)

    def shift(t):
        return round(t + sum(e["insert"] for e in edits if e["at"] <= t), 3)

    for s in sents:
        s["start"], s["end"] = shift(s["start"]), shift(s["end"])
        for w in s["words"]:
            w["t0"], w["t1"] = shift(w["t0"]), shift(w["t1"])
        s["cues"] = {k: shift(v) for k, v in s["cues"].items()}
    for a in T["acts"]:
        a["start"], a["end"] = shift(a["start"]), shift(a["end"])
    T["narration_end"] = sents[-1]["end"]
    T["duration"] = round(sents[-1]["end"] + S.TAIL_END_SCREEN, 3)
    T["audio_duration"] = round(len(y) / SR, 3)
    T["planned"] = False
    T["edited"] = "tools/insert_pauses.py"
    (HERE / "audio" / "timing.json").write_text(json.dumps(T, indent=1))
    (HERE / "audio" / "pause_edits.json").write_text(json.dumps(edits, indent=1))
    added = sum(e["insert"] for e in edits)
    print(f"{len(edits)} edits, {added:.2f} s added; narration ends {T['narration_end']:.2f} s; film {T['duration']:.2f} s")


if __name__ == "__main__":
    main()
