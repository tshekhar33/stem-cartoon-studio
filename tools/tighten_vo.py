"""Tighten a narration in the edit: shorten long silences inside each line, without a new voice take.

usage: python3 tools/tighten_vo.py projects/<name> [--cap 0.36] [--long 0.62 --long-before Zero. One.] [--tail 0.14]

Reads  projects/<name>/lines.json and audio/{narration,timeline,word_times} as el_narration.py wrote them.
The first run copies those three files to audio/raw/ and always works from that copy, so it is safe to re-run with
other settings (and el_narration.py can still rebuild the raw take from its cache).
Inside a line, any silence longer than --cap is shortened to --cap (or to --long when the next word is listed in
--long-before, for a deliberate dramatic beat). Each line's trailing silence is cut to --tail, and the pause from
lines.json is then inserted between lines exactly as before. Word times are mapped through the same cuts.
"""
import argparse, json, shutil
from pathlib import Path
import numpy as np
import soundfile as sf


def silent_runs(x, sr, rel_db=-38., win=.01):
    n = int(sr * win); m = len(x) // n
    if m == 0: return []
    rms = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12)
    quiet = rms < rms.max() * 10 ** (rel_db / 20)
    runs, i = [], 0
    while i < m:
        if quiet[i]:
            j = i
            while j < m and quiet[j]: j += 1
            runs.append((i * win, j * win)); i = j
        else: i += 1
    return runs


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('project')
    ap.add_argument('--cap', type=float, default=.36); ap.add_argument('--long', type=float, default=.62)
    ap.add_argument('--long-before', nargs='*', default=[]); ap.add_argument('--tail', type=float, default=.14)
    a = ap.parse_args()
    P = Path(a.project); A = P / 'audio'; R = A / 'raw'
    if not R.exists():
        R.mkdir()
        for f in ('narration.wav', 'timeline.json', 'word_times.json'): shutil.copy2(A / f, R / f)
    x, sr = sf.read(R / 'narration.wav', dtype='float32')
    TL = json.loads((R / 'timeline.json').read_text()); WT = json.loads((R / 'word_times.json').read_text())
    pauses = {l['id']: l.get('pause', .3) for l in json.loads((P / 'lines.json').read_text())}
    out, tmap, lines, t_new = [], [], [], 0.            # tmap: (orig_t0, orig_t1, new_t0) kept pieces
    for L in TL['lines']:
        s0, s1 = L['start'], L['end']; seg = x[int(s0 * sr):int(s1 * sr)]
        words = [(w, t - s0) for w, t in WT[L['id']]]
        keep, cur = [], 0.
        for r0, r1 in silent_runs(seg, sr):
            if r0 <= .02:                                   # leading silence: keep a hair
                keep.append((cur, max(cur, r1 - .04))); cur = max(cur, r1 - .04); continue
            dur = r1 - r0
            if r1 >= len(seg) / sr - .02:                   # trailing silence
                lim = a.tail
            else:
                nxt = next((w for w, t in words if t >= r1 - .06), '')
                lim = a.long if nxt in a.long_before else a.cap
            if dur > lim + .04:
                c0 = r0 + lim / 2; c1 = r1 - lim / 2       # keep the edges, cut the middle
                keep.append((cur, c0)); cur = c1
        keep.append((cur, len(seg) / sr))
        start_new = t_new
        for k0, k1 in keep:
            if k1 - k0 <= 0: continue
            piece = seg[int(k0 * sr):int(k1 * sr)]
            if len(piece) > 64:                             # 2 ms fades at every splice: no clicks
                f = np.linspace(0, 1, 64, dtype=np.float32); piece = piece.copy(); piece[:64] *= f; piece[-64:] *= f[::-1]
            out.append(piece); tmap.append((s0 + k0, s0 + k1, t_new)); t_new += len(piece) / sr
        lines.append({**L, 'start': round(start_new, 3), 'end': round(t_new, 3)})
        gap = pauses.get(L['id'], .3)
        out.append(np.zeros(int(gap * sr), np.float32)); t_new += int(gap * sr) / sr

    def remap(t):
        for o0, o1, n0 in tmap:
            if t < o0: return n0                           # inside a cut: snap to the next kept piece
            if t <= o1: return n0 + (t - o0)
        return t_new
    y = np.concatenate(out)
    sf.write(A / 'narration.wav', y, sr, subtype='PCM_16')
    WT2 = {k: [[w, round(remap(t), 3)] for w, t in v] for k, v in WT.items()}
    TL2 = {**TL, 'duration': round(len(y) / sr, 3), 'lines': lines, 'tightened': {'cap': a.cap, 'long': a.long, 'long_before': a.long_before, 'tail': a.tail}}
    (A / 'timeline.json').write_text(json.dumps(TL2, indent=1)); (A / 'word_times.json').write_text(json.dumps(WT2, indent=1))
    print(f"{TL['duration']:.2f} s -> {TL2['duration']:.2f} s")


if __name__ == '__main__':
    main()
