#!/usr/bin/env python3
"""Write audio/ELEVENLABS-SCRIPT.md (what the owner pastes into ElevenLabs) from script_source.py: one block per act,
one sentence per line, cue tags stripped, pause tags from the planned pauses, a few v3 delivery tags.
Then check it: python3 tools/check_elevenlabs.py
Run: python3 projects/inverse_trig/tools/export_elevenlabs.py"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)

MOOD = {"h6": "[curious]", "z1": "[curious]", "s2": "[curious]", "p2": "[curious]", "x2": "[curious]"}

HEADER = """# ElevenLabs script: The Visual Proof That Makes Inverse Trig Obvious

Paste one block per generation, in order: seven blocks (the hook, Studio's five chapters and the closing question).
Each block is under v3's 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV). Sending one joined file
also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | Your choice. **Joseff Novak** matches "You Can Rebuild All of Trig From This One Circle", which this film follows; Dan was the Riemann voice. |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | Default |

**This is Studio's voice-over word for word** (hook version 1 and its outline, 530 words), as chosen. Every piece of
maths is spelled the way the voice should say it, so no symbol can be misread: sin⁻¹(0.5) is "sine inverse of zero
point five", 1/√(1 − x²) is "one over the square root of one minus x squared", −90° is "minus ninety degrees", π/4 is
"pi over four", and so on (the full list is `SPELL` in `script_source.py`). The screen shows the notation.

**Before recording, decide the queried lines** in `research/STUDIO-AI-REVIEW.md` (the hook's last question is never
answered; "literally"; "curvature"; "belongs to Madhava"). If you change any line, tell Claude first: the script, this
file and the checks are rebuilt from `script_source.py`.

**Listen for:** "arc-sine" (one word, ARC-sine); "Madhava" (MAH-dhuh-vuh); "Kerala" (KEH-ruh-luh); "Leibniz"
(LIBE-nits); "eighty-nine point nine nine nine nine four degrees" read in full; "sixteen seventy-one" and "sixteen
seventy-three" as years. If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.
"""


def main():
    out = [HEADER]
    for i, (act, desc, items) in enumerate(src.ACTS, 1):
        out.append(f"## Act {i}: {act.title()} ({desc})\n")
        lines = []
        for j, (sid, text, pause, kind) in enumerate(items):
            if j and pause >= 1.4:
                lines.append("[long pause]")
            elif j and pause >= 0.8:
                lines.append("[pause]")
            clean = re.sub(r"\[\[[^\]]*\]\]", "", text)
            for k in getattr(src, "TTS_SPELL", ()):
                clean = clean.replace(k, src.SAY[k])
            lines.append((MOOD[sid] + " " if sid in MOOD else "") + clean)
        out.append("```\n" + "\n".join(lines) + "\n```\n")
    (HERE / "audio" / "ELEVENLABS-SCRIPT.md").write_text("\n".join(out))
    print("wrote audio/ELEVENLABS-SCRIPT.md")


if __name__ == "__main__":
    main()
