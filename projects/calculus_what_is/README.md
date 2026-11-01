# What Is Calculus, Really? (working title)

A long video planned on 1 Nov 2026 from Median's high-reach "Giải tích là gì?" ("What is calculus?").

It takes Median's format: a calculus overview with a character guide, layered parts and converging numbers. Everything else is original:
- **Story:** one suburban train and its two dashboard dials (the speedometer and the odometer).
- **Look:** the "Dusk Railway" world.
- **Character:** Pip as loco pilot, on the new rig v3.

**Status:** film v1 is built on the owner's ElevenLabs narration (Liam, 7:03 of voice, 7:15 with the end screen).
- The 1080p master and the review copies are rendered and audited; see `FINAL-QA-REPORT.md`.
- Nothing is published. It is waiting for the owner's review.

## Files

| File | What it is |
|---|---|
| `research/REFERENCE-STUDY.md` | A measured study of the reference: structure, stick-figure motion, palette, audio. It also lists what we will not reuse. |
| `script_source.py` | The narration in 7 acts, with `[[tags]]` for the visuals. About 1,250 words, roughly 9½ min read and about 11 min with the visual holds. |
| `script.md` | The recording script for the owner (exported from `script_source.py`). |
| `design/VISUAL-BIBLE.md` | World, colour roles, type, character, motion rules, camera, effects, sound, packaging. |
| `design/SHOT-LIST.md` | Every beat keyed to the script's line ids and tags. |
| `FACT-CHECK.md`, `tools/verify_math.py` | History sources, and 38 numeric checks (all pass). |
| `style_test.py` | A 21 s style test: the Dusk Railway, the freeze, and Pip on rig v3; then a v2-against-v3 gait comparison. |
| `../../src/mograph/stickrig3.py` | Rig v3. Rig v2 (`stickrig.py`) is unchanged, so earlier films still rebuild. |

## Gates passed so far

- `hook_lint.py` on `script_source.py`: **PASS**.
  - "calculus" is named at 0:05.
  - The promise comes at 0:39.
  - 3 s of below-floor content in the first minute.
- `verify_math.py`: **28 / 28**.
- Rig v3 measurements:
  - **Foot slide:** at most 0.007 px per 1/240 s while a foot is planted.
  - **Pelvis bob:** 0.032 of height.
  - **Pace:** walk duration comes from cadence (110–114 steps a minute).
  - **Frames:** a new pose every frame (0 held frames in a 1.5 s sample of the preview).
- **Not passed yet:** a human watch of the style test, by the owner.

## Renders

| File | Notes |
|---|---|
| `renders/calculus_what_is_v1/style_test_preview_540p.mp4` | Preview |
| `renders/calculus_what_is_v1/style_test_1080p.mp4` | 1920×1080, 30 fps, 21.2 s, 5-sample motion blur, silent |

Commands:
```
export PYTHONPATH=src
.venv/bin/python -m mograph.render --film projects/calculus_what_is/style_test.py --scale 0.5 --crf 20 --preset fast \
    --out renders/calculus_what_is_v1/style_test_preview_540p.mp4
.venv/bin/python -m mograph.render --film projects/calculus_what_is/style_test.py --scale 1.0 --crf 19 \
    --out renders/calculus_what_is_v1/style_test_1080p.mp4
python3 projects/calculus_what_is/tools/verify_math.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/calculus_what_is/script_source.py
python3 projects/calculus_what_is/tools/export_script.py
```

## Known limits of the style test

- **Small figure.** Pip is drawn at a realistic scale beside the train, so he is small in the wide shot. The film frames tighter when he acts (see the shot list).
- **Shrug.** The shrug reads weakly in profile; the rig has no shoulder-raise channel yet.
- **Turns.** A turn passes through a front view by collapsing to edge-on: a 2D trick, not a turnaround drawing.
- **No run yet.** Rig v3 has only a measured walk. Running would need its own gait curves; until then it falls back to rig v2's run.
- **Silent.** The style test has no sound; the sound design is planned in the visual bible.

