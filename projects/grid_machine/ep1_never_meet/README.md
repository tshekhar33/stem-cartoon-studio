# The Grid Machine, Episode 1: "Which one never meets black?"

| | |
|---|---|
| Master | `../../../renders/grid_machine_ep1_v1_1080x1920_60fps.mp4` (64.8 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`, speed 1.03, stability 0.4, style 0.3; **one generation** (856 characters). The take ran 71.4 s because the voice paused 0.9–1.6 s inside lines. `tools/tighten_vo.py --cap 0.36 --long 0.6 --long-before Zero. One.` shortened those silences in the edit to 63.9 s (raw take in `audio/raw/`), plus a 0.9 s tail |
| Presenter | Pip (`../../odds_that_lie/stickman.py`) |
| Structure | Reel playbook (`../../../reports/Reel hooks retention playbook.md`); house rules v2 in `../SERIES_PLAN.md` |
| Status | Pilot, built and checked. **Not posted**; owner review first. `PACKAGING.md`, `FACT-CHECK.md`; QA in `output/qa.json`; 540p proof `output/proof_540x960_30fps.mp4` |

## First 8 seconds
- **Frame 0:** red and blue sliding in beside black on a sheet of graph paper; Pip squinting through binoculars; on screen
  "Which one never meets black?" with RED · BLUE chips. The voice starts at 0.00 s with something the text doesn't say:
  "Red and blue both look parallel to black. One of them is lying."
- **4.3–7 s (foreshadow):** the three equations pop up; an empty 2×2 grid with question marks appears, unexplained.
  "By the end, you'll catch the liar from the equations alone."

## Beats and loops
| Time | Beat | Loops |
|---|---|---|
| 0–4 s | Hook: question + candidates; lines in motion; binoculars | A opens (which one never meets?) |
| 4.3–7 s | Foreshadow: equations, empty 2×2 grid | A; promise |
| 7.6–17.5 s | Rulers: red 1.5 at both ends; blue 1.3 and 1.7, closing in. "But where?" | B opens (where does blue hit?) |
| 17.9–23.3 s | Slide along black (counter x = 0, −10, −20, −36); the pin drops at (−36, 25); BLUE struck out | B closes |
| 23.7–27.7 s | Re-hook: "But sliding can't prove never"; headline "Can red EVER meet black?"; sweep to a million, red's gap still 1.5 | A reopens, sharper |
| 28.0–31.9 s | Prediction: "Lock in your guess", YES · NO, 3-2-1 over the running sweep | prediction |
| 32.0–47.6 s | The test, a₁b₂ − a₂b₁ (progress dots): red's grid 2·6 − 4·3 = 12 − 12 = 0; blue's 2·8 − 5·3 = 16 − 15 = 1 | C (what does the number mean?) |
| 48.1–52.5 s | Same tilt (matching slope triangles); the 1.5 gap slides along and never changes | C closes |
| 52.9–59.4 s | Payoff on the frame-0 picture: NEVER stamped on red; blue's arrow to "meets at (−36, 25)"; headline a₁b₂ − a₂b₁ = 0 → parallel (or the same line) | A closes |
| 59.9–64.8 s | Twist: "But that zero isn't done. In Class twelve, it flattens a whole sheet." The filled grid becomes the Grid Machine; Pip pulls the lever; the sheet starts to flatten; "NEXT: the zero that flattens the grid". Hard stop mid-flatten | Next-A opens |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration (ffprobe) | 64.77 s (gate ≥ 61 s) |
| Frames, decode errors | 3,886; 0 |
| Border check | PASS |
| Text safe zone (text-only proof, 10 fps) | PASS |
| Still holds ≥ 2.5 s | 0 |
| Loudness, LRA, true peak | −14.8 LUFS, 2.5 LU, −3.4 dBFS (gate ≤ −1) |
| Drift from the word clock | none |
| Captions | burned in; `captions.srt` (12 cues) |
| SHA-256 | `9138867902b5814c45954107babe1377ffc990a7ddf0ec5440d5d36e2b0f33f6` |

## Rendering notes
- `GridScene` lists top-level movers (not flattened families) so `redraw()` frames leave no ghosts. A full render
  before that fix kept frame 0 on screen for the whole reel; stills mode could not show it. Always check a full-length
  low-res render, not only stills.
- `redraw()` replaced `always_redraw` here: `become()` deep-copied to align submobjects and made the flattening frames
  take about 6 s each.

## Commands
```
python3 tools/el_narration.py projects/grid_machine/ep1_never_meet --voice FSZ4QLofSALZxepAyq63 --speed 1.03 --stability 0.4 --style 0.3
python3 tools/tighten_vo.py projects/grid_machine/ep1_never_meet --cap 0.36 --long 0.6 --long-before Zero. One.
cd projects/grid_machine/ep1_never_meet
GRID_STILLS=0,6.8,22,36,53.9,63.6 manim -r 540,960 --fps 1 --disable_caching scene.py Ep1      # layout stills
FB_TEXT_ONLY=1 manim -r 270,480 --fps 10 --disable_caching scene.py Ep1                       # text-only proof
python3 ../../../tools/safe_zone_check.py <text-only.mp4> --bg-image <paper_bg.png> --fps 10 --list
manim -r 540,960 --fps 30 --disable_caching scene.py Ep1                                       # preview
manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep1                                     # master
python3 ../../chasing_pi/finalize.py . <master.mp4> grid_machine_ep1_v1_1080x1920_60fps --cover 1.5
```
