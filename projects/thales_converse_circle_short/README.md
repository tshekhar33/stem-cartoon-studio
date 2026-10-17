# Thales backwards: "Two straight edges just drew a perfect circle."

| | |
|---|---|
| Master | `../../renders/thales_converse_circle_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 39.4 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Synthesized SFX + bed (`tools/sound_design.py`) |
| Plan slot | Series-plan gate "more than 100K views → same-object follow-up". Thales reached 120K on 2026-10-17 |

## Built to the 2026-10-17 evidence (RETENTION_PLAYBOOK.md)

- **Impossible claim against a known rule.** "Straight edges can't draw a circle." The corner of a carpenter's square pressed on two pins sweeps a full circle by 2.1 s. The payoff is seen, not read.
- **Named school rule, circles.** Thales, the subscriber magnet (9.3 subscribers per 1,000 engaged views), run backwards. It is the same object as the hit Short.
- **House formula:**
  - One big object.
  - No letters.
  - Serif MathTex headlines.
  - A one-move proof (spin the triangle half a turn: a rectangle).
  - A first-person line.
  - An honest limit (a wider angle sinks inside, a narrower one drifts outside).
  - A loop: the last frame returns to frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–2.3 s | "straight edges" → the corner sweeps the upper and lower halves; the circle closes: "→ perfect circle" |
| 2.6–7.6 s | "a right angle 90°", "two pins" (both flash), it slides, readout locked at 90°: "stays on one circle" |
| 7.9–11.6 s | "Thales' rule / backwards" (the word flips); "I never knew it worked both ways" |
| 12–14.7 s | "here's why": join the corner to the middle of the pins |
| 15–18.9 s | the triangle spins half a turn about the middle: "a rectangle" (four right angles) |
| 19.2–22.7 s | diagonals: one rotates onto the other ("equal"), four tick marks ("cut in half") |
| 23–28 s | corner = pin = same distance; the corner slides; a compass sweep draws the circle: "that's a circle" |
| 28.7–30.5 s | "not 90°?" |
| 30.7–37.2 s | 115°: the corner sinks inside (teal arc); 75°: it drifts outside (gold arc); back to 90°: "only 90° stays on" |
| 37.7–39.4 s | CTA; the square returns to frame 0 (loop) |

## Rebuild

```bash
cd projects/thales_converse_circle_short
python tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python tools/word_onsets.py h1 h2 l1 b1a b1b b1c b1d r1 b2
manim -r 540,960 --fps 30 --disable_caching scene.py ConverseShort      # proof
manim -r 1080,1920 --fps 60 --disable_caching scene.py ConverseShort    # master (writes audio/sfx_events.json)
python tools/sound_design.py && python tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/thales_converse_circle_short_v1_1080x1920_60fps.mp4
```

## QA

| Check | Result |
|---|---|
| Decode | 0 errors |
| Loudness | −15.0 LUFS, true peak −2.4 dBFS |
| Static holds | no freeze ≥ 2.5 s |
| Timing drift | 0 |
| Loop | the last frame matches frame 0 |
| SHA-256 | `output/upload-master.sha256` |
