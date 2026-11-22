#!/usr/bin/env python3
"""Insert the payoff silences the script plans (STUDIO-PLAYBOOK.md section 10) into the recorded narration, and shift
every measured word time to match.

Each sentence gap is lengthened by its kind: a chapter start gets a music interlude (CHAPTER), a planned pause of 1.4 s
or more TARGET_LONG, 0.9-1.4 s TARGET_MID, the rest at least BASE (BASE_HOOK in the hook). If the narration still ends
before TARGET_END, the ordinary gaps, then the mid ones, then the interludes grow evenly up to their CAPS. The cut is made at the middle of the measured gap,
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
TARGET_LONG, TARGET_MID = 1.8, 1.3
CHAPTER = 3.2               # a music interlude where each chapter starts (the owner asked for pauses and a music bed)
BASE, BASE_HOOK = 0.6, 0.45 # the least gap between sentences; the hook stays tight
TARGET_END = 180.0          # narration ends at 3:00, so the film (with its 15 s end screen) runs at least 3:10
CAPS = [("other", 1.0), ("mid", 1.6), ("chapter", 4.0)]   # where to add more, in order, if still short


def main():
    planned = {sid: p for _, _, items in S.ACTS for sid, _, p, _ in items}
    T = json.loads((HERE / "audio" / "timing.forced.json").read_text())
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "audio" / "narration_v1.mp3"), "-ar", str(SR),
                          "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    sents = T["sentences"]
    edits = [{"at": 0.0, "insert": LEAD, "why": "lead-in"}]
    firsts = {items[0][0] for _, _, items in S.ACTS[1:]}
    hook = {sid for sid, *_ in S.ACTS[0][2]}
    gaps = []
    for a, b in zip(sents, sents[1:]):
        p = planned[b["id"]]
        kind = ("chapter" if b["id"] in firsts else "long" if p >= 1.4 else "mid" if p >= 0.9 else
                "hook" if b["id"] in hook else "other")
        tgt = {"chapter": CHAPTER, "long": TARGET_LONG, "mid": TARGET_MID, "hook": BASE_HOOK, "other": BASE}[kind]
        gap = b["start"] - a["end"]
        gaps.append({"a": a, "b": b, "kind": kind, "gap": gap, "tgt": max(gap, tgt), "p": p})
    end = sents[-1]["end"] + LEAD + sum(g["tgt"] - g["gap"] for g in gaps)
    for kind, cap in CAPS:                       # stretch evenly until the narration reaches TARGET_END
        pool = [g for g in gaps if g["kind"] == kind]
        while end < TARGET_END - 1e-3 and pool:
            room = [g for g in pool if g["tgt"] < cap - 1e-6]
            if not room:
                break
            step = min((TARGET_END - end) / len(room), min(cap - g["tgt"] for g in room))
            for g in room:
                g["tgt"] += step
            end += step * len(room)
    for g in gaps:
        if g["tgt"] - g["gap"] > 1e-3:
            edits.append({"at": round((g["a"]["end"] + g["b"]["start"]) / 2, 3), "insert": round(g["tgt"] - g["gap"], 3),
                          "why": f"{g['a']['id']}->{g['b']['id']} {g['kind']}: measured {g['gap']:.2f} s, now {g['tgt']:.2f} s"})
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
