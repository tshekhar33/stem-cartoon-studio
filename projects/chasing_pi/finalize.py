"""Finish one Chasing Pi episode: sound mix, mux, QA, contact sheet, cover, captions.srt, SHA-256.

usage: python3 finalize.py <episode dir> <master.mp4 from manim> <render name> [--cover 2.4]
Writes ../../renders/<render name>.mp4 and, in the episode dir: output/contact_sheet_1fps.png, output/cover.png,
output/first_3s_strip.png, output/upload-master.sha256, captions.srt, and output/qa.json (printed as well).
Gates: duration >= 61 s, 0 decode errors, border check PASS, no static hold >= 2.5 s, true peak <= -1 dBFS (after AAC;
bright sibilants made the 192 kb/s encoder overshoot to +2.5 dBFS on Ep 2, so audio is 256 kb/s with a -4 dB limiter). Exit 1 if any gate fails.
"""
import argparse, hashlib, importlib.util, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser(); ap.add_argument('ep'); ap.add_argument('master'); ap.add_argument('name'); ap.add_argument('--cover', type=float, default=2.4)
a = ap.parse_args()
ep = Path(a.ep).resolve(); out = ROOT / 'renders' / f'{a.name}.mp4'; (ep / 'output').mkdir(exist_ok=True)
run = lambda *c, **k: subprocess.run(c, capture_output=True, text=True, **k)

mix = run('python3', str(ROOT / 'tools' / 'shorts_sound.py'), str(ep)).stdout.strip().splitlines()[-1]
if out.exists(): sys.exit(f'{out} exists: keep existing renders intact (bump the version)')
r = run('ffmpeg', '-v', 'error', '-y', '-i', a.master, '-i', str(ep / 'audio' / 'mix_premaster.wav'), '-map', '0:v', '-map', '1:a',
        '-vf', "tmix=frames=3:weights='1 2 1'", '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
        '-af', 'loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.63:attack=2:release=40:level=false', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
        '-shortest', str(out))
if r.returncode: sys.exit(r.stderr)
qa = {'mix': mix}
qa['duration'] = float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(out)).stdout)
qa['frames'] = int(run('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', str(out)).stdout)
qa['decode_errors'] = len(run('ffmpeg', '-v', 'error', '-i', str(out), '-f', 'null', '-').stderr.strip().splitlines())
eb = run('ffmpeg', '-hide_banner', '-nostats', '-i', str(out), '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr.split('Summary')[-1]
qa['lufs'] = float(re.search(r'I:\s+(-?[\d.]+) LUFS', eb).group(1)); qa['lra'] = float(re.search(r'LRA:\s+([\d.]+) LU', eb).group(1))
qa['true_peak'] = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', eb).group(1))
bc = run('python3', str(ROOT / 'tools' / 'border_check.py'), str(out)); qa['border'] = 'PASS' if bc.returncode == 0 else 'FAIL'
fz = run('ffmpeg', '-hide_banner', '-nostats', '-i', str(out), '-vf', 'freezedetect=n=0.00003:d=2.5,metadata=mode=print:file=-', '-an', '-f', 'null', '-')
qa['freezes'] = fz.stdout.count('freeze_start')
run('ffmpeg', '-v', 'error', '-y', '-i', str(out), '-vf', "fps=1,scale=216:384,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=red,tile=11x6:color=black",
    '-frames:v', '1', str(ep / 'output' / 'contact_sheet_1fps.png'))
run('ffmpeg', '-v', 'error', '-y', '-ss', str(a.cover), '-i', str(out), '-frames:v', '1', str(ep / 'output' / 'cover.png'))
run('ffmpeg', '-v', 'error', '-y', '-i', str(out), '-t', '3', '-vf', 'fps=6,scale=216:384,tile=18x1', '-frames:v', '1', str(ep / 'output' / 'first_3s_strip.png'))
qa['sha256'] = hashlib.sha256(out.read_bytes()).hexdigest()
(ep / 'output' / 'upload-master.sha256').write_text(f"{qa['sha256']}  {out.name}\n")
# captions.srt with the episode's own numerals
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(ep.parent)); import fbkit  # noqa: E402
spec = importlib.util.spec_from_file_location('epscene', ep / 'scene.py'); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
phr = next((getattr(v, 'PHRASES') for v in vars(mod).values() if isinstance(v, type) and issubclass(v, fbkit.FBScene)
            and v.__module__ == mod.__name__), ())      # the episode's own scene class, not a series base class
qa['srt_cues'] = fbkit.write_srt(ep, phr)
ev = json.loads((ep / 'audio' / 'sfx_events.json').read_text()); qa['drift'] = ev['drift']
qa['gates'] = {'duration>=61': qa['duration'] >= 61, 'decode': qa['decode_errors'] == 0, 'border': qa['border'] == 'PASS', 'freeze': qa['freezes'] == 0,
               'true_peak<=-1': qa['true_peak'] <= -1.0,
               'drift': not ev['drift']}
(ep / 'output' / 'qa.json').write_text(json.dumps(qa, indent=1)); print(json.dumps(qa, indent=1))
sys.exit(0 if all(qa['gates'].values()) else 1)
