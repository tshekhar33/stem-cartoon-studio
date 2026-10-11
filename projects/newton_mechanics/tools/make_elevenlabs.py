#!/usr/bin/env python3
"""script_source.py -> audio/ELEVENLABS-SCRIPT.md (paste-ready text, one block per chapter, with <break> tags).

Spoken-form rewrites apply only to the TTS text (captions keep the written form):
  g -> G, m g -> M G, m a -> M A (single-letter symbols read as letters).
Breaks: a sentence whose planned pause_before is >= 0.6 s gets an explicit <break>; two dramatic beats are added.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import script_source as S

SPOKEN = [(r"\bF equals m a\b", "F equals M A"), (r"\bm g\b", "M G"), (r"\bmass, m\b", "mass, M"),
          (r"(?<![A-Za-z'])g(?=[\s.,:;!?]|$)", "G")]
EXTRA = {"h6": [("Right now.", 'Right now. <break time="0.3s" />')],
         "h7": [("never landed.", 'never landed.')],
         "z19": [("falls one point", 'falls <break time="0.4s" /> one point')],
         "z20": [("It falls, and it misses.", '<break time="0.3s" /> It falls, and it misses.')]}

def spoken(sid, text):
    t = re.sub(r"\[\[[a-z0-9_]+\]\]", "", text)
    for a, b in EXTRA.get(sid, []):
        t = t.replace(a, b)
    for pat, rep in SPOKEN:
        t = re.sub(pat, rep, t)
    return re.sub(r"\s+", " ", t).strip()

def main():
    out = ["# ElevenLabs script — The Moon Is Falling (Newtonian mechanics)", "",
           "Paste each block into its own ElevenLabs chapter (or all blocks, in order, into one project). Export "
           "WAV (or MP3 at 192 kb/s or more). One file per chapter is fine: name them `01_HOOK`, `02_P1` and so on, "
           "or send one file for the whole script.", "",
           "**Voice:** the same ElevenLabs voice and settings you used for the logarithm film (42 Folds), for "
           "series continuity.", "",
           "**Spoken-form edits in this text only** (captions keep the written form): `G` for the symbol g, `M G` "
           "and `M A` for the symbols in the formulas.", "",
           "`<break>` tags mark pauses the animation needs (chapter openings, the hook's reveals, the Moon payoff). "
           "Please keep them.", ""]
    words = 0
    for act_id, act_name, lines in S.ACTS:
        out += [f"## {act_id} — {act_name}", "", "```"]
        for i, (sid, text, pause, kind) in enumerate(lines):
            line = spoken(sid, text)
            words += len(re.sub(r"<[^>]+>", "", line).split())
            if i > 0 and pause >= 0.6:
                line = f'<break time="{pause:.1f}s" /> ' + line
            out.append(line)
        out += ["```", ""]
    out += ["---", f"{words} words. Expected length about {words / 150:.1f} minutes at the logarithm film's "
            "measured pace (about 150 words per minute including pauses).", ""]
    (ROOT / "audio" / "ELEVENLABS-SCRIPT.md").write_text("\n".join(out))
    print("words", words, "->", ROOT / "audio" / "ELEVENLABS-SCRIPT.md")

if __name__ == "__main__":
    main()
