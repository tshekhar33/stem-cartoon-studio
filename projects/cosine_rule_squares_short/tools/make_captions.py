"""Write captions.srt from audio/timeline.json (one cue per spoken line, capped at the next onset).

Spoken number words are written back as numerals so captions match the screen.
"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPL = [("Twenty-five plus sixteen was forty-one", "25 + 16 was 41"), ("sixty-one", "61"), ("Twenty is", "20 is"), ("is five", "is 5"), ("is two", "is 2"), ("Five times two, twice, is twenty", "5 × 2, twice, is 20"), ("the twenty away. Twenty-one", "the 20 away. 21"), ("ninety degrees", "90°"), ("four times the cosine of the angle", "4 × the cosine of the angle"), ("a squared, plus b squared, minus two a b cos C", "a² + b² − 2ab cos C")]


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
