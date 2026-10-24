# Why sin Turns Into cos: "The steepness of a sine wave is a cosine wave."

| | |
|---|---|
| Master (v2, upload this) | `../../renders/sin_to_cos_short_v2_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 34.9 s, loops |
| Look | Shorts v2 (`SHORTS_PLAYBOOK_V2.md`): midnight palette on a vignette with grain, neon strokes, Lexend on a shared baseline, every element inside the safe zone, Delta only at the hook and the payoff |
| Voice | Kokoro `af_heart`, speed 1.08 (Shorts speed) |
| Sound | Synthesized SFX and bed (`tools/sound_design.py`, Shorts mix) |
| Plan slot | `SERIES_PLAN_2026-10-22.md`, calculus lane (follows the 112K derivative Short) |
| v1 | `../../renders/sin_to_cos_short_v1_1080x1920_60fps.mp4`. The owner rejected it on 2026-10-24 ("This is not good at all"). It is kept unchanged for comparison and must not be uploaded |

The beats, and the table matching the title, hook and aha, are in `analysis/RETENTION-PLAN.md`; the facts are in `FACT-CHECK.md`.

## How the picture carries the claim (v2)
1. **Hook.**
   - A ski rides a glowing sine wave.
   - Underneath, the ski's steepness draws a cosine wave live.
   - The whole claim is on frame 0: "steepness of sin … = cos".
2. **The reason.**
   - The right half of the same wave winds up into a small circle.
   - The circle's point keeps feeding the wave: height = sin.
3. **B-roll.**
   - A hard cut to a drawn Ferris wheel at the same angle; the red cabin's height is the yellow line.
   - Then a hard cut back to the same circle, now big.
4. **Build.** The motion arrow is the spoke turned a quarter turn. A ghost spoke turns about the centre and slides onto it.
5. **Rehook.**
   - "rising speed: ?" with the point at the very top, and a guess between three chips.
   - "?" becomes "0", and the wave is flat at its peak.
6. **Aha.**
   - The right triangle (spoke, height, base) turns a quarter turn and slides onto the point.
   - Its spoke lands on the motion arrow, and its blue base stands up: rising speed = blue side.
7. **Payoff and loop.**
   - "blue side = cos". Back to the two waves: the ski sweeps the whole wave ("Always").
   - The ski restarts, so the last frame is frame 0.

What changed from v1, and why, is in `analysis/RETENTION-PLAN.md` ("Why v2").

## Rebuild

```bash
cd projects/sin_to_cos_short
python tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python tools/word_onsets.py h1 l1 c1 c2 r1 r2 p1 p2
python tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin   # word starts (reference for the cues in scene.py)
manim -r 540,960 --fps 30 --disable_caching scene.py SinCosShort      # proof
python ../../tools/safe_zone_check.py <proof.mp4> --bg-image ../../assets/backgrounds/midnight_vignette_1080x1920.png --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py SinCosShort    # master (writes audio/sfx_events.json)
python tools/sound_design.py && python tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/sin_to_cos_short_v2_1080x1920_60fps.mp4
```

Fonts: install the bundled Lexend first: `mkdir -p ~/.fonts && cp ../../assets/fonts/lexend/*.ttf ~/.fonts/ && fc-cache -f` (SIL OFL 1.1, `assets/fonts/lexend/OFL.txt`).

## QA

QA_TABLE

## QA (v1, archived)

Upload master, 2026-10-21. The owner rejected it on 2026-10-24.

| Check | Result |
|---|---|
| Duration | 32.317 s (1939 frames), loops to frame 0 |
| Loudness | −14.9 LUFS integrated, LRA 2.3 LU, true peak −1.5 dBFS |
| Safe zone | PASS at 10 fps |
| SHA-256 | `38a72662…` (`output/upload-master-v1.sha256`) |

Not verified: how viewers respond. Record stayed-to-watch at 48 h in `POSTMORTEM.md` (gates in SERIES_PLAN_2026-10-22.md).
