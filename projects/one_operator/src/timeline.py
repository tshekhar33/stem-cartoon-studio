"""Word-level narration clock for the owner's one-operator recording (analysis/word_timings_v1.json: pocketsphinx
forced alignment of analysis/transcript_v1.txt on public/audio/voiceover_owner_v1_edit_v1.wav, see tools/edit_voice.py)."""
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
    """Start (or end) time of the first occurrence of `phrase` at/after `after`."""
    toks = [t for t in (_norm(x) for x in phrase.split()) if t]
    n = len(toks)
    for i in range(len(_NW) - n + 1):
        if WORDS[i]["s"] < after - 1e-6:
            continue
        if _NW[i:i + n] == toks:
            return WORDS[i + n - 1]["e"] if end else WORDS[i]["s"]
    raise KeyError(f"phrase not found after {after}: {phrase!r}")
