# QA report: Determinants Are Way Weirder Than You Think (film v1)

Built on 27 Nov 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, Dan, Friendly Relaxed, 2:26.3) of
YouTube Studio's chosen script, word for word (package 2, hook version 1, Studio's outline). The owner asked for 3:30,
with the extra time spread evenly after the hook by music and natural pauses, and not stretched on the end screen.
**Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/determinants_v1/determinants_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 48 kHz stereo, 210.0 s (3:30), 111 MB | No (git-ignored; rebuild with the commands below) |
| `renders/determinants_v1/determinants_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 45 MB | Yes |
| `renders/determinants_v1/determinants_review_720p_v1.mp4` | 720p review copy, CRF 23, 23 MB | Yes |
| `renders/determinants_v1/determinants_proof_540p_v1.mp4` | 540p proof, scaled from the master (same picture), 12 MB | Yes |
| `projects/determinants/captions.srt` | 44 cues from measured word times; the text is Studio's script (2D and 3D shown as symbols) | Yes |
| `renders/determinants_v1/covers/` | covers A and B, feed and search mock-ups, 160 px strip | Yes |

**Master checksum.**
- SHA-256: `e35ac250c41cb54b8c61e20753bb7e46fda4c53344839c13f1dcd22c68b634ea`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## How the 3:30 was reached

The recording is 2:26. The retention data (`research/STUDIO-AI-REVIEW.md`) says viewers stay about 80 to 110 s
whatever the length, and the hook decides the first 30 s. So the hook keeps the recording's pace and the time goes in
after it, where a viewer who stayed can take a slower explanation.

| Step | What | Result |
|---|---|---|
| Pauses (`tools/insert_pauses.py`, target mode) | No added time before 0:28; then chapter interludes, payoff silences, question beats and breaths, weighted by meaning and capped per kind; cuts only at measured quiet points; no word touched | 47 edits, 51.8 s; per 30 s of the film: 3.1, 7.5, 11.6, 9.8, 8.3, 9.1, 2.5 s |
| Music in the pauses (`tools/make_audio.py`) | the bed swells as the ducking releases; every pause of 1.3 s or more after the hook gets a short plucked motif from the current chord | 26 motifs; per 30 s: 0, 5, 6, 4, 5, 4, 2 |
| End screen | 12 s (3:18 to 3:30): two outro bars and one resolving chord that fades out | no stretched music tail |
| Length | narration ends at 3:18.0 | film 3:30.0 |

## Gates

| Gate | Result |
|---|---|
| Script = Studio's text (`tools/check_script.py`) | PASS: 379 words, token for token |
| Maths (`tools/verify_math.py`) | 26 / 26 computed checks pass, 7 NOTE lines for voice lines that are loose (`research/STUDIO-AI-REVIEW.md`) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 6 blocks |
| What was recorded | The four queried lines (a3, c8, c10, x2) were recorded as Studio wrote them (checked by recognition) |
| Alignment (`tools/align_anchor.py`) | 38 / 38 sentences forced, 89 % of tokens anchored |
| Hook (`hook_lint.py`, measured timing) | **WARN**: A3 only (no explicit "by the end" promise; the first line states the thesis that the climax resolves, so it passes by hand). PASS A1, A2 ("vector" at 0:00), B1 |
| Structure (`structure_lint.py`, measured timing) | PASS: S1, S2 (first question at 15.7 s), S3 (116 words a minute), S4 (31 pauses of 0.8 s or more), S7 (handoff at 3:08) |
| Loudness (master) | −14.1 LUFS integrated, 5.3 LU range, −2.4 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |
| Music | Generated from code only (`audio/MUSIC-PROVENANCE.md`): no sample, loop, stock track or AI music service |

## The two Pips (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Inverse trig | Riemann | Chain rule |
|---|---|---|---|---|
| On screen | 204 s of 210 s (97 %) | 88 % | 83 % | 97 % |
| Moving while on screen | 92 % | 90 % | 84 % | 95 % |
| Large (taller than 30 % of the frame) | 183 s (overstated: the orange vector and the orange flipped shape fill the mask) | 34 s | 22 s | 104 s (overstated) |

The mask also counts other orange (the orange vector, the flipped parallelogram, chips). Flat Pip is small and counts
little.

**Flat Pip** is printed on the sheet and drawn through the matrix as a homography, so every shear, stretch, flip and
collapse he suffers is the true image: stretched by [3 1; 1 2], mirrored and upside down at det −4, squashed into the
line at det 0, and turned over with the sheet in the climax.

**The host's jobs:** he pulls the hook's orange tip down across the axis with a rope, hand over hand; waves the
brackets away; walks to the outer box and cuts the six scrap pieces with scissors, one snip each; holds up a fist for
the right-hand rule, turns it over at "upside down" and somersaults; flinches at the alarm bell; hauls on a rope tied to
Flat Pip in the line and cannot pull him out; turns a geared crank that turns the sheet over through 3D; points at the
two dials; presents the flat parallelogram that u lifts into a box; shrugs at the open question; hosts the end screen.

## What the screen does with the loose lines

The owner recorded the queried lines as Studio wrote them. The screen stays true:
- **a3 "Apply any transformation"**: a chip says "a matrix: a linear map"; the grid lines stay straight and parallel.
- **c8 "The mirror reflection was an extra physical dimension all along"**: "a half-turn in 3D (det +1) = a mirror in
  2D (det −1)".
- **c10 "how many dimensions your transformation preserved"** (that is the rank): the dials say "how much space scales
  ×4" and "which way it faces: flipped", with "det = 0: a dimension is lost".
- **x2 "using only a flat cross-product"**: "volume = u · (v × w)" and "a cross product, then a dot product".
- **h3 "an area of negative four"** is the paradox the film resolves: "size 4, but the sign is −".
- **a5 "the excess corner boxes"**: two rectangles and four triangles are cut away, 12 − 2 − 3 − 2 = 5.

## Review and audit history

- **Stills reviews per shot** fixed: the area shot's look target used the view before it existed; cover B's −A under
  the duration badge (B redesigned with Pip); duplicate "?" marks in the hook and the outro; the outro's labels, formula
  and "?" re-laid out; the host's spot in the flip shot.
- **Smoke test**: every 0.25 s and every frame within 1.5 s of each shot change: 1,337 frames, no errors (run again
  after the proof fixes).
- **The first 540p proof**: 0 black, 0 freezes, 0 low-motion runs. Its 3.5 s sweep of 60 frames found the chapter 2
  chips clipping "2nd: orange" once the sheet tilts (the panel moved right) and the outro's chapter card over a
  near-empty stage with a stray arrowhead (the flat parallelogram now waits on the floor for u to lift it).
- **The master** and the proof scaled from it: all gates pass; frames from the new proof at the two fixed passages (1:46, 2:51) and the end screen confirm the fixes.

**Not a gate.** The cue-latency heuristic flags 16 of 48 cues with no measurable rise in motion within 0.23 s (most
are spoken while something is already moving).

## Known limits

- **Hook A3** is WARN, as planned; the voice was recorded as written.
- **The end screen's right slot** waits for the next video (the triple-product film the outro promises); until then use
  "Best for viewer" or the chain rule film.
- **Pace.** 116 words a minute, slower than the 130 to 140 the visual-first rule wants: that is the owner's choice of
  3:30 for a 379-word script, and the time sits in the pauses with music, not in slowed speech.

## Commands

```
export PYTHONPATH=src
python3 projects/determinants/tools/check_script.py
.venv/bin/python projects/determinants/tools/verify_math.py
python3 projects/determinants/tools/check_elevenlabs.py
.venv/bin/python projects/determinants/tools/align_anchor.py projects/determinants/audio/narration_16k.wav
.venv/bin/python projects/determinants/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/determinants/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/determinants/audio/timing.json
.venv/bin/python projects/determinants/tools/make_audio.py
.venv/bin/python projects/determinants/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/determinants/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/determinants/audio/final_mix.wav --out renders/determinants_v1/determinants_upload_master_v1.mp4
.venv/bin/python projects/determinants/tools/audit_video.py renders/determinants_v1/determinants_upload_master_v1.mp4 \
    renders/determinants_v1/audit_master
cd renders/determinants_v1
ffmpeg -i determinants_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart determinants_review_1080p_crf24_v1.mp4
ffmpeg -i determinants_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart determinants_review_720p_v1.mp4
ffmpeg -i determinants_upload_master_v1.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart determinants_proof_540p_v1.mp4
.venv/bin/python ../../projects/determinants/tools/pip_presence.py determinants_proof_540p_v1.mp4
```

**Render times on 4 cores.** The first 540p proof took 10.0 min; the 1080p master took 43 min.
