# Cyclic quadrilateral: "Opposite corners: always 180°."

| | |
|---|---|
| Master | `../../renders/cyclic_quad_180_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 38.85 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 11 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`); voice levelled by RMS (see build notes) |
| Workflow | The Euclid-series (Thales) house workflow, with the safe zone and sound v2 |
| Plan slot | Circle family, item 4 of the owner's list (2026-11-01). Atlas concept GEO-CIR-CYCLIC. Uses the inscribed angle theorem (the channel's inscribed-angle Short) |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

The earlier midnight-style draft in `../cyclic_quad_short/script.md` (Shorts v2 pilot) is kept unchanged. This build replaces its look with the Thales workflow and its proof with the arc proof below.

## House formula, as applied

- **Claim seen on frame 0.** Four corners move on a circle. The opposite pair (teal and gold wedges) feeds a live readout under the circle: "106° + 74° = 180°", "75° + 105° = 180°" and so on. Headline: "opposite corners: always 180°".
- **One big object:** the circle and the quadrilateral.
- **Serif MathTex headlines** on the spoken word; Delta stands bottom-left.
- **One-move proof:**
  - Each corner looks across at the arc on the far side (teal and gold).
  - The two arcs are the whole circle: 220° + 140° = 360° at the centre.
  - An edge angle is half the centre angle: 220° becomes 110° and 140° becomes 70°, flying into the readout.
  - So the pair shares half of 360°: 180°.
- **Numbers:** one corner 100°, so the opposite corner is 80° (shown as "?" first).
- **First-person line:** "I memorised that for exams, and never once asked why."
- **Honest limit:** pull one corner off the circle and the readout breaks (100° + 67° = 167°, in coral). Put it back and the sum returns to 180°.
- **Loop:** the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–4.1 s | The corners move; the readout always totals 180°; flash on "eighty" |
| 4.4–7.4 s | "I memorised it, never asked why": Delta is surprised |
| 7.8–11.9 s | "here's why": teal sight lines from one corner; the teal far arc grows; "each corner sees the far arc" |
| 12.2–17.6 s | The teal arc pulses; gold sight lines from the opposite corner; the gold arc grows; "together: the whole circle" |
| 17.9–24.0 s | Centre, radii and two sectors; "at the centre: 360°" (220° + 140°); "an edge angle is half the centre angle"; 220° → 110° and 140° → 70° fly into the readout |
| 24.3–28.2 s | "½ × 360° = 180°"; the corners move (75° + 105°) with the total locked; "180° every time" |
| 28.6–32.1 s | The arcs fade; the gold readout becomes "?"; "one corner: 100°"; 80° appears on "eighty" |
| 32.4–36.8 s | One corner is pulled off the circle: 167°, in coral; "off the circle: it breaks"; back on the circle: 180°; "the circle does the work" |
| 37.2–38.85 s | CTA; loop back to frame 0 |

## Rebuild

```bash
cd projects/cyclic_quad_180_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                        # 11 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py CyclicQuadShort      # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py CyclicQuadShort    # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/cyclic_quad_180_short_v1_1080x1920_60fps.mp4
```

## Build notes

- **Why the arc proof.** It needs no case split: the arcs depend only on the two corners B and D, so it works whether the centre is inside the shape or not, and with a reflex centre angle (220°). The four-isosceles-triangle proof needs the centre inside.
- **No corner labels.** The first proof put live readouts at the corners. They crowded the wedges and sat on top of the centre-angle labels, which point at the same corners. The colour-coded wedges and one readout line are clearer, and "half" became a visible move: 220° turns into 110° in the readout.
- **Safe zone.** The first proof failed the right 14% zone: the readout line was too wide. It is now smaller, left-aligned at x −2.25 (clear of Delta), and its flashes are smaller. Proof v3 and the master pass.
- **Wrap-around.** Corner angles are animated as plain numbers, so a corner that crosses 0° is written as 365°, not 5°. With 5°, the corner swept backwards through the other corners in the first verify run; `verify_geometry.py` now checks the order on every path.
- **Voice level.** This take has one stray peak (−0.5 dBFS against a usual −4.6), so peak normalisation left the voice about 4 dB low against the cues. `shorts_sound.py` now accepts an optional `voice_rms_db` in the cue sheet; this project sets −20.8 dBFS, the level of the earlier Shorts. Without the key, the tool behaves as before (checked on the two-tangents mix).
- **Word lookup** uses exact matches first (lesson from the cosine rule Short).

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 38.850 s (2,331 frames) |
| Decode | 0 errors |
| Loudness | −14.5 LUFS integrated, LRA 1.7 LU, true peak −3.3 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on proof v3 and on the master (proof v1 and v2 failed the right zone; fixed) |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, proof and master) |
| Timing drift | 0 (proof v1 drifted 0.27 s at "together"; fixed) |
| Loop | last frame vs frame 0: mean absolute difference 0.47 of 255 |
| Math | `tools/verify_geometry.py`: 11 of 11 PASS (180° on 2,000 random cyclic quadrilaterals, both pairs; edge = half centre including reflex; 360° at the centre; 110/70 and 220/140; 100 → 80; off the circle 167.47° and inside 193.71°; corner order; layout; rounded readouts always total 180; circle in the box); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): every on-circle frame reads a total of 180°, the sectors read 220° + 140° and 150° + 210°, the pulled corner reads 167° in coral |
| Captions | `captions.srt`, 9 cues (180°, 360°, 100° and 80° as numerals) |
| Sound | 11 cues (about 1 per 3.5 s); voice RMS −20.9 dBFS, cue peak −20.5 dBFS, pad −45.9 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s).
