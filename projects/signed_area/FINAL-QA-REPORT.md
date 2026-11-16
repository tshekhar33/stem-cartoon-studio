# QA report: The Calculus Secret That Drains Your Area (film v1)

Built on 16 Nov 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, voice Joseff Novak) of YouTube
Studio's chosen script, word for word (hook option 2 "Exam Trap" and its outline). **Not published.** It is waiting
for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/signed_area_v1/signed_area_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 256 kb/s 48 kHz stereo, 240.5 s (4:00), 110 MB | No (git-ignored; rebuild with the command below) |
| `renders/signed_area_v1/signed_area_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 46 MB | Yes |
| `renders/signed_area_v1/signed_area_review_720p_v1.mp4` | 720p review copy, CRF 23, 20 MB | Yes |
| `renders/signed_area_v1/signed_area_proof_540p_v1.mp4` | 540p proof, scaled from the master (same picture) | Yes |
| `projects/signed_area/captions.srt` | 65 cues from measured word times; the text is Studio's script | Yes |
| `renders/signed_area_v1/covers/` | cover A ("AREA CAN DECREASE") and cover B ("CURVE DIPS BELOW", +3 and −5) | Yes |

**Master checksum.**
- SHA-256: `913a3d4ffd1af0a69c94558cfeb7e7f9e63917e0614b0733d45097f03f08230f`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Script = Studio's text | PASS: 613 words, identical word for word |
| Maths (`tools/verify_math.py`) | 23 / 23 pass |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS |
| Alignment | 42 / 42 sentences forced, 535 of 613 tokens anchored (87 %), 0 out of order |
| Payoff silences (`tools/insert_pauses.py`) | 8 cuts at sentence gaps, 4.35 s added, no word touched |
| Hook (`hook_lint.py`, measured timing) | **FAIL** B8: "simple" at 0:46 ("…by simple arithmetic"), recorded as written; **WARN** A3: no explicit "by the end" promise by 0:45. PASS A1, A2, B1. |
| Structure (`structure_lint.py`, measured timing) | **WARN** S3: 163 words a minute (target 130–140). PASS S1, S2 (question at 0:15), S4 (9 pauses of 0.8 s or more), S7. |
| Title (`title_lint.py`) | Cover A WARN (repeats "area"); cover B PASS |
| Loudness | −14.9 LUFS integrated, 3.5 LU range, −4.9 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |

The lines Claude flagged before recording (`research/STUDIO-AI-REVIEW.md`) were recorded as Studio wrote them, as the
owner chose.

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Trig shortcut | Three slopes |
|---|---|---|---|
| On screen | 236 s of 240 s (98 %) | 88 % | 99 % |
| Moving while on screen | 91 % | 91 % | 85 % |
| Large (taller than 30 % of the frame) | about 20 s | about 14 s | about 44 s |

His jobs: he points at the area, jumps at the EXAM TRAP stamp, measures the +3 rectangle, crouches and pulls the tape
down to −5, ducks the collision, reads the exam paper, paints both regions with a roller, points at the cut, flips the
valley, drives the car forward and in reverse, turns the tank's valve, points through the summary card and at the 1/x
end-screen slot.

## Review and audit history

- **Stills reviews per shot** (about 75 frames) fixed: the cover headline off-centre; the "vanish" valley shrinking its
  fill but not its curve; the cancel labels and the collision chip over the curve; the multiplication labels staying
  on after the camera zoomed out; the exam paper over the curve's tail; low-contrast +30/−50 labels; the odometer
  under the car's readout; the curve's tail running into the tank.
- **A 71-frame sweep** (every 3.4 s): no further problems.
- **The first 540p proof** (rendered before the master): 0 black, but 2 freezes (1:51, the parked car at the end of
  chapter 2; 2:40, the bridge question) and 1 low-motion run (3:30, the glowing valley). Fixed with the car driving
  into place, a moving sweep under the bridge question and a breathing glow; the three segments re-rendered and
  re-audited clean.
- **The master** and the proof scaled from it: all gates pass.

**Not a gate.** The cue-latency heuristic flags 22 of 53 cues with no measurable rise in motion within 0.23 s.

## Known limits

- **Pace.** 163 words a minute; Studio's script is 613 words and the voice reads fast. The edit added the payoff
  silences without touching the words.
- **Overlap.** "Why Integrals Are More Than Just Area?" and the tank video make the "area is only the picture" point;
  this film adds the sign: the exam trap, the reversing car, the draining tank.
- **Pad and SFX** are synthesised by `tools/make_audio.py`, not licensed; `--no-pad` removes the pad.

## Commands

```
export PYTHONPATH=src
python3 projects/signed_area/tools/verify_math.py
.venv/bin/python projects/signed_area/tools/align_anchor.py projects/signed_area/audio/narration_16k.wav
.venv/bin/python projects/signed_area/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/signed_area/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/signed_area/audio/timing.json
.venv/bin/python projects/signed_area/tools/make_audio.py
.venv/bin/python projects/signed_area/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/signed_area/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/signed_area/audio/final_mix.wav --out renders/signed_area_v1/signed_area_upload_master_v1.mp4
.venv/bin/python projects/signed_area/tools/audit_video.py renders/signed_area_v1/signed_area_upload_master_v1.mp4 \
    renders/signed_area_v1/audit_master
cd renders/signed_area_v1
ffmpeg -i signed_area_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart signed_area_review_1080p_crf24_v1.mp4
ffmpeg -i signed_area_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart signed_area_review_720p_v1.mp4
ffmpeg -i signed_area_upload_master_v1.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart signed_area_proof_540p_v1.mp4
.venv/bin/python projects/signed_area/tools/pip_presence.py signed_area_proof_540p_v1.mp4
```

**Render times on 4 cores.** The first 540p proof took 8.6 min; the 1080p master took 36 min.
