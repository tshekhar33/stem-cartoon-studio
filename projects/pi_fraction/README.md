# This Fraction Fakes π to 6 Decimal Places (film 2 of the map-of-maths series)

Scripted by Claude to the series brief (`series/map_of_maths/SERIES-PLAN.md`, film 2) and the owner's 28-day Studio read
(`CHANNEL_GROWTH_PLAYBOOK.md` section 11), recorded by the owner (ElevenLabs, Dan, Friendly Relaxed, 6 Dec 2026, 2:41)
and built at its natural length, 3:20. Shots as built: `design/STORYBOARD.md`. QA: `FINAL-QA-REPORT.md`. Upload sheet:
`PACKAGING.md`.

| File | What it is |
|---|---|
| `script_source.py` | the narration (433 words, five acts), visual cue tags, Zu Chongzhi spelled for the voice |
| `audio/ELEVENLABS-SCRIPT.md` | what the owner pasted into ElevenLabs |
| `audio/timing.json` | measured word times after the pause edit (`timing.forced.json`: before it; `timing.planned.json`: the plan) |
| `audio/pause_edits.json`, `audio/alignment_report.txt` | the pause edit and the alignment report |
| `world.py` | the world: the fraction machine, the digit rows, the measuring game's rows and magnifier, the square, the series map |
| `sh_hook.py`, `sh_game.py`, `sh_close.py`, `sh_never.py`, `sh_next.py`, `film.py` | the five shots and the film |
| `tools/` | alignment (`align_anchor.py`, `force_align.py`), `insert_pauses.py`, `make_audio.py`, `captions_from_timing.py`, `audit_video.py`, `pip_presence.py`, `build_script.py`, `export_elevenlabs.py`, `check_elevenlabs.py` |
| `captions.srt` | captions from the measured times |
| `verify_fraction.py` | every claim of the script and every number the film draws (16 checks) |
| `covers_fraction.py` | the three thumbnails and the feed checks (`renders/pi_fraction_v1/covers/`) |
| `analysis/RETENTION-PLAN.md`, `research/FACT-CHECK.md` | the 30-second test, and every factual claim with its source |
| `atlas.py`, `kit.py`, `pip2.py`, `pond.py`, `labels_base.py`, `hk.py`, `film_base.py` | the kit, copied from `projects/pi_city/` |

Rebuild (the narration MP3 is git-ignored; put the owner's file at `audio/narration_v1.mp3`):

```
ffmpeg -i projects/pi_fraction/audio/narration_v1.mp3 -ar 16000 -ac 1 projects/pi_fraction/audio/narration_16k.wav
.venv/bin/python projects/pi_fraction/tools/align_anchor.py projects/pi_fraction/audio/narration_16k.wav
.venv/bin/python projects/pi_fraction/tools/insert_pauses.py
.venv/bin/python projects/pi_fraction/tools/make_audio.py
.venv/bin/python projects/pi_fraction/tools/captions_from_timing.py
PYTHONPATH=src .venv/bin/python projects/pi_fraction/verify_fraction.py
PYTHONPATH=src .venv/bin/python -m mograph.dry_run --film projects/pi_fraction/film.py
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/pi_fraction/film.py --scale 0.5 \
    --audio projects/pi_fraction/audio/final_mix.wav --out renders/pi_fraction_v1/pi_fraction_proof_540p_v1.mp4
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/pi_fraction/film.py --scale 1.0 --crf 18 \
    --audio projects/pi_fraction/audio/final_mix.wav --out renders/pi_fraction_v1/pi_fraction_upload_master_v2.mp4
PYTHONPATH=src .venv/bin/python projects/pi_fraction/covers_fraction.py
```
