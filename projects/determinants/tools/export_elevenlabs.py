#!/usr/bin/env python3
"""Write audio/ELEVENLABS-SCRIPT.md (what the owner pastes into ElevenLabs) from script_source.py: one block per act,
one sentence per line, cue tags stripped, pause tags from the planned pauses, a few v3 delivery tags.
Then check it: python3 tools/check_elevenlabs.py
Run: python3 projects/determinants/tools/export_elevenlabs.py"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)

MOOD = {"h5": "[curious]", "a9": "[curious]", "o10": "[curious]", "x3": "[curious]"}

HEADER = """# ElevenLabs script: Determinants Are Way Weirder Than You Think

Paste one block per generation, in order: six blocks (the hook, Studio's three chapters, the climax and the closing
question). Each block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV). Sending one
joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags), or the model you used for the inverse trig film |
| Voice | **The same voice and settings as the inverse trig recording** (its file name shows stability 50, similarity 75), so the channel keeps one voice |
| Speed | Default |

**This is Studio's voice-over word for word** (hook version 1 and the outline, 379 words), as chosen. Only "2D" and
"3D" are spelled ("two D", "three D") so the voice cannot misread them; the screen shows the symbols.

**Before recording, decide the queried lines** in `research/STUDIO-AI-REVIEW.md` ("any transformation", "how many
dimensions … preserved", "an extra physical dimension", "a flat cross-product"). If you change any line, tell Claude
first: the script, this file and the checks are rebuilt from `script_source.py`.

**Listen for:** "parallelepiped" (par-uh-lel-uh-PIE-ped, stress on PIE); "two D" and "three D" as letters;
"counter-clockwise" in one breath; "determinant" (dee-TER-min-ant). If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. If a word changes, tell Claude: the captions and the alignment
come from this text.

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
