# QA report: What Is Calculus, Really? (film v1)

Built on 1 Nov 2026 on the owner's ElevenLabs narration (`audio/narration_v1.mp3`, voice "Liam"). **Not published.** It is waiting for the owner's review.

## Deliverables

| File | Spec | In git |
|---|---|---|
| `renders/calculus_what_is_v1/calculus_upload_master_v1.mp4` | 1920×1080, 30 fps, H.264 CRF 18, AAC 256 kb/s 48 kHz stereo, 434.9 s, 219 MB | No (git-ignored; rebuild with the command below) |
| `renders/calculus_what_is_v1/calculus_review_1080p_crf24_v1.mp4` | 1080p review copy, CRF 24 | Yes |
| `renders/calculus_what_is_v1/calculus_review_720p_v1.mp4` | 720p review copy | Yes |
| `renders/calculus_what_is_v1/calculus_proof_540p.mp4` | 540p proof (rendered before the two near-freeze fixes below) | Yes |
| `projects/calculus_what_is/captions.srt` | 122 cues from measured word times | Yes |

**Master checksum.**
- SHA-256: `5e8014b6069d066454e26b71843c1ac0f1acf265b28c40e1d7c014b78dca3703`
- Byte-identical rebuilds are not expected: x264 runs threaded, and the film grain is seeded per frame.

## Gates

| Gate | Result |
|---|---|
| Hook lint (`hook_lint.py` on `script_source.py`) | PASS. "Calculus" is named at 0:05 (measured 0:08.4); promise at 0:39 planned, 0:33.5 measured; 3 s below the floor in the first minute. |
| Maths (`tools/verify_math.py`) | 38 / 38 pass |
| Alignment | 59 / 59 lines forced, 86 % of words anchored, 0 out of order |
| Loudness | −14.6 LUFS integrated, 2.9 LU range, −4.6 dBTP (gate: −15 to −13 LUFS, true peak at or below −1 dBTP) |
| Master, black frames | 0 segments |
| Master, freezes (1.4 s or longer at −55 dB) | 0 events |
| Master, low motion | 0 runs of 1 s or longer |

## Audit history

The 540p proof found two near-freezes (1.4–1.5 s each):
- **At 4:41.** The stacked graphs faded in late. They now fade in on "Stack the two graphs".
- **At 7:11.** The end screen held still. It now has a second wave, a breathing subscribe ring and a drifting needle.

Both segments were re-rendered and showed 0 freeze events. The master contains both fixes.

**Not a gate.** The audit's cue-latency heuristic flags 52 of 118 cues with no measurable rise in motion within 0.23 s. At 1080p, film grain lifts the baseline. Most flagged cues are small text or colour changes that a 240×135 difference test cannot see. The stills check (about 150 frames reviewed by eye, every beat) found no cue that fired on the wrong word.

## Known limits

- **Speaking rate.** The narration is faster than planned (177 words a minute against 140), so some holds are short. Examples: the "?" prediction checkpoint at 1:58 lasts 1.9 s, against the planned silent second.
- **Exaggerated wobble.** The whole-run speed wobble is ±0.5–0.6 m/s, drawn honestly at the graph's scale. On the ramps it shows as gentle bumps.
- **Pad.** The music pad is synthesised by `make_audio.py`, not licensed music. The `--no-pad` flag removes it.
- **Rig.** Pip has no front view and no shoulder-raise channel, so the shrug reads lightly in profile.

## Commands

```
export PYTHONPATH=src
python3 projects/calculus_what_is/tools/verify_math.py
.venv/bin/python projects/calculus_what_is/tools/make_audio.py
python3 projects/calculus_what_is/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/calculus_what_is/film.py --scale 0.5 --crf 23 --preset veryfast \
    --audio projects/calculus_what_is/audio/final_mix.wav --out renders/calculus_what_is_v1/calculus_proof_540p.mp4
.venv/bin/python -m mograph.render --film projects/calculus_what_is/film.py --scale 1.0 --crf 18 --preset medium \
    --audio projects/calculus_what_is/audio/final_mix.wav --out renders/calculus_what_is_v1/calculus_upload_master_v1.mp4
.venv/bin/python projects/calculus_what_is/tools/audit_video.py renders/calculus_what_is_v1/calculus_upload_master_v1.mp4 \
    renders/calculus_what_is_v1/audit_master
```

**Render times on 4 cores.**
- The 540p proof took 20 min.
- The 1080p master took 92 min.
