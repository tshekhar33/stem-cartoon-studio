# QA report: Hyperbolic functions (film v1)

Built on 3 Nov 2026 on the owner's ElevenLabs narration (`audio/narration_v1.mp3`, voice "Liam"). **Not published.**
It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/hyperbolic_functions_v1/hyperbolic_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 256 kb/s 48 kHz stereo, 512.6 s, 227 MB | No (git-ignored; rebuild with the command below) |
| `renders/hyperbolic_functions_v1/hyperbolic_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 92 MB | Yes |
| `renders/hyperbolic_functions_v1/hyperbolic_review_720p_v1.mp4` | 720p review copy, CRF 23, 43 MB | Yes |
| `renders/hyperbolic_functions_v1/hyperbolic_proof_540p_v1.mp4` | 540p proof, rendered **before** the fixes below; stored at CRF 23 | Yes |
| `projects/hyperbolic_functions/captions.srt` | 154 cues from measured word times | Yes |
| `renders/hyperbolic_functions_v1/covers/` | four cover/title pairs (`PACKAGING.md`) | Yes |

**Master checksum.**
- SHA-256: `dee78737b6436542e1fadb9ef33ab46b9fb0a6b8c8fd3fbabd19f2fb36d679ce`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Hook lint (`hook_lint.py` on `audio/timing.json`) | **FAIL**, on the recorded words. B2: the first sentence opens "This video is about hyperbolic functions" (a topic agenda at 0:00). A1 WARN: the first sentence names no above-floor object. PASS: "cosine" at 0:07 (A2), a promise at 0:26 (A3), 0 s below the floor in the first minute (B1). The narration is the owner's recording, so it was not cut; the picture opens on the payoff (the lantern sweeping a hyperbolic sector) under that line. A re-record that opens on "Someone writes e to the x plus e to the minus x over two on the board…" would pass. |
| Maths (`tools/verify_math.py`) | 58 / 58 pass |
| Alignment | 98 / 98 sentences forced, 1,247 of 1,540 tokens anchored (81 %), 0 out of order |
| Loudness | −14.7 LUFS integrated, 2.4 LU range, −4.6 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |

## Review and audit history

**Stills review.** About 200 frames were checked by eye across every beat at half resolution before the proof.
It fixed label collisions, small formulas, a broken circle morph, empty openings, and end-screen slots that Pip and
the scene sat inside.

**The 540p proof** found one freeze: 1.9 s at 7:09, where the Euler line sat still before "cosine". Its contact
sheet also showed four weak beats and one bug. Fixes (all in the master):
- **7:09 freeze.** The intro *i* now flies into the exponent of e^{ix} on the word "i", and the line is written word
  by word. A segment re-render showed 0 freeze events.
- **6:34 bug.** The hyperbola vanished for about a second when the circle's morph completed; it now stays.
- **0:44.** The cos graph starts drawing with its sentence (no empty second).
- **1:02.** Pip walks on, and a "the halfway trick" title with the elastic fills the beat before f is drawn.
- **2:00–2:20.** The even and odd parts of e^x, and their names, are set large and centred over the dimmed graph.
- **3:03.** "e^x = ?" waits on the row before the series terms arrive.

**Not a gate.** The audit's cue-latency heuristic flags 53 of 140 cues with no measurable rise in motion within
0.23 s. Most are small text or colour changes that a 240×135 difference test cannot see, or cues that land inside
an already-moving shot. The stills review found no cue on the wrong word.

## Known limits

- **Reference recording.** The owner's screen recording of the reference was not in this session's container, so
  the editing study builds on the measured numbers from 1 Nov 2026 plus a web review (`research/EDITING-NOTES.md`).
- **Transcript.** No script text came with the audio. Four words are still uncertain and affect captions only
  (`audio/TRANSCRIPT-NOTES.md`).
- **Speaking rate.** The narration runs at about 185 words a minute, so some holds are short.
- **Pad and SFX.** Both are synthesised by `tools/make_audio.py`, not licensed; `--no-pad` removes the pad.
- **Rig.** Pip has no front view, so the shrug and the wave read lightly in profile.

## Commands

```
export PYTHONPATH=src
python3 projects/hyperbolic_functions/tools/verify_math.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/hyperbolic_functions/audio/timing.json
.venv/bin/python projects/hyperbolic_functions/tools/make_audio.py
python3 projects/hyperbolic_functions/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/hyperbolic_functions/film.py --scale 0.5 --workers 4 \
    --audio projects/hyperbolic_functions/audio/final_mix.wav --out renders/hyperbolic_functions_v1/hyperbolic_proof_540p_v1.mp4
.venv/bin/python -m mograph.render --film projects/hyperbolic_functions/film.py --scale 1.0 --crf 18 --preset medium \
    --workers 4 --audio projects/hyperbolic_functions/audio/final_mix.wav \
    --out renders/hyperbolic_functions_v1/hyperbolic_upload_master_v1.mp4
.venv/bin/python projects/hyperbolic_functions/tools/audit_video.py \
    renders/hyperbolic_functions_v1/hyperbolic_upload_master_v1.mp4 renders/hyperbolic_functions_v1/audit_master
cd renders/hyperbolic_functions_v1
ffmpeg -i hyperbolic_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart hyperbolic_review_1080p_crf24_v1.mp4
ffmpeg -i hyperbolic_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart hyperbolic_review_720p_v1.mp4
```

**Render times on 4 cores.**
- The 540p proof took about 30 min.
- The 1080p master took 115 min.
