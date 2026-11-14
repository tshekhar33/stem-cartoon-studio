"""Add short silences to the voiceover where the viewer is asked to guess.

    python3 tools/insert_pauses.py VOICEOVER.mp3 OUT.wav

ElevenLabs reads the two guess prompts without stopping, so the film adds digital silence in the
existing gaps after them (the recording's floor there is about -86 dBFS RMS, so nothing audible
drops out). The voice samples themselves are untouched and the result is lossless 16-bit WAV.
"""
import subprocess
import sys
import wave

SR = 44100
PAUSES = [   # (gap midpoint in the delivered file, seconds of silence added)
    (16.17, 1.20),    # after "Lock in a guess."
    (134.65, 0.60),   # after "...the big rectangle and the small one. Exactly."
    (181.15, 1.00),   # after "Same answer as log x, or different? Guess."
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
