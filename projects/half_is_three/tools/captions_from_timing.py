#!/usr/bin/env python3
"""Write captions.srt from audio/timing.json (measured word times). Sentences over 84 characters split again and
again at the punctuation nearest the middle (else the middle space); cues wrap to two lines of at most ~42 characters; each cue ends at the next cue's
onset at the latest (no overlaps). Sentences whose timing is still planned (not recorded) are left out."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
T = json.load(open(HERE / "audio" / "timing.json"))
cues = []


def split(ws):
    """recursively split a run of words at the punctuation (else the space) nearest its middle until <= 84 chars"""
    txt = " ".join(w["w"] for w in ws)
    if len(txt) <= 84 or len(ws) < 4:
        cues.append([ws[0]["t0"], ws[-1]["t1"], txt]); return
    mid = len(txt) / 2
    pos = lambda i: len(" ".join(w["w"] for w in ws[:i + 1]))
    cand = [i for i, w in enumerate(ws[1:-2], 1) if re.search(r"[,.:;?!]$", w["w"])]
    near = [i for i in cand if abs(pos(i) - mid) < 0.3 * len(txt)]
    k = min(near or range(1, len(ws) - 2), key=lambda i: abs(pos(i) - mid))
    split(ws[:k + 1]); split(ws[k + 1:])


for s_ in T["sentences"]:
    if s_.get("measured") is False: continue
    split(s_["words"])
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
SHOW = {"\u2014 ": " \u2014 ",                           # an em dash written between words reads as a pause
        "everyday": "every day", "zero-point-five": "0.5"}                           # spoken the same; the captions spell it correctly
for c_ in cues:
    for k_, v_ in SHOW.items():
        c_[2] = c_[2].replace(k_, v_)
out = "\n".join(f"{i}\n{f(a)} --> {f(b)}\n{wrap(txt)}\n" for i, (a, b, txt) in enumerate(cues, 1))
(HERE / "captions.srt").write_text(out)
print(len(cues), "cues; last ends", f(cues[-1][1]))
