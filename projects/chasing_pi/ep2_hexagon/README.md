# Chasing π, Episode 2: "A hexagon proves pi can't be three."

| | |
|---|---|
| Master | `../../../renders/chasing_pi_ep2_v1_1080x1920_60fps.mp4` (62.3 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`, same settings as Episode 1; **one generation** (11 lines, 869 characters), cached in `audio/el_cache/` |
| Status | Built and checked. **Not posted.** Post kit: `PACKAGING.md`; facts: `FACT-CHECK.md`; QA: `output/qa.json` |

## First 3 seconds
- **Frame 0:** "a hexagon proves π ≠ 3" is on screen; two bars (hexagon in teal, circle in coral) are already racing.
- **About 1.5 s:** both bars reach 3.00.
- **About 2.1 s:** the circle pulls ahead to 3.14, and the gold 0.14 lands with a reveal sound.

## Beats
| Time | Beat |
|---|---|
| 0–2.4 s | Hook race: circle 3.14 beats hexagon 3.00 |
| 2.6–6.5 s | Recap: one roll is 3 diameters and a bit |
| 6.8–16.4 s | "today: the proof": a compass opened to the radius steps round the edge, 6 times exactly (counter); the circle scales and the steps still fit; "that's a perfect hexagon" |
| 16.7–25.8 s | "why 6?": one triangle, all 3 sides = the radius, every corner 60°, 6 × 60° = 360° (the six triangles fill the centre) |
| 26.1–30.3 s | The hexagon unfolds: 6 radii = 3 diameters |
| 30.6–38.1 s | The arcs bulge outside every side (arc 1.05 r > side 1.00 r); the circle unrolls longer; "π > 3" |
| 38.6–52.3 s | "your turn!": radius 5, hexagon perimeter = ?; 3-2-1; 6 × 5 = 30 |
| 52.8–62.3 s | "π > 3, but by how much?"; inside and outside polygons tease Episode 3; "follow for part 3" |

## Rebuild
```bash
cd projects/chasing_pi/ep2_hexagon
python3 ../../../tools/el_narration.py . --voice FSZ4QLofSALZxepAyq63 --speed 1.03 --stability 0.4 --style 0.3   # cached: no new characters
manim -r 540,960 --fps 30 --disable_caching scene.py Ep2                  # proof
FB_TEXT_ONLY=1 manim -r 540,960 --fps 30 --disable_caching scene.py Ep2   # text-only proof for the safe-zone check
manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep2                # master
python3 ../finalize.py . <master.mp4> chasing_pi_ep2_v1_1080x1920_60fps --cover 2.3
```

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 62.317 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −15.0 LUFS, LRA 3.3 LU, true peak −3.8 dBFS |
| Borders | `border_check.py` PASS on all four edges |
| Safe zone (text) | Text-only proof against bare paper: PASS. A gold flash near the right edge was replaced by an in-place pulse |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheet of the master reviewed |
| Captions | Burned in; `captions.srt` (11 cues) |

**Audio fix found on this episode.** The first mux peaked at +2.5 dBFS after AAC encoding; the mix itself peaked at −3.6 dBFS. Bright "s" sounds made the 192 kb/s encoder overshoot. `finalize.py` now encodes at 256 kb/s with a −4 dB limiter and gates the decoded true peak at −1 dBFS or below. Episode 1 was not affected: it measures −3.3 dBFS.

Not checked: the ElevenLabs take has not been listened to by a human.
