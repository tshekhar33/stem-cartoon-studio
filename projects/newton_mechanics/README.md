# The Moon Is Falling: Newtonian mechanics from zero (v1, pre-narration)

This is an original English explainer on Newtonian mechanics. It follows the hook shape and teaching order of a user-supplied Vietnamese reference, but every example, number, staging and sentence is our own (`DIFFERENCE-AUDIT.md`). The visual grammar comes from the reference study (`research/VISUAL-REFERENCE-STUDY.md`): lines-and-circles actors who move like people, in a "Night Lab" world (`design/ART-DIRECTION-BRIEF.md`).

| Part | Planned | Content |
|---|---|---|
| Hook | 0:00 | A book vs a sheet, then the sheet on top of the book; "the Moon is falling, 1.4 mm every second" |
| 1 Where is it? | 0:57 | Pip's forgotten keys (240 m distance, 80 m displacement); a track lap; vectors |
| 2 How fast? | 2:28 | Road trip (75 km/h average, speedometer); speed vs velocity; carousel |
| 3 Speeding up | 4:07 | Standing on a bus; Earth's 30 km/s; cyclist at 1.5 m/s²; area under v–t = 27 m |
| 4 Letting go | 5:49 | g; 10 m diver (1.4 s, 50 km/h); book and sheet explained; vacuum chamber; ball tossed up |
| 5 Thrown | 7:42 | Multi-flash rolled vs dropped balls; ball off a 5 m wall at 8 m/s |
| 6 Round and round | 8:56 | Tangent release; v²/r; car on ice; washing-machine spin drum |
| 7 Who is moving? | 10:37 | Aeroplane (904 km/h attendant); drink in smooth flight; bottle rolls on landing |
| 8 Law one | 12:22 | Hockey puck on carpet, wood and ice; Voyager 1; tablecloth trick |
| 9 Law two | 13:55 | Sled with 1 vs 3 children; e-scooter (2.5 m/s²); mass vs weight; why everything falls alike |
| 10 Law three | 16:30 | Skateboard push-apart; swimmer; balloon; rocket; horse-and-cart paradox |
| 11 Everyday forces | 18:10 | Bathroom scale (squat, jump); toolbox friction; anti-lock brakes |
| 12 Falling and missing | 20:07 | Raindrops; skydiver; ISS as a falling lift; Newton's Moon test, 1.4 mm/s |
| End | 23:48 | Bookend; energy and momentum next |

## Files

- `script_source.py`: the narration, with stable sentence ids and `[[tag]]` word cues.
  - `tools/build_script.py` writes `script.md` and `audio/timing.planned.json`.
  - `tools/make_elevenlabs.py` writes `audio/ELEVENLABS-SCRIPT.md`, the text the user records.
- `tools/verify_math.py`: 51 checks of every spoken number.
- `FACT-CHECK.md`, `DIFFERENCE-AUDIT.md`, `PACKAGING.md`, `PROJECT-BRIEF.md`, `analysis/RETENTION-PLAN.md`, `design/ART-DIRECTION-BRIEF.md`, `research/VISUAL-REFERENCE-STUDY.md`.
- `nl.py`: the Night Lab kit (stage, number-line floor, chalk props, vectors, type).
- `rig_test.py`: the motion test reel for the new rig, `src/mograph/stickrig.py`.

## Rig v2 (`src/mograph/stickrig.py`)

- **Actors:** `Actor(name, colour, H, gy, x)` with authoring calls:
  - `key(t, POSE)`: pose-to-pose with lead and lag channels;
  - `walk(t0, t1, x1, style)`: planted-foot walk, brisk, shuffle or run;
  - `clip(t0, t1, fn)`: a procedural segment;
  - `look(t0, t1, target)`, `grip(t0, t1, hand, target)`, `offset(...)` and `emote(...)`.
- **Pose library:** about 30 poses, including stand, look up, point, think, crouch, pick up, carry, reach up, throw follow-through, catch, push, pull, squash, sit, skate, jump, skydive, float and slump.
- **Skeleton access:** `joints(t)` returns the skeleton, so props can follow hands.

## Reproduce the test reel

From the repository root, with `.venv` (skia-python, numpy, Pillow, ffmpeg):

```bash
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/newton_mechanics/rig_test.py --scale 0.5 --out projects/newton_mechanics/proof/rig_test_540p.mp4 --crf 20 --preset veryfast
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/newton_mechanics/rig_test.py --scale 1.0 --out renders/newton_mechanics_v1/rig_test_reel_v1_1080p.mp4 --crf 20
```

**Test reel v1:** `renders/newton_mechanics_v1/rig_test_reel_v1_1080p.mp4`
- 1920×1080, 30 fps, 59.2 s (1,776 frames), 6.6 MiB, no audio.
- Full decode clean; 0 black frames (`blackdetect pix_th=0.03`, needed on a dark stage).
- `freezedetect` (−55 dB, 1.4 s) flags 2 holds: the look-up at 3.2–5.4 s and the static-friction strain at 18.4–20.8 s. They hold only breathing, an emote bob and a small tremble. The film adds the rostrum camera float that removed every freeze in 42 Folds.
- SHA-256 `df7203c28b69b48c6a6a2429d5c22d3e250bc4b9524eb3accd13a03071c8fb1e`.

## Next (after user review)

1. **Approve or adjust the rig and the script.**
2. **Record** `audio/ELEVENLABS-SCRIPT.md` with the same voice as 42 Folds.
3. **Build** with the same pipeline as 42 Folds: anchor alignment → word-keyed scenes → sound design and voice-first mix → captions → 540p proof and audits → 1080p master → covers → Short → QA report.
