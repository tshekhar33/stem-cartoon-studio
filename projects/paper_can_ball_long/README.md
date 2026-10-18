# Why Paper Can Wrap a Can—but Not a Ball (long video, 16:9)

| | |
|---|---|
| Master (v2, upload this) | `../../renders/paper_can_ball_long_v2_1920x1080_60fps.mp4` |
| Format | 1920×1080, 60 fps, 3-frame motion-blur blend, 4:22 |
| Voice | Kokoro `af_heart`, speed 1.00, long-form pauses (`LONGFORM_PLAYBOOK.md`) |
| Sound | Long profile: 15 soft payoff tones, a pad-only bed ducked under the voice (`tools/sound_design.py`), −14 LUFS |
| Origin | Owner request, 2026-10-17. It is the first video built with the owner's tactics (RETENTION_PLAYBOOK.md, "Owner tactics for long videos") |
| v1 | `../../renders/paper_can_ball_long_v1_1920x1080_60fps.mp4` (3:53) used the Shorts pace and Shorts sound. It is kept unchanged for comparison and should not be uploaded |

## v2: long-form pace and sound (owner review, 2026-10-18)

The owner flagged that v1 used the Shorts pace and Shorts sound effects, which could hurt long-form performance. The long-form rules now live in `LONGFORM_PLAYBOOK.md`, separate from the Shorts rules. The Shorts rules stay unchanged.

| Measure | v1 (Shorts pace) | v2 (long-form) |
|---|---|---|
| Voice | speed 1.08; 187 wpm overall | speed 1.00; 167 wpm overall |
| Pauses between lines | mean 0.46 s | 0.6 s default; 1.0 s after questions and payoffs; 1.6 s at chapter turns; 0.5 s in the hook |
| Sound effects | 162 (41.7 per minute) on every text change and move | 15 soft tones (3.4 per minute), payoffs only |
| Music | 100 BPM pulse (kick, hats, pad) | pad only, one chord per 8 s; about 18 dB under the voice, rising in pauses |
| Headline changes | one per 2.4 s | about one per 5 s; 43 narration echoes removed (`hl(..., minor=True)`) |
| Fastest text or object change | 0.36 s | 0.6 s |
| Hard question in the hook | 7.5 s | 8.2 s |

How it is built:
- `common.py` sets `PROFILE='long'`.
- A `minor` headline hands over in place: the key headline stays and nothing changes (`Handoff`).
- `Chapter.play` sets a 0.6 s minimum for text and object changes and never runs past the chapter end. `fast=True` exempts word-synced runs.
- `self.reveal()` marks a payoff. In the long profile, only these marks sound. Every other `self.hit()` is muted.
- `tools/align_onsets.py` keeps each word cue on its word after the narration is regenerated. It scales the reference onsets in `audio/word_onsets_ref.json` and snaps them to the new measured onsets.

## How the owner's tactics are applied

The full plan with timestamps is in `analysis/RETENTION-PLAN.md`.

- **Explain, then twist, with the hard question in under 10 s.**
  - 0:00 A can unrolls into a flat label, and not one square stretches.
  - 0:05 The same sheet wrinkles on a ball.
  - 0:08 "Both are round. So what is the ball doing that a can never does?"
- **Title, thumbnail and hook ask one question.** All three thumbnails show the wrapped can ✓ and the wrinkled ball ✗.
- **Grade-8 math only as reminders.**
  - "Around, times height. You know this one." (about 3 s)
  - "Two pi r … Same old formula." (about 4 s)
  - No formula is spoken in the hook.
- **One board-creator tease with a glimpse.**
  - 1:38 Quick detour: a pizza slice droops, then curling it across makes the tip stand straight.
  - Time anchor: "We'll come back to it right after the ball." A pinned "later" card stays on screen.
  - It is paid off at 3:20 with Gauss's remarkable theorem.
- **Less AI-made feel.**
  - Predict, test, surprise: the straw test, the cone guess, and the longer/shorter/same guess.
  - A first-person misstep: "I believed the more curved answer for years."
  - The deep idea is named only after it is seen.
- **Making complex simple.** Gaussian curvature is never defined by formula. It is a string, a ruler and "how much a small circle falls short", and then "curve × curve".

## Chapters (v2 times)

| Start | Chapter | Picture | Payoff |
|---|---|---|---|
| 0:00 | Open | can unrolls; sheet wrinkles on a ball; straw wraps fine | "it's not how much it curves"; open loop "one number ?" |
| 0:33 | Paper's one rule | squares survive roll, curl, fold; can label = flat rectangle; cone unrolls to a fan | bend ✓, stretch ✗; around × height reminder |
| 1:08 | Paper on a ball | drape with true pleats; peeled globe gores with gaps | too much paper ↔ too little skin |
| 1:38 | Tease: the pizza | droop, then curl across: the tip locks straight | pinned "later" card |
| 1:56 | The string test | paper 2πr; can 2πr exactly; viewer guess; ball 2/π (36% short); saddle 1.123× too long | bars for paper, can, ball, saddle |
| 2:36 | The one number | card flips to "curvature"; 0, 0, +, −; ant with string and ruler; ruffles; curve × 0 = 0 (can, straw); curve × curve > 0 (ball); triangle > 180° | the open loop is paid |
| 3:20 | The pizza, explained | slice at 0; bending can't change it (Theorema Egregium, 1827); curl across ⇒ straight along; tape measure, page, roof | the tease is paid |
| 3:48 | Maps | globe ≠ flat; Mercator with Tissot circles; Greenland vs Africa (14×); interrupted equal-area "orange peel" | "a can is secretly flat. a ball never is." |

