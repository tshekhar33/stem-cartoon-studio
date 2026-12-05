# QA report: Walk a Circle in This City and π Comes Out as 4 (film 1, v1)

Built on 5 Dec 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, Dan, Friendly Relaxed, 2:53) of
Claude's script (`script_source.py`), written to the series brief (`series/map_of_maths/SERIES-PLAN.md`, film 1).
**Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/pi_city_v1/pi_city_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 48 kHz stereo, 210.0 s (3:30), 116 MB | No (git-ignored; rebuild with `README.md`) |
| `renders/pi_city_v1/pi_city_review_1080p_crf27_v1.mp4` | 1080p review copy from the master, CRF 27, 27 MB | Yes |
| `renders/pi_city_v1/pi_city_review_720p_v1.mp4` | 720p review copy from the master, CRF 25, 16 MB | Yes |
| `renders/pi_city_v1/pi_city_proof_540p_v1.mp4` | 540p proof, 40 MB | No (local only) |
| `projects/pi_city/captions.srt` | 45 cues from the measured word times; Gołąb, 1932, 3.14159, 32 ÷ 8 = 4 shown correctly | Yes |
| `renders/pi_city_v1/covers/` | thumbnails A, B, C (4K and 1280×720), feed mock-ups, 160 px strip, search mock-up | Yes |
| `projects/pi_city/PACKAGING.md` | the upload sheet: title, thumbnails, description with measured chapters, tags, cards, end screen | Yes |

**Master checksum.**
- SHA-256: `3acf5522279b00e047a3b5e1f8fcf21caf5e8822478bffa7001a479bfa74995f`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Script before recording (`hook_lint.py`, `structure_lint.py` on planned timing) | PASS; WARN S3 only (155 words a minute planned) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 5 blocks |
| Alignment (`tools/align_anchor.py`) | 31 / 31 sentences forced, 79 % of tokens anchored, 0 non-monotonic steps |
| Pauses (`tools/insert_pauses.py`, target 3:30) | 64 edits at measured quiet points, 24.9 s added (chapters 7.9 s, payoffs 6.4 s); the hook untouched; no word touched. Four held beats before a key number were skipped: Dan ran those words together, with no quiet point |
| Hook (`hook_lint.py`, measured timing) | PASS: A1, A2 ("So why four?" at 0:13), A3 (promise at 0:19), B1 |
| Structure (`structure_lint.py`, measured timing) | PASS: S1, S2 (question at 13.9 s), S3 (143 words a minute), S4 (13 pauses of 0.8 s or more), S7 (handoff at 3:06) |
| Maths (`verify_city.py`) | 24 / 24 PASS: every claim of the script, plus every number the film draws (the slide's table, Gołąb's 2,000 rules, the 32-block route, 355/113's six decimals, the digits) |
| Facts (`research/FACT-CHECK.md`) | Gołąb 1932 and Adler–Tanton 2000 cited; wording kept to what they prove |
| Dry run (`mograph.dry_run`) | 6,300 frames, every motion-blur sample: 0 errors |
| Loudness (`final_mix.wav`) | −14.0 LUFS integrated, −2.8 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Proof: black frames / freezes / low motion | 0 / 0 / 0 |
| Master: loudness | −14.1 LUFS integrated, 4.3 LU range, −2.8 dBTP |
| Master: black frames / freezes / low motion | 0 / 0 / 0 (`renders/pi_city_v1/audit_master/`) |
| Length | 3:30, as the series plan asks |
| Music | generated from code only (`audio/MUSIC-PROVENANCE.md`): no sample, loop, stock track or AI music service |

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | The hub | 1/2 = 3 |
|---|---|---|---|
| On screen | 206 s of 210 s (98 %) | 94 % | 98 % |
| Moving while on screen | 87 % | 89 % | 92 % |
| Large (taller than 30 % of the frame) | 38 s | 196 s (overstated) | 62 s |

Pip's jobs:
- In the hook, he walks the 32-block route round the diamond.
- He walks an ordinary circle on a rope, then walks the streets.
- He becomes the king on the chessboard (a crown) and walks the hexagon.
- He points along Gołąb's number line.
- He turns this way and that inside the round circle.
- He hosts the digits and the end screen.

## Found and fixed

| When | What | Fix |
|---|---|---|
| Alignment | "hexagons" was missing from the aligner's dictionary and stopped the run | added (with "Go-womp" and "favourite"); the script is now scanned before aligning |
| Stills | the hook's route stepped outside the diamond at each corner | every pair of steps goes inside first, as the hub's taxi does |
| Stills | the π table fell toward 0 near a king's end of the slide (a large power underflowed) and drew a stray line | each step is scaled by its larger coordinate before the power |
| First proof | crashed at 1:50: the same underflow in the slide's outline (0 raised to a negative power) | the same scaling; a dry run of every frame now comes before each proof |
| Stills | the new blocks covered the fountain and the crossed-out ruler | both are drawn over the blocks |
| Proof review | two Pips showed in the dissolves between chapters | Pip walks to the king's cell under chapter 2's card; the round chapter starts where Gołąb's scene left him; the last chapter brings him in under its card |
| Stills | the match chips under the turning shapes touched; the Gołąb name card hit "never below 3" | a shared header with short chips; the labels moved down |

## Known limits

- **16 of 41 cues** show no rise in motion within 0.23 s of their word. Most visuals begin just before their word on
  purpose (the across line starts 0.5 s before "eight"; the street route before "thirty-two"). Others are small
  changes the measure cannot see: the crown, a chip.
- **Two quiet beats of about 1.5 s:**
  - 1:52, the board clears before the triangle streets draw;
  - 2:06, the bare number line before the 2,000 rules drop.

  Pip moves in both, so the low-motion gate passes.
- **"Next week, the fraction…"** is true only if film 2 is published a week after this one, as the series calendar
  plans.

## Commands and render times (4 cores)

- Dry run: 48 s. Proof (540p): 10 min. Master (1080p, CRF 18): 38.6 min. Review copies: about 3 min.
- The full rebuild sequence is in `README.md`.
