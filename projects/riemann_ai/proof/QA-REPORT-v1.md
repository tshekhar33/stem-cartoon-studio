# Proof QA: riemann_preview_v1_480p.mp4 (2026-10-21)

File: `/mnt/project-files/riemann_ai/renders/riemann_preview_v1_480p.mp4`, SHA-256
`4b95c8a68c19340f41d82f43214e055b6b044430f6417bbd3a935293c24f2f16`. Full tool output:
`qa_preview_output_v1.txt`; one still every 8 s: `contact_sheet_v1.jpg`.

## Automated checks

| Check | Result |
|---|---|
| Container | H.264 854×480 30 fps + AAC 48 kHz stereo, 309.200 s |
| Frame count | 9,276 decoded = 9,276 on the film clock; every chapter clip matches its clock exactly |
| Cue overruns | none in any of the 17 chapter logs |
| Loudness | voice delivered at -25.6 LUFS, true peak -1.7 dBTP; film mix -15.9 LUFS integrated, true peak -1.9 dBTP, LRA 3.7 LU (target -16 ± 0.2, TP ≤ -1.5); re-measured independently with ffmpeg `ebur128`: -15.9 LUFS |
| Sync | the voice is laid unshifted from 0.000 s; the limiter's look-ahead is latency-compensated |
| Chapter cuts | all 16 pass both the whole-frame and the busiest-block check |
| Holds with only the ambient waves moving | 213.7 s + 2.7 s (the Dunn quote being read), 241.4 s + 2.5 s ("the only one of the 722 a person edited") |

## Fixes made during QA

- **Delta blinked out at eight cuts.** `Film.retire_all` faded Delta with everything else, so it
  vanished for 0.3 s and popped back at the next chapter. It now keeps Delta and settles it in the
  pose the next chapter opens with.
- **Three small jumps at cuts**: the S03→S04 readout (rebuilt with a different layout), a fourth
  zero (t = 30.42) popping in at S08→S09, and the 2026 counter at S12→S13. Each rebuild now matches
  the previous chapter's last frame.
- **Layout**: the S14 walls at 1/8 vs 1/12 (and 7/8 vs 11/12) were 0.11 units apart on the strip
  and could not be told apart; S14 now has a zoom panel of real parts ¾ to 1, with the two papers
  as side-by-side cards on a common baseline. Smaller fixes: S11 bar labels, the S08 first-zero
  label crossing the strip's edge, the S13 page grid touching Delta, the S15 177,828 label, the
  S15 quote size (with a gloss for RH and quasi-RH) and the S16 headline width.
- **Holds**: beats added at "computer proof checker", "person" and "Riemann hypothesis" (S14, S15).

## Manual still audit

Stills were checked at 240p for every chapter and at 480p for S10–S17 and the fixed cuts. Open
items:

- Audience comprehension is unverified (no viewer test).
- The 1896 slivers are schematic (see README, Known limits).
