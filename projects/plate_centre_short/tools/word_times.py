"""Estimate the start time of every word in the narration (no speech recogniser needed).

For each line, Kokoro speaks every prefix and every suffix of the line. The mean of the two estimates (prefix
length; line length minus suffix length), scaled to the real line length, is the first guess. Each guess then snaps to the quietest 10 ms frame within 0.12 s (the gap before the word).

Usage: python tools/word_times.py --model <kokoro-v1.0.onnx> --voices <voices-v1.0.bin> [--speed 1.08]
Writes audio/word_times.json: {line_id: [[word, seconds], ...]} on the narration clock.
"""
import argparse, json
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

A = Path(__file__).resolve().parent.parent / 'audio'


def trim_len(x, sr, thresh=.004):
    i = np.where(np.abs(x) > thresh)[0]
    return 0. if len(i) == 0 else (i[-1] - i[0]) / sr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', required=True); ap.add_argument('--voices', required=True)
    ap.add_argument('--voice', default='af_heart'); ap.add_argument('--speed', type=float, default=1.08)
    a = ap.parse_args()
    k = Kokoro(a.model, a.voices)
    tl = json.loads((A / 'timeline.json').read_text())
    x, sr = sf.read(A / 'narration.wav'); h = int(.01 * sr)
    out = {}
    for line in tl['lines']:
        words = line['text'].split(); s, e = line['start'], line['end']
        say = lambda w: trim_len(np.asarray(k.create(' '.join(w), voice=a.voice, speed=a.speed, lang='en-us')[0]), sr)
        full = say(words)
        res = [[words[0], s]]
        for i in range(1, len(words)):
            pre, suf = say(words[:i]) - .06, full - say(words[i:])   # a prefix ends with final lengthening
            g = s + (pre + suf) / 2 * (e - s) / full
            lo, hi = int((g - .12) * sr), int((g + .12) * sr)
            env = [np.sqrt(np.mean(x[j:j + h] ** 2)) for j in range(lo, hi, h)]
            res.append([words[i], round((lo + int(np.argmin(env)) * h) / sr + .01, 3)])
        out[line['id']] = res
        print(line['id'], ' '.join(f'{w}@{t:.2f}' for w, t in res))
    (A / 'word_times.json').write_text(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
