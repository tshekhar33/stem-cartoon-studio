# All of Math Explained in 8 Minutes With One Number (the map-of-maths hub film)

The outlier attempt planned in `series/map_of_maths/OUTLIER-PLAN.md`: scripted by Claude to the approved plan,
recorded by the owner (ElevenLabs, Dan, Friendly Relaxed, 4 Dec 2026, 6:59), built to 7:42. Shots as built:
`design/STORYBOARD.md`. QA: `FINAL-QA-REPORT.md`.

| File | What it is |
|---|---|
| `script_source.py` | the narration (1,061 words, ten acts = the ten chapters), visual cue tags, names spelled for the voice |
| `audio/ELEVENLABS-SCRIPT.md` | what the owner pasted into ElevenLabs |
| `audio/timing.json` | measured word times after the pause edit (`timing.forced.json`: before it; `timing.planned.json`: the plan) |
| `audio/pause_edits.json`, `audio/alignment_report.txt` | the pause edit and the alignment report |
| `atlas.py` | the world: the map of maths, the chapter turns, counters, the six region icons, `fm` (formulas with a pi that renders) |
| `sh_*.py`, `film.py` | the ten shots and the film |
| `tools/` | alignment (`align_anchor.py`, `force_align.py`), `insert_pauses.py`, `make_audio.py`, `captions_from_timing.py`, `audit_video.py`, `pip_presence.py`, `build_script.py`, `export_elevenlabs.py`, `check_elevenlabs.py` |
| `captions.srt` | captions from the measured times (names and numbers shown correctly) |
| `verify_hub.py` | every number in the package, the script and the film (31 checks) |
| `covers_all.py` | the three thumbnails and the feed checks (`renders/all_of_math_v1/covers/`) |
| `analysis/RETENTION-PLAN.md`, `research/FACT-CHECK.md` | the 30-second test, and every factual claim with its source |
| `pip2.py`, `kit.py`, `hk.py`, `labels_base.py`, `film_base.py`, `pond.py` | the kit, copied from `projects/half_is_three/` (the algebra chapter reuses the pond) |

Rebuild (the narration MP3 is git-ignored; put the owner's file at `audio/narration_v1.mp3`):

```
ffmpeg -i projects/all_of_math/audio/narration_v1.mp3 -ar 16000 -ac 1 projects/all_of_math/audio/narration_16k.wav
.venv/bin/python projects/all_of_math/tools/align_anchor.py projects/all_of_math/audio/narration_16k.wav
.venv/bin/python projects/all_of_math/tools/insert_pauses.py
.venv/bin/python projects/all_of_math/tools/make_audio.py
.venv/bin/python projects/all_of_math/tools/captions_from_timing.py
python3 projects/all_of_math/verify_hub.py
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/all_of_math/film.py --scale 0.5 \
    --audio projects/all_of_math/audio/final_mix.wav --out renders/all_of_math_v1/all_of_math_proof_540p_v1.mp4
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/all_of_math/film.py --scale 1.0 --crf 18 \
    --audio projects/all_of_math/audio/final_mix.wav --out renders/all_of_math_v1/all_of_math_upload_master_v1.mp4
```
