# 7 Geometry Rules That Never Break (long video, 16:9)

| | |
|---|---|
| Master | `../../renders/geometry_rules_long_v1_1920x1080_60fps.mp4` |
| Format | 1920×1080, 60 fps, 3-frame motion-blur blend, 5:17 |
| Voice | Kokoro `af_heart`, speed 1.08 (the house voice of the Euclid Shorts) |
| Sound | Synthesized SFX + 100 BPM bed (`tools/sound_design.py`), −14 LUFS |
| Plan slot | SERIES_PLAN_EUCLID.md, long video (owner chose to build it before the remaining circle Shorts, 2026-10-17) |

## Why it is built this way (data of 2026-10-17)

- **Subscribers came for named school rules, circles above all.** Thales brought 74% of the subscribers from the three measured Shorts, so the video opens on the Thales object and leads with the circle rules.
- **Only an impossible claim hooks.** The open is a broken-rule attempt ("I'm going to try to break it"). The finale delivers the triangle Short's winning picture: three right angles on a ball.
- **The bodies of the Shorts hold 83–87% average viewed.** Each chapter therefore reuses the proven one-move proof of its Short, re-laid out for 16:9.
- **Long-form gates** (CHANNEL_GROWTH_PLAYBOOK.md, RETENTION_PLAYBOOK.md):
  - The title's object is on screen at 0.0 s.
  - Checkable micro-payoff at 4.7 s.
  - An open loop: the "+1 hidden thing", paid off at 4:43.
  - Every chapter ends by changing one constraint of the same object.
  - The video ends 3 s after the last payoff.
  - See `analysis/RETENTION-PLAN.md`.

**Length.** The plan estimated 7–8 min. The finished script covers all seven proofs plus the finale in 5:17, at the house voice speed with no filler. That is inside the playbook's long-video target of ≥40% average viewed at 4–6 min.

## Chapters

| Start | Chapter | One move | Honest limit / bridge |
|---|---|---|---|
| 0:00 | Can I break a right angle? | push the point everywhere; 7 tiles; "+1 hidden thing" | open loop |
| 0:25 | Rule 1: 90° corner | radius → 2 isosceles → 2α+2β=180 → α+β=90 | the two ends; chord off the diameter: 90° → 35° |
| 1:04 | Rule 2: inscribed angle | wedges slide to the centre: 2x+2y vs x+y | rule 1 = rule 2; other side 145°; 35+145=180 (cyclic quadrilateral); both proofs used the triangle sum |
| 1:54 | Rule 3: triangle = 180° | tear-the-corners check, then the parallel line + Z twins | "remember that parallel line … the one step that can fail" |
| 2:26 | Rule 4: equal steps | tiling by copies of the top triangle; 3:2 = 3:2 | finer tiles between the marks; midline = ½ base |
| 3:04 | Rule 5: Varignon | one diagonal: midline parallel and half (= rule 4) | area exactly half, until the edges cross |
| 3:36 | Rule 6: same area | cut and slide → 6×4 = 24 | lift the top line: 30 ≠ 24 |
| 4:02 | Rule 7: Viviani | three triangles; ½·side cancels | outside: overshoots |
| 4:34 | Finale | the proofs used a parallel line, a slide and base × height, so they need flat paper | on a ball: 90+90+90 = 270; rule 3 falls, and rules 1 and 2 with it; angle sum tests flatness |

## Rebuild

```bash
cd projects/geometry_rules_long
python tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python tools/word_onsets.py o1 o2 o3 o4 a3 a4 a5 b1 b3 b4 b5 b7 c2 c2b c4 d2 d5 e2 f1 f4 g4 h2 h4 h5
tools/build.sh proof     # 960x540@30, every chapter, padded to exact spans, concatenated
tools/build.sh master    # 1920x1080@60 (writes audio/sfx_<chapter>.json)
python tools/sound_design.py && python tools/make_captions.py
ffmpeg -i $WORK/video.mp4 -i audio/mix_premaster.wav -map 0:v -map 1:a -c:v copy \
  -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest \
  ../../renders/geometry_rules_long_v1_1920x1080_60fps.mp4
manim -s -r 1280,720 thumbs.py ThumbA   # also ThumbB, ThumbC
```

## Build notes

- **One Scene per chapter.** `common.py` holds the frame-quantised chapter boundaries. `self.at()` takes global narration time. The renders measured zero timing drift in every chapter.
- **Exact chapter spans.** `tools/build.sh` pads or trims each chapter clip to its frame span before concatenating, so picture and narration cannot drift apart across chapters.
- **Live waits.** A dt-based clock updater keeps every wait live. This avoids the frozen-frame bug from the same-area Short and drives the tile icons.
- **Separate media directories.** Each chapter renders into its own media dir; a shared LaTeX cache raced under parallel renders.

## QA (upload master, 2026-10-17)

| Check | Result |
|---|---|
| Container | 1920×1080, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 317.000 s (19020 frames) = narration end + 0.95 s |
| Decode | 0 errors |
| Loudness | −14.9 LUFS integrated, LRA 2.1 LU, true peak −1.5 dBFS |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`). One 2.8 s hold in Rule 4 was found and fixed with a tile shimmer |
| Sync | zero timing drift in every chapter; each clip padded to its exact frame span |
| Captions | `captions.srt`, 62 cues, numerals match the screen |
| SHA-256 | `output/upload-master.sha256` |

Not verified: audience comprehension (no external viewer test). Retention-plan timings are hypotheses until the Studio curve arrives.
