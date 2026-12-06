# QA report: This Fraction Fakes π to 6 Decimal Places (film 2, v2)

Built on 6 Dec 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, Dan, Friendly Relaxed, 2:41) of
Claude's script (`script_source.py`), written to the series brief (`series/map_of_maths/SERIES-PLAN.md`, film 2) and
the owner's 28-day Studio read (`CHANNEL_GROWTH_PLAYBOOK.md` section 11). **Not published.** It is waiting for the
owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/pi_fraction_v1/pi_fraction_upload_master_v2.mp4` | **the upload file**: 1920×1080, 30 fps, H.264 CRF 18, AAC 48 kHz stereo, 200.5 s (3:20), 107 MB | No (git-ignored; rebuild with `README.md`) |
| `renders/pi_fraction_v1/pi_fraction_upload_master_v1.mp4` | the first master, kept: two bare stretches (below); do not upload | No (local only) |
| `renders/pi_fraction_v1/pi_fraction_review_1080p_crf27_v2.mp4` | 1080p review copy from the v2 master, CRF 27, 22 MB | Yes |
| `renders/pi_fraction_v1/pi_fraction_review_720p_v2.mp4` | 720p review copy from the v2 master, CRF 25, 14 MB | Yes |
| `renders/pi_fraction_v1/pi_fraction_proof_540p_v1.mp4` | 540p proof, 35 MB (before the three fixes below) | No (local only) |
| `projects/pi_fraction/captions.srt` | 41 cues from the measured word times; 355/113, 22/7, 292, 52163/16604, 1761 and Zu Chongzhi shown correctly | Yes |
| `renders/pi_fraction_v1/covers/` | thumbnails A, B, C (4K and 1280×720), feed mock-ups, 160 px strip, search mock-up | Yes |
| `projects/pi_fraction/PACKAGING.md` | the upload sheet: title, thumbnails, description with measured chapters, tags, cards, end screen | Yes |

**Master checksum.**
- v2 (upload): SHA-256 `b7c79c31ba7523ff122741c8e01f114b6098aa40a65a368959a9d7fcba15c7a1`
- v1 (kept, not for upload): SHA-256 `314381a5de263bc7cc3ea951934dcf99bc6c68f1812994f12c6e385c139854f0`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Script before recording (`hook_lint.py`, `structure_lint.py` on planned timing) | PASS; WARN S3 only (146 words a minute planned) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 5 blocks |
| Alignment (`tools/align_anchor.py`) | 27 / 27 sentences forced, 83 % of tokens anchored (367 of 441), 0 non-monotonic steps |
| Pauses (`tools/insert_pauses.py`, natural rhythm, no target length) | 73 edits at measured quiet points, 28.1 s added (four chapter cards of 2.4 s, payoffs 1.5 s, held beats before "two hundred and ninety-two" and "twice"); no word touched; none skipped |
| Hook (`hook_lint.py`, measured timing) | PASS: A1, A2 ("converge" at 0:07), A3 (promise at 0:23), B1 (6 s of spoken numbers in the first minute) |
| Structure (`structure_lint.py`, measured timing) | PASS: S1, S2 (question at 17.7 s), S3 (138 words a minute), S4 (14 pauses of 0.8 s or more), S7 (handoff at 3:00) |
| Maths (`verify_fraction.py`) | 16 / 16 PASS: the convergents and their digits, the 292, the error 2.67e-7, the first better fraction 52163/16604, the Earth fence (3.40 m), Euclid on 355 and 113 (3, 7, 16), the square's 1; 2, 2, 2 … and its copies |
| Facts (`research/FACT-CHECK.md`) | Zu Chongzhi (429–500, the milü or "close ratio"), Lambert 1761, the Earth's circumference; wording kept to what they support |
| Dry run (`mograph.dry_run`) | 6,016 frames, every motion-blur sample: 0 errors (before the proof and again after the fixes) |
| Loudness (`final_mix.wav`) | −14.0 LUFS integrated, −2.5 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Proof: black frames / freezes / low motion | 0 / 0 / 0 (`renders/pi_fraction_v1/audit_proof/`) |
| Master v2: loudness | −14.1 LUFS integrated, 4.3 LU range, −2.7 dBTP |
| Master v2: black frames / freezes / low motion | 0 / 0 / 0 (`renders/pi_fraction_v1/audit_master/`) |
| Empty screen (`tools/empty_gate.py`, new: runs of 0.6 s or more with under 0.6 % of the frame lit, Pip and the map left out) | proof: 5 runs; master v1: 2 runs; **master v2: 0** (`audit_master/empty_gate.txt`) |
| Length | 3:20 at its natural rhythm (the recording ran 2:41, shorter than the 3:30 planned); inside the 3:00–5:30 band of the Studio read |
| Music | generated from code only (`audio/MUSIC-PROVENANCE.md`): no sample, loop, stock track or AI music service |

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Film 1 | The hub |
|---|---|---|---|
| On screen | 199 s of 200 s (99 %) | 98 % | 94 % |
| Moving while on screen | 89 % | 87 % | 89 % |
| Large (taller than 30 % of the frame) | 104 s | 38 s | 196 s (overstated) |

Pip's jobs:
- In the hook, he waits beside the digits, walks to the machine and cranks out four fractions, then gasps at the jam.
- He points along the measuring game's rows and gasps at the 292.
- He presents Zu Chongzhi's scroll, gasps at the 3.4 m, and walks back to crank out 52163/16604.
- He asks for the guess, points at the whole steps and the square, and cheers "forever".
- He hosts Lambert, the size-or-move question, the clock and the end screen.

## Found and fixed

| When | What | Fix |
|---|---|---|
| Script | the first hook read three fractions aloud: `hook_lint` B1 failed (31 s of spoken numbers in the first minute) | the voice names the idea ("converge", "this one") and the screen carries the fractions; B1 6 s |
| Alignment | "pi's", "pip's", "square's", "hexagons", "favourite" and "womp" were missing from the aligner's dictionary | added before the first run (the script is now scanned first) |
| Stills | the first frame was empty; Pip covered the digits; JAMMED overlapped the gears; the rows overlapped Pip | the picture shows from frame 0; Pip waits at the side and walks in; JAMMED above the cabinet; the rows moved up |
| Stills | the square's copies shrank in place and "forever" did not read | the camera dives one copy per "two" (zoom ×2.414, turned −45°), larger copies fade, then it pulls back out |
| Stills | the STOP stamp sat on Pip; the end screen's formula sat on the clock | the stamp moved left; the clock centred in its slot with the formula under it |
| Proof review (cue frames) | the game opened on a dark, empty bar for 3.5 s; the whole-steps bar was a grey smear at 540p; 0.8 s of blank screen before the square | π's bar lit, with "π = 3.14159…", "how many sticks fit?" and the stick held up under it; a magnifier on the steps, "each 1/113"; the square draws from its sentence's first word. Checked with stills and a dry run; the master's audit covers them |
| Master v1 (new empty-screen gate) | two bare stretches the eye had missed: 1.0 s at 0:34 as the first chapter card left, and 1.75 s at 2:59 on "Next week…", the pitch itself | π's bar grows as the card leaves; the clock fades in on "Next week" while the ruler and arrow leave; master v2 rendered |

## Known limits

- **23 of 42 cues** (master v2) show no rise in motion within 0.23 s of their word. Most visuals begin before their word on
  purpose: the comb starts racing 0.3 s before "two hundred and ninety-two", the clock 0.5 s before "clock", the
  Earth's fence before "Earth". Others are small changes the measure cannot see: a chip, a name card.
- **The proof predates five small fixes** (above). They were checked with stills and a full dry run, not with a
  second proof; the v2 master passed every gate, the empty-screen gate included.
- **Pip walks across the jam board at 1:39** on his way back to the crank (under a second).
- **"Next week, a five-hour clock…"** is true only if film 3 is published a week after this one, as the series
  calendar plans.

## Commands and render times (4 cores)

- Dry run: 21 s. Proof (540p): 11.4 min. Master (1080p, CRF 18): 45 min (twice). Review copies: about 3 min.
- The full rebuild sequence is in `README.md`.
