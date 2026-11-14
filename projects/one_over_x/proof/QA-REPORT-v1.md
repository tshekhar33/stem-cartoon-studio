# QA report: proof v1 (480p)

File: `/mnt/project-files/one_over_x/renders/ox_preview_v1_480p.mp4`
Video stream MD5 `3b93b19bc3f850357b7efca338983471`, audio stream MD5
`444d9f9c640e384175cc1fa5d565c4eb`, the same on the local render and the shared copy. The shared
copy's whole-file hash and size differ from the local file (13,214,496 vs 13,208,621 bytes) while
both streams match, so the shared folder rewrites the container, not the content. Full tool
output: `render_output_v1.txt`, `assemble_output_v1.txt`, `qa_preview_output_v1.txt`; stills
every 8 s: `contact_sheet_v1.jpg` (also at `/mnt/project-files/one_over_x/renders/ox_contact_sheet_v1.jpg`).

Sound: the live video's own voice-and-music track (`public/audio/original_mix.m4a`, a stream copy
of the upload's AAC, 229.67 s). `tools/make_soundtrack.py` cuts the sign-off "Neutron and
Numbers. Making the complex simple." (213.00–216.91 s): voice to 212.79 s, music back at
216.98 s through a 0.4 s equal-power crossfade, film end 225.07 s (3:45). There are 116
synthesised effect cues.

## Commands

```
~/.venv-manim/bin/python tools/make_soundtrack.py public/audio/original_mix.m4a public/audio/narration_cut_v1.wav
RES=854,480 JOBS=6 tools/render_chapters.sh OUT/media
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media public/audio/narration_cut_v1.wav OUT/proof/ox_preview_v1_480p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/ox_preview_v1_480p.mp4 OUT/proof/contact_sheet_v1.jpg
```

The 12 chapters render in about 70 s with 6 jobs at 480p.

## Automated gates

| Gate | Result |
|---|---|
| Container | 854×480, 30 fps H.264; AAC 48 kHz stereo; 225.067 s |
| Frames decoded vs film clock | 6,752 = 6,752 |
| Per-chapter frames vs clock | 12/12 exact |
| CUE-OVERRUN (late by more than one frame) | none |
| Chapter cuts, whole-frame change vs neighbours | 11/11 ok |
| Chapter cuts, busiest 8×8 block | 11/11 ok |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | -16.0 LUFS integrated, true peak -2.8 dBTP, LRA 2.0 LU (soundtrack gain -1.8 dB) |

The largest frame-to-frame changes (118.5 s and 155.6–155.8 s) are the fades at the end of S07
and S09, where the lane clears for the next chapter. They are intended.

## Problems found and fixed during the proof

1. **S08 crashed** (`ValueError: zip() argument 2 is shorter than argument 1`). The x readout,
   a `DecimalNumber` with live updaters, was morphed into "e = 2.718…" and its glyph count
   changed mid-animation. Its updaters are now cleared once the slider stops, and the morph is a
   crossfade (`FadeTransform`).
2. **Cue overruns** in S09 (0.30 s), S10 (0.23 s) and S11 (0.77 s).
   - S09: an extra pulse after the +C reveal ran into the cut. It was dropped.
   - S10: the n slider is re-timed so its last two steps play under "shrink to zero together",
     with the top and bottom labels highlighted.
   - S11: the red family now appears on "the same curves" and races off in 0.8 s, landing on
     "infinity"; "The infinity" gets its own pulse.
3. **Layout.**
   - S09 dimmed the plot with `set_opacity`, which filled the curve's polygon grey. It now uses
     `fade`, which scales each part's own opacity.
   - S08's lane was re-spaced: the readouts, "e = 2.718…", ln 2 and the boxed ∫₁ˣ dt/t = ln x no
     longer overlap.
   - The F_n plot now stops at x = 6, so the curves stay clear of the formula. The ln legend in
     S11 moved to the top left, and the split formula and "the constant" fit in frame.
   - In S12 the box around ln|x| now moves with its formula; before, an empty box was left
     behind and later framed x^{n+1}.
   - S07's log rule and S08's e readout crossfade instead of morphing glyph by glyph.
4. **Four holds of 2.5 s or more**, at 203.9 s (3.1 s), 94.6 s (3.0 s), 129.0 s (2.9 s) and
   34.9 s (2.7 s). Fixes: the 1 × 1 square and the "area < 1" chip pulse on "By the end" (S03);
   the ×2 hops and counters pulse on "counting multiplications is exactly" (S06); the curve, the
   integral's limits and the e mark react to "the area under one over x from one to x" (S08);
   the "n ≠ −1" sticker shivers and lifts to show the "?" under it (S12).
5. **Two cut jumps.** The S04→S05 and S05→S06 cuts brightened a region, because the copy that
   was about to move was stacked on its original. The copies now start invisible. The [2, 4]
   "A" label also sat under the moving slab in S05 and over it in S06; labels are now always on
   top.

## Checked by eye

Stills of every chapter at 360p, then the 480p contact sheet. Frame 0 shows the curve, the area
from 1 to 2 marked "?" and the power-rule card. The cuts at 54.2, 77.7 and 175.8 s were compared
frame by frame.

## Not done

- The 1080p master and captions wait for the owner's review of this proof.
- Thumbnail A needs the owner's puzzled-face shot. The owner's current thumbnail and CTR figure
  were asked for and have not arrived.
