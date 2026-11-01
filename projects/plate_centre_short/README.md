# Find the centre of a broken plate: "One broken piece: find its centre."

| | |
|---|---|
| Master | `../../renders/plate_centre_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 33.77 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Sound v2: 9 curated cues and a calm pad (`audio/sfx_cues.json`, `../../tools/shorts_sound.py`); voice levelled by RMS to −20.8 dBFS |
| Workflow | The Euclid-series (Thales) house workflow, with the safe zone and sound v2 |
| Plan slot | Circle family, item 6 of the owner's list. Atlas concepts GEO-CIR-CHORDBISECT and GEO-CONSTRUCT-BISECT |
| Status | Built and checked. **Not uploaded**: awaiting owner review |

## The owner's brief (2026-11-01)

"Make this intuitively very strong, because too much triangle and circle done on my channel. Make it different, to feel like something new."

How this build answers it:

- **A new object.** No triangle and no textbook circle. The one big object is a broken piece of plate rim: a ceramic band with jagged ends and a painted teal stripe. The circle only appears at the payoff, when the compass rebuilds the plate.
- **A real question.** "This is all that's left of a plate. Where was its centre?" (Archaeologists size pots from rim pieces; that line is in the description, not the narration.)
- **Intuition before names.** The centre is the same distance from every point on the edge. A probe with two strings tied to two pins shows what "equally far from both" looks like: off the line the strings read 5.5 and 10.7; on it they match, all the way up. We call it the fair line; the textbook name sits in brackets under it.
- **A limit that surprises.** Flatten the shard and the two fair lines turn parallel: the centre runs off the top of the screen. A straight edge has no centre.

## House formula, as applied

- **Claim seen on frame 0:** the shard, three pins, two fair lines and their crossing. Headline: "one broken piece: find its centre". In the hook the pins slide, the lines swing, and the crossing never moves. Then a compass sweeps out the whole plate.
- **Serif MathTex headlines** on the spoken word; Delta stands bottom-left.
- **First-person line:** "I did this with a compass at school, and never knew why it works."
- **Loop:** the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–4.2 s | Pins slide; the two fair lines swing; the crossing stays put; the compass sweeps the plate |
| 4.2–7.4 s | "I did it with a compass, never knew why": back to the bare shard; Delta surprised |
| 7.7–12.0 s | "here's the idea"; "the centre: equally far from the edge": dashed spokes with equal ticks to a "?" |
| 12.3–18.4 s | "pin two points"; the probe starts off the line (5.5 vs 10.7), joins it ("equally far from both"), and climbs it, drawing the line ("they all sit on one straight line"); "the fair line (perpendicular bisector)" |
| 18.7–21.2 s | "pin a third point"; a second probe draws the gold line; "a second fair line" |
| 21.5–26.3 s | "fair to all three"; "it's where they cross": three strings read 12, 12, 12; "there's the whole plate": the compass sweep |
| 26.7–31.7 s | "flatten the edge: the lines go parallel": the shard straightens, the lines turn vertical, the crossing leaves the top (arrow); "the centre runs off to infinity" |
| 32.1–33.8 s | CTA; the shard bends back and the pins return; loop to frame 0 |

## Rebuild

```bash
cd projects/plate_centre_short
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python3 tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --speed 1.08
python3 tools/verify_geometry.py                                         # 11 checks, must print ALL PASS
manim -r 540,960 --fps 30 --disable_caching scene.py PlateCentreShort      # proof
python3 ../../tools/safe_zone_check.py <proof.mp4> --bg '#F7F3E8' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py PlateCentreShort    # master (writes audio/sfx_events.json)
python3 ../../tools/shorts_sound.py . && python3 tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/plate_centre_short_v1_1080x1920_60fps.mp4
```

## Build notes

- **One geometry for every flatness.** The shard is parametrised by arc length from its bottom point on a circle of curvature k. The plate has k = 1/R; the honest-limit beat animates k down to 1/80. The pins keep their arc positions, so the same code draws the hook, the proof and the flattening.
- **Lines and the arrow are clipped** to the safe box (Liang-Barsky). When the crossing leaves the box, a coral arrow at the top points to where it went.
- **Probe labels (proofs v1–v2).** At first the probe joined the line close to the shard and its string labels sat on the band. Proof v3 starts the climb higher and puts a cream backing behind each label.
- **Word lookup** uses exact matches first (lesson from the cosine rule Short).

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 33.767 s (2,026 frames) |
| Decode | 0 errors |
| Loudness | −14.4 LUFS integrated, LRA 1.6 LU, true peak −3.4 dBFS |
| Safe zone | `tools/safe_zone_check.py --bg '#F7F3E8' --fps 10`: **PASS** on all three proofs and on the master |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, proofs and master) |
| Timing drift | 0 |
| Loop | last frame vs frame 0: mean absolute difference 0.56 of 255 |
| Math | `tools/verify_geometry.py`: 11 of 11 PASS (fair line through the centre for 2,000 chords; equal strings exactly on the line; 2,000 pin triples cross at the centre; strings read 12; the crossing rises to 1/k; a straight edge gives parallel lines; layout of the shard, pins, probe labels and plate); `FACT-CHECK.md` |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`): the crossing stays fixed while the pins move; the probe's strings are unequal off the line and equal on it; 12, 12, 12 at the crossing; the flattened lines are parallel |
| Captions | `captions.srt`, 8 cues |
| Sound | 9 cues (about 1 per 3.8 s); voice RMS −20.9 dBFS, cue peak −21.4 dBFS, pad −46.1 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: the narration was not checked by speech recognition or a human listener. Word times are estimates (about ±0.1–0.2 s).
