"""Write captions.srt from audio/timeline.json (one cue per spoken line, capped at the next onset).

Spoken numbers are written as numerals so captions match the screen.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPL = [("two pi r", "2πr"), ("Two pi r", "2πr"), ("one eighty", "180°"), ("fourteen times", "14×"),
        ("five hundred years", "500 years"), ("Paper, zero. Can, zero.", "Paper, 0. Can, 0."),
        ("Anything times zero is zero", "Anything × 0 = 0"), ("below zero", "below 0"), ("starts at zero", "starts at 0"),
        ("stay at zero", "stay at 0"), ("Paper is zero.", "Paper is 0.")]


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
