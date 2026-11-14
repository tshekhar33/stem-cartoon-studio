"""Write the Short's English captions (SRT) from its own word timings.

    python3 tools/make_captions.py OUT.srt

Uses the long film's cue builder (projects/radians_long/tools/make_captions.py) with shorter
lines for a vertical frame: at most 2 x 32 characters and 4 s per cue. The words are the owner's
recording, re-timed onto the Short's clock by src/short_timeline.py, so the captions match the
voice exactly.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "src"))
from short_timeline import WORDS  # noqa: E402

spec = importlib.util.spec_from_file_location("long_captions", HERE.parent / "radians_long/tools/make_captions.py")
cap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cap)
cap.MAX_CHARS, cap.MAX_LINE, cap.MAX_DUR = 64, 32, 4.0


def main(out):
    words = [{"w": x["w"], "s": x["s"], "e": x["e"], "p": x["seg"]} for x in WORDS]
    cues = [c for ph in cap.phrases(words) for c in cap.chunks(ph)]
    with open(out, "w") as f:
        for n, c in enumerate(cues, 1):
            end = c[-1]["e"]
            if n < len(cues):
                end = min(end + 0.3, cues[n][0]["s"])
            f.write(f"{n}\n{cap.ts(c[0]['s'])} --> {cap.ts(end)}\n{cap.two_lines(' '.join(x['w'] for x in c))}\n\n")
    print(f"{len(cues)} cues -> {out}")


if __name__ == "__main__":
    main(sys.argv[1])
