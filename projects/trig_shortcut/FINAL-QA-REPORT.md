# QA report: The Trig Shortcut That Feels Like Cheating (film v1)

Built on 16 Nov 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, voice Joseff Novak) of a script
written before recording (`script_source.py`). **Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/trig_shortcut_v1/trig_shortcut_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 256 kb/s 48 kHz stereo, 251.8 s (4:12), 126 MB | No (git-ignored; rebuild with the command below) |
| `renders/trig_shortcut_v1/trig_shortcut_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 49 MB | Yes |
| `renders/trig_shortcut_v1/trig_shortcut_review_720p_v1.mp4` | 720p review copy, CRF 23, 22 MB | Yes |
| `renders/trig_shortcut_v1/trig_shortcut_proof_540p_v1.mp4` | 540p proof, scaled from the master (same picture) | Yes |
| `projects/trig_shortcut/captions.srt` | 58 cues from measured word times; the text is the script itself | Yes |
| `renders/trig_shortcut_v1/covers/` | cover A (the owner's choice, corrected) and cover B (`PACKAGING.md`) | Yes |

**Master checksum.**
- SHA-256: `5ba9eeb95b0272dedd3a919064283569e6b8c129d42772d38141f141ea215834`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Maths (`tools/verify_math.py`) | 162 / 162 pass, including every cell of the cover's table |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 6 blocks |
| Alignment | 42 / 42 sentences forced, 512 of 635 tokens anchored (81 %), 0 out of order |
| Payoff silences (`tools/insert_pauses.py`) | 10 cuts at sentence gaps, 5.4 s added, no word touched |
| Structure (`structure_lint.py`, measured timing) | **WARN** S3: 159 words a minute (target 130–140). PASS S1 (the problem by 0:20), S2 (question at 0:30), S4 (13 pauses of 0.8 s or more), S7 (handoff at 3:52); no flat announcements, no wrap-up lines. |
| Hook (`hook_lint.py`, measured timing) | **WARN** B1: 17 s of spoken numbers in the first minute (the angles and roots; they are the shortcut the title promises). PASS A1, A2 (sine at 0:00), A3 (promise at 0:33). |
| Title (`title_lint.py`) | Cover A WARN (the title repeats "trig"); cover B PASS |
| Loudness | −14.8 LUFS integrated, 4.8 LU range, −4.9 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Three slopes | Reference (Median) |
|---|---|---|---|
| On screen | 220 s of 252 s (88 %) | 99 % | 38 % |
| Moving while on screen | 91 % | 85 % | not measured |
| Large (taller than 30 % of the frame) | about 14 s | about 44 s | about 12 s above 45 % |

Pip is smaller here (140 px) because the circle scenes give the space to the maths; his close-ups are the question
(0:30), the "?" over the hyperbola (3:52) and the cover frame. The mask counts any pixels of his orange, so it is a
guide, not a precise figure.

## Review and audit history

- **Stills reviews per shot** (about 90 frames) fixed: the count digits that read as exponents; the angles snapping
  back too early; an empty frame at 0:35; labels on the y-axis; Pip covering the sine leg (he now rides a cart on the
  point instead of a hanging gondola); overlapping 30°/60° labels; the tangent row spacing; the formula on the axis
  in the count; the end-screen brand over Pip's head.
- **A 72-frame sweep** (every 3.5 s) found triple images of the table text during a fast pan at 1:50; the three fast
  camera moves were slowed.
- **The first 540p proof** (rendered before the master): 0 black, but 1 freeze (2:40–2:42, the parallel-lines hold)
  and 1 low-motion run (1:46–1:47, the 45° hold). Fixed with light pulses climbing both parallel lines and a
  breathing fill on the squares; both segments re-rendered and re-audited clean.
- **The master** and the proof scaled from it: all gates pass.

**Not a gate.** The cue-latency heuristic flags 32 of 74 cues with no measurable rise in motion within 0.23 s; most
are labels or colour changes inside shots that are already moving.

## Known limits

- **Voice.** The owner recorded with Joseff Novak (Calm and Professional), not Liam; the playbook records it.
- **Pace.** 159 words a minute after the inserted silences; the target is 130–140. Next script: about 540 words for
  4 minutes.
- **Overlap.** Two existing channel videos cover similar ground (`research/STUDIO-AI-REVIEW.md`); this film tests a
  different package and different content.
- **Pad and SFX** are synthesised by `tools/make_audio.py`, not licensed; `--no-pad` removes the pad.

## Commands

```
export PYTHONPATH=src
python3 projects/trig_shortcut/tools/verify_math.py
.venv/bin/python projects/trig_shortcut/tools/align_anchor.py projects/trig_shortcut/audio/narration_16k.wav
.venv/bin/python projects/trig_shortcut/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/trig_shortcut/audio/timing.json
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/trig_shortcut/audio/timing.json
.venv/bin/python projects/trig_shortcut/tools/make_audio.py
.venv/bin/python projects/trig_shortcut/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/trig_shortcut/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/trig_shortcut/audio/final_mix.wav --out renders/trig_shortcut_v1/trig_shortcut_upload_master_v1.mp4
.venv/bin/python projects/trig_shortcut/tools/audit_video.py renders/trig_shortcut_v1/trig_shortcut_upload_master_v1.mp4 \
    renders/trig_shortcut_v1/audit_master
cd renders/trig_shortcut_v1
ffmpeg -i trig_shortcut_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart trig_shortcut_review_1080p_crf24_v1.mp4
ffmpeg -i trig_shortcut_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart trig_shortcut_review_720p_v1.mp4
ffmpeg -i trig_shortcut_upload_master_v1.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart trig_shortcut_proof_540p_v1.mp4
.venv/bin/python projects/trig_shortcut/tools/pip_presence.py trig_shortcut_proof_540p_v1.mp4
```

**Render times on 4 cores.** The first 540p proof took 9.4 min; the 1080p master took 40 min.
