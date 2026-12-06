#!/usr/bin/env python3
"""Write audio/ELEVENLABS-SCRIPT.md (what the owner pastes into ElevenLabs) from script_source.py: one block per act,
one sentence per line, cue tags stripped, pause tags from the planned pauses, a few v3 delivery tags.
Then check it: python3 tools/check_elevenlabs.py
Run: python3 projects/pi_fraction/tools/export_elevenlabs.py"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)

MOOD = {"h3": "[amazed]", "h4": "[curious]", "g6": "[amazed]", "z2": "[amazed]", "p1": "[curious]", "p5": "[amazed]",
        "x1": "[curious]"}

HEADER = """# ElevenLabs script: This Fraction Fakes π to 6 Decimal Places (map-of-maths film 2)

Paste one block per generation, in order: five blocks (the hook, the measuring game, how close, the game no fraction
can win, the next question). Every block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or
WAV). Sending one joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Dan, Friendly Relaxed, the same settings as the hub and film 1** (stability 50, similarity 75), so the series keeps one voice |
| Speed | Default |

**Drafted by Claude** to the series brief, 431 words for a film of about 3:30 (`series/map_of_maths/SERIES-PLAN.md`,
film 2). Every number is written as words. One name is spelled the way it should sound: "Zoo Chong-jur" is Zu Chongzhi
(the captions keep the real spelling).

**Listen for:**
- "pi" as "pie", every time;
- "Zoo Chong-jur" (Zu Chongzhi, a Chinese name);
- "two hundred and ninety-two" said clearly, both times;
- "three fifty-five over one thirteen" as "three-fifty-five over one-thirteen";
- a small lift on the surprises: "and jams", "two hundred and ninety-two times", "never a fraction of its side".

If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`, `[amazed]`), and replace
`[pause]` with `<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.
"""

# The smallest fix for the one wrong line, offered under its act (research/STUDIO-AI-REVIEW.md); not in script_source.
FIXES = {}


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
