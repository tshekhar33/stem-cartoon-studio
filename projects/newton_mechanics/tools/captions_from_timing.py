#!/usr/bin/env python3
"""Write captions.srt from audio/timing.json (measured word times). Sentences over 84 characters split at the
punctuation nearest the middle; cues wrap to two lines of at most ~42 characters; each cue ends at the next cue's
onset at the latest (no overlaps). Sentences whose timing is still planned (not recorded) are left out."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
T = json.load(open(HERE / "audio" / "timing.json"))
cues = []
for s in T["sentences"]:
    if s.get("measured") is False: continue
    ws = s["words"]
    if len(s["text"]) <= 84:
        cues.append([ws[0]["t0"], s["end"], s["text"]]); continue
    cand = [i for i, w in enumerate(ws[:-1]) if re.search(r"[,.:?]$", w["w"])]
    mid = len(" ".join(w["w"] for w in ws)) / 2
    pos = lambda i: len(" ".join(w["w"] for w in ws[:i + 1]))
    k = min(cand, key=lambda i: abs(pos(i) - mid)) if cand else len(ws) // 2
    cues.append([ws[0]["t0"], ws[k]["t1"], " ".join(w["w"] for w in ws[:k + 1])])
    cues.append([ws[k + 1]["t0"], s["end"], " ".join(w["w"] for w in ws[k + 1:])])
for a, b in zip(cues[:-1], cues[1:]):
    a[1] = min(a[1] + 0.25, b[0] - 0.05)
cues[-1][1] += 0.4
def wrap(txt, width=42):
    if len(txt) <= width: return txt
    sp = [m.start() for m in re.finditer(" ", txt)]
    k = min(sp, key=lambda i: abs(i - len(txt) / 2))
    return txt[:k] + "\n" + txt[k + 1:]
def f(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
out = "\n".join(f"{i}\n{f(a)} --> {f(b)}\n{wrap(txt)}\n" for i, (a, b, txt) in enumerate(cues, 1))
(HERE / "captions.srt").write_text(out)
print(len(cues), "cues; last ends", f(cues[-1][1]))
