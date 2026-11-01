# The cosine rule: "Open the right angle, and Pythagoras breaks."

| | |
|---|---|
| Master | `../../renders/cosine_rule_squares_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 42.4 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 10 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`) |
| Workflow | The Euclid-series (Thales) house workflow, as used for `../sine_rule_circle_short` and `../ssa_two_triangles_short`, with the safe zone and sound v2 |
| Plan slot | Next in the "rules you use, seen" run after the sine rule (owner's go, 2026-11-01). Atlas concept TRG-COSINERULE |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

## House formula, as applied

- **Impossible claim against a known rule, seen by 2 s.** The 5-4 right triangle shows its three squares (25 + 16 = 41). The angle opens to 120° and the big square becomes 61: "Pythagoras breaks".
- **One big object:** the triangle with its three squares. Every number on screen is exact where it is stated (21, 41, 61).
- **Serif MathTex headlines** on the spoken word; Delta stands bottom-left.
- **One-move proof:** drop a shadow from the top corner. The shadow is 2, and 5 × 2, twice, is the missing 20 (two rectangles appear in the caption band).
- **First-person line:** "I always thought the fix was a whole new rule. It's one extra piece."
- **The other case:** close the angle to 60°. The shadow falls inside: 41 − 20 = 21.
- **Link back:** at 90° there is no shadow, which is Pythagoras.
- **Payoff:** "shadow = 4 cos(angle)". The angle sweeps both ways with the shadow live, then c² = a² + b² − 2ab cos C appears, coloured like the squares.
- **Loop:** the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–2.4 s | 25 + 16 = 41; the right angle opens to 120°; the big square climbs to 61; "Pythagoras breaks" |
| 2.8–8.2 s | "25 + 16 = 41", "big square 61", "missing: 20" |
| 8.5–12.3 s | "one extra piece": Delta is surprised |
| 12.7–16.1 s | "drop a shadow": the squares dim; the drop runs from the top corner to the line; the shadow is gold |
| 16.4–22.0 s | Labels 5 and 2; two 5×2 rectangles, "= 20"; "41 + 20 = 61" |
| 22.4–27.2 s | "close the angle": 120° → 60°; "shadow falls inside"; "41 − 20 = 21" |
| 27.5–30.9 s | Back to 90°: no shadow, right-angle mark; "no shadow: Pythagoras" |
| 31.3–39.0 s | "shadow = 4 cos(angle)" while the angle sweeps 112° → 68° → 90°; then c² = a² + b² − 2ab cos C (each term pulses as it is spoken) |
| 39.4–42.4 s | "the cosine rule", CTA, loop to frame 0 |

## Rebuild

```bash
cd projects/cosine_rule_squares_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                       # 15 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py CosineRuleShort     # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py CosineRuleShort   # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/cosine_rule_squares_short_v1_1080x1920_60fps.mp4
```

## Build notes (bugs the proof renders caught)

- **Word lookup must prefer exact matches.** With prefix matching, the cue for "Twenty" hit "Twenty-five" (4.2 s of drift), "a" hit "angle" and "b" hit "big". `w()` now uses exact matches first and falls back to prefixes. Repeated words take an index (`w('b2', 'five', 2)`).
- **Indicate on a new mobject leaves it on screen.** The square-outline pulses left stale outlines behind. `flash_big()` now fades a temporary outline in and out.
- **Long formulas go on two lines.** On one line the payoff formula fitted to the safe width at about 70% of house size.

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 42.433 s (2,546 frames) |
| Decode | 0 errors |
| Loudness | −14.5 LUFS integrated, LRA 1.6 LU, true peak −3.2 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on the proof and on the master |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, master) |
| Timing drift | 0 (the first proof drifted up to 4.2 s because of the word-lookup bug; fixed) |
| Loop | last frame vs frame 0: mean absolute difference 0.24 of 255 |
| Math | `tools/verify_geometry.py`: 15 of 15 PASS (41/61/21 exact, shadow ±2 and 0, 20 = 2·5·2, shadow = 4 cos for 1°–179°, the two-Pythagoras reason, 1,000 random triangles, layout inside the safe box for every angle 60°–120°); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): no stale outlines, the right-angle mark only at 90°, the shadow behind the corner at 120° and inside at 60° |
| Captions | `captions.srt`, 9 cues (numbers as numerals; the formula as a² + b² − 2ab cos C) |
| Sound | 10 cues (about 1 per 4.2 s); voice RMS −22.6 dBFS, cue peak −20.6 dBFS, pad −45.9 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s).
