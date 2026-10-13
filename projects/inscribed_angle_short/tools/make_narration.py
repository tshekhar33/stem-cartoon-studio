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
    ("h1", "These five angles look different.", 0.20),
    ("h2", "They're identical. Thirty-five degrees, every single one.", 0.30),
    ("h3", "Drag any one. It won't budge.", 0.40),
    ("l1", "It's the rule hiding behind Thales' ninety degrees. And one line explains it.", 0.35),
    ("b1a", "Connect the center to the point and both ends.", 0.25),
    ("b1b", "Every radius is equal, so you get two isosceles triangles. X and x. Y and y.", 0.45),
    ("r1", "Now slide them to the center.", 0.30),
    ("b2a", "The two x's fill this angle exactly. Two x.", 0.25),
    ("b2b", "The two y's fill the other side. Two y.", 0.30),
    ("b2c", "So the center gets two x plus two y. The edge only gets x plus y. Exactly half.", 0.40),
    ("b2d", "Seventy at the center means thirty-five at every point on the edge.", 0.70),
    ("r2", "So what if the center angle is one eighty?", 0.30),
    ("b3a", "Half of one eighty is ninety. That's Thales. It was this rule all along.", 0.45),
    ("b3b", "Drop below the chord, though, and you measure the other side. One forty-five.", 0.45),
    ("cta", "Follow, and remember.", 0.20),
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
