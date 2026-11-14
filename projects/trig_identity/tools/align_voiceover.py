"""Word-level timings for the voiceover by forced alignment against the locked script.

    ~/.venv-align/bin/python tools/align_voiceover.py VOICEOVER.mp3 SCRIPT.txt OUT.json

The voiceover reads the script word for word, so the decoder only has to place the known words
in time (pocketsphinx 5, bundled en-us acoustic model, 10 ms frames). Every script token gets
{"w": token as written, "s": start s, "e": end s, "p": paragraph index}; a token such as
"fifty-seven" or "2025" spans the words it is spoken as. The run stops if the decoded words do
not match the script exactly.
"""
import json
import re
import subprocess
import sys

from pocketsphinx import Decoder

SPOKEN = {}
EXTRA = {   # words missing from the bundled dictionary
    "cbse": "S IY B IY EH S IY", "cosec": "K OW S EH K", "hypotenuse": "HH AY P AA T AH N UW S",
    "memorises": "M EH M ER AY Z IH Z", "ncert": "EH N S IY IY AA R T IY",
    "rationalising": "R AE SH AH N AH L AY Z IH NG",
    # ElevenLabs sometimes expands the abbreviations it was given (trig film: "cosecant plus
    # cotangent" in paragraph 13); the decoder picks whichever form was spoken
    "cosec(2)": "K OW S IY K AH N T", "cot(2)": "K OW T AE N JH AH N T", "sec(2)": "S IY K AH N T",
    "tan(2)": "T AE N JH AH N T"}
FILLERS = ("<sil>", "<s>", "</s>", "[NOISE]")


def spoken(tok):
    for a, b in SPOKEN.items():
        tok = tok.replace(a, b)
    return re.findall(r"[a-zA-Z']+", tok.lower())


def main(voice, script, out):
    text = open(script).read()
    paras = [p for p in text.split("\n\n") if p.strip()]
    words = [w for p in paras for tok in p.split() for w in spoken(tok)]

    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", voice, "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], check=True, capture_output=True).stdout
    duration = len(raw) / 2 / 16000
    dec = Decoder(samprate=16000, lm=None)
    items = list(EXTRA.items())
    for i, (w, ph) in enumerate(items):
        dec.add_word(w, ph, i == len(items) - 1)
    dec.set_align_text(" ".join(words))
    dec.start_utt()
    dec.process_raw(raw, full_utt=True)
    dec.end_utt()
    segs = [(s.word, s.start_frame / 100, s.end_frame / 100) for s in dec.seg() if s.word not in FILLERS]

    res, i = [], 0
    for k, p in enumerate(paras):
        for tok in p.split():
            parts = spoken(tok)
            if not parts:
                continue
            for j, w in enumerate(parts):
                got = segs[i + j][0].split("(")[0]
                if got != w:
                    sys.exit(f"alignment mismatch at {tok!r}: decoded {got!r}, expected {w!r}")
            res.append({"w": tok, "s": round(segs[i][1], 2), "e": round(segs[i + len(parts) - 1][2], 2), "p": k})
            if any("(" in segs[i + j][0] and segs[i + j][0].split("(")[0] in ("cosec", "cot", "sec", "tan")
                   for j in range(len(parts))):
                res[-1]["said"] = "expanded"
            i += len(parts)
    if i != len(segs):
        sys.exit(f"{len(segs) - i} decoded words left over")
    json.dump({"source": voice.split("/")[-1], "script": script.split("/")[-1],
               "method": "pocketsphinx 5 forced alignment (bundled en-us model), 10 ms frames",
               "duration": round(duration, 2), "words": res}, open(out, "w"), indent=0)
    print(f"{len(res)} tokens in {len(paras)} paragraphs, {duration:.2f} s of audio -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
