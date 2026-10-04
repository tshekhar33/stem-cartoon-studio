# Why the Derivative of x³ Is 3x² — course episode A1

A 3:48 narrated-film project (16:9, 1080p30) built on a custom skia motion-graphics engine (`src/mograph/`). One lit cube, one accent colour that always means *the nudge*. A 3D macro dolly into a corner, a peel-apart of slabs/rods/speck into a persistent derivation, a log-decade chart, and a graph whose tangent slope equals the slabs' area.

**Status:** draft for review. Visual master and proof exist; **the locked narration is not in this repo**, so the master carries sound design only and `script.md` + `audio/timing.json` are the narration contract. Nothing is published.

## Layout (project folder)

| Path | What |
|---|---|
| `script_source.py` → `script.md`, `captions.srt`, `audio/timing.json` | single source for the narration and word-level cue tags (`tools/build_script.py`) |
| `film.py`, `film_base.py`, `ov_*.py` | the film: director's timeline, camera, world, overlays per act |
| `../../src/mograph/` | reusable engine: easing, tracks, cues, camera, solids, typography, bloom/grain post, renderer |
| `tools/verify_math.py` | 23 exact-arithmetic checks behind every number in the film |
| `tools/make_audio.py` | original sound design synthesised from the cue sheet; optional guide voice for the proof |
| `tools/audit_bounds.py`, `tools/audit_video.py` | layout / freeze / black / motion / cue-response audits |
| `tools/retime_from_audio.py` | re-lock every cue to the real narration recording |
| `analysis/`, `design/`, `research/` | retention plan, word-level visual score, art direction, visual system, QA |
| `proof/` (here), `../../renders/derivative_x3_cube_v1/` | half-res proofs and audit records; upload master, covers, checksums |

## Render commands

```bash
python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt   # skia-python numpy pillow
sudo apt-get install -y fonts-inter fonts-ibm-plex fonts-stix espeak-ng ffmpeg libegl1 libgl1 libgles2 libglx-mesa0 libfontconfig1 libfreetype6
export PYTHONPATH=$PWD/src
python projects/derivative_x3_cube/tools/verify_math.py
python projects/derivative_x3_cube/tools/build_script.py
python projects/derivative_x3_cube/tools/make_audio.py --guide          # WAV stems are git-ignored; regenerate
# master audio: two-pass loudnorm to -16 LUFS / -1.8 dBTP target (measured result lands at about -16.2 LUFS, -1.57 dBTP)
ffmpeg -i projects/derivative_x3_cube/audio/sound_design_mix.wav -af loudnorm=I=-16:TP=-1.8:LRA=11:print_format=json -f null -   # pass 1: read measured_*
ffmpeg -i projects/derivative_x3_cube/audio/sound_design_mix.wav -af "loudnorm=I=-16:TP=-1.8:LRA=11:measured_I=...:measured_TP=...:measured_LRA=...:measured_thresh=...:offset=...:linear=true,aresample=48000" -ar 48000 -c:a pcm_s16le projects/derivative_x3_cube/audio/sound_design_mix.master.wav
# half-res proof (guide voice, placeholder only)
python -m mograph.render --film projects/derivative_x3_cube/film.py --scale 0.5 --out projects/derivative_x3_cube/proof/x3_cube_proof_540p_v4.mp4 --audio projects/derivative_x3_cube/audio/proof_mix.norm.wav --workers 4 --preset veryfast --crf 21
# 1080p master (sound design only)
python -m mograph.render --film projects/derivative_x3_cube/film.py --scale 1.0 --out renders/derivative_x3_cube_v1/x3_cube_upload_master_v1.mp4 --audio projects/derivative_x3_cube/audio/sound_design_mix.master.wav --workers 4 --preset slow --crf 17
# audits
python projects/derivative_x3_cube/tools/audit_video.py <video.mp4> <outdir>
python -m mograph.render --film projects/derivative_x3_cube/film.py --bounds bounds.json --bounds-fps 10 --workers 3 && python projects/derivative_x3_cube/tools/audit_bounds.py bounds.json bounds.md
# covers (1280x720)
COVER=A python -m mograph.render --film projects/derivative_x3_cube/cover.py --scale 0.6667 --stills 0 --still-dir /tmp/covers_A
```

Proof and master share the same 30 fps and the same time-based model: every animated value is a pure function of absolute time.
