# QA report: radians follow-up Short, v1

Checked on 2026-10-04 against `RIGOROUS_STEM_VIDEO_SYSTEM.md` (gates 9 and 10) and the Shorts
rules in `CHANNEL_GROWTH_PLAYBOOK.md`. Tools: Manim Community 0.21.0, ffmpeg 6.1.1, numpy 2.4.6,
scipy 1.17.1, Pillow 12.3.0.

| File | Facts |
|---|---|
| Master `radians_short_master_v1_1080x1920.mp4` | as encoded: 18,124,679 bytes, SHA-256 `583c230a68a48490e06bce705ff5079198001845c506bb2cab06548ba005198d`. The copy in `/mnt/project-files/radians_long/short/` gains a content-credentials `uuid` box after `ftyp` (18,130,554 bytes); its streams are identical: video MD5 `5621a055e34992f67354702f2a0908b8`, audio MD5 `9bd4f427b9032c427ff40a3b2336f314` (`ffmpeg -i FILE -map 0:v -c copy -f md5 -`, same with `0:a`), and `moov` still precedes `mdat` |
| Preview `preview_v2.mp4` (540×960, scratch only) | 6,784,988 bytes, SHA-256 `dbd881540614e9eb23e3778bafc8992252dfa53b0cce84bd76d55bb1544d6d46` |
| Soundtrack `mix_master.m4a` | SHA-256 `782d01eefdbfaa2bdfb3b4fef9a9c3be759e970dd4eb965ac0eaba7694ca03c4` |

## Automated checks (`tools/qa_short.py`)

Full output: `qa_master_output_v1.txt` (master) and `qa_preview_output_v2.txt` (preview).

| Check | Master result | Gate |
|---|---|---|
| Size, aspect, frame rate | 1080×1920, 9:16, 60 fps | Pass |
| Video codec | H.264 High, yuv420p, BT.709 primaries, transfer and matrix | Pass |
| Audio | AAC-LC, 48 kHz, stereo | Pass |
| Fast start | top-level boxes `ftyp moov free mdat` | Pass |
| Duration | 34.333 s video, 34.333 s audio; 2,060 frames decoded = 2,060 on the Short's clock | Pass |
| Full decode | exit 0, no errors | Pass |
| Black frames (0.1 s minimum) | none | Pass |
| Subtitle streams | none (captions ship as a separate .srt) | Pass |
| Loudness | -14.1 LUFS integrated, LRA 2.6 LU, true peak -2.0 dBTP | Pass, see note 1 |
| True freezes of 1 s or more | none | Pass |
| Stretches of 2 s or more where only ambient drift moves | none | Pass |
| Low-motion runs of 5 s or more | none | Pass |
| Motion density | mean frame change 0.850, 6.0× the accepted long film's 0.141 | See note 2 |
| Largest frame-to-frame changes | 0.03–0.18 s (the hook flash), 18.90–18.92 s (the answer hit), 32.22 s (the call to action) | All intended |

The preview passed the same checks with the same numbers (to within 0.02 on the motion means).

**Note 1.** The system's default target is -16 LUFS for a long narration-led video "unless the
platform requests otherwise". The Short is mixed to -14 LUFS for the Shorts feed, which YouTube
plays at about -14 LUFS: a -16 mix would play 2 dB quieter than the Shorts around it. True peak
stays within the -1.5 dBTP limit.

**Note 2.** There is no accepted Short in the repository to compare motion density with, so the
reference is the owner-approved long film (16:9, 5:14). The formats differ; the comparison only
shows the Short is far denser, as a Short should be.

## Visual checks

- Whole-Short contact sheet from the muxed master, one still every 2 s plus the last frame,
  with the Shorts UI zones shaded: `contact_sheet_master_v1.jpg`.
- Cue sheets from the muxed master at 45 high-risk moments (just before, at and after every
  state change: frame 0, the flip, the break, the grab, both mode flips, the typing, the result
  decode, the fly to the board, the guess, the hit, the stamp, the whip pan, the stretch, the
  zoom cut, the bend, the question and the call to action): `cue_sheet_master_v1_*.jpg`.
- Frame-by-frame strips of the preview through the hook (0–0.6 s), the grab, the fly, the whip
  pan, the zoom cut, the bend and the call to action.
- Full-resolution crops of the master at 0.00 s, 20.82 s, 27.11 s and 34.33 s.

Defects found and fixed before the master:

1. The finished file had 2,057 frames instead of 2,060: `-shortest` cut 3 frames because the AAC
   stream starts 21 ms early (encoder priming). Removed from `tools/finish.py`.
2. The MEMORISED stamp sat in the top-right corner, under the Shorts header and its search and
   menu icons. Moved to the card's lower right corner, under "cos x".
3. The rule's d/dx fraction overflowed its card by 0.06 units top and bottom. Card enlarged to
   5.2 × 1.42 and the rule set at 58 instead of 66.
4. The card's lower edge and the bottom of "dx" peeked into the top of frame 0. The card now
   fades in as the camera pulls back, so frame 0 shows only the switch.

Freeze-frame checklist: no overlaps between text and figures, nothing clipped, nothing that
must be read inside the Shorts UI zones (the final arrow points into the bottom band on
purpose), one dominant object per beat, no stale object across the whip pan or the zoom cut
(the 57× chip is the one object carried through, on purpose), every number checked:
sin(0.01) = 0.0099998, sin(0.01°) = 0.0001745, ratio 57.29.

## Playbook checks

| Check | Result |
|---|---|
| Title ≤ 50 characters, one object plus one tension | "Your Calculator Breaks a Calculus Rule in Degrees", 49 |
| At most one hashtag | #math only |
| Title object on screen at 0.0 s | the calculator's DEG/RAD switch fills frame 0 |
| Audio hook at 0.0 s | an impact and the switch click both start on the first sample; the flash peaks at 0.03–0.13 s while the camera shakes and pulls back |
| 0.8–1.2 s silence after the key visual change | 0.90 s after "Fifty-seven times smaller" |
| No call to action before the last 10% | the end card starts at 32.19 s of 34.33 s (last 6.2%) |
| Ends on the next question | "Where does 57 come from?" stays on screen through the end card |

## Gates

| Gate | Status | Evidence or gap |
|---|---|---|
| 1 Audio | Pass | the owner's recording is used unmodified (ten phrases, 8 ms fades at each cut); word timings are the long film's alignment, shifted by `src/short_timeline.py` |
| 2 Fact check | Pass | the numbers above; the claims are the long film's, already fact-checked there |
| 4 Word-level score | Pass (self-assessed) | every cue is a lookup of a spoken word; the render fails if a cue matches out of spoken order |
| 7 Resolved keyframes | Partial | checked on production renders, not drawn before animation (as for the long film) |
| 8 Implementation | Pass | renders end to end at 540×960 and 1080×1920 with exactly 2,060 frames |
| 9 Proof QA | Pass, one item open | open: no accepted Short exists for the motion-density comparison (note 2) |
| 10 Master | Pass | every check above, regenerated from the muxed master; captions end at 32.14 s; final frame is the end card; cover exported |

Not verified: how real viewers respond (retention, Related video click-through). That needs
YouTube Studio data after publication.
