# Tangent meets radius: "Touch a circle anywhere: always 90°."

| | |
|---|---|
| Master | `../../renders/tangent_radius_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 38.4 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 11 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`) |
| Workflow | The Euclid-series (Thales) house workflow, with the safe zone and sound v2 |
| Plan slot | Circle family, item 2 of the owner's list (2026-11-01). Atlas concept GEO-CIR-TANRADIUS. Rhymes with the Thales hit ("Always 90°") |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

## House formula, as applied

- **Claim seen on frame 0.** A straight line rolls around the circle. Where it touches, the radius meets it at a locked 90° (right-angle mark and readout). Headline: "touch a circle: always 90°".
- **One big object:** the circle, the tangent and the radius.
- **Serif MathTex headlines** on the spoken word; Delta stands bottom-left.
- **One-move proof:** walk along the tangent with a string to the centre.
  - Everywhere else you are outside the circle; the coral excess over the radius is computed live. So the touching point is the closest.
  - The shortest path to a line is the perpendicular: a slant is the long side of a right triangle (the gold triangle).
- **First-person line:** "I learned that as a rule, and never asked why."
- **The converse:** square off the end of a radius, and that line is a tangent.
- **Loop:** the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–4.5 s | The line rolls 125° → 20° → −40° (flash on "ninety") → 90°; the right angle stays locked |
| 4.8–7.3 s | "only touches: a tangent" |
| 7.6–9.8 s | "never asked why": Delta is surprised |
| 10.2–13.8 s | "here's why"; the walker appears on the top tangent; "keep a string to the centre" |
| 14.1–20.2 s | The walker crosses the whole tangent: the coral excess shrinks to zero at the touching point; "outside: longer", then "touching point: closest" |
| 20.6–27.9 s | "shortest path: straight down": a fan of slanted strings, the 90° mark; "any slant: the long side" (gold right triangle) |
| 28.3–31.4 s | "the radius meets it at 90°", "every time": the line rolls again, locked |
| 31.8–36.4 s | "backwards: square it off": a radius, its right angle, the perpendicular drawn; "that line: a tangent" |
| 36.7–38.4 s | CTA; loop back to frame 0 |

## Rebuild

```bash
cd projects/tangent_radius_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                     # 9 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py TangentShort      # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py TangentShort    # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/tangent_radius_short_v1_1080x1920_60fps.mp4
```

## Build notes

- **Degree signs:** use MathTex `90^\circ`, never a unicode ° inside `\text{}`. `two90()` builds headlines that end in 90°.
- **Tangents are clipped** to the safe box (`clip()`, Liang-Barsky), so a rolling line never crosses the button column, the title band or Delta.
- **Word lookup** uses exact matches first (lesson from the cosine rule Short).

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 38.400 s (2,304 frames) |
| Decode | 0 errors |
| Loudness | −14.4 LUFS integrated, LRA 1.8 LU, true peak −3.5 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on the proof and on the master |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, master) |
| Timing drift | 0 |
| Loop | last frame vs frame 0: mean absolute difference 0.44 of 255 |
| Math | `tools/verify_geometry.py`: 9 of 9 PASS (perpendicular at 721 positions, every other point outside, distance √(R² + s²), the right triangle, the 15° contrast, the converse, tangents clipped to the safe box); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): the right-angle mark is locked while rolling, the coral excess reaches zero only at the touching point, the converse line meets the circle once |
| Captions | `captions.srt`, 9 cues (90° as a numeral) |
| Sound | 11 cues (about 1 per 3.5 s); voice RMS −21.4 dBFS, cue peak −20.6 dBFS, pad −46.1 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s).
