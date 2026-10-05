"""Write captions.srt from audio/timeline.json (one cue per spoken line, capped at the next onset).

Spoken number words are written back as numerals so captions match the screen.
"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPL = [("Zero point nine nine nine, repeating forever", "0.999…, repeating forever"),
        ("zero point nine repeating", "0.999…"), ("zero point three repeating", "0.333…"),
        ("Zero point nine nine", "0.99"), ("Zero point nine", "0.9"),
        ("zero point nine", "0.9"), ("zero point three, repeating", "0.333…, repeating"),
        ("One third", "One third (⅓)")]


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
