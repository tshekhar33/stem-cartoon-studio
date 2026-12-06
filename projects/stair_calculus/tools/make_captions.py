"""Write an SRT caption file from the word timings (the words are the script, as recorded).

    python3 tools/make_captions.py analysis/voiceover_v1_word_timings.json packaging/lg_captions_en.srt

Cues follow sentences (also broken at pauses of 0.6 s or more); a sentence too long for one
cue (two lines of at most 42 characters, at most 6 seconds) is split into near-equal parts.
A cue stays up at least 1 s when the next cue leaves room.
"""
import json
import math
import sys

MAX_CHARS, MAX_LINE, MAX_DUR, MIN_DUR, GAP = 84, 42, 6.0, 1.0, 0.6


def ts(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def two_lines(text):
    if len(text) <= MAX_LINE:
        return text
    spaces = [i for i, ch in enumerate(text) if ch == " "]
    cut = min(spaces, key=lambda i: max(i, len(text) - i - 1))   # most balanced pair of lines
    return text[:cut] + "\n" + text[cut + 1:]


def phrases(words):
    """Sentences, also broken at long pauses and paragraph changes."""
    out, cur = [], []
    for w in words:
        if cur and (w["s"] - cur[-1]["e"] >= GAP or w["p"] != cur[-1]["p"]):
            out.append(cur)
            cur = []
        cur.append(w)
        if w["w"].endswith((".", "?", "!", ":")):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def chunks(ph):
    """Split a phrase into the fewest near-equal cues that fit, so no cue is an orphan word."""
    length = len(" ".join(x["w"] for x in ph))
    n = max(math.ceil(length / MAX_CHARS), math.ceil((ph[-1]["e"] - ph[0]["s"]) / MAX_DUR), 1)
    while True:
        target, out, cur = length / n, [], []
        for w in ph:
            too_long = len(" ".join(x["w"] for x in cur + [w])) > target + 6 and len(out) < n - 1
            too_slow = cur and w["e"] - cur[0]["s"] > MAX_DUR      # slow counting ("one, one, one, ...")
            if cur and (too_long or too_slow):
                out.append(cur)
                cur = []
            cur.append(w)
        out.append(cur)
        texts = [" ".join(x["w"] for x in c) for c in out]
        if all(len(t) <= MAX_CHARS and max(len(l) for l in two_lines(t).split("\n")) <= MAX_LINE
               for t in texts) or n > 20:
            return out
        n += 1


def main(src, out):
    words = json.load(open(src))["words"]
    cues = [c for ph in phrases(words) for c in chunks(ph)]
    with open(out, "w") as f:
        for n, c in enumerate(cues, 1):
            end = c[-1]["e"]
            if n < len(cues):
                # linger a little (at least MIN_DUR on screen), never overlap the next cue or pass
                # the cue length limit
                end = min(max(end + 0.3, c[0]["s"] + MIN_DUR), cues[n][0]["s"], max(end, c[0]["s"] + MAX_DUR))
            else:
                end = max(end + 0.3, c[0]["s"] + MIN_DUR)
            f.write(f"{n}\n{ts(c[0]['s'])} --> {ts(end)}\n{two_lines(' '.join(x['w'] for x in c))}\n\n")
    print(f"{len(cues)} cues -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
