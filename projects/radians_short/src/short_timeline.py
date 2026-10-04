"""The Short's edit: which phrases of the long film's recording it uses and where they land.

Both the audio builder and the scene import this module, so a cue written as a phrase lands
on the same frame in picture and sound. Times are seconds on the Short's own clock.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]          # projects/
LONG = ROOT / "radians_long"
SOURCE_WORDS = json.load(open(LONG / "analysis/voiceover_v1_word_timings.json"))["words"]
VOICE = LONG / "public/audio/voiceover_elevenlabs_adam_v1.mp3"

FPS = 60

# (first word, last word, gap before the first word); indices into SOURCE_WORDS
SEGMENTS = [
    (0, 13, None),    # Your calculator has one setting that quietly breaks a rule every calculus student memorises.
    (14, 15, 0.25),   # Grab it.
    (16, 17, 0.25),   # Radian mode.
    (18, 23, 0.22),   # Sine of zero point zero one.
    (24, 31, 0.25),   # You get back almost exactly what you typed.
    (32, 40, 0.25),   # Now switch to degrees and type the same thing.
    (41, 47, 0.25),   # Before you press equals, guess: same answer?
    (48, 50, 0.90),   # Fifty-seven times smaller.          (a held beat for the guess)
    (51, 67, 0.90),   # That fifty-seven is why ... in one mode and not the other.   (silence on the result)
    (93, 109, 0.45),  # And once you see where the fifty-seven comes from, you'll never need to memorise the rule again.
]
END_HOLD = 2.2       # call to action after the last word


def _build():
    words, slices = [], []
    prev_end = None
    for k, (a, b, gap) in enumerate(SEGMENTS):
        first, last = SOURCE_WORDS[a], SOURCE_WORDS[b]
        offset = 0.0 if gap is None else prev_end + gap - first["s"]
        # pads reach into the source's own silence, never into a neighbouring word
        before = SOURCE_WORDS[a - 1]["e"] if a > 0 else None
        after = SOURCE_WORDS[b + 1]["s"] if b + 1 < len(SOURCE_WORDS) else None
        src_in = 0.0 if before is None else max(first["s"] - 0.08, (before + first["s"]) / 2)
        src_out = last["e"] + 0.20 if after is None else min(last["e"] + 0.20, (last["e"] + after) / 2)
        slices.append({"src_in": src_in, "src_out": src_out, "at": src_in + offset})
        for w in SOURCE_WORDS[a:b + 1]:
            words.append({"w": w["w"], "s": w["s"] + offset, "e": w["e"] + offset, "seg": k})
        prev_end = last["e"] + offset
    return words, slices


WORDS, SLICES = _build()
DURATION = round((WORDS[-1]["e"] + END_HOLD) * FPS) / FPS


def w(phrase, after=0.0, end=False):
    """Short time of the first occurrence of `phrase` (whitespace-separated words) after `after`."""
    toks = phrase.split()
    norm = lambda s: s.lower().strip(".,:;?!")
    for i in range(len(WORDS) - len(toks) + 1):
        if WORDS[i]["s"] < after - 1e-6:
            continue
        if all(norm(WORDS[i + j]["w"]) == norm(t) for j, t in enumerate(toks)):
            return WORDS[i + len(toks) - 1]["e"] if end else WORDS[i]["s"]
    raise KeyError(phrase)


if __name__ == "__main__":
    for x in WORDS:
        print(f'{x["s"]:7.3f} {x["e"]:7.3f}  {x["w"]}')
    print("duration", DURATION, "frames", round(DURATION * FPS))
    for s in SLICES:
        print({k: round(v, 3) for k, v in s.items()})
