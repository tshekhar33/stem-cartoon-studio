"""Generate narration line-by-line with local Kokoro TTS and write a timeline.

Usage:
    python tools/make_narration.py --model <kokoro-v1.0.onnx> --voices <voices-v1.0.bin>

Outputs (in ../audio):
    narration.wav   mono 24 kHz, all lines with the authored pauses
    timeline.json   [{id, text, start, end}] in seconds on the narration clock
"""
import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

HERE = Path(__file__).resolve().parent
AUDIO = HERE.parent / "audio"

LEAD_IN = 0.0  # the voice hook starts on frame 0
LINES = [
    ("h1", "Zero point nine nine nine, repeating forever, is exactly one.", 0.25),
    ("h2", "Not almost one. Exactly one.", 0.45),
    ("l1", "Most people bet it's a tiny bit smaller. I did too.", 0.30),
    ("l2", "But one zoom settles it.", 0.50),
    ("b1a", "If two numbers are different, there's a gap between them. So let's measure the gap.", 0.30),
    ("b1b", "Zero point nine misses one by a tenth.", 0.25),
    ("b1c", "Zero point nine nine, by a hundredth.", 0.25),
    ("b1d", "Every new nine makes the gap ten times smaller.", 0.35),
    ("b1e", "With nines that never stop, the gap is smaller than any number you can name. The only gap that small is zero.", 0.90),
    ("r1", "Still think there's room in there? Try to squeeze a number in.", 0.40),
    ("b2a", "Anything between them must start with zero point nine.", 0.25),
    ("b2b", "The next digit has to be nine. And the next.", 0.25),
    ("b2c", "Every digit is forced. You just wrote zero point nine repeating again.", 0.90),
    ("r2", "And you can check this in three seconds.", 0.40),
    ("b3a", "One third is zero point three, repeating.", 0.30),
    ("b3b", "Multiply both sides by three.", 0.30),
    ("b3c", "Three thirds is one. Three times zero point three repeating is zero point nine repeating.", 0.90),
    ("c1", "So in the real numbers, it isn't creeping toward one. It's one, written a different way.", 0.50),
    ("cta", "Follow. Next, the same zoom shows what a derivative really is.", 1.20),
]


def trim(x, sr, thresh=0.004, pad=0.03):
    idx = np.where(np.abs(x) > thresh)[0]
    if len(idx) == 0:
        return x
    a = max(0, idx[0] - int(pad * sr))
    b = min(len(x), idx[-1] + int(pad * sr))
    return x[a:b]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--voices", required=True)
    ap.add_argument("--voice", default="af_heart")
    ap.add_argument("--speed", type=float, default=1.08)
    args = ap.parse_args()

    kokoro = Kokoro(args.model, args.voices)
    AUDIO.mkdir(exist_ok=True)
    chunks, timeline, t = [], [], LEAD_IN
    sr_out = None
    if LEAD_IN:
        chunks.append(np.zeros(int(LEAD_IN * 24000), dtype=np.float32))
    for lid, text, pause in LINES:
        samples, sr = kokoro.create(text, voice=args.voice, speed=args.speed, lang="en-us")
        sr_out = sr
        samples = trim(np.asarray(samples, dtype=np.float32), sr)
        dur = len(samples) / sr
        timeline.append({"id": lid, "text": text, "start": round(t, 3), "end": round(t + dur, 3)})
        chunks.append(samples)
        chunks.append(np.zeros(int(pause * sr), dtype=np.float32))
        t += dur + pause
    audio = np.concatenate(chunks)
    sf.write(AUDIO / "narration.wav", audio, sr_out)
    meta = {"voice": args.voice, "speed": args.speed, "sample_rate": sr_out,
            "duration": round(len(audio) / sr_out, 3), "lines": timeline}
    (AUDIO / "timeline.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps({"duration": meta["duration"], "lines": len(timeline)}))


if __name__ == "__main__":
    main()
