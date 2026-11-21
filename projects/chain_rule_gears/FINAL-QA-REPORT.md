# QA report: The Chain Rule Is Way Weirder Than You Think (film v1)

Built on 20–21 Nov 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, voice Joseff Novak, "Calm and
Professional", 2:56) of YouTube Studio's chosen script, word for word (package 3, hook version 2 and its outline).
**Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/chain_rule_gears_v1/chain_rule_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 256 kb/s 48 kHz stereo, 193.9 s (3:14), 151 MB | No (git-ignored; rebuild with the command below) |
| `renders/chain_rule_gears_v1/chain_rule_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 55 MB | Yes |
| `renders/chain_rule_gears_v1/chain_rule_review_720p_v1.mp4` | 720p review copy, CRF 23, 29 MB | Yes |
| `renders/chain_rule_gears_v1/chain_rule_proof_540p_v1.mp4` | 540p proof, scaled from the master (same picture) | Yes |
| `projects/chain_rule_gears/captions.srt` | 52 cues from measured word times; the text is Studio's script, du/dx shown as written | Yes |
| `renders/chain_rule_gears_v1/covers/` | cover A ("THEY MULTIPLY?!") and cover B ("IT'S JUST GEARS"), feed check, 160 px strip | Yes |

**Master checksum.**
- SHA-256: `ee410ff69381eb665606faaf575f50923691ef57d6e0db90e9d7cac5a580f610`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Script = Studio's text | PASS: 432 words, identical word for word (`du/dx` spelled "d-u d-x" for the voice) |
| Maths (`tools/verify_math.py`) | 35 / 35 pass, plus 4 NOTE lines for voice lines that are loose (see `research/STUDIO-AI-REVIEW.md`) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 5 blocks |
| What was recorded | Every queried line recorded as Studio wrote it (checked by recognition on those windows) |
| Alignment | 36 / 36 sentences forced, 351 of 432 tokens anchored (81 %), 0 out of order |
| Payoff silences (`tools/insert_pauses.py`) | 7 edits at sentence gaps, 2.68 s added (with the 0.4 s lead-in), no word touched |
| Hook (`hook_lint.py`, measured timing) | **FAIL** B8: "simply" at 0:32 ("…expects their rates of change to simply add together"), recorded as written. **WARN** A1 (the first line names gears, not a calculus term; the chain rule is named at 0:08), A3 (no "by the end" promise; the question is answered at 1:57), B1 (11 s of plain arithmetic in the first minute). PASS A2. |
| Structure (`structure_lint.py`, measured timing) | **PASS**: S1, S2 (question at 0:18), S3 (144 words a minute), S4 (10 pauses of 0.8 s or more), S7 (handoff at 2:52) |
| Title (`title_lint.py`) | PASS with both covers |
| Loudness | −14.8 LUFS integrated, 4.6 LU range, −4.4 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |

## What the screen does with the loose lines

The owner kept Studio's words, so the voice says du/dx is "the instant gear radius", u is "the linear speed where
teeth touch", and calculus "jams" on a curved surface. The screen stays true: it shows du/dx = r₁/r₂ live at the
contact, the same tooth speed on both gears (ω₁r₁ = ω₂r₂), u as the middle gear's label, du cancelling over the middle
gear, and the close draws the gears grinding as the voice says without any claim in text.

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Signed area | Trig shortcut |
|---|---|---|---|
| On screen | 188 s of 194 s (97 %) | 98 % | 88 % |
| Moving while on screen | 95 % | 91 % | 91 % |
| Large (taller than 30 % of the frame) | 104 s (overstated, see below) | about 20 s | about 14 s |

The hue mask also counts this film's other orange (the ×10 tags, the rubber strips, the orange pinion), so these
figures are high; "large" is mostly the rubber sheet. Pip is in every shot except the dive into the mesh.

His jobs: he cranks the train from a crate, walks the 2 + 3 miles and cheers, shrugs at "rates add", pulls the rubber
strip to twice its length and stamps ×6, walks the varying strip, points at the surge and shrugs at the crawl, walks
to the two-way gear, turns the gearbox's input crank, cranks the train again for the climax, watches the grid curl,
and hosts the end screen.

## Review and audit history

- **Stills reviews per shot** (about 90 frames) fixed: the hook's train too small and its formula, rulers and labels
  colliding; the walk and machines too small, and the machines landing on the walk; Pip on the walk's floor while on
  the sheet, so his hands never reached the strip; the elliptical gears reading as round (eccentricity raised from
  0.5 to 0.6, re-verified) and a lightening hole reading as an axle; the transmission stamp in the caption zone; the
  climax's title over "links multiply" and its last line over the ×10 tag.
- **A 57-frame sweep** (every 3.4 s): no further problems.
- **The first 540p proof** crashed at the first frame after the hard cut to the close (a helper returned nothing
  while its fade-in was 0); the quarter-second smoke test had stepped over that frame. Fixed, and every frame within
  1.5 s of each shot change now renders.
- **The second proof**: 0 black, 0 freezes, but 11 low-motion runs (the walk's opening, 30–31 s, the machines at
  33–40 s, the end screen). Fixed with the mile segments lighting up, a light running along the hops, Pip cheering,
  tokens flowing through the machines and a breathing next-video slot; the stretches re-rendered and checked against
  the full film's threshold.
- **The master** and the proof scaled from it: all gates pass.

**Not a gate.** The cue-latency heuristic flags 20 of 59 cues with no measurable rise in motion within 0.23 s (most are
spoken while something is already moving).

## Known limits

- **Hook B8.** "simply" at 0:32 is in the recording; removing it means re-recording that sentence.
- **Length.** 3:14, not Studio's 4:00: Studio's script is 432 words. The channel's average view duration has been
  1:10–2:10 whatever the length, so a shorter film should keep a higher share of it.
- **The close** follows the voice's claim that calculus "jams" on a curved surface; on screen nothing says so in text.
  The pinned comment and the next video can set it right (the chain rule holds there; the ratios become matrices).
- **Pad and SFX** are synthesised by `tools/make_audio.py` (409 events, tooth ticks at the train's real tooth-passing
  times), not licensed; `--no-pad` removes the pad.

## Commands

```
export PYTHONPATH=src
python3 projects/chain_rule_gears/tools/verify_math.py
python3 projects/chain_rule_gears/tools/check_elevenlabs.py
.venv/bin/python projects/chain_rule_gears/tools/align_anchor.py projects/chain_rule_gears/audio/narration_16k.wav
.venv/bin/python projects/chain_rule_gears/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/chain_rule_gears/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/chain_rule_gears/audio/timing.json
.venv/bin/python projects/chain_rule_gears/tools/make_audio.py
python3 projects/chain_rule_gears/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/chain_rule_gears/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/chain_rule_gears/audio/final_mix.wav --out renders/chain_rule_gears_v1/chain_rule_upload_master_v1.mp4
.venv/bin/python projects/chain_rule_gears/tools/audit_video.py renders/chain_rule_gears_v1/chain_rule_upload_master_v1.mp4 \
    renders/chain_rule_gears_v1/audit_master
cd renders/chain_rule_gears_v1
ffmpeg -i chain_rule_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart chain_rule_review_1080p_crf24_v1.mp4
ffmpeg -i chain_rule_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart chain_rule_review_720p_v1.mp4
ffmpeg -i chain_rule_upload_master_v1.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart chain_rule_proof_540p_v1.mp4
.venv/bin/python ../../projects/chain_rule_gears/tools/pip_presence.py chain_rule_proof_540p_v1.mp4
```

**Render times on 4 cores.** The 540p proof took 9.3 min; the 1080p master took 41 min.
