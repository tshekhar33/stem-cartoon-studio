# Proof QA report, v1 (Gate 9)

Proof: `/mnt/project-files/radians_long/renders/radians_preview_v1_480p.mp4`
As assembled: SHA-256 `218375533e7b2d3c92518e1125374c842900ca41aaa725b0ffa618af716e0160`, 18,444,169 bytes. The copy in the project files is
18,450,044 bytes (SHA-256 `68a22f3508c46e6ab8d13ec32ba380c881ffbe6a6ce44ffe147a08d28bcbc224`) because the file store adds a
5,875-byte C2PA content-credentials box; its picture and sound are bit-identical
(decoded video MD5 `6d2faa89cc2c88fd28e5efadc046c820`, audio packets MD5 `5b52868d3fdbfff3928b446638bab258`,
both from `ffmpeg -i FILM -map 0:v -f md5 -` and `ffmpeg -i FILM -map 0:a -c:a copy -f md5 -`).
An approval applies to those two streams.

## Container

H.264 High, yuv420p, 854×480, 30 fps; AAC-LC 48 kHz stereo 193 kb/s; 314.533 s; two streams,
no subtitle stream; moov atom before mdat (fast start). Full decode: zero errors.

## Automated checks (`tools/qa_preview.py`, raw output in `qa_preview_output_v1.txt`)

