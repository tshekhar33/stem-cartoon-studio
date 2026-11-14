"""Provisional word timings from the script alone, so the scenes can be built and test-rendered
before the owner's recording arrives.

    python3 tools/estimate_timings.py script_v2.txt analysis/voiceover_est_word_timings.json

Same format as tools/align_voiceover.py. Pace is the owner's ElevenLabs "Liam" voice measured on
the product-vs-chain recording (15.3 characters a second, spaces included); each word gets time in
proportion to its length plus a short hold at commas and full stops, paragraphs are 0.6 s apart
and the try-it countdown adds 5 s before the paragraph that answers it. src/timeline.py uses this
file only while analysis/voiceover_v1_word_timings.json does not exist.
"""
import json
import sys

RATE = 15.3          # characters per second, spaces included
PARA_GAP = 0.6
COUNTDOWN = ("Divide by sine A.", 5.0)


def main(script, out):
    paras = [p.strip() for p in open(script).read().split("\n\n") if p.strip()]
    # raw weights: length per word plus holds at punctuation, then scaled so each paragraph
    # lasts its characters / RATE (the measured pace already includes sentence pauses)
    t, res = 0.0, []
    for k, p in enumerate(paras):
        if k:
            t += PARA_GAP
        if p.startswith(COUNTDOWN[0]):
            t += COUNTDOWN[1]
        toks = p.split()
        wts = [(len(x) + 1, 3.0 if x[-1] in ".?!:" else 1.5 if x[-1] in ",;" else 0.0) for x in toks]
        scale = (len(p) / RATE) / sum(a + b for a, b in wts)
        for tok, (a, b) in zip(toks, wts):
            res.append({"w": tok, "s": round(t, 2), "e": round(t + a * scale - 0.03, 2), "p": k})
            t += (a + b) * scale
    json.dump({"source": "ESTIMATE (no recording yet)", "script": script.split("/")[-1],
               "method": f"length-proportional estimate at {RATE} chars/s", "duration": round(t, 2),
               "words": res}, open(out, "w"), indent=0)
    print(f"{len(res)} tokens in {len(paras)} paragraphs, {t:.2f} s estimated -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
