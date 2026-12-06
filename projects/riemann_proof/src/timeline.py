"""Word-level narration clock for the owner's Riemann-proof recording (Dan) (analysis/word_timings_v1_edit.json: pocketsphinx
forced alignment of analysis/script_as_recorded.txt, shifted by tools/edit_voice.py)."""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DATA = json.loads((HERE.parent / "analysis" / "word_timings_v1_edit.json").read_text())
WORDS = DATA["words"]
AUDIO_DURATION = DATA["duration"]


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def _split_dashes(words):
    """'pyramids—so' is one aligned token; split it at the em dash, sharing its time by letter count."""
    out = []
    for x in words:
        parts = [q for q in x["w"].split("\u2014") if q]
        if len(parts) < 2:
            out.append(x)
            continue
        tot = sum(len(q) for q in parts)
        t = x["s"]
        for q in parts:
            d = (x["e"] - x["s"]) * len(q) / tot
            out.append({"w": q, "s": t, "e": t + d})
            t += d
    return out


WORDS = _split_dashes(WORDS)
_NW = [_norm(w["w"]) for w in WORDS]


def w(phrase, after=0.0, end=False):
    """Start (or end) time of the first occurrence of `phrase` at/after `after`."""
    toks = [t for t in (_norm(x) for x in phrase.split()) if t]
    n = len(toks)
    for i in range(len(_NW) - n + 1):
        if WORDS[i]["s"] < after - 1e-6:
            continue
        if _NW[i:i + n] == toks:
            return WORDS[i + n - 1]["e"] if end else WORDS[i]["s"]
    raise KeyError(f"phrase not found after {after}: {phrase!r}")
