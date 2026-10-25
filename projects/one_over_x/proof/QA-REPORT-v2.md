# QA report: proof v2 (480p)

File: `/mnt/project-files/one_over_x/renders/ox_preview_v2_480p.mp4` (3:45, 854×480). Video
stream MD5 `45d2d998f4e27ba126edd497ad94ade1`, audio stream MD5
`4ffb14c2fcb03530092265d2da15d715`, the same on the local render and the shared copy. Proof v1
is kept unchanged beside it. Full tool output: `render_output_v2.txt`, `assemble_output_v2.txt`,
`qa_preview_output_v2.txt`; stills every 8 s: `contact_sheet_v2.jpg` (also at
`/mnt/project-files/one_over_x/renders/ox_contact_sheet_v2.jpg`).

## Why v2

The owner rejected proof v1 on 2026-10-25: too many overlaps, an extra figure in the hook that
was not needed, and a music bed and effects that were too loud. They asked for the style of the
earlier films, without trying too much. What changed:

- **Hook.** S01 is text only: the three power-rule rows are written as the voice says them, then
  fold into the rule. v1 opened on the curve, the area and a "?" card.
- **Lane.** One small anchor formula and at most three rows, each in a fixed slot. v1 stacked up
  to six items with boxes, chips and stickers. All boxes, chips and stickers are gone.
- **Effects.** 12 soft cues (v1: 116), each 10 dB under the trig-table film's levels.
- **Music bed.** Turned down inside the original track with `tools/reduce_music.py`
  (`design/VISUAL-SYSTEM.md`, Sound). Measured on the two delivered proofs over every pause of
  0.3 s or more before the cut: pauses −29.4 dBFS in v1, −38.0 dBFS in v2; speech −18.4 and
  −18.7 dBFS. The gap between voice and bed grew from 10.9 dB to 19.3 dB.

## Commands

```
~/.venv-manim/bin/python tools/reduce_music.py public/audio/original_mix.m4a public/audio/mix_reduced_v2.wav
~/.venv-manim/bin/python tools/make_soundtrack.py public/audio/mix_reduced_v2.wav public/audio/narration_cut_v2.wav --tail public/audio/original_mix.m4a --tail-db -12
RES=640,360 JOBS=6 tools/render_chapters.sh OUT/t2        # layout check, stills per chapter
RES=854,480 JOBS=6 tools/render_chapters.sh OUT/media_v2
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media_v2 public/audio/narration_cut_v2.wav OUT/proof/ox_preview_v2_480p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/ox_preview_v2_480p.mp4 OUT/proof/contact_sheet_v2.jpg
```

`reduce_music.py` printed: pauses (bed only) −27.6 → −36.2 dBFS (−8.6 dB); speech −16.6 →
−16.8 dBFS (−0.2 dB).

## Automated gates

| Gate | Result |
|---|---|
| Container | 854×480, 30 fps H.264; AAC 48 kHz stereo; 225.067 s |
| Frames decoded vs film clock | 6,752 = 6,752 |
| Per-chapter frames vs clock | 12/12 exact |
| CUE-OVERRUN (late by more than one frame) | none |
| Chapter cuts, whole-frame change vs neighbours | 11/11 ok |
| Chapter cuts, busiest 8×8 block | 11/11 ok |
| True freezes ≥ 1 s | 0 |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | −16.0 LUFS integrated, true peak −2.9 dBTP, LRA 2.1 LU (soundtrack gain −1.8 dB) |

## Problems found and fixed during the proof

1. **The first v2 soundtrack was 3 dB hot and clipped.** `reduce_music.py` read the track with
   ffmpeg's `-ac 1`, which sums the two channels at −3 dB each, so the mono signal was 3 dB above
   either channel and 4,388 samples hit full scale. It now averages the channels
   (`pan=mono|c0=0.5*c0+0.5*c1`).
2. **The first v2 soundtrack went silent after 12 s.** `make_soundtrack.py --tail` started its
   3 s fade-out at 9.28 s (the tail's own length minus 3) instead of 3 s before the film's end.
   Caught by the assembler's LRA reading (28.9 LU instead of about 2) and confirmed with
   per-window levels. Fixed; the rebuilt track measures −14.2 LUFS, LRA 2.1 LU, like the source.
3. **One cue overrun** in S08 (0.27 s at "one over x"): the readout now leaves 0.4 s before
   "The area under", and ∫₁ˣ dt/t arrives on that phrase.
4. **Overlaps found in stills** (every chapter at 360p, 8 stills each):
   - S09: the anchor slid to the centre across the fading "area = ln x" row. The plot and the
     row now fade first; the anchor moves 0.05 s after.
   - S11: the "ln x" legend at the curve's end touched F_n(x). It now sits above the curve at
     x = 4.6. The third lane row moved down to y = −1.5 so the red "→ ∞" row has room.
   - S12: ln|x| replaced the "?" flush against "=". It now sits 0.12 to the right.
   - S01, S02: pulses of 1.4 on exponents grew into the x beside them. Exponent pulses are now
     1.2 to 1.25.

## Checked by eye

Stills of all 12 chapters at 360p after every fix, full-size frames of the S01 and S02 pulses,
and the 480p contact sheet. No element overlaps another at rest; the only contact is during a
crossfade in one slot.

## Not checked

Nobody has listened to the mix. The levels above are measured, not heard. Spectral subtraction
can leave a faint "watery" sound on the voice; if the owner hears it, the fallback is
`--alpha 1.0` (gentler) or the pause gate alone.

## Not done

- The 1080p master and captions wait for the owner's review of this proof.
- Thumbnail A needs the owner's puzzled-face shot. Their current thumbnail and CTR figure have
  not arrived.
- Frame 0 no longer matches thumbnail mock A (curve and "?"); it is now the first power-rule row.
