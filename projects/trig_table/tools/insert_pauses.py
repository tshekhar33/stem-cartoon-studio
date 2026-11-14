"""Add short silences to the voiceover where the film needs room to breathe.

    python3 tools/insert_pauses.py VOICEOVER.mp3 OUT.wav
    python3 tools/insert_pauses.py --timings RAW.json OUT.json

ElevenLabs reads straight through (paragraph gaps 0.3-0.4 s), so the film adds silence at the
quietest 5 ms point of chosen gaps (-70.8 to -75.1 dBFS there): a guess pause after the opening
question, the try-it countdown, and short breaths after the big reveals. The voice samples
themselves are untouched and the result is lossless 16-bit WAV. With --timings, the word timings
of the delivered file are shifted by the same pauses, so the paused voice never needs a second
alignment.
"""
import subprocess
import sys
import wave

SR = 44100
PAUSES = [   # (quiet point in the delivered file, seconds of silence added)
    (12.872, 1.40),   # the guess: after "Guess the angle at the first one."
    (37.055, 0.40),   # after the hook's promise "...trap pi."
    (68.740, 0.30),   # after "the sides are the ratios."
    (91.827, 0.50),   # after "And the third side is sine thirty."
    (129.789, 0.50),  # after "...lying on a single line."
    (174.159, 0.40),  # after "It's four equal shadows."
    (261.727, 0.40),  # after "No roots, nowhere to slip."
    (268.060, 5.00),  # the try-it countdown: after "Pause and try it."
    (293.460, 0.50),  # after "...it starts from sine thirty."
]


def main(src, out):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], check=True, capture_output=True).stdout
    pieces, last = [], 0
    for t, dur in PAUSES:
        cut = int(round(t * SR)) * 2
        pieces += [raw[last:cut], b"\x00\x00" * int(round(dur * SR))]
        last = cut
    pieces.append(raw[last:])
    with wave.open(out, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(b"".join(pieces))
    print(f"{len(raw) / 2 / SR:.3f} s -> {sum(map(len, pieces)) / 2 / SR:.3f} s, wrote {out}")


def shift_timings(src, out):
    import json
    data = json.load(open(src))
    for x in data["words"]:
        add = sum(dur for t, dur in PAUSES if t <= x["s"])
        x["s"], x["e"] = round(x["s"] + add, 2), round(x["e"] + add, 2)
    data["duration"] = round(data["duration"] + sum(d for _, d in PAUSES), 2)
    data["source"] += " + tools/insert_pauses.py"
    json.dump(data, open(out, "w"), indent=0)
    print(f"shifted {len(data['words'])} words by the {len(PAUSES)} pauses -> {out}")


if __name__ == "__main__":
    if sys.argv[1] == "--timings":
        shift_timings(*sys.argv[2:4])
    else:
        main(*sys.argv[1:3])
