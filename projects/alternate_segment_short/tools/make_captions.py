"""Write captions.srt from audio/timeline.json (one cue per spoken line, capped at the next onset).

Spoken number words are written back as numerals so captions match the screen.
"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPL = [("fifty degrees", "50°"), ("Still fifty", "Still 50°"), ("is ninety", "is 90°"), ("at ninety too", "at 90° too"),
        ("both fifty-degree angles are ninety, minus the same forty", "both 50° angles are 90°, minus the same 40°"),
        ("is one thirty", "is 130°")]


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


tl = json.loads((HERE / "audio" / "timeline.json").read_text())["lines"]
out = []
for i, l in enumerate(tl):
    text = l["text"]
    for a, b in REPL:
        text = text.replace(a, b)
    end = min(l["end"] + .25, tl[i + 1]["start"]) if i + 1 < len(tl) else l["end"] + .6
    out.append(f"{i+1}\n{ts(l['start'])} --> {ts(end)}\n{text}\n")
(HERE / "captions.srt").write_text("\n".join(out))
print(len(out), "cues")
