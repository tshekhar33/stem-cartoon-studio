"""Word-level narration clock for the original upload's narration.

Timings come from analysis/word_timings_v1.json: pocketsphinx forced alignment of
analysis/transcript_v1.txt (reconstructed from the audio, no script was supplied) against the
voice-and-music track of the live video. The film keeps that track's timeline unchanged up to
the cut before the sign-off (chapter.VOICE_CUT).
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DATA = json.loads((HERE.parent / "analysis" / "word_timings_v1.json").read_text())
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
