#!/usr/bin/env python3
"""Write audio/ELEVENLABS-SCRIPT.md (what the owner pastes into ElevenLabs) from script_source.py: one block per act,
one sentence per line, cue tags stripped, pause tags from the planned pauses, a few v3 delivery tags.
Then check it: python3 tools/check_elevenlabs.py
Run: python3 projects/trig_shortcut/tools/export_elevenlabs.py"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)

MOOD = {"h5": "[curious]", "s9": "[curious]", "g10": "[curious]", "k1": "[serious]", "c3": "[curious]"}

HEADER = """# ElevenLabs script: The Chain Rule Is Way Weirder Than You Think

Paste one block per generation, in order: five blocks, one per act (the hook and Studio's chapters). Each block is
under v3's 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV) and name the files `act1_hook` …
`act5_close`. Sending one joined file
also works. Do not add gaps between acts: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Joseff Novak**, the voice of the trig and signed-area films |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | Default |

**This is Studio's script word for word** (package 3, hook version 2 and its outline, 432 words), as chosen. Two
symbols are spelled as the voice should say them: Studio's `du/dx` is written `d-u d-x`, and `u` is the letter u.
Keep the pause tags: the last two recordings ran at about 163 words a minute whatever the Speed setting, and the
picture needs its silences. The edit also inserts the payoff silences at sentence boundaries.

**Listen for:** "d-u d-x" said as letters ("dee-you dee-ex"), "u" said as the letter, "Leibniz's" said
"LIBE-nits-iz". If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]` …), and replace `[pause]` with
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
            lines.append((MOOD[sid] + " " if sid in MOOD else "") + clean)
        out.append("```\n" + "\n".join(lines) + "\n```\n")
    (HERE / "audio" / "ELEVENLABS-SCRIPT.md").write_text("\n".join(out))
    print("wrote audio/ELEVENLABS-SCRIPT.md")


if __name__ == "__main__":
    main()