## Film v1 (built on the ElevenLabs narration)

**Source audio.**
- File: `audio/narration_v1.mp3` (git-ignored).
- Specs: 423.1 s, mono, −26.0 LUFS, −2.7 dBTP.
- Speaking rate: 177 words a minute, faster than the 140 planned, so the film runs 7:15 rather than about 11 min.

**Alignment.**
- Method: pocketsphinx anchors plus forced alignment (`tools/align_anchor.py`).
- Result: 59 of 59 lines forced, 86 % anchored, 0 out-of-order words (`audio/alignment_report.txt`).
- Every `[[tag]]` cue fires on its measured word (`audio/timing.json`).

**Picture.** `film.py` plus six scene modules:

| Module | Covers |
|---|---|
| `sh_hook` | the cab dial, the train, the freeze, 0 m and 0 s, Error against 72, the two dials, the promise |
| `sh_strange` | Zeno's stoa and frozen arrow, Newton and Leibniz across the Channel, "walk up to the instant" |
| `sh_zoom` | the graph, the window table, the limit, the secant into the tangent, the magnifier, the derivative, 20 + h/4, t/2, d/dt t² |
| `sh_odo` | the rectangle, Pip laying strips, 300/500 → 400, the integral and ∫, the triangle that cracks, the whole run, 2 km |
| `sh_onedial` | one dial read two ways, the stacked graphs, Pip's lantern walk, the sliver, the fundamental theorem, the shortcut |
| `sh_end` | the wheel-sensor objection, the honest footnote, h/4, back to the freeze, the unfreeze, the comment question, the end screen |

- Shared world and maths kit: `kit.py`. Timing helpers: `film_base.py`.
- Shots are joined by pans, a rise into the stars and dissolves; there are no hard cuts.
- Pip walks at the retuned rig v3 pace (`pace="walk"`, 165 steps a minute, 1.33 body heights a second), matching the reference figure's natural pace.

**Sound.** `tools/make_audio.py` builds the mix:
- **Voice chain:** high-pass, then 3:1 peak compression, then +15.3 dB, then a limiter.
- **Pad:** a quiet synthesised pad that changes chord per act, ducked 7 dB under the voice.
- **Effects:** 439 synthesised SFX keyed to the cues: train rumble and clacks, the freeze, ticks, bells, strips landing, footsteps from the rig's own step times. They are ducked 10 dB under the voice.
- **Result:** −14.6 LUFS integrated, −4.6 dBTP (gate: −15 to −13 LUFS, ≤ −1 dBTP).
- `--no-pad` builds a version without the pad.

**Captions.** `captions.srt` has 122 cues from the measured word times, at most two lines of 42 characters.

**Commands:**
```
export PYTHONPATH=src
python3 projects/calculus_what_is/tools/verify_math.py
.venv/bin/python projects/calculus_what_is/tools/make_audio.py
python3 projects/calculus_what_is/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/calculus_what_is/film.py --scale 0.5 --crf 23 --preset veryfast \
    --audio projects/calculus_what_is/audio/final_mix.wav --out renders/calculus_what_is_v1/calculus_proof_540p.mp4
```

**Renders (film v1).**

| File | Notes |
|---|---|
| `renders/calculus_what_is_v1/calculus_upload_master_v1.mp4` | 1080p CRF 18 master, 219 MB. Git-ignored; checksum in the QA report. |
| `renders/calculus_what_is_v1/calculus_review_1080p_crf24_v1.mp4` | 1080p review copy |
| `renders/calculus_what_is_v1/calculus_review_720p_v1.mp4` | 720p review copy |
| `renders/calculus_what_is_v1/calculus_proof_540p.mp4` | 540p proof (before two near-freeze fixes) |

## Next

1. The owner watches the film and notes any changes; apply them and re-render.
2. Packaging: thumbnail and title, from the Median teardown rules.
