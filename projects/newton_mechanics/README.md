# The Moon Is Falling (v1): built on the user's recorded narration

This is a 7:22 explainer on why the Moon never hits us. The user wrote and recorded their own script (`audio/narration_upload_1.mp3`: voice plus a soft music bed). This film animates that recording.

The visual grammar comes from the reference study (`research/VISUAL-REFERENCE-STUDY.md`):
- lines-and-circles actors who move like people, using rig v2 (`src/mograph/stickrig.py`);
- one continuous dark "Night Lab" world with no hard cuts (`design/ART-DIRECTION-BRIEF.md`).

| Part | Time | Shots |
|---|---|---|
| Hook | 0:00–0:53 | The Moon question; Pip's bench with balls A and B; predictions; slow motion ×10, they land together; B ten times faster, still together; "1.4 mm" with Pip's hands; 4.5 billion years |
| Strobe | 0:54–1:50 | Strobe photograph: A at 5, 20, 45 and 80 cm; B at the same heights with equal 20 cm steps; constant sideways speed; projections; Newton's first law; where, not when |
| Wall | 1:50–2:11 | Kick off a 5 m wall at 8 m/s: 1 s, 8 m; kicked vs dropped; two motions stacked |
| Weight | 2:11–3:22 | Balance; heavier B; book vs sheet; sheet on the book; air pushed aside; vacuum chamber (bowling ball and feather); twice the pull ÷ twice the mass; +10 m/s every second |
| Orbit | 3:22–4:45 | Pip throws harder; flat floor; the Earth curves 5 m in 8 km; 8 km/s; the one-second step; orbit (pull at right angles); Space Station; astronauts float, falling together |
| Moon | 4:45–6:34 | 1 km/s; 60 Earth radii; inverse square, 60 × 60 = 3,600; 4.9 m ÷ 3,600 = 1.4 mm; the orbit's own curve gives 1.4 mm too; same distance; the table ball and the Moon; footnote (oval, 3.8 cm a year) |
| End | 6:34–7:22 | Orbits are falls; ball, station and Moon: same fall, different sideways speed; the Moon is falling right now; 5, 20, 45 grow as squares; area under a straight line, where calculus begins; end card |

## Files

**Narration and timing**
- `script_source.py`: the recorded narration, as reconstructed from the audio (see `audio/TRANSCRIPT-NOTES.md`).
- `audio/timing.json`: measured word times (`tools/align_anchor.py`).
- `script_long_draft.py`: the earlier 22-minute draft, which was not recorded.

**Picture**
- `film.py` (19 shots joined by camera moves) and `film_base.py`.
- Scene files: `sh_hook.py`, `sh_strobe.py`, `sh_weight.py`, `sh_orbit.py`, `sh_moon.py`, `sh_end.py`.
- Kits: `nl.py` (stage), `kit.py` (props).
- `covers.py`: thumbnails A, B and C.

**Sound and checks**
- `tools/make_audio.py`: synthesised sound effects under the user's mix. No second music bed; the voice is untouched apart from a static trim.
- `tools/captions_from_timing.py` writes `captions.srt`.
- `tools/verify_math.py`: 26 of 26 pass for the recorded narration.
- `tools/audit_video.py`: video audits.

**Earlier and supporting material**
- `rig_test.py`: the rig v2 motion test reel.
- `FACT-CHECK.md`, `DIFFERENCE-AUDIT.md`, `PACKAGING.md`, `PROJECT-BRIEF.md`, `FINAL-QA-REPORT.md`.

## Reproduce

Run from the repository root with `PYTHONPATH=$PWD/src` and the `.venv` (skia-python, numpy, scipy, pocketsphinx, Pillow, ffmpeg):

```bash
P=projects/newton_mechanics
# 1. the user's file -> audio/narration_upload_1.mp3 (git-ignored); measure word times
.venv/bin/python $P/tools/align_anchor.py $P/audio/narration_upload_1.mp3 && cp $P/audio/timing.forced.json $P/audio/timing.json
# 2. sound effects under the user's mix -> audio/final_mix.wav; captions
.venv/bin/python $P/tools/make_audio.py
.venv/bin/python $P/tools/captions_from_timing.py
# 3. proof, then master
.venv/bin/python -m mograph.render --film $P/film.py --scale 0.5 --audio $P/audio/final_mix.wav --out $P/proof/proof_v1_540p.mp4 --crf 22 --preset veryfast
.venv/bin/python -m mograph.render --film $P/film.py --scale 1.0 --audio $P/audio/final_mix.wav --out renders/newton_mechanics_v1/newton_upload_master_v1.mp4 --crf 18 --preset medium
# 4. covers
.venv/bin/python -m mograph.render --film $P/covers.py --scale 0.6667 --stills 0,1,2 --still-dir renders/newton_mechanics_v1/covers
```

Note: `tools/align_anchor.py` writes the cue tags exactly as they appear in `script_source.py`. The two repeated tags were renamed there (`further_o2`, `onesec_o7`), so a fresh alignment stays consistent.
