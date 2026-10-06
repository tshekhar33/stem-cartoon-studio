#!/usr/bin/env python3
"""script_source.py -> audio/ELEVENLABS-SCRIPT.md (paste-ready text, one block per chapter, with <break> tags).

Spoken-form rewrites apply only to the TTS text (captions keep the written form):
  pH -> P H, e (the number) -> E, r percent -> R percent, Oughtred -> Awtred (pronunciation).
Breaks: a sentence whose planned pause_before is >= 0.6 s gets an explicit <break>; two dramatic beats are added.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import script_source as S

SPOKEN = [(r"\bpH\b", "P H"), (r"\bover r\b", "over R"), (r"\bOughtred\b", "Awtred"), (r"\br percent\b", "R percent"),
          (r"\be to the x\b", "E to the X"), (r"(?<![A-Za-z'])e(?=[\s.,:;!?]|$)", "E")]
EXTRA = {"h8": [("forty-two,", 'forty-two, <break time="0.5s" />')],
         "h4": [],
         "n6": [("seven one eight.", 'seven one eight. <break time="0.4s" />')]}

def spoken(sid, text):
    t = re.sub(r"\[\[[a-z0-9_]+\]\]", "", text)
    for a, b in EXTRA.get(sid, []):
        t = t.replace(a, b)
    for pat, rep in SPOKEN:
        t = re.sub(pat, rep, t)
    return re.sub(r"\s+", " ", t).strip()

def main():
    out = ["# ElevenLabs script — 42 Folds to the Moon", "",
           "Paste each block into its own ElevenLabs chapter (or all blocks, in order, into one). Export one WAV "
           "(or MP3 ≥ 192 kbps), single file.", "",
           "**Voice:** the same voice and settings as the x³ film, for series continuity: *Adam*, speed 1.00, "
           "stability 50, similarity 75, style 0–15 %.", "",
           "**Spoken-form edits in this text only** (captions keep the written form): `P H` for pH, `E` for the "
           "number e, `R percent` for r percent, and `Awtred` for William Oughtred (pronounced AW-tred).", "",
           "`<break>` tags mark pauses the animation needs: the 1.2 s pause after the guess is where viewers lock "
           "in their number. Do not remove it.", ""]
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
    out += ["---", f"{words} words. Expected length about {words / 148:.1f} minutes at the x³ film's measured pace "
            "(148 words per minute including pauses).", ""]
    (ROOT / "audio" / "ELEVENLABS-SCRIPT.md").write_text("\n".join(out))
    print("words", words, "->", ROOT / "audio" / "ELEVENLABS-SCRIPT.md")

if __name__ == "__main__":
    main()
