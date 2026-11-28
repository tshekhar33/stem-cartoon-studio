#!/usr/bin/env python3
"""Write audio/ELEVENLABS-SCRIPT.md (what the owner pastes into ElevenLabs) from script_source.py: one block per act,
one sentence per line, cue tags stripped, pause tags from the planned pauses, a few v3 delivery tags.
Then check it: python3 tools/check_elevenlabs.py
Run: python3 projects/half_is_three/tools/export_elevenlabs.py"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)

MOOD = {"h6": "[curious]", "k11": "[curious]", "d7": "[curious]", "d13": "[curious]", "s4": "[amazed]",
        "p4": "[curious]", "x3": "[curious]"}

HEADER = """# ElevenLabs script: 1/2 = 3 (And It's Not A Trick)

Paste one block per generation, in order: six blocks (the hook, Studio's three chapters, the climax and the next
video's question). Each block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV).
Sending one joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Dan, Friendly Relaxed, the same settings as the determinants recording** (its file name shows stability 50, v3), so the channel keeps one voice |
| Speed | Default |

**This is Studio's voice-over word for word** (the outline from hook version 2, 520 words), as chosen. Every number is
already written as words, so nothing needs spelling.

**Before recording, decide the queried lines** in `research/STUDIO-AI-REVIEW.md`. One line is wrong as worded (act 5,
"that partner only exists when the clock size is a prime number": half also exists on a 9-hour clock). Its smallest
fix is printed under act 5; paste that block instead if you accept it. If you change any line, tell Claude: the
script, this file and the checks are rebuilt from `script_source.py`.

**Listen for:** "zero-point-five" read as "zero point five", not "zero five"; "six-hour" and "five-hour" as "six hour"
and "five hour"; "Two times three equals one" with a small lift on "one" (it is the surprise); the list "two, four,
zero, two, four, zero" evenly spaced, like a machine ticking. If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. If a word changes, tell Claude: the captions and the alignment
come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`, `[amazed]`), and replace
`[pause]` with `<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.
"""

# The smallest fix for the one wrong line, offered under its act (research/STUDIO-AI-REVIEW.md); not in script_source.
FIXES = {"p3": ("that partner only exists when the clock size is a prime number.",
                "that partner exists for every number only when the clock size is a prime number.")}


def main():
    out = [HEADER]
    for i, (act, desc, items) in enumerate(getattr(src, "ALL_ACTS", src.ACTS), 1):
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
        fixed = [ln for ln in lines]
        hit = False
        for sid, (old, new) in FIXES.items():
            for k, ln in enumerate(fixed):
                if old in ln:
                    fixed[k] = ln.replace(old, new); hit = True
        if hit:
            out.append("**The same block with the smallest fix** (the prime line; paste this one instead if you "
                       "accept it):\n")
            out.append("\n".join("> " + ln for ln in fixed) + "\n")
    (HERE / "audio" / "ELEVENLABS-SCRIPT.md").write_text("\n".join(out))
    print("wrote audio/ELEVENLABS-SCRIPT.md")


if __name__ == "__main__":
    main()
