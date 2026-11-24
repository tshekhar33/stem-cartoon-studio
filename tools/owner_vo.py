"""Use an owner-supplied voiceover (one file, all lines in order) in place of el_narration.py.

usage: python3 tools/owner_vo.py projects/<name> <voiceover.mp3|wav> [--head 0.06] [--tail 0.14]

1. Forced alignment (PocketSphinx, bundled en-us model; no network): every word of lines.json is located in the take.
   lines.json must match what was actually said; if alignment fails, compare the take with the text.
2. Each line is cut from its first word (minus --head) to its last word (plus --tail).
3. The lines are laid end to end with the pause from lines.json after each (so beats are set in the edit, not in the take).
Writes projects/<name>/audio/narration.wav (mono 44.1 kHz), timeline.json and word_times.json in el_narration.py's
format, plus audio/alignment.json (every word's start and end in the source take). The take is copied to audio/source/.
"""
import argparse, json, re, shutil, subprocess
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 44100


def decode(path, sr):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(sr), '-f', 'f32le', 'pipe:1'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.float32)


def align(x16, words):
    """One (word, start, end) per text word. A word missing from the dictionary (e.g. 'dv') is aligned letter by letter."""
    from pocketsphinx import Decoder
    d = Decoder(samprate=16000)
    toks, n = [], []
    for w in words:
        c = re.sub(r"[^a-z']", '', w.lower())
        parts = [c] if d.lookup_word(c) else list(c.replace("'", ''))
        toks += parts; n.append(len(parts))
    d.set_align_text(' '.join(toks))
    pcm = (np.clip(x16, -1, 1) * 32767).astype('<i2').tobytes()
    d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
    segs = [(s.word, s.start_frame / 100, (s.end_frame + 1) / 100) for s in d.seg() if s.word not in ('<s>', '</s>', '<sil>')]
    if len(segs) != len(toks): raise SystemExit(f'alignment found {len(segs)} of {len(toks)} tokens: check lines.json against the take')
    out, i = [], 0
    for w, k in zip(words, n):
        out.append((w, segs[i][1], segs[i + k - 1][2])); i += k
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('take')
    ap.add_argument('--head', type=float, default=.06); ap.add_argument('--tail', type=float, default=.14)
    a = ap.parse_args()
    P = Path(a.project); A = P / 'audio'; (A / 'source').mkdir(parents=True, exist_ok=True)
    take = Path(a.take); src = A / 'source' / take.name
    if take.resolve() != src.resolve(): shutil.copy2(take, src)
    lines = json.loads((P / 'lines.json').read_text())
    words = [(l['id'], w) for l in lines for w in l['text'].split()]
    segs = align(decode(src, 16000), [w for _, w in words])
    x = decode(src, SR)
    span = {}
    for (lid, w), (_, s, e) in zip(words, segs):
        a0, b0 = span.get(lid, (s, e)); span[lid] = (min(a0, s), max(b0, e))
    out, tl, wt, t = [], [], {}, 0.
    ids = [l['id'] for l in lines]
    for i, l in enumerate(lines):
        s, e = span[l['id']]
        lo = max(0., s - a.head) if i == 0 else max(s - a.head, (span[ids[i - 1]][1] + s) / 2)
        hi = min(len(x) / SR, e + a.tail) if i == len(lines) - 1 else min(e + a.tail, (e + span[ids[i + 1]][0]) / 2)
        clip = x[int(lo * SR):int(hi * SR)].copy(); f = np.linspace(0, 1, 128, dtype=np.float32)
        clip[:128] *= f; clip[-128:] *= f[::-1]                     # no clicks at the cuts
        tl.append({'id': l['id'], 'text': l['text'], 'start': round(t, 3), 'end': round(t + len(clip) / SR, 3)})
        wt[l['id']] = [[w, round(t + (ws - lo), 3)] for (lid, w), (_, ws, _) in zip(words, segs) if lid == l['id']]
        out += [clip, np.zeros(int(l.get('pause', .3) * SR), np.float32)]
        t += len(clip) / SR + int(l.get('pause', .3) * SR) / SR
    y = np.concatenate(out)
    sf.write(A / 'narration.wav', y, SR, subtype='PCM_16')
    (A / 'timeline.json').write_text(json.dumps({'duration': round(len(y) / SR, 3), 'lines': tl, 'voice': 'owner-supplied',
                                                 'source': src.name}, indent=1))
    (A / 'word_times.json').write_text(json.dumps(wt, indent=1))
    (A / 'alignment.json').write_text(json.dumps([[lid, w, s, e] for (lid, w), (_, s, e) in zip(words, segs)], indent=1))
    print(f'{len(words)} words aligned; take {len(x) / SR:.2f} s -> narration {len(y) / SR:.2f} s')


if __name__ == '__main__':
    main()
