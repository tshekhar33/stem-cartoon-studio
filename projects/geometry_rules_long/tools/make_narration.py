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
    # ---- cold open: explain (the corner never breaks), twist (on a ball it does: thumbnail B), hard question
    # pauses follow LONGFORM_PLAYBOOK.md: 0.6 s default, 1.0 s after questions and payoffs, 1.6 s at chapter turns;
    # the two hook lines keep 0.5 s so the twist starts near 6.5 s
    ("o1", "This corner is ninety degrees. Push it anywhere on the circle.", 0.50),
    ("o2", "Still ninety. It never breaks.", 0.50),
    ("o3", "But draw a triangle on a ball, and you get ninety, ninety, ninety. Two hundred seventy degrees.", 1.00),
    ("o4", "So what is flat paper secretly doing for every rule you learned?", 1.00),
    ("o5", "Here are seven geometry rules that never break on flat paper. I'll attack each one, and find the single move that makes it unbreakable.", 0.60),
    ("o6", "And at the end, you'll see the one thing all seven need, and why a ball takes it away.", 1.60),
    # ---- rule 1: Thales
    ("a1", "Rule one is this corner. Most people memorize it. I only believed it after one extra line.", 0.60),
    ("a2", "Connect the center to the point. Every radius has the same length, so now there are two isosceles triangles.", 0.60),
    ("a3", "Two equal angles here. Alpha and alpha. Two here. Beta and beta.", 0.60),
    ("a4", "The big triangle holds all four. Two alpha plus two beta is one eighty.", 0.60),
    ("a5", "Halve it. Alpha plus beta is ninety. And that's exactly the corner.", 1.00),
    ("a6", "Drag the point. Alpha grows, beta shrinks, and the sum never leaves ninety.", 0.60),
    ("a6b", "The only exception is the two ends, where there's no triangle at all.", 0.60),
    ("a7", "But move one end off the diameter, and the ninety is gone.", 1.60),
    # ---- rule 2: inscribed angle
    ("b1", "Thirty-five. Thirty-five. Thirty-five. A different number, but still the same at every point.", 0.60),
    ("b2", "Rule two. Any chord gives one angle all along the edge, and it's exactly half the angle at the center.", 0.60),
    ("b3", "Same move. Connect the center. Isosceles again. X and x. Y and y.", 0.60),
    ("b4", "Slide the pieces to the center. Two x plus two y fill it. The edge only gets x plus y. Exactly half.", 1.00),
    ("b5", "Now open the chord into a diameter. The center is one eighty, so the edge is ninety. Rule one was rule two all along.", 1.00),
    ("b6", "Drop below the chord, though, and you measure the other side. One forty-five.", 0.60),
    ("b7", "Thirty-five plus one forty-five is one eighty. So four points on a circle always make opposite corners that add up to one eighty.", 1.00),
    ("b8", "And notice: both proofs so far leaned on a triangle adding up to one eighty.", 1.60),
    # ---- rule 3: triangle sum
    ("c1", "Rule three. Every triangle adds up to one eighty.", 0.60),
    ("c2", "Stretch it. Squash it. Make it skinny. One eighty, every time.", 0.60),
    ("c2b", "Tear off the three corners and line them up. A perfectly straight line.", 0.60),
    ("c2c", "But that only shows it's true. Not why.", 0.60),
    ("c3", "So why? Draw one line through the top corner, parallel to the base.", 0.60),
    ("c4", "Each bottom angle has a twin up top. Same Z shape, same angle.", 0.60),
    ("c5", "All three sit on one straight line. One eighty.", 1.00),
    ("c6", "Remember that parallel line. Three more rules are built on it, and it's the one step that can fail.", 1.60),
    # ---- rule 4: basic proportionality (equal steps)
    ("d1", "Rule four. A short side, and a long side. Lines parallel to the base.", 0.60),
    ("d2", "One. Two. Three. Four. Every one hits both sides at the same mark.", 0.60),
    ("d3", "Sixty percent down here means sixty percent down there.", 0.60),
    ("d4", "Here's why. Slide copies of the tiny top triangle down. The gaps are the same triangle, flipped. They tile the whole thing.", 0.60),
    ("d5", "So both sides split into equal steps. Three down, two left. Three to two, on both sides.", 1.00),
    ("d5b", "And if the line lands between the marks? Use smaller tiles. The steps still line up.", 0.60),
    ("d6", "And a line exactly halfway joins the two midpoints, and it's exactly half the base. Keep that one.", 1.60),
    # ---- rule 5: Varignon
    ("e1", "Rule five. Take any messy four-sided shape, and join the midpoints of its sides.", 0.60),
    ("e2", "A perfect parallelogram. Drag any corner. It never breaks, even when the shape caves in.", 1.00),
    ("e3", "Why? Draw one diagonal. In each triangle, the midpoint line runs parallel to it, and half as long. That's rule four.", 0.60),
    ("e4", "So opposite sides are twins. Equal, and parallel. The other diagonal does the same for the other pair.", 1.00),
    ("e5", "Bonus: its area is exactly half the messy shape, as long as the edges don't cross.", 1.60),
    # ---- rule 6: same base, same parallels, same area
    ("f1", "Rule six. Lean a parallelogram as far as you like. Twenty-four squares. Twenty-four. Twenty-four.", 0.60),
    ("f2", "Same base, same height, same area.", 0.60),
    ("f2b", "Smooth out the steps, and you get a slanted parallelogram.", 0.60),
    ("f3", "Cut the triangle off this end. Slide it to the other side. It fits perfectly.", 0.60),
    ("f4", "Now it's a rectangle. Six by four. The area never changed.", 1.00),
    ("f5", "The catch? Lift the top line, and the area grows. The height is the whole secret.", 1.60),
    # ---- rule 7: Viviani
    ("g1", "Rule seven. An equilateral triangle, and a point anywhere inside. Measure straight to each side.", 0.60),
    ("g2", "Drag the point. Pull it toward one side, and the others grow to cover it. The total never changes.", 0.60),
    ("g3", "Connect the point to the corners. Now there are three smaller triangles, each on a full side, each as tall as one distance.", 0.60),
    ("g4", "Their areas add up to the whole triangle. The side is the same every time, so it cancels. The three distances add up to the height.", 1.00),
    ("g5", "Step outside, and the total overshoots. It only works inside.", 1.60),
    # ---- finale: the hidden dependency (flat paper), the sphere, the consequence
    ("h1", "Seven rules. Not one of them broke.", 0.60),
    ("h2", "But look at what the proofs used. A parallel line. A slide. Base times height. Every one of them needs flat paper.", 0.60),
    ("h3", "Now, back to that triangle on a ball.", 0.60),
    ("h4", "Ninety. Ninety. Ninety. Two hundred seventy degrees.", 1.00),
    ("h5", "On a sphere there are no parallel lines. Two lines that both start straight up still crash at the pole. That one step fails, and rule three falls.", 0.60),
    ("h5b", "And the bigger the triangle, the more its angles add up to.", 0.60),
    ("h6", "And rules one and two were built on rule three, so they fall with it.", 0.60),
    ("h7", "Which means you can tell whether your world is flat without ever leaving it. Add up the angles of a triangle.", 1.00),
    ("h8", "On flat paper, these seven never break. Follow, and remember.", 0.20),
]
CHAPTERS = [("open", "o1"), ("rule1", "a1"), ("rule2", "b1"), ("rule3", "c1"), ("rule4", "d1"),
            ("rule5", "e1"), ("rule6", "f1"), ("rule7", "g1"), ("finale", "h1")]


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
