"""Add short silences to the voiceover where the film needs room to breathe.

    python3 tools/insert_pauses.py VOICEOVER.mp3 OUT.wav
    python3 tools/insert_pauses.py --timings RAW.json OUT.json

ElevenLabs reads straight through (paragraph gaps 0.3-0.45 s), so the film adds silence at the
quietest 5 ms point of chosen gaps (-69.6 to -73.5 dBFS there): the long one is the try-it
countdown. The voice samples themselves are untouched and the result is lossless 16-bit WAV.
With --timings, the word timings of the delivered file are shifted by the same pauses, so the
paused voice never needs a second alignment.
"""
import subprocess
import sys
import wave

SR = 44100
PAUSES = [   # (quiet point in the delivered file, seconds of silence added)
    (23.764, 0.40),   # after the hook: "the product is exactly one."
    (91.147, 0.50),   # after "Area, still one.": the rectangle settles
    (131.242, 0.40),  # after the searched proof's "Done."
    (233.097, 0.40),  # after the 2019 answer
    (257.472, 5.00),  # the try-it countdown: after "Pause and try it."
    (294.087, 0.60),  # before the topper bonus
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
