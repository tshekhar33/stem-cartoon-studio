# Side-side-angle: "Same two sides. Same angle. Two different triangles."

| | |
|---|---|
| Master | `../../renders/ssa_two_triangles_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 38.6 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 11 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`) |
| Workflow | The Euclid-series (Thales) house workflow, as used for `../sine_rule_circle_short`, with the safe zone and sound v2 |
| Plan slot | Playbook pilot P12 (`neutron-numbers-math-playbook/07_FIRST_15_SHORTS/P12_missing_congruence_rule.md`). Follows the sine rule Short (this is its "ambiguous case") |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

## House formula, as applied

- **Impossible claim against a known rule, seen by 2 s.** A side of 6 swings from the top of a side of 10 and lands on the bottom arm twice. That gives two triangles with the same two sides and the same 30° angle.
- **One big object, no letters on the figure.** Only the numbers 10, 6 and 30° appear.
- **Serif MathTex headlines** on the spoken word; Delta stands bottom-left.
- **One-move proof:** the compass swing, rehearsed in the hook, then traced.
- **First-person line:** "I always thought two sides and an angle locked a triangle in."
- **The fix:** put the angle between the sides. The 6 moves onto the bottom arm, giving side, angle, side: one triangle.
- **Honest exception:** a right angle. The hypotenuse swing meets the line twice, but only once on the arm (the other point is behind the corner, ✗). So right angle, hypotenuse, side works.
- **Loop:** the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–2.4 s | The swing lands at the near point (teal triangle), then the far point (gold triangle): "same two sides, same angle" → "two different triangles" |
| 3.5–6.8 s | "30° angle" (label), "side 10" (label) |
| 7.0–10.2 s | "side 6" hinged at the top (flash); "swing it": the compass trace sweeps |
| 10.5–12.9 s | "hits it twice": here (teal), and here (gold) |
| 13.3–16.6 s | "I thought it was locked in": Delta is surprised |
| 16.9–20.7 s | "same 10", "same 6", "same 30°", "two different shapes": the two triangles light up in turn |
| 21.0–23.5 s | "the angle isn't between them": the angle, then the two sides pulse |
| 23.7–28.4 s | The 6 moves onto the bottom arm; "no choice left"; the join; "side, angle, side: one triangle" |
| 28.9–36.5 s | "a right angle?": side 10 up, the hypotenuse of 12 swings, a ✗ behind the corner, then "reaches the arm only once"; "right angle, hypotenuse, side: works" |
| 36.9–38.6 s | CTA; loop back to frame 0 |

## Rebuild

```bash
cd projects/ssa_two_triangles_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                    # 13 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py SSAShort        # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py SSAShort      # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/ssa_two_triangles_short_v1_1080x1920_60fps.mp4
```

## Build notes

- **Never name a constant `UP`.** Manim's `UP` is used by `swap()`, Delta's placement and other shifts. The first proof defined `UP` as the 30° direction, which pushed Delta off-screen and tilted every headline swap. The safe-zone gate caught it. The constant is now `U30`.
- **Swings stay inside the safe box.** The compass trace stops at 310° (its tip stays left of x 3.24), and the hypotenuse swing starts at 225° (its tip stays right of x −4.05). There is no flash at the far swing point, which sits near the right edge.

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 38.617 s (2,317 frames) |
| Decode | 0 errors |
| Loudness | −14.4 LUFS integrated, LRA 1.7 LU, true peak −3.4 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on the proof and on the master. The first proof failed (Delta off-screen, swing tips past the edges); fixed as described in the build notes |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, master) |
| Timing drift | 0 (the first proof drifted 0.29 s at the first-person line; fixed) |
| Loop | last frame vs frame 0: mean absolute difference 0.44 of 255 |
| Math | `tools/verify_geometry.py`: 13 of 13 PASS (both swing points on the arm at 5.344 and 11.977, both triangles 10/6/30°, not congruent, SAS unique, the RHS swing meets the arm once, 1,000 random SSA cases); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): swing points exact, ✗ only behind the corner, every label on its own side |
| Captions | `captions.srt`, 11 cues (numbers as numerals: 30°, 10, 6) |
| Sound | 11 cues (about 1 per 3.5 s); voice RMS −20.6 dBFS, cue peak −20.6 dBFS, pad −45.9 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s). In the "side 6" beat the swinging side starts close to the side of 10, so the "6" and "10" labels sit near each other for about 1 s.
