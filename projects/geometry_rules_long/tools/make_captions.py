"""Write captions.srt from audio/timeline.json (one cue per spoken line, capped at the next onset).

Spoken numbers are written as numerals so captions match the screen.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPL = [("ninety degrees", "90°"), ("Ninety.", "90°."), ("ninety.", "90°."), ("ninety,", "90°,"), ("leaves ninety", "leaves 90°"),
        ("is ninety", "is 90°"), ("Two hundred seventy degrees", "270°"), ("Thirty-five plus one forty-five is one eighty", "35° + 145° = 180°"),
        ("Thirty-five", "35°"), ("One forty-five", "145°"), ("one eighty", "180°"), ("One eighty", "180°"),
        ("Two alpha plus two beta", "2α + 2β"), ("Alpha plus beta", "α + β"), ("Alpha and alpha", "α and α"), ("Beta and beta", "β and β"),
        ("Alpha grows, beta shrinks", "α grows, β shrinks"), ("Two x plus two y", "2x + 2y"), ("x plus y", "x + y"),
        ("Sixty percent", "60%"), ("sixty percent", "60%"), ("Three down, two left. Three to two", "3 down, 2 left. 3 : 2"),
        ("Twenty-four", "24"), ("Six by four", "6 × 4"), ("Base times height", "Base × height"),
        ("One. Two. Three. Four.", "1. 2. 3. 4."), ("Rule one", "Rule 1"), ("Rule two", "Rule 2"), ("Rule three", "Rule 3"),
        ("Rule four", "Rule 4"), ("Rule five", "Rule 5"), ("Rule six", "Rule 6"), ("Rule seven", "Rule 7"),
        ("rule one", "rule 1"), ("rule two", "rule 2"), ("rule three", "rule 3"), ("rule four", "rule 4"),
        ("rules one and two", "rules 1 and 2")]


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
