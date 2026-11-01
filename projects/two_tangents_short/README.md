# Two tangents: "Both tangents: always equal."

| | |
|---|---|
| Master | `../../renders/two_tangents_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 36.2 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 10 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`) |
| Workflow | The Euclid-series (Thales) house workflow, with the safe zone and sound v2 |
| Plan slot | Circle family, item 3 of the owner's list (2026-11-01). Atlas concept GEO-CIR-TANEQUAL. Follow-up to the tangent Short: its proof uses the tangent rule |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

## House formula, as applied

- **Claim seen on frame 0.** A point moves around outside the circle. Its two tangents carry tick marks and live lengths that always agree. Headline: "both tangents: always equal".
- **One big object:** the circle, the point and its two tangents. The example is radius 3, distance 5, so the figure fills the safe box.
- **Serif MathTex headlines** on the spoken word; Delta stands bottom-left.
- **One-move proof:** the radii make 90° (the tangent rule). The line to the centre is the shared long side of two right triangles. Fold along it, and one triangle lands exactly on the other. Same long side, same radius, so the tangents match (RHS).
- **Numbers:** radius 3, distance 5: both tangents are 4 (3-4-5).
- **First-person line:** "I didn't believe that, until I saw why."
- **Honest limit:** slide the point onto the circle, and both tangents shrink to nothing together.
- **Loop:** the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–4.9 s | The point moves (distance 5.4 → 6 → 4.5 → 5); the live lengths always agree; flash on "same" |
| 5.5–7.5 s | "I didn't believe it, until I saw why": Delta is surprised |
| 7.9–13.9 s | "here's why": radii to both touching points; "both 90°" with right-angle marks; "that's the tangent rule" |
| 14.2–18.9 s | The gold line to the centre; "two right triangles" (teal and gold fills); "same long side" |
| 19.2–23.0 s | "fold it": the teal triangle folds over the gold line; "lands exactly" |
| 23.3–30.3 s | "same long side, same radius", "so the tangents must match"; labels 3 (radius) and 5 (distance); "both 4" on "four" |
| 30.7–34.2 s | "both shrink together": the point slides onto the circle; the labels fade as the tangents shrink to 0 |
| 34.5–36.2 s | CTA; loop back to frame 0 |

## Rebuild

```bash
cd projects/two_tangents_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                          # 9 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py TwoTangentsShort      # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py TwoTangentsShort    # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/two_tangents_short_v1_1080x1920_60fps.mp4
```

## Build notes

- **Scale.** The first draft used radius 5, distance 13 (5-12-13). At that scale the figure and labels were too small and a 3.3 s static hold failed the freeze gate. Radius 3, distance 5 doubles the drawing scale (0.767 scene units per unit).
- **Layout is computed.** `verify_geometry.py` checks every point, touching point and length label on every animated path, including the loop back to frame 0, against the safe box. The hook keyframes were chosen from a grid search of the reachable positions.
- **Labels.** The live lengths sit at the tangent's midpoint, pushed away from the centre. They fade below length 1.2 so they do not pile up near the circle in the last beat. The "5" on the shared side sits inside the circle, clear of the arc, on a cream box with a gold outline.
- **Word lookup** uses exact matches first (lesson from the cosine rule Short).

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 36.233 s (2,174 frames) |
| Decode | 0 errors |
| Loudness | −14.5 LUFS integrated, LRA 1.9 LU, true peak −3.4 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on the proof and on the master |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, proof and master) |
| Timing drift | 0 |
| Loop | last frame vs frame 0: mean absolute difference 0.56 of 255 |
| Math | `tools/verify_geometry.py`: 9 of 9 PASS (equal tangents at 2,000 random points, both 90°, the fold reflection, the shared side, 3-4-5, shrink to 0 on the circle, none inside, layout on every path, circle in the box); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): the two labels agree on every frame, the folded triangle lands on the other, 3, 5 and 4 are on the right sides, both tangents reach 0 together |
| Captions | `captions.srt`, 8 cues (90°, 3, 5 and 4 as numerals) |
| Sound | 10 cues (about 1 per 3.6 s); voice RMS −20.8 dBFS, cue peak −20.5 dBFS, pad −45.9 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s).
