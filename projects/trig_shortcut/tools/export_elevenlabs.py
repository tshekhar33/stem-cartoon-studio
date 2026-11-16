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

MOOD = {"h7": "[curious]", "s7": "[curious]", "t5": "[serious]", "t9": "[curious]", "k8": "[warm]", "c2": "[curious]"}

HEADER = """# ElevenLabs script: The Trig Shortcut That Feels Like Cheating

Paste one block per generation, in order: six blocks, one per act. Each block is under v3's 3,000-character limit.
Export MP3 at 192 kbps or higher (or WAV) and name the files `act1_hook` … `act6_close`. Sending one joined file
also works. Do not add gaps between acts: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Liam**, the voice of the hyperbolic functions and three-slopes films |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | **0.88** if your model shows the Speed slider; otherwise leave the default |

**Why slower.** Your last three films ran at 168–183 words a minute; this script is planned for about 140, with a
silence after each result (`STUDIO-PLAYBOOK.md` section 10). The edit inserts those silences at sentence boundaries
even if the voice runs on, so the pause tags help but are not critical.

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
