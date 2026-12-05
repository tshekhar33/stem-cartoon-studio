# QA report: All of Math Explained in 8 Minutes With One Number (film v1)

Built on 4 Dec 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, Dan, Friendly Relaxed, 6:59.3) of
Claude's script (`script_source.py`), written to the approved outlier plan (`series/map_of_maths/OUTLIER-PLAN.md`).
The owner asked Claude to keep learning and improving. **Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/all_of_math_v1/all_of_math_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 48 kHz stereo, 462.0 s (7:42), 251 MB | No (git-ignored; rebuild with `README.md`) |
| `renders/all_of_math_v1/all_of_math_review_1080p_crf27_v1.mp4` | 1080p review copy from the master, CRF 27, 56 MB | Yes |
| `renders/all_of_math_v1/all_of_math_review_720p_v1.mp4` | 720p review copy from the master, CRF 25, 35 MB | Yes |
| `renders/all_of_math_v1/all_of_math_proof_540p_v1.mp4` | 540p proof (before the two fixes below), 85 MB | No (local only) |
| `projects/all_of_math/captions.srt` | 108 cues from the measured word times; names and numbers shown correctly | Yes |
| `renders/all_of_math_v1/covers/` | thumbnails A, B, C (4K and 1280×720), feed mock-ups, 160 px strip, search mock-up | Yes |
| `projects/all_of_math/PACKAGING.md` | the upload sheet: title, thumbnails, description with measured chapters, tags, cards, end screen | Yes |

**Master checksum.**
- SHA-256: `b195af424a5014ca4908eb36604c8de3cb4e31f15e028b34dacf040308716139`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Script before recording (`hook_lint.py`, `structure_lint.py` on planned timing) | PASS; WARN S3 only (148 words a minute planned) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 10 blocks |
| What was recorded | the script as written (free recognition of the weakest sentences matches it; pi is heard as "high" by the recogniser) |
| Alignment (`tools/align_anchor.py`) | 73 / 73 sentences forced, 84 % of tokens anchored, 0 non-monotonic steps |
| Pauses (`tools/insert_pauses.py`, target 7:42) | 27 edits at measured quiet points, 30.8 s added (chapters 15.6 s, payoffs 14.9 s); the hook untouched; no word touched. The new fit step kept commas and plain gaps at their recorded length |
| Hook (`hook_lint.py`, measured timing) | PASS: A1, A2 ("calculus" at 0:00), A3 (promise at 0:22), B1 |
| Structure (`structure_lint.py`, measured timing) | PASS: S1, S2 (question at 16 s), S3 (142 words a minute), S4 (38 pauses of 0.8 s or more), S7 |
| Maths (`verify_hub.py`) | 31 / 31 PASS (package, script and every generated number on screen) |
| Facts (`research/FACT-CHECK.md`) | every claim sourced: Zu Chongzhi, Lambert 1761, JPL's 15 decimals, Barbier 1860, the 20p and 50p, the Basel problem's dates |
| Loudness (master) | −14.0 LUFS integrated, 3.2 LU range, −3.3 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |
| Length against the title ("in 8 Minutes") | 7:42, under 8:00 |
| Music | generated from code only (`audio/MUSIC-PROVENANCE.md`): no sample, loop, stock track or AI music service |

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | 1/2 = 3 | Determinants |
|---|---|---|---|
| On screen | 436 s of 462 s (94 %) | 98 % | 97 % |
| Moving while on screen | 89 % | 92 % | 92 % |
| Large (taller than 30 % of the frame) | 196 s (overstated: the number-theory orange and the coral counters also count) | 62 s | 183 s (overstated) |

Pip's jobs, one per chapter: host of the hook and the map; walks the grid city's streets; cranks the fraction machine
(one turn per fraction); hops the five-pad pond and then walks the half turn on the circle (his walk is the arc);
pushes the plank and rides it over the three-cornered rollers; stacks the tower's tiles and hops the sine wave's
crossings; draws numbers from two hats; spins with the map at "turning"; hosts the end screen.

## Found and fixed

| When | What | Fix |
|---|---|---|
| Thumbnail draft | cover C's grid-city counter read 3.14159 | it reads 4.00000 (around ÷ across is 32 ÷ 8 in a grid city) |
| Script draft | "not one circle anywhere" overclaims (the roller is built from arcs) | "none of them is about circles" |
| Script draft | "Eight and twelve share two" (they also share 4) | "Six and ten share two" |
| Pause edit | the natural rhythm alone added 79 s (film 8:30, over the title's promise) | a fit step: small beats first, chapter and payoff beats kept; 7:42 |
| Before the proof | the probability tally drew from a linear congruential generator whose low bits alternate parity: 82 % green on screen against the 61 % spoken | seeded `random.Random`: 61.1 %; `verify_hub.py` now checks the tally |
| Build | pi vanished in formulas (Latin Modern has no Greek) | `atlas.fm` sets pi and the operators in STIX |
| Proof review | the "centres bob" label hid behind the plank | moved under the ground line (in the master) |
| Proof review | the calculus ending was two counters on an empty stage for 6 s | the tower and Pip stay on stage (in the master) |

## Known limits

- **38 of 107 cues** show no rise in motion within 0.23 s of their word. Most visuals begin before their word on
  purpose (the tiles start falling before "quarter", the map turns before the chapter's first word). A few
  transitions (the big roller to the family of shapes, the tower to the wave) cross-fade through a thinner frame for
  about half a second.
- **"The pond from my last video"** (algebra chapter) is true only if 1/2 = 3 is the long video published just before
  this one. Reword in a re-record if the order changes.
- **The proof file** is from before the two proof-review fixes; the master and the review copies have them.

## Commands and render times (4 cores)

- Proof (540p): about 21 min. Master (1080p, CRF 18): 85.7 min. Review copies: about 5 min.
- The full rebuild sequence is in `README.md`.
