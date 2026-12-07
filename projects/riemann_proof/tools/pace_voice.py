"""Natural pacing for the owner's recording: lossless silences inside the existing gaps (v2, owner 2026-12-07:
"long form video pacing at this much faster level make viewer leave ... include most necessary short and long pauses").

    ~/.venv-manim/bin/python tools/pace_voice.py

The ElevenLabs read leaves only ~0.28 s after a sentence and ~0.29 s between paragraphs. Every gap is widened to a
target length, measured from the end of one word to the start of the next:
  after a sentence ............ 0.62 s   (0.50 s inside the hook, which must keep moving)
  after a question ............ 0.80 s
  between paragraphs .......... 1.40 s   (chapter changes)
  after an aha line ........... the value in AHA (0.8 - 1.8 s) so the picture can land
The silence is inserted at the quietest 10 ms inside the gap, so no word is touched. Commas are left as read.

Reads public/audio/voiceover_owner_v1.mp3 + analysis/word_timings_v1.json (the unedited read); writes
public/audio/voiceover_owner_v1_paced_v2.wav and analysis/word_timings_v2_paced.json (with the pad list, so
src/timeline.py can map old film times to new ones).
"""
import json
import pathlib
import subprocess

import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "public/audio/voiceover_owner_v1.mp3"
DST = ROOT / "public/audio/voiceover_owner_v1_paced_v2.wav"
TIM = ROOT / "analysis/word_timings_v1.json"
OUT = ROOT / "analysis/word_timings_v2_paced.json"

SENT, SENT_HOOK, QUES, PARA = 0.62, 0.50, 0.80, 1.40
HOOK_END = 32.0
# (word as written, the word after it) -> total gap in seconds
AHA = {("yes.", "On"): 0.8, ('hypothesis."', "Attached"): 0.9, ("sentence.", "Every"): 0.8, ("line.", "So"): 1.0,
       ("fall?", "Prime"): 1.6, ("numbers.", "Then,"): 1.5, ("29.", "How"): 1.0, ("predictable?", "In"): 1.0,
       ("place.", "And"): 0.9, ("wave.", "So"): 1.8, ("started.", "That"): 0.8, ("zero.", "Climb"): 1.2,
       ("line.", "But"): 1.5, ("break?", "Each"): 1.0, ("control.", "Zeros"): 1.0, ("pattern.", "Keep"): 1.6,
       ("inside.", "Now"): 1.0, ("is.", "And"): 1.5, ("drift.", "So,"): 1.5, ("trust.", "A"): 0.9,
       ("awe.", "On"): 0.8, ("checks.", "So"): 1.6, ("things.", "Proof"): 0.9, ("first.", "No"): 1.3,
       ('today."', "The"): 1.5, ("dollars?", "I"): 1.0}


def target(a, b):
    if (a["w"], b["w"]) in AHA:
        return AHA[(a["w"], b["w"])]
    if b["p"] != a["p"]:
        return PARA
    end = a["w"].rstrip('"')
    if end.endswith("?"):
        return QUES
    if end.endswith((".", "!")):
        return SENT_HOOK if a["e"] < HOOK_END else SENT
    return None


def main():
    d = json.loads(TIM.read_text())
    words = d["words"]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(SRC), "-f", "f32le", "-ac", "1", "-ar", "44100", "-"],
                         check=True, capture_output=True).stdout
    sr = 44100
    x = np.frombuffer(raw, np.float32)
    pads = []
    for a, b in zip(words, words[1:]):
        tg = target(a, b)
        if tg is None:
            continue
        gap = b["s"] - a["e"]
        add = round(tg - gap, 3)
        if add <= 0.02:
            continue
        i0, i1 = int(a["e"] * sr), int(b["s"] * sr)
        hop = int(0.01 * sr)
        if i1 - i0 > 2 * hop:
            rms = [np.sqrt(np.mean(x[k:k + hop] ** 2)) for k in range(i0, i1 - hop, hop)]
            at = (i0 + hop * int(np.argmin(rms)) + hop // 2) / sr
        else:
            at = (a["e"] + b["s"]) / 2
        pads.append((round(at, 4), add))
    out, pos = [], 0
    for t, dur in pads:
        i = int(round(t * sr))
        out += [x[pos:i], np.zeros(int(round(dur * sr)), np.float32)]
        pos = i
    out.append(x[pos:])
    y = np.concatenate(out)
    sf.write(DST, y, sr, subtype="PCM_16")

    def m(t):
        return t + sum(dur for p, dur in pads if t >= p)

    for wd in words:
        wd["s"], wd["e"] = round(m(wd["s"]), 3), round(m(wd["e"]), 3)
    d["duration"] = round(len(y) / sr, 3)
    d["pads"] = [[p, dur] for p, dur in pads]
    d["method"] += "; paced v2 (tools/pace_voice.py)"
    OUT.write_text(json.dumps(d, indent=1))
    print(f"{len(x) / sr:.2f}s -> {len(y) / sr:.2f}s, {len(pads)} pauses, +{sum(p[1] for p in pads):.2f}s")


if __name__ == "__main__":
    main()
