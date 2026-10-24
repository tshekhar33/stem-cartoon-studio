"""Re-align one stretch of the voiceover where the whole-file alignment drifted.

    ~/.venv-align/bin/python tools/realign_span.py VOICEOVER.mp3 TIMINGS.json T0 T1 FIRST LAST

FIRST and LAST are the indices of the first and last script tokens spoken between T0 and T1
(choose T0 and T1 inside silences). The tokens are forced-aligned against that stretch alone, the
same way as tools/align_voiceover.py, and written back into TIMINGS.json in place.
"""
import json
import subprocess
import sys

from pocketsphinx import Decoder

from align_voiceover import EXTRA, FILLERS, spoken


def main(voice, timings, t0, t1, first, last):
    t0, t1, first, last = float(t0), float(t1), int(first), int(last)
    data = json.load(open(timings))
    toks = data["words"][first:last + 1]
    words = [w for t in toks for w in spoken(t["w"])]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t0}", "-t", f"{t1 - t0}", "-i", voice,
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], check=True, capture_output=True).stdout
    dec = Decoder(samprate=16000, lm=None)
    items = list(EXTRA.items())
    for i, (w, ph) in enumerate(items):
        dec.add_word(w, ph, i == len(items) - 1)
    dec.set_align_text(" ".join(words))
    dec.start_utt()
    dec.process_raw(raw, full_utt=True)
    dec.end_utt()
    segs = [(s.word, s.start_frame / 100 + t0, s.end_frame / 100 + t0) for s in dec.seg() if s.word not in FILLERS]
    i = 0
    for t in toks:
        parts = spoken(t["w"])
        for j, w in enumerate(parts):
            got = segs[i + j][0].split("(")[0]
            if got != w:
                sys.exit(f"alignment mismatch at {t['w']!r}: decoded {got!r}, expected {w!r}")
        t["s"], t["e"] = round(segs[i][1], 2), round(segs[i + len(parts) - 1][2], 2)
        i += len(parts)
    if i != len(segs):
        sys.exit(f"{len(segs) - i} decoded words left over")
    data["method"] += f"; tokens {first}-{last} re-aligned on {t0}-{t1} s alone"
    json.dump(data, open(timings, "w"), indent=0)
    print(f"re-aligned {len(toks)} tokens ({toks[0]['w']} .. {toks[-1]['w']}) on {t0}-{t1} s")


if __name__ == "__main__":
    main(*sys.argv[1:7])
