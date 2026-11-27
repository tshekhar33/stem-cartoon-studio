# Infinite ink: x sin(1/x) vs x² sin(1/x) (YouTube Short, remake of the owner's Antigravity version)

| | |
|---|---|
| Master | `../../renders/infinite_ink_short_v1_1080x1920_60fps.mp4` (75.1 s; 1080×1920, 60 fps); 540p proof `output/proof_540x960_30fps.mp4` |
| Voice | The owner's narration, extracted from the Antigravity render (`audio/source/antigravity_vo.wav`, 77.0 s, no music bed: gaps fall to −55…−63 dB). `tools/owner_vo.py` aligned all 193 words and re-spaced the 17 lines: 74.7 s. The voice itself is untouched |
| Original's problems | 15 fps; a small boxed graph with thin strokes and tiny text; long static holds (32–47 s, 3–9 s, 61–77 s); the "ink" never shown; Σ1/n vs Σ1/n², "flat" and "hidden wiggles" told, not shown |
| Remake | 60 fps, navy neon, glowing strokes. A live INK bar on the true arc length; frame 0 a pen racing toward 0 over a ghost of the curve; walls and the 2×2 box slam in; a ×1,000,000 zoom counter; a ball bouncing wall to wall; the 1/n bounces fly into the bar until it bursts to ∞; a pinch to x²; the bar stalls and locks at 2.94; a spirit level on "flat"; a magnifier on "hidden wiggles" that shakes "no"; the ladder panels (shatter, connect, lock); puzzle cards with a wandering p slider and a searching tangent. Shakes on every hit; 25 sound cues |
| Status | Built and checked. **Not posted**; owner review first |

## QA (final master; `output/qa.json`)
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

## Commands
```
python3 tools/owner_vo.py projects/infinite_ink_short projects/infinite_ink_short/audio/source/antigravity_vo.wav
python3 tools/shorts_sound.py projects/infinite_ink_short
cd projects/infinite_ink_short
FB_TEXT_ONLY=1 manim -r 270,480 --fps 10 --disable_caching scene.py InfiniteInk     # then tools/safe_zone_check.py against a plain #070B1A frame
manim -r 1080,1920 --fps 60 --disable_caching scene.py InfiniteInk
python3 ../chasing_pi/finalize.py . <master.mp4> infinite_ink_short_v1_1080x1920_60fps --cover 0.6
```
