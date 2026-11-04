# QA report: Three slopes at the same height (film v1)

Built on 4 Nov 2026 on the owner's ElevenLabs narration (`audio/narration_v1.mp3`, voice "Liam"). **Not published.**
It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/three_slopes_v1/three_slopes_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 256 kb/s 48 kHz stereo, 274.2 s, 133 MB | No (git-ignored; rebuild with the command below) |
| `renders/three_slopes_v1/three_slopes_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 56 MB | Yes |
| `renders/three_slopes_v1/three_slopes_review_720p_v1.mp4` | 720p review copy, CRF 23, 27 MB | Yes |
| `renders/three_slopes_v1/three_slopes_proof_540p_v1.mp4` | 540p proof (same picture as the master) | Yes |
| `projects/three_slopes/captions.srt` | 86 cues from measured word times | Yes |
| `renders/three_slopes_v1/covers/` | four cover/title pairs (`PACKAGING.md`) | Yes |

**Master checksum.**
- SHA-256: `224cbaa6764f73ba7af4b88650d6a0e76cfe96070dffd652edfb2f7d92712ab4`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Hook lint (`hook_lint.py` on `audio/timing.json`) | **WARN** (A3): no explicit promise by 0:45. PASS A1 ("Differentiation measures change."), A2 (above-floor object at 0:00), B1 (0 s below the floor in the first minute). The first lines state the question the ending answers ("why does e to the x come back unchanged, while sine becomes cosine?"), which the rule accepts when checked by hand. |
| Maths (`tools/verify_math.py`) | 65 / 65 pass |
| Alignment | 79 / 79 sentences forced, 627 of 738 tokens anchored (85 %), 0 out of order |
| Loudness | −14.4 LUFS integrated, 2.5 LU range, −4.4 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |

## This film's improvement: Pip's engagement (measured)

The owner asked for the stick figure to hold attention the way Median's figure does
(`research/STICKMAN-ENGAGEMENT-STUDY.md`: on screen 38 % of his natural-log film). Measured on our proof with a hue
mask for Pip at 2 samples a second:

| Measure | Three slopes | Reference (Median, natural log) |
|---|---|---|
| Pip on screen | 271 s of 274 s (99 %) | 38 % |
| Pip moving while on screen | 85 % of his screen time | not measured |
| Pip large (taller than 30 % of the frame) | about 44 s (cold open, ride, "?" close-ups) | about 12 s above 45 % |
| Pip's jobs | 40+ actions keyed to words (`design/SHOT-LIST.md`) | stagehand, typesetter, counter, climber, reactor |

The measurement counts any orange pixels of Pip's colour; it is a guide, not a precise figure.

## Review and audit history

- **Per-act stills reviews** (about 180 frames) fixed: the booth framed too wide; the wheel and its rows clipping at
  the frame edges; two formulas colliding; labels under the cart; the swirl in the wheel-to-track morph (replaced
  by a fade and a drawn track); label overlaps on the ln hill and the tightrope.
- **A full sweep every 3.9 s** (70 frames) before the proof found the remaining overlaps.
- **The 540p proof**: 0 black, 0 freezes, 0 low-motion runs; its contact sheet showed no empty beats except the
  1.6 s wheel-to-track transition at 1:35, which is intended.
- **The master**: the same gates, all pass.

**Not a gate.** The cue-latency heuristic flags 46 of 107 cues with no measurable rise in motion within 0.23 s.
Most are text or colour changes inside shots that are already moving (Pip walking, the wheel turning); the stills
reviews found no cue on the wrong word.

## Known limits

- **Transcript.** No script text came with the audio. Two phrases are uncertain and affect captions only: "Put them
  and log; read them at the same height" (0:07) and "One." (3:54). See `audio/TRANSCRIPT-NOTES.md`.
- **Reference figure.** We kept Pip alone: the narration has no second voice. A companion character is noted in the
  study for a future script with questions and answers.
- **Rig.** Pip has no front view, so his direct looks at the viewer are a head turn and a "?" mark.
- **Pad and SFX** are synthesised by `tools/make_audio.py`, not licensed; `--no-pad` removes the pad.

## Commands

```
export PYTHONPATH=src
python3 projects/three_slopes/tools/verify_math.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/three_slopes/audio/timing.json
.venv/bin/python projects/three_slopes/tools/make_audio.py
.venv/bin/python projects/three_slopes/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/three_slopes/film.py --scale 0.5 --crf 23 --preset veryfast --workers 4 \
    --audio projects/three_slopes/audio/final_mix.wav --out renders/three_slopes_v1/three_slopes_proof_540p_v1.mp4
.venv/bin/python -m mograph.render --film projects/three_slopes/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/three_slopes/audio/final_mix.wav --out renders/three_slopes_v1/three_slopes_upload_master_v1.mp4
.venv/bin/python projects/three_slopes/tools/audit_video.py renders/three_slopes_v1/three_slopes_upload_master_v1.mp4 \
    renders/three_slopes_v1/audit_master
cd renders/three_slopes_v1
ffmpeg -i three_slopes_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart three_slopes_review_1080p_crf24_v1.mp4
ffmpeg -i three_slopes_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart three_slopes_review_720p_v1.mp4
```

**Render times on 4 cores.**
- The 540p proof took about 25 min (it shared the CPU with the cover renders).
- The 1080p master took 72 min.
