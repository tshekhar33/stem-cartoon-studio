# Infinite ink: x sin(1/x) vs x² sin(1/x) (YouTube Short, the owner's Antigravity version re-animated)

## v2: the owner's original style, smoother animation (current)
| | |
|---|---|
| Master | `../../renders/infinite_ink_short_v2_1080x1920_60fps.mp4` (1080×1920, 60 fps); 540p proof `output_v2/proof_v3_540x960_30fps.mp4` |
| Scene | `scene_v2.py` (class `InfiniteInkV2`) |
| Voice | The owner's narration from the Antigravity render, untouched: same timing, no music bed, no effects, no loudness change (`audio/source/antigravity_vo.wav`, 77.0 s) |
| Kept | Measured from the original's 1080×1920 frames: centred plane (origin 0.35 above centre in the box views, 0.35 below for the ladder, 1.35 below at 2.725 units for the puzzles); 782 px box; axes #A7ABB8 at half brightness until the formula arrives; grid every 1/8 unit; serif tick labels and captions (Caladea, the metric twin of the original's Cambria-style face); formula and status lines on dark plates; 5 px curve with a soft halo; dashed walls; pink arrows and "step ~ 1/n"; the "?" circle; the puzzle text; caption wording, pill and place; every beat on the original's clock |
| Changed (animation only) | 60 fps instead of 15; smooth continuous zooms with live tick labels instead of jumps; zigzags keep streaming while deep in the zoom; the tracing dot glides with a short trail; the arrows step inward as the bounces shrink; smooth morphs between curves; sin(1/x) shown in the box on its line (the original held the flat line there); p sweeps 2 → 1 → 2 on "what exact exponent p flips"; text writes in; a gentle camera breathe so no shot is frozen |
| Kept correct | x sin(1/x) is drawn even. The original drew \|x\| sin(1/x) (odd) under the x sin(1/x) label; owner can ask for the original's shape |
| Status | Built. **Not posted**; owner review first |

QA: see `../../renders/infinite_ink_short_v2_1080x1920_60fps.qa.txt` (written by `finish_v2.sh`).

```
cd projects/infinite_ink_short
GRID_STILLS=1,5,14,24,40,54,66 manim -r 1080,1920 --fps 60 --disable_caching scene_v2.py InfiniteInkV2   # stills vs the original
manim -r 540,960 --fps 30 --disable_caching scene_v2.py InfiniteInkV2                                    # proof
manim -r 1080,1920 --fps 60 --disable_caching scene_v2.py InfiniteInkV2                                  # master
sh finish_v2.sh <render.mp4> ../../renders/infinite_ink_short_v2_1080x1920_60fps.mp4                    # mux original audio + checks
```

## v1: restyle (rejected by the owner; do not post)
| | |
|---|---|
| Master | `../../renders/infinite_ink_short_v1_1080x1920_60fps.mp4` (75.1 s; 1080×1920, 60 fps); 540p proof `output/proof_540x960_30fps.mp4` |
| Voice | The owner's narration, extracted from the Antigravity render (`audio/source/antigravity_vo.wav`, 77.0 s, no music bed: gaps fall to −55…−63 dB). `tools/owner_vo.py` aligned all 193 words and re-spaced the 17 lines: 74.7 s. The voice itself is untouched |
| Original's problems | 15 fps; a small boxed graph with thin strokes and tiny text; long static holds (32–47 s, 3–9 s, 61–77 s); the "ink" never shown; Σ1/n vs Σ1/n², "flat" and "hidden wiggles" told, not shown |
| Remake | 60 fps, navy neon, glowing strokes. A live INK bar on the true arc length; frame 0 a pen racing toward 0 over a ghost of the curve; walls and the 2×2 box slam in; a ×1,000,000 zoom counter; a ball bouncing wall to wall; the 1/n bounces fly into the bar until it bursts to ∞; a pinch to x²; the bar stalls and locks at 2.94; a spirit level on "flat"; a magnifier on "hidden wiggles" that shakes "no"; the ladder panels (shatter, connect, lock); puzzle cards with a wandering p slider and a searching tangent. Shakes on every hit; 25 sound cues |
| Status | Built and checked. **Not posted**; owner review first |

### v1 QA (`output/qa.json`)
| Check | Result |
|---|---|
| Duration | 75.12 s |
| Frames, decode errors | 4,507; 0 |
| Border check | PASS |
| Text safe zone (text-only proof, 10 fps) | PASS after fixes. The first master failed: the ink readout, the zoom counter and the p label reached the right 14%, the captions touched the bottom 25%, and slide-ins crossed the frame edge. That master was deleted, unpublished |
| Still holds ≥ 2.5 s | 0 |
| Loudness, LRA, true peak | −14.4 LUFS, 2.8 LU, −3.8 dBFS |
| Drift | none |
| Captions | burned in; `captions.srt` (17 cues) |
| SHA-256 | `ff616fc178d8065a396fdcfafd6b0b2cdb0dd08268d7b019618a1362229d5e61` |

Known nits: from about 42 to 44.8 s the INK readout dips from 2.94 to 2.71 as the view zooms back out, before the lock shows 2.94. The zoom counter briefly reads "×1" at about 30 and 44 s.

### v1 commands
```
python3 tools/owner_vo.py projects/infinite_ink_short projects/infinite_ink_short/audio/source/antigravity_vo.wav
python3 tools/shorts_sound.py projects/infinite_ink_short
cd projects/infinite_ink_short
FB_TEXT_ONLY=1 manim -r 270,480 --fps 10 --disable_caching scene.py InfiniteInk     # then tools/safe_zone_check.py against a plain #070B1A frame
manim -r 1080,1920 --fps 60 --disable_caching scene.py InfiniteInk
python3 ../chasing_pi/finalize.py . <master.mp4> infinite_ink_short_v1_1080x1920_60fps --cover 0.6
```
