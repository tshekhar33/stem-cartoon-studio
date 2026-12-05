# Walk a Circle in This City and π Comes Out as 4 (film 1 of the map-of-maths series)

Scripted by Claude to the series brief (`series/map_of_maths/SERIES-PLAN.md`, film 1), recorded by the owner
(ElevenLabs, Dan, Friendly Relaxed, 5 Dec 2026, 2:53) and built to 3:30. Shots as built: `design/STORYBOARD.md`.
QA: `FINAL-QA-REPORT.md`. Upload sheet: `PACKAGING.md`.

| File | What it is |
|---|---|
| `script_source.py` | the narration (472 words, five acts), visual cue tags, Gołąb spelled for the voice |
| `audio/ELEVENLABS-SCRIPT.md` | what the owner pasted into ElevenLabs |
| `audio/timing.json` | measured word times after the pause edit (`timing.forced.json`: before it; `timing.planned.json`: the plan) |
| `audio/pause_edits.json`, `audio/alignment_report.txt` | the pause edit and the alignment report |
| `world.py` | the world: the city, the chessboard, triangle streets, a route-walking Pip, the L^p slide, Gołąb's 2,000 rules, the series map |
| `sh_hook.py`, `sh_city.py`, `sh_rules.py`, `sh_round.py`, `sh_next.py`, `film.py` | the five shots and the film |
| `tools/` | alignment (`align_anchor.py`, `force_align.py`), `insert_pauses.py`, `make_audio.py`, `captions_from_timing.py`, `audit_video.py`, `pip_presence.py`, `build_script.py`, `export_elevenlabs.py`, `check_elevenlabs.py` |
| `captions.srt` | captions from the measured times |
| `verify_city.py` | every claim of the script and every number the film draws (24 checks) |
| `covers_city.py` | the three thumbnails and the feed checks (`renders/pi_city_v1/covers/`) |
| `analysis/RETENTION-PLAN.md`, `research/FACT-CHECK.md` | the 30-second test, and every factual claim with its source |
| `atlas.py`, `kit.py`, `pip2.py`, `pond.py`, `labels_base.py`, `hk.py`, `film_base.py` | the kit, copied from `projects/all_of_math/` |

Rebuild (the narration MP3 is git-ignored; put the owner's file at `audio/narration_v1.mp3`):

```
ffmpeg -i projects/pi_city/audio/narration_v1.mp3 -ar 16000 -ac 1 projects/pi_city/audio/narration_16k.wav
.venv/bin/python projects/pi_city/tools/align_anchor.py projects/pi_city/audio/narration_16k.wav
.venv/bin/python projects/pi_city/tools/insert_pauses.py
.venv/bin/python projects/pi_city/tools/make_audio.py
.venv/bin/python projects/pi_city/tools/captions_from_timing.py
PYTHONPATH=src .venv/bin/python projects/pi_city/verify_city.py
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/pi_city/film.py --scale 0.5 \
    --audio projects/pi_city/audio/final_mix.wav --out renders/pi_city_v1/pi_city_proof_540p_v1.mp4
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/pi_city/film.py --scale 1.0 --crf 18 \
    --audio projects/pi_city/audio/final_mix.wav --out renders/pi_city_v1/pi_city_upload_master_v1.mp4
```
