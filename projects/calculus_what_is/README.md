# What Is Calculus, Really? (working title)

A long video planned on 1 Nov 2026 from Median's high-reach "Giải tích là gì?" ("What is calculus?").

It takes Median's format: a calculus overview with a character guide, layered parts and converging numbers. Everything else is original:
- **Story:** one suburban train and its two dashboard dials (the speedometer and the odometer).
- **Look:** the "Dusk Railway" world.
- **Character:** Pip as loco pilot, on the new rig v3.

**Status:** the script is waiting for the owner's recording. Nothing is published.

## Files

| File | What it is |
|---|---|
| `research/REFERENCE-STUDY.md` | A measured study of the reference: structure, stick-figure motion, palette, audio. It also lists what we will not reuse. |
| `script_source.py` | The narration in 7 acts, with `[[tags]]` for the visuals. About 1,250 words, roughly 9½ min read and about 11 min with the visual holds. |
| `script.md` | The recording script for the owner (exported from `script_source.py`). |
| `design/VISUAL-BIBLE.md` | World, colour roles, type, character, motion rules, camera, effects, sound, packaging. |
| `design/SHOT-LIST.md` | Every beat keyed to the script's line ids and tags. |
| `FACT-CHECK.md`, `tools/verify_math.py` | History sources, and 28 numeric checks (all pass). |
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

## Next

1. **The owner records** `script.md`, act by act.
2. Then the build:
   - forced alignment to measured word times;
   - build the scenes to the shot list;
   - effects under the voice;
   - preview, audits, then the master.
