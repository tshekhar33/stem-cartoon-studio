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
    # ---- hook: explain, then twist (<10 s)
    # pauses follow LONGFORM_PLAYBOOK.md: 0.6 s default, 1.0 s after questions and payoffs, 1.6 s at chapter turns;
    # the two hook lines keep 0.5 s so the hard question starts near 8 s
    ("h1", "A can is just a rolled-up rectangle. Unroll the label, and not one square stretches.", 0.50),
    ("h2", "So why can't the same paper wrap a ball?", 0.50),
    ("h3", "Both are round. So what is the ball doing that a can never does?", 1.00),
    # ---- predict, test, first payoff
    ("p1", "Most people say a ball is just more curved.", 0.60),
    ("p2", "So take a straw. It curves far tighter than a football, and the paper still wraps it perfectly.", 0.60),
    ("p3", "So it's not how much it curves. It comes down to one number, and by the end you'll see it everywhere.", 1.00),
    ("p4", "I believed the more curved answer for years. Let's test it properly.", 1.60),
    # ---- paper's one rule; the can
    ("s1a", "Paper follows one rule. It can bend, but it can't stretch.", 0.60),
    ("s1b", "Draw squares on it. Roll it, curl it, fold it. Every square keeps its sides and its corners.", 0.60),
    ("s1c", "Roll it into a can, and the squares just curve around. Up the side, the lines stay perfectly straight.", 0.60),
    ("s1d", "That's why the label peels off as a flat rectangle. Around, times height. You know this one.", 1.00),
    ("s1e", "Quick guess. Can paper wrap a cone? It's pointy, and curved.", 0.60),
    ("s1f", "Yes. A party hat unrolls into a flat fan. Curved around, straight down the side, just like the can.", 1.60),
    # ---- the ball: too much paper, too little skin
    ("s2a", "Now press the same squares onto a ball.", 0.60),
    ("s2b", "The top is fine. But toward the edge, there's too much paper. It has nowhere to go, so it bunches into wrinkles.", 1.00),
    ("s2c", "Now go the other way. Peel a ball, and lay the skin flat. It splits into strips, with gaps between them.", 0.60),
    ("s2c2", "Globe makers have printed maps like this for five hundred years. Flat strips with gaps, glued on by hand.", 0.60),
    ("s2d", "Too much paper one way. Too little skin the other. Something about a ball doesn't add up.", 1.60),
    # ---- mid-video tease: the pizza slice
    ("t1", "Quick detour, one you've seen at every pizza place. A floppy slice droops.", 0.60),
    ("t2", "Curl it across the middle, and suddenly the tip stands straight.", 1.00),
    ("t3", "That's this exact rule. Bend one way, and the other way locks. Keep that slice in mind. We'll come back to it right after the ball.", 1.60),
    # ---- the string-circle test
    ("c1", "Here's the test that settles it. Pin down a string, and swing a circle.", 0.60),
    ("c2", "On paper, a string of length r draws a circle two pi r long. Same old formula.", 0.60),
    ("c3", "Swing the same string on the can. Two pi r again. Exactly. The can is secretly flat.", 1.00),
    ("c3b", "Guess before we swing it on the ball. Longer, shorter, or the same?", 1.00),
    ("c4", "Now on the ball. The circle comes up short. With this string, about a third short.", 1.00),
    ("c5", "That's the wrinkles. Paper brings two pi r of edge, and the ball only has room for less.", 0.60),
    ("c6", "And on a saddle, like a chip, the circle comes out too long. Paper would have to stretch, or tear.", 1.60),
    # ---- the one number
    ("n1", "So that's the number. How much a small circle falls short. Mathematicians call it curvature.", 1.00),
    ("n2", "Paper, zero. Can, zero. Ball, positive. Chip, negative.", 0.60),
    ("n2b", "And an ant could measure it without ever leaving the surface. Just a string, and a ruler.", 0.60),
    ("n2c", "Lettuce and coral grow too much edge, so they ruffle. That's curvature below zero.", 0.60),
    ("n3", "And here's why the straw fooled us. This curvature multiplies two directions.", 0.60),
    ("n4", "A can curves around, but not up. Anything times zero is zero, no matter how tight the curl.", 0.60),
    ("n5", "A ball curves both ways at once. That's what a can never does.", 1.00),
    ("n6", "It's the same number that makes a triangle on a ball add up to more than one eighty.", 1.60),
    # ---- tease paid off: the pizza
    ("z1", "Now, the pizza.", 0.60),
    ("z2", "A flat slice starts at zero. And bending without stretching can never change that number. Gauss proved it, and named it the remarkable theorem.", 1.00),
    ("z3", "So curl the slice across, and that direction curves. The other one has to stay at zero. Straight. No droop.", 1.00),
    ("z4", "It's the same trick in a tape measure, a page you hold curled at the edge, and a corrugated roof. Curve it across, and it stays stiff along.", 1.60),
    # ---- bigger consequence: maps; close
    ("m1", "And it's why every flat map of the Earth is wrong.", 0.60),
    ("m2", "The Earth is a ball. Paper is zero. No flat map can keep every distance.", 0.60),
    ("m3", "The usual map keeps shapes, and pays with size. Toward the poles, it blows the land up.", 0.60),
    ("m4", "Greenland looks as big as Africa. Africa is fourteen times bigger.", 1.00),
    ("m5", "Want the sizes right? Then cut the map like an orange peel. Gaps again, and Greenland shrinks back down.", 0.60),
    ("e1", "So paper wraps a can, because a can is secretly flat. A ball never is.", 1.00),
    ("e2", "Follow, and remember.", 0.20),
]
CHAPTERS = [("open", "h1"), ("paper", "s1a"), ("ball", "s2a"), ("tease", "t1"), ("circle", "c1"),
            ("number", "n1"), ("pizza", "z1"), ("maps", "m1")]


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
    ap.add_argument("--speed", type=float, default=1.00)  # long-form speed (LONGFORM_PLAYBOOK.md); Shorts use 1.08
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
            "duration": round(len(audio) / sr_out, 3), "lines": timeline,
            "chapters": [{"id": c, "first_line": l, "start": next(x["start"] for x in timeline if x["id"] == l)} for c, l in CHAPTERS]}
    (AUDIO / "timeline.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps({"duration": meta["duration"], "lines": len(timeline)}))


if __name__ == "__main__":
    main()
