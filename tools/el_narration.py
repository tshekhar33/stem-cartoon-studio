"""Narration with ElevenLabs text-to-speech, one request per line, with exact word times.

usage: python3 tools/el_narration.py projects/<name> --voice <voice_id> [--model eleven_multilingual_v2] [--speed 1.06]
       [--stability 0.45] [--style 0.25] [--dry-run]   (--dry-run: list new vs cached lines and the characters they cost)
Reads  projects/<name>/lines.json       [{"id": "h1", "text": "...", "pause": 0.3}, ...]
Writes projects/<name>/audio/narration.wav    mono 44.1 kHz, the lines with their pauses
       projects/<name>/audio/timeline.json    {"duration", "lines": [{id, text, start, end}], "voice", "model", "settings"}
       projects/<name>/audio/word_times.json  {line_id: [[word, start_s], ...]} on the narration clock
       projects/<name>/audio/el_cache/        one mp3 + alignment per line (reused when text and settings are unchanged)

The API key is not read here: the session's network proxy adds it to requests to api.elevenlabs.io.
Word times come from ElevenLabs' character alignment, not from an estimate.
"""
import argparse, base64, hashlib, io, json, subprocess, sys, urllib.request
from pathlib import Path
import numpy as np
import soundfile as sf

API = 'https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128'
SR = 44100
# House settings: steady but not flat; a little style; clear consonants. Tuned for short, punchy explainer lines.
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.25, 'use_speaker_boost': True}   # defaults; see --stability/--style


def tts(voice, model, text, prev_text, next_text, speed):
    body = {'text': text, 'model_id': model, 'voice_settings': {**SETTINGS, 'speed': speed}}
    if prev_text: body['previous_text'] = prev_text
    if next_text: body['next_text'] = next_text
    req = urllib.request.Request(API.format(voice=voice), data=json.dumps(body).encode(), method='POST',
                                 headers={'Content-Type': 'application/json', 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def decode_mp3(b):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'pipe:0', '-ac', '1', '-ar', str(SR), '-f', 'f32le', 'pipe:1'],
                         input=b, capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.float32)


def words_from_alignment(al):
    """[(word, start_s)] from ElevenLabs character alignment; a word starts at its first non-space character."""
    out, cur, t0 = [], '', None
    for ch, st in zip(al['characters'], al['character_start_times_seconds']):
        if ch.isspace():
            if cur: out.append((cur, t0)); cur, t0 = '', None
        else:
            if not cur: t0 = st
            cur += ch
    if cur: out.append((cur, t0))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('--voice', required=True)
    ap.add_argument('--model', default='eleven_multilingual_v2'); ap.add_argument('--speed', type=float, default=1.06)
    ap.add_argument('--stability', type=float); ap.add_argument('--style', type=float)
    ap.add_argument('--dry-run', action='store_true', help='print what would be generated (and its characters), call nothing')
    a = ap.parse_args()
    if a.stability is not None: SETTINGS['stability'] = a.stability
    if a.style is not None: SETTINGS['style'] = a.style
    P = Path(a.project); A = P / 'audio'; C = A / 'el_cache'; C.mkdir(parents=True, exist_ok=True)
    lines = json.loads((P / 'lines.json').read_text())
    chunks, timeline, words, t = [], [], {}, 0.
    for i, ln in enumerate(lines):
        prev_text = lines[i - 1]['text'] if i else ''; next_text = lines[i + 1]['text'] if i + 1 < len(lines) else ''
        key = hashlib.sha1(json.dumps([a.voice, a.model, a.speed, SETTINGS, ln['text'], prev_text, next_text]).encode()).hexdigest()[:16]
        f = C / f"{ln['id']}_{key}.json"
        if a.dry_run:
            print(('cached ' if f.exists() else 'NEW    ') + f"{ln['id']:4s} {len(ln['text']):4d} chars  {ln['text']}"); continue
        if not f.exists():
            f.write_text(json.dumps(tts(a.voice, a.model, ln['text'], prev_text, next_text, a.speed)))
            print('generated', ln['id'], file=sys.stderr)
        d = json.loads(f.read_text())
        x = decode_mp3(base64.b64decode(d['audio_base64']))
        al = d.get('normalized_alignment') or d['alignment']
        ws = words_from_alignment(d['alignment'])
        # trim leading/trailing silence, keep 30 ms
        idx = np.where(np.abs(x) > .004)[0]
        a0 = max(0, idx[0] - int(.03 * SR)) if len(idx) else 0; a1 = min(len(x), idx[-1] + int(.03 * SR)) if len(idx) else len(x)
        x = x[a0:a1]; off = a0 / SR; dur = len(x) / SR
        timeline.append({'id': ln['id'], 'text': ln['text'], 'start': round(t, 3), 'end': round(t + dur, 3)})
        words[ln['id']] = [[w, round(t + max(0., s - off), 3)] for w, s in ws]
        chunks += [x, np.zeros(int(ln.get('pause', .3) * SR), np.float32)]; t += dur + ln.get('pause', .3)
    if a.dry_run:
        print('characters billed if all NEW:', sum(len(l['text']) for l in lines)); return
    audio = np.concatenate(chunks); sf.write(A / 'narration.wav', audio, SR)
    meta = {'voice': a.voice, 'model': a.model, 'settings': {**SETTINGS, 'speed': a.speed}, 'sample_rate': SR,
            'duration': round(len(audio) / SR, 3), 'lines': timeline}
    (A / 'timeline.json').write_text(json.dumps(meta, indent=2)); (A / 'word_times.json').write_text(json.dumps(words))
    print(json.dumps({'duration': meta['duration'], 'lines': len(timeline)}))


if __name__ == '__main__':
    main()
