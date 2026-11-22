# QA report: The $1M Riemann Trap: Solved at Last? (film v1)

Built on 22 Nov 2026 on the owner's ElevenLabs recording (`audio/narration_v1.mp3`, voice Dan, "Upbeat Dynamic and
Friendly", 2:37) of YouTube Studio's chosen script, word for word (hook version 2 and its outline). The narration was
stretched to 3:00 with pauses and a synthesised music bed, at the owner's request (at least 3:10). **Not published.**
It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/riemann_v1/riemann_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 256 kb/s 48 kHz stereo, 195.0 s (3:15), 100 MB | No (git-ignored; rebuild with the command below) |
| `renders/riemann_v1/riemann_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24, 43 MB | Yes |
| `renders/riemann_v1/riemann_review_720p_v1.mp4` | 720p review copy, CRF 23, 21 MB | Yes |
| `renders/riemann_v1/riemann_proof_540p_v1.mp4` | 540p proof, scaled from the master (same picture) | Yes |
| `projects/riemann_hypothesis/captions.srt` | 41 cues from measured word times; the text is Studio's script | Yes |
| `renders/riemann_v1/covers/` | cover A ("17M LINES OF PROOF", chosen) and cover B ("ALL ON ½?"), feed check, 160 px strip | Yes |
| `renders/riemann_v1/riemann_audio_preview_v1.mp3` | the 3:15 mix the owner approved | Yes |

**Master checksum.**
- SHA-256: `95286d15cfe3be13f20d4eae7b8b6ab2cf37557de939bd9443cd2758072cc676`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Script = Studio's text | PASS: 383 words, identical word for word (`14.13i` and `0.75` spelled out for the voice only) |
| Maths (`tools/verify_math.py`) | 23 / 23 computed checks pass, 7 sourced facts, 7 NOTE lines for voice lines that are loose (see `research/STUDIO-AI-REVIEW.md`) |
| ElevenLabs script = film script (`tools/check_elevenlabs.py`) | PASS, 5 blocks |
| What was recorded | Every queried line recorded as Studio wrote it (checked by recognition on those windows) |
| Pauses (`tools/insert_pauses.py`, target mode) | 33 edits at sentence gaps, 23.1 s added, no word touched; narration ends at 3:00 |
| Hook (`hook_lint.py`, measured timing) | **FAIL** A2: the voice first names the problem at 0:49 (the screen names it at 0:09, see below). **FAIL** B1: a false positive (it counts the date "20 November 2026" as arithmetic). **WARN** A1, A3. |
| Structure (`structure_lint.py`, measured timing) | **PASS**: S1, S2 (question at 0:22), S3 (129 words a minute), S4 (10 pauses of 0.8 s or more), S7 (handoff at 2:50) |
| Title (`title_lint.py`) | WARN: 37 characters (under 40); no words repeated with either cover |
| Loudness (master) | −13.7 LUFS integrated, 4.3 LU range, −4.0 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |
| Music | Generated from code only (`audio/MUSIC-PROVENANCE.md`): no sample, loop, stock track or AI music service |

## What the screen does with the loose lines

The owner kept Studio's words. The screen stays true where the voice is loose:
- **The hook never says what was proved.** "of the Riemann Hypothesis" appears under the CLAIMED PROOF stamp at 0:09.
- **"fully checked by computer"**: the chip says "checked by computer", "every step, by the Lean kernel".
- **"provided every zero sits in one exact place"**: the staircase is rebuilt from the real zeros (an identity), and
  the line at ½ glows with the question "all on Re(s) = ½ ?".
- **"the syntax contains no logical flaws"**: the screen says "every logical step, from the axioms up".
- **"two full years of publication"**: Clay's rule in three steps (refereed publication, general acceptance, then two
  more years).
- **"shatters prime distribution"**: the hypothetical zero is labelled Re(s) = 0.75 (hypothetical); its wave breaks
  the √x fence, and the chip gives the sizes at x = 10¹² (10⁶ against 10⁹).
- **"no human has explained"**: "explained by a human: not yet", beside the status board's "as of 22 Nov 2026".

## Pip (measured on the proof, hue mask, 2 samples a second)

| Measure | This film | Chain rule | Signed area |
|---|---|---|---|
| On screen | 161 s of 195 s (83 %) | 97 % | 98 % |
| Moving while on screen | 84 % | 95 % | 91 % |
| Large (taller than 30 % of the frame) | 22 s | 104 s (overstated) | about 20 s |

The mask also counts other orange (question marks, chips, the flag). Pip is off screen on the four chapter cards. He
stands still more often than in the chain-rule film (reading the counters, watching the waves), so "moving" is lower.

His jobs: he pushes the green bar to two thirds and holds up the date; he watches the checker; he points at each lamp
on the status board; he carries the question mark to the critical line; he walks the number line while the staircase
climbs above him; he reads the two counters; he points at the RH fence; he listens to "how loud?"; he points at ζ(2)'s
tiles and at the first zero; he conducts the 100 waves; he covers his ears when the off-line wave shatters the fence;
he pushes the progress bar notch by notch; he flips the status lamps again; he shrugs at the black box; he walks to the
twin primes; and he hosts the end screen.

## Review and audit history

- **Stills reviews per shot** (about 85 frames) fixed: the staircase label floating before its curve; Pip over the
  "gap" figure; the |ζ| heatmap washed out (new colour ramp); plane labels over the heatmap; "smooth part only" over its
  curve; the x^0.75 wave over the chapter 3 labels (the plot shortened); the year labels on the progress bar under
  Pip; the NOT A PROOF stamp over the counter; Pip over the closing chips; the end screen's scrolling zeros moving the
  wrong way.
- **The data precompute** crashed on the pole of ζ at s = 1 in the |ζ| grid; guarded and re-run.
- **The smoke test**: every 0.25 s and every frame within 1.5 s of each shot change: no errors.
- **The first 540p proof**: 0 black, 0 freezes, 0 low-motion runs. A 60-frame sweep (every 3.2 s) found one chip
  touching the frame edge (fixed). The hook then gained the on-screen name of the problem.
- **The master** and the proof scaled from it: all gates pass.

**Not a gate.** The cue-latency heuristic flags 16 of 59 cues with no measurable rise in motion within 0.23 s (most
are spoken while something is already moving).

## Known limits

- **Hook A2.** The voice names the Riemann Hypothesis first at 0:49; fixing that in the voice means re-recording h2
  ("…a claimed proof of the Riemann Hypothesis"). The screen names it at 0:09.
- **News film.** Every status on screen is dated 22 Nov 2026. On upload day, re-check Clay's page, the Lean community
  statement and any human-readable exposition; update the pinned comment, and re-render the status beats if anything
  changed.
- **Length.** 3:15 with 23 s of added pauses and music; Studio's script is 383 words.

## Commands

```
export PYTHONPATH=src
.venv/bin/python projects/riemann_hypothesis/tools/verify_math.py
python3 projects/riemann_hypothesis/tools/check_elevenlabs.py
.venv/bin/python projects/riemann_hypothesis/tools/precompute.py            # about 2.5 min; writes data/rh_film.json
.venv/bin/python projects/riemann_hypothesis/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/riemann_hypothesis/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/riemann_hypothesis/audio/timing.json
.venv/bin/python projects/riemann_hypothesis/tools/make_audio.py
python3 projects/riemann_hypothesis/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/riemann_hypothesis/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/riemann_hypothesis/audio/final_mix.wav --out renders/riemann_v1/riemann_upload_master_v1.mp4
.venv/bin/python projects/riemann_hypothesis/tools/audit_video.py renders/riemann_v1/riemann_upload_master_v1.mp4 \
    renders/riemann_v1/audit_master
cd renders/riemann_v1
ffmpeg -i riemann_upload_master_v1.mp4 -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a copy \
    -movflags +faststart riemann_review_1080p_crf24_v1.mp4
ffmpeg -i riemann_upload_master_v1.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart riemann_review_720p_v1.mp4
ffmpeg -i riemann_upload_master_v1.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart riemann_proof_540p_v1.mp4
.venv/bin/python ../../projects/riemann_hypothesis/tools/pip_presence.py riemann_proof_540p_v1.mp4
```

**Render times on 4 cores.** The 540p proof took 7.8 min; the 1080p master took 31 min.
