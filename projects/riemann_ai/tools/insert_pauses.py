"""Add short silences to the voiceover where the viewer is asked to guess.

    python3 tools/insert_pauses.py VOICEOVER.mp3 OUT.wav

ElevenLabs reads the two guess prompts and the question turns without stopping (every paragraph
gap is 0.2-0.55 s), so the film adds digital silence at the midpoints of those existing gaps (the
recording's floor there is -85 to -87 dBFS RMS, so nothing audible drops out). The voice samples themselves are untouched and the result is lossless 16-bit WAV.
"""
import subprocess
import sys
import wave

SR = 44100
PAUSES = [   # (gap midpoint in the delivered file, seconds of silence added)
    (16.30, 1.20),    # after "Lock it in." (bet 1)
    (126.38, 1.00),   # after "Make a guess." (bet 2)
    (137.75, 0.50),   # after "But what if one is off the line?"
    (177.25, 0.50),   # after "So how far off the line could a zero be?"
    (219.79, 0.40),   # after "There are two walls."
    (291.62, 0.60),   # before the last line, "What's hiding in it?"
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
