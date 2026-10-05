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
    ("h1", "You pick a door. The host opens another one. Goat.", 0.35),
    ("h2", "Should you switch? Most people say it doesn't matter.", 0.30),
    ("l1", "They're wrong. Switching wins two out of three times.", 0.50),
    ("b1a", "Your first pick wins one time in three.", 0.25),
    ("b1b", "So the other two doors hold two thirds, together.", 0.40),
    ("r1", "Now watch the host.", 0.30),
    ("b2a", "He knows where the car is. He always opens a goat.", 0.25),
    ("b2b", "That two thirds doesn't vanish. It slides onto the last door.", 0.50),
    ("r2", "Still not sure? Make it a hundred doors.", 0.30),
    ("b3a", "You pick one. He opens ninety-eight goats.", 0.35),
    ("b3b", "Would you really stay?", 0.60),
    ("c1", "I ran a thousand games. Staying won about one in three. Switching, two in three.", 0.50),
    ("cta", "Follow for more math your gut gets wrong.", 1.00),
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
    ap.add_argument("--voice", default="am_michael")
    ap.add_argument("--speed", type=float, default=1.08)
    ap.add_argument("--out", default=None, help="write narration+timeline here instead of audio/")
    args = ap.parse_args()

    global AUDIO
    if args.out: AUDIO = Path(args.out)
    kokoro = Kokoro(args.model, args.voices)
    AUDIO.mkdir(parents=True, exist_ok=True)
    if "+" in args.voice:  # blend: "am_fenrir+am_michael"
        a, b = args.voice.split("+"); args.voice = (kokoro.get_voice_style(a) + kokoro.get_voice_style(b)) / 2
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
    meta = {"voice": args.voice if isinstance(args.voice, str) else "blend", "speed": args.speed, "sample_rate": sr_out,
            "duration": round(len(audio) / sr_out, 3), "lines": timeline}
    (AUDIO / "timeline.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps({"duration": meta["duration"], "lines": len(timeline)}))


if __name__ == "__main__":
    main()
