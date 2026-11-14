"""Add short silences to the voiceover after the film's reveals.

    python3 tools/insert_pauses.py VOICEOVER.mp3 OUT.wav

ElevenLabs reads straight through every question (sentence gaps are 0.17-0.49 s), so the film adds
digital silence at the quietest 5 ms point of chosen gaps (the recording's floor there is -90.6 to
-95.5 dBFS RMS, so nothing audible drops out). Gaps with a higher floor (109.1 s at -73 dBFS,
101.2 s at -76, 88.4 s at -82) are left alone.
The voice samples themselves are untouched and the result is lossless 16-bit WAV.
"""
import subprocess
import sys
import wave

SR = 44100
PAUSES = [   # (quiet point in the delivered file, seconds of silence added)
    (10.151, 0.60),   # after "So why did we lose an entire dimension?"
    (15.402, 0.30),   # after "or is an entire direction missing?"
    (22.097, 0.60),   # after the three-arrow teaser question
    (41.393, 1.20),   # prediction 1: "can it take us anywhere genuinely new?"
    (82.168, 1.20),   # prediction 2: "or just a wider strip?"
    (118.021, 0.80),  # after "...that gives each point one address?"
    (125.081, 0.30),  # after "They meet exactly."
    (139.177, 0.40),  # before "That smallest complete set is a basis."
    (148.628, 0.50),  # after the subscribe line
    (155.993, 0.30),  # before "Final prediction."
    (163.139, 1.20),  # prediction 3: "Decide before the printer moves."
    (179.242, 0.40),  # before the closing paragraph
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


if __name__ == "__main__":
    main(*sys.argv[1:3])
