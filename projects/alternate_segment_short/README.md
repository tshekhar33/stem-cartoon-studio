# Alternate segment theorem: "This angle: always 50°, even on the tangent."

| | |
|---|---|
| Master | `../../renders/alternate_segment_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 33.95 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 9 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`); voice levelled by RMS to −20.8 dBFS like the earlier Shorts |
| Workflow | The Euclid-series (Thales) house workflow, with the safe zone and sound v2 |
| Plan slot | Circle family, item 5 of the owner's list (2026-11-01). Atlas concept GEO-CIR-ALTSEG (UK-specific, GCSE Higher). Builds on the Thales and tangent Shorts |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

## House formula, as applied

- **Claim seen on frame 0:** a point on the far arc sees the chord at 50°; its triangle is filled, and the tangent is drawn faintly. Headline: "this angle: always 50°". By 4 s the point has slid down to the touching point, the triangle has collapsed, and the line through the point and T has swung onto the tangent: "even on the tangent: still 50°". This is the impossible-looking claim the inscribed-angle postmortem asked for.
- **One big object:** the circle, the chord and the tangent.
- **Serif MathTex headlines** on the spoken word; Delta stands bottom-left.
- **The name, with both angles on screen:** during "the alternate segment theorem", the point climbs back up while the 50° stays at the touching point. The two equal angles are visible together.
- **One-move proof:** draw the diameter from the touching point and slide the point to its far end (still 50°).
  - Thales gives 90° at the third corner.
  - The tangent rule gives 90° between the tangent and the diameter.
  - The chord splits that 90° into 50° + 40°, and the triangle's far corner is 90° − 40° as well.
- **First-person line:** "I hated it at school, until I saw why."
- **Honest limit:** a point on the near arc sees 130°, not 50°. That is why the theorem names the opposite segment. The far segment is then shaded and the point moves inside it, still 50°.
- **Loop:** the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–4.6 s | The point slides 150° → 205° → the touching point; the readout stays 50°; the line through it and T swings onto the tangent; "even on the tangent: still 50°" |
| 4.9–9.1 s | "the alternate segment theorem": the point climbs back to 205° while the 50° stays at T; "I hated it, until I saw why" (Delta surprised) |
| 9.4–15.1 s | "here's why"; the gold diameter; the point slides to its far end; "at the far end: still 50°" |
| 15.4–21.5 s | "Thales: this corner is 90°" (yellow square at A); "the tangent rule: also 90°" (yellow square at T; the 50° at T becomes a ring around it); pulses on "meets" and "ninety" |
| 21.8–26.5 s | Both 50s flash; "90° − 40° = 50°"; the gold 40° at T; "so they have to match" (Delta smiles) |
| 26.9–31.9 s | The proof marks clear; "near side: 130°" (a point on the near arc, obtuse wedge); "so it's the opposite segment": the far segment shaded, the point moves to 200° |
| 32.3–33.95 s | CTA; loop back to frame 0 |

## Rebuild

```bash
cd projects/alternate_segment_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                        # 14 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py AltSegmentShort      # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py AltSegmentShort    # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/alternate_segment_short_v1_1080x1920_60fps.mp4
```

## Build notes

- **The limit is drawn, not faked.** At the touching point, the ray from the point to T has no direction, so the scene uses the tangent ray there. `verify_geometry.py` checks that this is the limit of the slide (the ray is within 0.005° of the tangent at 0.01° from T).
- **Crowding at the touching point (proof v1).** A yellow 90° arc and its label ran through the 50° label. Proof v2 removes them: the 50° and 40° marks at T are ring segments, and the yellow right-angle square sits inside them. The 130° label was also dropped from the thin near triangle; the headline carries the number.
- **Name beat (proof v1).** The frame was nearly empty for 5 s after the collapse. In v2 the point climbs back during the name, so both 50° angles are on screen while the theorem is named.
- **Word lookup** uses exact matches first (lesson from the cosine rule Short).

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 33.950 s (2,037 frames) |
| Decode | 0 errors |
| Loudness | −14.5 LUFS integrated, LRA 2.3 LU, true peak −3.3 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on both proofs and on the master |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, proofs and master) |
| Timing drift | 0 |
| Loop | last frame vs frame 0: mean absolute difference 0.53 of 255 |
| Math | `tools/verify_geometry.py`: 14 of 14 PASS (50° at 4,000 far-arc positions; the tangent limit; 2,000 random chords; Thales at A; tangent ⟂ diameter; 50 + 40 = 90 at T; 90 + 40 + 50 in the triangle; 130° on the near arc; layout on every path; label separation; the square inside the rings; circle and tangent in the box); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): the readout is 50° on every far-arc frame and at T; the square at A and at T; 40° between the chord and the diameter; the near-side wedge is obtuse |
| Captions | `captions.srt`, 7 cues (50°, 90°, 40° and 130° as numerals) |
| Sound | 9 cues (about 1 per 3.8 s); voice RMS −21.0 dBFS, cue peak −20.4 dBFS, pad −46.0 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s).