| Check | Result |
|---|---|
| Frames decoded vs the film clock | 9,436 = 9,436 |
| True freezes (whole-frame change < 0.02 for ≥ 1 s) | none |
| Black frames (`blackdetect`, d = 0.1 s, pixel threshold 0.10) | none |
| Stretches ≥ 2.5 s where only the background ripples move | 6, from 2.5 to 3.4 s; none reaches 5 s |
| Chapter cuts, whole-frame change vs the 10 pairs around | 11 of 11 ok |
| Chapter cuts, busiest 8×8 block at full size vs the 4 pairs around | 11 of 11 ok (5.6–9.5 against 2.7–10.1 around; the S10→S11 cut sits inside the wheel's spin, 97 against 93–101) |
| Largest frame-to-frame changes | 0:23.0–0:23.2, the intended clear-out at the start of S02 |
| Loudness (`ebur128`) | −15.9 LUFS integrated, true peak −2.0 dBTP, LRA 3.8 LU |

The still stretches, longest first, and what holds the screen during each:
4:52.5 (3.4 s, "θ = s" and the DEG passenger while the narration states the thesis),
2:08.2 (3.0 s, velocity with right-angle mark), 0:56.0 (2.6 s, "360 equal slices"),
4:43.1 (2.6 s, ticks returning), 2:38.1 (2.6 s, memory anchor rows), 3:47.9 (2.5 s, pendulum
numbers). In each, the narration is describing the state on screen. Three earlier stretches
(2:16.2 turned triangle, 2:48.3 walker at 180°, 4:31.5 mini zoom) are now broken by the stroke
pulses on the spoken line.

## Visual audits

- Whole-film contact sheet, one still every 8 s (`contact_sheet_v1.jpg`, 39 stills).
- Every chapter cut at −0.4 s, the last frame before, the first frame after, and +0.4 s. Each
  chapter opens on exactly the frame the previous one closed on; no black flash and no two
  compositions at once. This audit found the arrow-style jump at 2:54, now fixed (see `../POSTMORTEM.md`).
- Transition interiors at 0/25/50/75/100%: zoom inset opening (1:17.6), guide arrow (1:24.5),
  radius-triangle quarter turn (2:14.3), bent radius (4:18.2); plus the pendulum's +10° extreme and
  the false-claim slot. The rotating triangle crosses the arrow and the "sin θ" label for part of
  its 1.5 s turn; that is the motion being narrated and nothing stays covered.
- Corrected labels at full size: ×133 (1:28.5), the ≈ rows (3:07, 3:13, 4:48).
- Every stroke pulse on a line (13 moments, 1:23.5 to 5:03.2), its peak frame beside the frame
  just before it: each spoken line visibly thickens, and the rim also turns teal.
- The final walk (5:06.75–5:12.6) sampled nine times: the e^{iθ} label stays clear of the walker.
- `design/audit-timestamps.txt` lists 95 timestamps to repeat on the upload master.

## Freeze-frame checklist

- [x] No text-text, text-geometry or card-geometry overlap in resolved frames (only the transitional triangle sweep above)
- [x] No clipping at frame edges
- [x] Target, brace and label groups inside the safe margin
- [x] Active evidence kept out of the bottom band
- [x] Figure and explanation in one viewing zone
- [x] Similar lines distinct (sine solid terracotta, cosine dashed ochre, walked arc teal)
- [x] Limiting geometry visible (the 0.01 step is shown magnified, with its tag)
- [x] No unrelated old object remains (retired families are purged)
- [x] No empty explanatory container persists
- [x] No misleading transform artifact (text is faded, never morphed)
- [x] Numbers, symbols, signs and units correct (`../FACT-CHECK.md`)
- [x] A single dominant object per frame
- [x] Resolved frames hold long enough to read
- [x] Every hold longer than 0.75 s has a closed motion cycle (the 14 s ripple loop, which registers above the freeze threshold)

## Sound-off review (self-review; no independent viewer)

What the picture alone lets a viewer infer:

| Chapter | Inference from the picture |
|---|---|
| S01 | In RAD, sin(0.01) ≈ 0.01; in DEG the same keys give a number 57.3 times smaller; the rule gets a ≠ in DEG |
| S02 | The rule is exact in RAD and carries ÷57.3 in DEG; 7 of 10 students (cited) think otherwise; pendulum and wheel formulas assume radians |
| S03 | "sin x ≈ x" for a small wedge depends on the unit |
| S04 | On a radius-one circle, the walked distance is the angle; 360 is one arbitrary count; 1 rad ≈ 57.3°; zoomed ×133, height and distance of a 0.01 walk are the same length |
| S05 | In degrees, 0.01 is a hundredth of a slice, not a length; the rule is questioned again |
| S06 | At unit speed the velocity is perpendicular to the radius; its upward part is the rate of the height; turning the radius triangle shows that part is cos θ; checks at 0° and 90° |
| S07 | At 180° the walker moves straight down: slope −1 = cos 180° |
| S08 | A degree is 1/57.3 of a radius, so the degree rule is cos ÷ 57.3; the calculator numbers from the start obey it; the factor is π/180 |
| S09 | Four derivatives return sine in RAD and a flat line in DEG |
| S10 | The pendulum formula uses sin θ → θ; for 10° the radian numbers agree within 0.5%, the degree version gives sin 10 = 10; degrees suit fixed angles, radians turning ones |
| S11 | The whole argument on one circle, summarised in four rows |
| S12 | Passenger π/180 in degrees vs 1 in radians; equal angle steps are equal distance steps; e^{iθ} walks with speed |i e^{iθ}| = 1 to i |

Weak points with sound off: the promise line at 0:41 ("you'll never need to memorise the rule
again") is only a pulse on the rule; "Degrees do not make calculus wrong" relies on a ✓.

## Gate 9 sequence

| Step | Status |
|---|---|
| 1 Compile source | Done (all chapters render) |
| 2 Complete half-resolution proof | Done |
| 3 Contact sheet and transcript-derived audit | Done (8 s sheet; cut and transition audits; audit list for the master) |
| 4 Targeted frames for high-risk cues | Done for the cuts, insets, triangle turn, bent radius, pendulum, corrected labels and the final walk |
| 5 High-risk frames at final resolution | Done at proof resolution (480p); repeat on the 1080p master |
| 6 Watch for teaching flow and for layout | Done as frame review; no human viewing session |
| 7 Freeze-frame checklist | Done (above) |
| 8 Black-frame and freeze audit | Done, clean |
| 9 Motion-density comparison against an accepted film | Not done: no accepted film of this format is in the repository. No low-motion run reaches 5 s |
| 10 Same frame rate for proof and master; no per-frame fixed updaters | Done: 30 fps in both; every continuous updater uses dt or absolute time |

## Quality score (self-assessed)

| Category | Weight | Score | Deductions |
|---|---:|---:|---|
| Conceptual and mathematical accuracy | 20 | 19 | Two rounded "=" and one magnification tag were wrong in an earlier render (fixed) |
| Word-level visual coverage | 20 | 18 | Six 2.5–3.4 s holds carry only ambient motion |
| Attention control and hierarchy | 15 | 13 | The 1° slice and the insets are small at phone size |
| Layout, proximity and readability | 15 | 13 | Smallest captions (20–22 pt) are hard to read at 480p |
| Motion grammar and object permanence | 10 | 9 | Triangle sweep crosses labels mid-turn |
| Colour separation and accessibility | 10 | 9 | Not tested with a colour-vision simulator |
| Narration sync and audio | 5 | 5 | |
| Technical delivery and project records | 5 | 4 | Proof only; master, captions and cover pending |
| **Total** | **100** | **90** | At the master threshold; no blocking defect found |

## Open items

- Owner review of this proof (the gate that matters).
- End-screen tail: add 5–20 s of picture after the last word for the i^i link, or keep 0.5 s.
- Gate 10 after approval: render at 1920×1080, repeat the automated checks and this audit list
  on the muxed master, make captions and a cover.

## Upload master (Gate 10), 2026-10-04

Approved by the owner from the proof above. Rendered with `RES=1920,1080 JOBS=4 tools/render_chapters.sh`, then
`tools/assemble_preview.py` and `tools/qa_preview.py` (raw output in `qa_master_output_v1.txt`).
File: `/mnt/project-files/radians_long/renders/radians_master_v1_1080p.mp4`, 1920×1080, 30 fps, 314.533 s,
SHA-256 `a0e56b6d4d0fba2886b0c699feeb427908598e601aefab71911522ff35cd7770` as assembled; decoded video bbbfeabddefafe6e1e726d031b302b44, audio packets 5b52868d3fdbfff3928b446638bab258.
Results: 9,436 frames = clock; no freezes, no black frames, no decode errors; 11 of 11 cuts ok on both metrics;
the same six 2.5–3.4 s still stretches as the proof; −15.9 LUFS, −2.0 dBTP. Contact sheet matches the proof.
Not yet done: captions, cover, end-screen tail (owner's choice pending), the full 95-timestamp audit at 1080p.
