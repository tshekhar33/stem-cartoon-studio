# The sine rule: "The sine rule is just one circle."

| | |
|---|---|
| Master | `../../renders/sine_rule_circle_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 42.6 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 11 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`) |
| Workflow | The Euclid-series (Thales) house workflow, chosen by the owner on 2026-10-31 over the playbook's dark proof-of-concept look |
| Plan slot | Same-object follow-up to the Thales Short ("Always 90°", best subscriber converter). Playbook pilot P05 (`neutron-numbers-math-playbook/07_FIRST_15_SHORTS/P05_sine_rule_circle.md`) |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

## House formula, as applied

- **Impossible claim against a known rule, seen by about 1 s.** "The sine rule is just one circle." Each side, divided by the sine of the angle across, lands on the circle as a diameter: three sides become three diameters.
- **One big object.** One triangle in its circle. Corners are generated on the circle, so every angle is exact.
- **No letters on the figure.** The rule is written in words (side / sin(angle) = diameter), and colours link each side to its angle.
- **Serif MathTex headlines**, swapped on the spoken word. Delta stands bottom-left.
- **One-move proof.** Slide a corner along its arc (the angle stays 54°) until a side runs through the middle. Thales gives 90°, so sine = side / diameter. The same move is rehearsed at the other two corners.
- **First-person line:** "I used that rule for years, and never saw the circle."
- **Honest limit:** a wide corner (126°). Its sine equals sin 54°, and the 54° partner is drawn dashed.
- **Loop:** the last frame returns to frame 0 (coloured sides, "the sine rule").

## Changes from the earlier Euclid Shorts

- **Safe zone.** Everything stays inside the Shorts safe zone, so `tools/safe_zone_check.py` passes. The circle is centred on the safe box (x = −0.405, R = 3.15), and Delta's floor sits at y = −3.72, above the bottom 25%. The older Thales Shorts let the circle and Delta reach into the button and title areas.
- **Sound v2** replaces the old hit-per-change mix, following the owner's 2026-10-24 review.
- **Word times** are estimated with Kokoro (`tools/word_times.py`) rather than in proportion to character position.

## Beats

| Time | Beat |
|---|---|
| 0–1.4 s | The three sides lift and land on the circle as three diameters; "the sine rule → one circle" |
| 2.2–7.0 s | "side / sin(angle)": the coral side, the coral 54° angle across it; the side becomes the gold width: "= width" |
| 7.4–10.1 s | "I never saw the circle": Delta is surprised; the circle flashes |
| 10.4–17.0 s | "slide the corner": the corner slides 112° → 150° → 78° → 132° → 100°, with ghosts left behind; the readout stays 54°; "same arc, same angle" (the arc lights up) |
| 17.3–19.9 s | "keep sliding": the corner reaches 36°, opposite the fixed corner; the gold side runs through the centre |
| 20.1–24.2 s | "a diameter", the right-angle mark, "90° Thales" |
| 24.5–29.8 s | "sin = opposite / longest side", then "sin(angle) = side / diameter" (the coral side and the gold diameter pulse) |
| 30.1–34.3 s | "side / sin(angle) = diameter" (reveal); "every corner": the same slide at the other two corners, with right angles flashing |
| 34.4–40.5 s | "a wide corner?": the corner fades across to the short arc (126°); "sin 126° = sin 54°" with the dashed 54° partner; "still the diameter" |
| 40.9–42.6 s | CTA; loop back to frame 0 |

## Rebuild

```bash
cd projects/sine_rule_circle_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                    # 15 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py SineRuleShort     # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py SineRuleShort   # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/sine_rule_circle_short_v1_1080x1920_60fps.mp4
```

The Kokoro model files are not in the repository. This build used copies in the session scratchpad.

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 42.583 s (2,555 frames) |
| Decode | 0 errors |
| Loudness | −14.5 LUFS integrated, LRA 1.8 LU, true peak −3.2 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on the proof and on the master |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, master) |
| Timing drift | 0 (scene drift log empty) |
| Loop | last frame vs frame 0: mean absolute difference 0.39 of 255 |
| Math | `tools/verify_geometry.py`: 15 of 15 PASS (exact angles 54/74/52, all three ratios = 2R, the slide keeps 54°, no slide through a corner, Thales right angles, sin 126° = sin 54°, 1,000 random triangles); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): readouts constant, right-angle marks only while a side is a diameter, no degenerate triangle |
| Captions | `captions.srt`, 12 cues (spoken numbers as numerals: 90°, 180°) |
| Sound | 11 cues (about 1 per 3.9 s); voice RMS −22.5 dBFS, cue peak −20.5 dBFS, pad −45.8 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s).