## Rebuild

```bash
cd projects/paper_can_ball_long
python tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.00
python tools/word_onsets.py h1 h3 p2 s1b n2 c2 c3 c4 m4 s2b s2d t2 t3 z2 z3 z4 m2 n4 n5
python tools/align_onsets.py   # keep each scored word index on its word
WORK=/tmp/pcb_proof  tools/build.sh proof     # 960x540@30, every chapter, padded to exact spans, concatenated
WORK=/tmp/pcb_master tools/build.sh master    # 1920x1080@60 (writes audio/sfx_<chapter>.json)
python tools/sound_design.py && python tools/make_captions.py
ffmpeg -i $WORK/video.mp4 -i audio/mix_premaster.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest \
  ../../renders/paper_can_ball_long_v2_1920x1080_60fps.mp4
manim -s -r 1280,720 thumbs.py ThumbA   # also ThumbB, ThumbC
```

Set `CHAPTERS="Ball Maps"` to re-render only those chapters. The concat step reuses the other clips already in `$WORK`. `JOBS` sets parallel renders (default 3).

## Build notes

- **2.5D surface renderer** (`common.py`):
  - An orthographic `Cam`, painter's sort, and quantised two-tone shading.
  - Depth buckets merge polygons and lines into a few VMobjects per frame (about 0.02–0.05 s per mesh).
  - Every bending is an exact isometry: `roll`, `cone_roll`, `bend_along`, `curl_across`. So the grid squares on screen really keep their sides.
- **Ball drape.** It uses the geodesic polar map. The pleats are sized by the true circumferential excess 1 − sin(ρ/R)/(ρ/R), so the wrinkles show the real amount of extra paper.
- **Saddle circle.** It is a real geodesic circle, traced by RK4 shooting on z = (x² − y²)/(2a). Its bar length (1.123) is computed, not chosen.
- **Map outlines.** They are coarse, hand-entered coastlines (`geo.py`). Their spherical areas are checked in FACT-CHECK.md.
- **Chapter structure.** There is one Scene per chapter with frame-quantised boundaries. `self.at()` takes global narration time. A dt-based clock updater keeps every wait live. Each chapter renders into its own media dir, because a shared LaTeX cache races under parallel renders.

## QA (v2 master, 2026-10-18)

| Check | Result |
|---|---|
| Container | 1920×1080, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 262.217 s (15733 frames) = narration end + 0.95 s |
| Decode | 0 errors |
| Loudness | −14.6 LUFS integrated, LRA 2.4 LU, true peak −3.2 dBFS |
| Static holds | none ≥ 4 s (long-form gate). Four holds of 2.6–3.2 s while the voice explains (0:25, 0:29, 0:46, 3:46) |
| Sync | worst lag 0.16 s (2:42); each clip padded to its exact frame span |
| Sound | 15 payoff tones (3.4 per minute); no other SFX; pad bed about 18 dB under the voice |
| Text | about one headline change per 5 s; no headline drawn over another (frame review) |
| Hook | the can and the ball are both on screen by 0:06; the hard question starts at 8.2 s |
| Captions | `captions.srt`, 47 cues, v2 times |
| SHA-256 | `output/upload-master.sha256` (`6db9e2a3…`); v1 in `output/upload-master-v1.sha256` |

## QA (v1, archived)

Upload master, 2026-10-17.

| Check | Result |
|---|---|
| Container | 1920×1080, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 233.083 s (13985 frames) = narration end + 0.95 s |
| Decode | 0 errors |
| Loudness | −14.7 LUFS integrated, LRA 2.0 LU, true peak −2.0 dBFS |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`); longest 2.32 s at 2:09 |
| Sync | each clip padded to its exact frame span. Measured drift: none, except one 0.07 s overrun in the Tease (inside a single swap) |
| Hook | the hard question starts at 7.5 s (under 10 s); the can and the ball are both on screen by 5 s |
| Captions | `captions.srt`, 47 cues; numerals match the screen (2πr, 0, 180°, 14×, 500) |
| SHA-256 | `output/upload-master.sha256` (`134c9190…`) |

Gate found and fixed. The first master had a 2.73 s still hold at 2:51, where the ball sat behind "what a can never does". It passed in the 30 fps proof but failed at 60 fps. Fixes:
- The ball now turns slowly under the answer.
- The triangle is drawn side by side, with three right-angle marks (90 + 90 + 90).
- Only the Number chapter was re-rendered.

## Lessons for the next videos
- **Run freezedetect on the master, not only the proof.** A hold that passes at 30 fps can fail at 60 fps.
- **An `always_redraw` group whose submobject count grows (0 → 3 sides) does not animate progressively here.** It showed the finished triangle at once. Use `Create` on static parts when the camera is still.
- **Corner cards limit headline width.** With a pinned card on each side, a one-line headline must stay under about 10.6 units (`hl` default), and a two-line headline under about 8.3.
- **Check every moving object against the headline line at its first frame.** The ball sheet started too high and touched the title.

Not verified: audience comprehension (no external viewer test). Retention-plan timings are hypotheses until the Studio curve arrives.
- **Long-form is its own format (2026-10-18).** The Shorts tempo (a sound on every change, a text change every 2 s, 0.4 s pauses) does not carry over to long videos. Check a long video against `LONGFORM_PLAYBOOK.md` before rendering.
- **Manim's `Scene.remove` drops only the exact object.** A headline that entered in slices (`FadeIn(h[:3])`) leaves its parts on screen. Remove every top-level group built from its parts (see `Handoff`).
- **A minimum animation length breaks counted beats.** Exempt word-synced runs (`fast=True`), then check drift in every chapter.
