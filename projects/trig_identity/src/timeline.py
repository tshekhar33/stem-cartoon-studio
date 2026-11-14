"""Word-level narration clock for the supplied ElevenLabs voiceover.

Timings come from analysis/voiceover_v1_word_timings.json (pocketsphinx forced alignment of
script_v2.txt against the owner's recording with the pauses added by tools/insert_pauses.py). Until
that recording exists, analysis/voiceover_est_word_timings.json (tools/estimate_timings.py) stands
in, so every scene is written against phrases and relocks when the real timings arrive.
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
_REAL = HERE.parent / "analysis" / "voiceover_v1_word_timings.json"
_EST = HERE.parent / "analysis" / "voiceover_est_word_timings.json"
DATA = json.loads((_REAL if _REAL.exists() else _EST).read_text())
ESTIMATED = not _REAL.exists()
WORDS = DATA["words"]
AUDIO_DURATION = DATA["duration"]


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


_NW = [_norm(w["w"]) for w in WORDS]


def w(phrase, after=0.0, end=False):
    """Start time (or end time) of the first occurrence of `phrase` at/after `after`."""
    toks = [_norm(x) for x in phrase.split()]
    toks = [t for t in toks if t]
    n = len(toks)
    for i in range(len(_NW) - n + 1):
        if WORDS[i]["s"] < after - 1e-6:
            continue
        if _NW[i:i + n] == toks:
            return WORDS[i + n - 1]["e"] if end else WORDS[i]["s"]
    raise KeyError(f"phrase not found after {after}: {phrase!r}")


def paragraph_bounds():
    out = {}
    for x in WORDS:
        s, e = out.get(x["p"], (1e9, 0))
        out[x["p"]] = (min(s, x["s"]), max(e, x["e"]))
    return [out[k] for k in sorted(out)]
