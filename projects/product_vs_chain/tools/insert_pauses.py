"""Add short silences to the voiceover after the film's reveals.

    python3 tools/insert_pauses.py VOICEOVER.mp3 OUT.wav

ElevenLabs reads straight through every reveal (paragraph gaps are 0.23-0.58 s), so the film adds
digital silence at the quietest 5 ms point of chosen gaps (the recording's floor there is -88 to
-90 dBFS RMS, so nothing audible drops out). The 228 s gap is skipped: its floor is only -66 dBFS.
The voice samples themselves are untouched and the result is lossless 16-bit WAV.
"""
import subprocess
import sys
import wave

SR = 44100
PAUSES = [   # (quiet point in the delivered file, seconds of silence added)
    (17.570, 0.50),   # after the three terms of the exact change are named
    (23.935, 0.40),   # after "It's really there."
    (39.320, 0.60),   # after "Exactly the true slope across that step."
    (63.935, 0.90),   # after "It was multiplied by a step that vanishes."
    (115.690, 0.60),  # after "So the product rule adds."
    (142.725, 0.80),  # after "The wrong answer, back again, doubled."
    (190.605, 0.40),  # before "Here's a test of that idea."
    (242.605, 0.60),  # after "The two that survive are the strips."
    (277.685, 0.50),  # before the last paragraph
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
