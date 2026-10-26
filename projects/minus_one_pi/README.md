# Why (-1)^π is weirder than you think

Production, 2026-10-25. The owner supplied the narration (ElevenLabs voice "Puja", 3:02), a vidIQ
outline, the title "Why (-1)^π is weirder than you think" and two vidIQ thumbnails. They asked
for an engaging film on that audio.

**Status:** 480p proof v1 delivered on 2026-10-25 and approved by the owner on 2026-10-26 ("yeah
good render it in hq"). The 1080p master v1 and captions were delivered on 2026-10-26:
`/mnt/project-files/minus_one_pi/renders/mop_master_v1_1080p.mp4` (3:08) and `mop_captions_en.srt`.
Every QA gate passes (`proof/QA-REPORT-v1.md`, `proof/QA-REPORT-master-v1.md`). Nothing is
published, and no packaging has been made.

## Decisions

- **Style.** The radians film's look and grammar: mint substrate, the complex plane at the radians
  circle's place, the anchor (−1)^π with at most three lane rows, and Delta on the rim. The
  radians film ends on e^{iθ} walking the circle, and this film starts there.
  `design/VISUAL-SYSTEM.md` is the contract.
- **The picture idea.** A logarithm of −1 is a walk to −1: π, 3π, 5π, … So (−1)^π means "walk π
  times as far". The principal branch walks π half-turns (π² ≈ 9.87) and lands on
  −0.9027 − 0.4303 i. The other branches land 50.97° apart and never repeat, and none of them is
  real.
- **The narration has a maths error.** It says "e to the minus pi squared … cosine zero plus i
  sine zero". `tools/edit_voice.py` cuts that 11.2 s line and leaves a 3.3 s silence, in which
  the screen shows e^{iπ²} = cos π² + i sin π². A one-line re-record would let the voice say it.
- **The call to action** at the end of the narration is kept, because it is the owner's audio.
  The live 1/x video lost viewers at its sign-off, so the proof runs the call to action over new
  facts (no two values are equal, none is real).
- **vidIQ outline and thumbnails.** The recording follows the outline. The thumbnails are the
  owner's to choose; none was made here.

## Files

| Item | Where |
|---|---|
| Delivered recording (unmodified) | `public/audio/voiceover_elevenlabs_puja_v1.mp3`, also at `/mnt/project-files/minus_one_pi/audio/` |
| vidIQ thumbnails as supplied | `/mnt/project-files/minus_one_pi/plan/vidiq_thumb_A_so_weird.jpeg`, `vidiq_thumb_B_dark.jpeg` |
| Transcript (from the audio) and word timings, raw and edited | `analysis/transcript_v1.txt`, `analysis/word_timings_v1.json`, `analysis/word_timings_edit_v1.json` |
| Voice edit (the cut and four pauses) | `tools/edit_voice.py` (rebuilds `public/audio/narration_edit_v1.wav`, not committed) |
| Design contract | `design/VISUAL-SYSTEM.md` |
| Scenes S01–S09, chapter clock, Delta on the rim | `src/` |
| Sound effects (synthesised, D-major pentatonic) | `tools/sfx.py` |
| Proof v1: QA report, tool output, contact sheet | `proof/` |
| Captions (47 cues, from the edited timings) | `publish/mop_captions_en.srt` |

`proof/QA-REPORT-v1.md` has the build commands for the proof, and `proof/QA-REPORT-master-v1.md`
has them for the master.
