# QA report: The Visual Proof That Makes Inverse Trig Obvious (film v1)

Built on 24 Nov 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, 3:55.6) of YouTube Studio's chosen
script, word for word (hook version 1 and its outline). The owner asked for richer stick-figure animation and natural
pauses. **Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/inverse_trig_v1/inverse_trig_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 48 kHz stereo, 290.9 s (4:51), 146 MB | No (git-ignored; rebuild with the commands below) |
| `renders/inverse_trig_v1/inverse_trig_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 57 MB | Yes |
| `renders/inverse_trig_v1/inverse_trig_review_720p_v1.mp4` | 720p review copy, CRF 23, 27 MB | Yes |
| `renders/inverse_trig_v1/inverse_trig_proof_540p_v1.mp4` | 540p proof, scaled from the master (same picture), 14 MB | Yes |
| `projects/inverse_trig/captions.srt` | 68 cues from measured word times; the text is Studio's script | Yes |
| `renders/inverse_trig_v1/covers_reverse/` | covers A (navy), B (black), C (no headline), feed and search mock-ups, 160 px strip | Yes |

**Master checksum.**
- SHA-256: `c95d48640ba0babcd2c5d5c2a4f3bc1211543af18b29bf36b0df3d79c833e986`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Script = Studio's text (`tools/check_script.py`) | PASS: 530 words, token for token |
| Maths (`tools/verify_math.py`) | 24 / 24 computed checks pass, 2 sourced facts, 7 NOTE lines for voice lines that are loose (`research/STUDIO-AI-REVIEW.md`) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 7 blocks |
| What was recorded | The four queried lines (h6, "literally", "curvature", "belongs to") were recorded as Studio wrote them (checked by recognition on those windows) |
| Alignment (`tools/align_anchor.py`) | 37 / 37 sentences forced, 0 non-monotonic steps, 76 % of tokens anchored |
| Pauses (`tools/insert_pauses.py`, natural rhythm) | 81 edits at measured quiet points, 40.4 s added, no word touched; 5 breaks skipped for lack of a quiet point |
| Hook (`hook_lint.py`, measured timing) | **WARN**: A3 only (no "by the end" promise; the promise is in h5 at 0:22, so it passes by hand). PASS A1, A2 ("sine" at 0:00), B1 |
| Structure (`structure_lint.py`, measured timing) | **WARN**: S1 (the first 20 s state the idea rather than a question; the question comes at 0:33) and S3 (147 words a minute, counting the spelled-out maths such as "zero point five two four"; 116 a minute on Studio's 530 words). PASS: S2, S4 (16 pauses of 0.8 s or more), S7 ("Why?" at 4:35) |
| Loudness (master) | −13.6 LUFS integrated, 3.7 LU range, −3.5 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |
| Music | Generated from code only (`audio/MUSIC-PROVENANCE.md`): no sample, loop, stock track or AI music service |

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Riemann | Chain rule |
|---|---|---|---|
| On screen | 255 s of 291 s (88 %) | 83 % | 97 % |
| Moving while on screen | 90 % | 84 % | 95 % |
| Large (taller than 30 % of the frame) | 34 s | 22 s | 104 s (overstated) |

The mask also counts other orange (the 150° arc, "?" marks, chips). Pip is off screen on the chapter cards and in
the climb past the top of the frame.

**What is new in his animation** (`pip2.py`, built on rig v3, which is unchanged): a face with eyes that follow what
he looks at, blinks (sometimes double), brows and a mouth, and ten keyed expressions; reaction marks drawn upright
(!, ?, a sweat drop, sparkles, dizzy stars, z's); hops with anticipation, stretch and a landing squash; a scarf that
streams with his speed; a slide; walking round the outside of a circle and up a straight line, with somersault flips
between surfaces; a mirrored twin; and close-ups (the hook's miss, the dizzy laps, Pip and his twin at 120° and 60°).

His jobs: he holds the bead at height 0.5 in the cover frame and lifts it to "hand it a height"; presents the three
promise cards; lets the bead rise past 1 and reacts when the beam misses; pulls the arc into a straight tape; walks
into the notation trap, windmills at the trapdoor, hops over it and slams the plunger that stamps "NOT THE SAME"; runs
laps while his angle counter climbs; stomps and breaks off the left half; flips onto the tangent line and climbs it;
pushes a point past the boundary and walks the circle while his twin draws the zigzag; climbs the quarter circle to
height 0.999, slides down and waves the trig symbols away; holds up the key, paints the area with a roller, leaps along
the partial sums, runs the 271 years of the timeline, yawns at the slow counter, guides the triangles into 45° and
hosts the end screen.

## What the screen does with the loose lines

The owner recorded the queried lines as Studio wrote them. The screen stays true:
- **h6 "what breaks the geometry the moment that height exceeds one?"** (the film never answers it in the voice): the
  bead rises past 1, the arc grows to a quarter turn and the beam misses the circle; a chip says "above 1, the beam
  misses the circle" and "no angle has a sine above 1".
- **"the curvature flattens horizontally"**: the screen says "the circle flattens out"; the zoom shows the direction.
- **"belongs to Madhava"**: "credited by later Kerala texts", "Kerala, c. 1350–1425".
- **"Expanding this curve yields 1 − 1/3 + 1/5 − 1/7"**: 1/(1 + x²) = 1 − x² + x⁴ − x⁶ + … and "area: 1 − 1/3 + 1/5 − …".
- **"summing 1,000 terms yields 3.1406"**: the counter shows 4 × the sum, with π = 3.14159… beside it.
- **"1/sin(0.5) is 2.086"**: labelled "(0.5 in radians)".
- **"literally"** stays in the voice (a banned word; the owner kept it).

## Review and audit history

- **Stills reviews per shot** (about 180 frames) fixed: π and ≈ missing from Latin Modern Roman (now from the maths
  font); the hook's height label on the circle; promise-card text overflowing; the h6 answer arriving too late (now at
  the miss, with a push-in, and the chapter card shortened to 2.5 s); labels 0.5 and 0.524 on top of each other; Pip
  covering the "arc-sine" lettering; the trap board's text over Pip; the plunger out of reach; one angle chip shown early
  (the wrong "five"); the 150° label on the beam; the zoom inset over the stamp; Pip landing on the summary icons;
  meters reading 22.98 instead of 22.37 after Pip arrived; the trig words in a font without θ; the area box over the
  formula; the series box in the path of Pip's leaps; the timeline bracket through Pip; the plus sign over a digit.
- **Bugs**: `spell()` rewrote a cue tag (fixed); Pip looking at his own hand recursed (fixed).
- **Smoke test**: every 0.25 s and every frame within 1.5 s of each shot change: 1,746 frames, no errors.
- **The first 540p proof**: 0 black, 0 freezes, 0 low-motion runs; a 3.5 s sweep of 83 frames found the plus sign.
- **The master** and the proof scaled from it: all gates pass.

**Not a gate.** The cue-latency heuristic flags 21 of 62 cues with no measurable rise in motion within 0.23 s (most
are spoken while something is already moving).

## Known limits

- **Pace.** 147 words a minute by the lint, because it counts the maths as spoken ("zero point five two four" is five
  words). Studio's 530 words run at 116 a minute.
- **Hook A3 and structure S1** are WARN, as in the plan; the voice was recorded as written.
- **The end screen's right slot** waits for the next video (the π/4 film); until then use "Best for viewer".

## Commands

```
export PYTHONPATH=src
python3 projects/inverse_trig/tools/check_script.py
.venv/bin/python projects/inverse_trig/tools/verify_math.py
python3 projects/inverse_trig/tools/check_elevenlabs.py
.venv/bin/python projects/inverse_trig/tools/align_anchor.py projects/inverse_trig/audio/narration_16k.wav
.venv/bin/python projects/inverse_trig/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/inverse_trig/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/inverse_trig/audio/timing.json
.venv/bin/python projects/inverse_trig/tools/make_audio.py
.venv/bin/python projects/inverse_trig/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/inverse_trig/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/inverse_trig/audio/final_mix.wav --out renders/inverse_trig_v1/inverse_trig_upload_master_v1.mp4
.venv/bin/python projects/inverse_trig/tools/audit_video.py renders/inverse_trig_v1/inverse_trig_upload_master_v1.mp4 \
    renders/inverse_trig_v1/audit_master
cd renders/inverse_trig_v1
ffmpeg -i inverse_trig_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart inverse_trig_review_1080p_crf24_v1.mp4
ffmpeg -i inverse_trig_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart inverse_trig_review_720p_v1.mp4
ffmpeg -i inverse_trig_upload_master_v1.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart inverse_trig_proof_540p_v1.mp4
.venv/bin/python ../../projects/inverse_trig/tools/pip_presence.py inverse_trig_proof_540p_v1.mp4
```

**Render times on 4 cores.** The first 540p proof took 12.8 min; the 1080p master took 57 min.
