# QA report: 1/2 = 3 (And It's Not A Trick) (film v1)

Built on 28 Nov 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, Dan, Friendly Relaxed, 3:02.4) of
YouTube Studio's chosen script, word for word (package 4, the outline from hook version 2). The owner asked to keep
improving the stick-figure involvement. **Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/half_is_three_v1/half_is_three_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 48 kHz stereo, 224.0 s (3:44), 115 MB | No (git-ignored; rebuild with the commands below) |
| `renders/half_is_three_v1/half_is_three_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 46 MB | Yes |
| `renders/half_is_three_v1/half_is_three_review_720p_v1.mp4` | 720p review copy, CRF 23, 22 MB | Yes |
| `renders/half_is_three_v1/half_is_three_proof_540p_v1.mp4` | 540p proof, scaled from the master (same picture), 11 MB | Yes |
| `projects/half_is_three/captions.srt` | 57 cues from measured word times; Studio's text (0.5 and "every day" spelled for reading) | Yes |
| `renders/half_is_three_v1/covers/` | covers A, B, C, feed mock-ups, 160 px strip | Yes |

**Master checksum.**
- SHA-256: `d8e6c9e39caab3eedda5975989df3505955c3f14d2e7601c68fe60a4cec50779`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## What was recorded

- **Studio's last beat was not in the recording.** The narration ends on p4: "what happens when you try to take the
  square root of negative one on this dial?" (checked by recognition of the last minute). The film ends on that
  question, held 4 s over the music, then the end screen: the open problem for the next video, as the owner's
  structure asked. Studio's unrecorded lines stay in `script_source.py` (`NOT_RECORDED`) so the word-for-word check
  still covers the whole text.
- **The one wrong line, p3, was recorded as written** ("that partner only exists when the clock size is a prime
  number"). The screen states the true rule: "every number has a partner only on prime clocks", beside dials of 5, 6,
  7 and 9 pads (on 9, half is 5 but 3 has no partner).
- The loose lines (s6, s9 "division completely breaks", "physically impossible") were recorded as written; the screen
  says "÷ 2 breaks" and "no number × 2 gives 1 on 6 pads".

## Gates

| Gate | Result |
|---|---|
| Script = Studio's text (`tools/check_script.py`) | PASS: 520 words, token for token (478 recorded) |
| Maths (`tools/verify_math.py`) | 26 / 26 computed checks pass, 10 NOTE lines (`research/STUDIO-AI-REVIEW.md`) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 6 blocks |
| Alignment (`tools/align_anchor.py`) | 43 / 43 sentences forced, 91 % of tokens anchored, 0 non-monotonic steps |
| Pauses (`tools/insert_pauses.py`, natural rhythm) | 74 edits at measured quiet points, 25.5 s added, held beats before "one", "three" and "anything"; no word touched; 3 breaks skipped for lack of a quiet point |
| Hook (`hook_lint.py`, measured timing) | **FAIL** A2 and B1 on the lint's word lists (it reads 1/2 = 3 as arithmetic); WARN A1, A3. The manual 30-second test passes (`analysis/RETENTION-PLAN.md`): the held belief (half is 0.5) breaks at 0:05 with the cover's equation on screen from 0:00 |
| Structure (`structure_lint.py`, measured timing) | PASS: S1, S2 (question at 23 s), S3 (139 words a minute), S4 (13 pauses of 0.8 s or more), S7 |
| Loudness (master) | −14.0 LUFS integrated, 4.3 LU range, −2.5 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |
| Music | Generated from code only (`audio/MUSIC-PROVENANCE.md`): no sample, loop, stock track or AI music service |

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Determinants | Inverse trig |
|---|---|---|---|
| On screen | 219 s of 224 s (98 %) | 97 % | 88 % |
| Moving while on screen | 92 % | 92 % | 90 % |
| Large (taller than 30 % of the frame) | 62 s (the mask also counts other orange: the underline, the scale, the door's light) | 183 s (overstated) | 34 s |

**Pip's body is the arithmetic.** One hop is one step on the ring of lily pads. He hops three pads and three more
and lands on 1 (3 + 3 = 6 = 1); he hops by twos, 0 → 2 → 4 → 1, and three hops of 2 give 1, so 1/2 = 3; on six pads
he hops by twos on each spoken number, two, four, zero, two, four, zero, then on, slower and dizzy, and never
reaches 1, until he sits down. Each landing has anticipation, a stretch, a squash and a water plop.

**His other jobs:** he cuts the cake in half and puts a half on the dial scale; hops once per hour as the wall clock
moves from 10 to 3; jumps from the jetty onto the pond; jumps for the gap where 0.5 would be and falls in (clipped at
the waterline), then climbs back; slices the cake again and throws the knife into the pond; stands with his twin on
pads 2 and 3 joined by a glowing link (2 × 3 = 1); walks under the four dials, happy at 5 and 7, worried at 6 and 9;
pushes a door open on the pond; ponders "√−1 = ?"; leaps down to host the end screen.

## Review and audit history

- **Stills reviews per shot** fixed: the hook's equation moved and the badge stamped; the clock's sum running off the
  right edge (twice); a ring too small for the frame (one shared, larger ring); the definition panel colliding with the
  back pad and Pip's head; formulas where Pip stands on the back pad (moved to a side board); hop labels landing on the
  board equation; the six products crammed into one line; the partner labels colliding with a chip; "2 × 3 = 1" on pad
  0's number; Pip's walk running into the dial labels; the scene too bright behind the end screen.
- **Bugs:** the cover equation's parts drawn on top of each other (no advance); a look-at target built from Pip's own
  hand (the thrown knife) recursed, the trap from the inverse trig film; the rig's shadow staying on its first ground
  line (Pip now draws his own on the pad under him).
- **Smoke test**: every 0.25 s and every frame within 1.5 s of each shot change: 1,296 frames, no errors.
- **The first 540p proof**: 0 black, 0 freezes, 0 low-motion runs; its 3.5 s sweep of 64 frames found nothing to fix.
- **The master** and the proof scaled from it: all gates pass.

**Not a gate.** The cue-latency heuristic flags 26 of 64 cues with no measurable rise in motion within 0.23 s (most
are spoken while something is already moving).

## Known limits

- **The hook lint FAILs** (A2, B1): a heuristic blind spot for hooks built on a school object with a deep why. The
  manual test is the gate here.
- **The film ends on the question**, not on Studio's pitch line (not recorded). If the owner records it, it can go
  in the 4 s hold before the end screen.
- **The end screen's right slot** waits for the next video (√−1 on a clock); until then use "Best for viewer" or the
  determinants film.
- **Cover A** follows Studio's description of the owner's chosen cover; the image did not reach the session.

## Commands

```
export PYTHONPATH=src
python3 projects/half_is_three/tools/check_script.py
python3 projects/half_is_three/tools/verify_math.py
python3 projects/half_is_three/tools/check_elevenlabs.py
python3 projects/half_is_three/tools/build_script.py
.venv/bin/python projects/half_is_three/tools/align_anchor.py projects/half_is_three/audio/narration_16k.wav
.venv/bin/python projects/half_is_three/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/half_is_three/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/half_is_three/audio/timing.json
.venv/bin/python projects/half_is_three/tools/make_audio.py
.venv/bin/python projects/half_is_three/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/half_is_three/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/half_is_three/audio/final_mix.wav --out renders/half_is_three_v1/half_is_three_upload_master_v1.mp4
.venv/bin/python projects/half_is_three/tools/audit_video.py renders/half_is_three_v1/half_is_three_upload_master_v1.mp4 \
    renders/half_is_three_v1/audit_master
cd renders/half_is_three_v1
ffmpeg -i half_is_three_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart half_is_three_review_1080p_crf24_v1.mp4
ffmpeg -i half_is_three_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart half_is_three_review_720p_v1.mp4
ffmpeg -i half_is_three_upload_master_v1.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart half_is_three_proof_540p_v1.mp4
.venv/bin/python ../../projects/half_is_three/tools/pip_presence.py half_is_three_proof_540p_v1.mp4
```

**Render times on 4 cores.** The first 540p proof took 10.5 min; the 1080p master took 44 min.
