# "This triangle has three right angles": 180° on paper vs 270° on a globe

| | |
|---|---|
| Format | Vertical Short, 1080×1920, 60 fps with a 3-frame motion blur blend, ~52 s, seamless loop |
| Style | Studio cartoon (warm off-white, navy, teal, coral, yellow, Delta) |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Synthesized SFX and music bed (`tools/sound_design.py`), including a paper-tear crackle |

## Structure

| Time | Beat |
|---|---|
| 0–8 s | Hook: an octant triangle on the globe, with stamps 90+90+90 = 270 |
| 8–12 s | Lock-in |
| 12–21 s | Tear corners: 50+60+70 = 180, then a skinny 20+25+135 = 180 |
| 21–24 s | Rehook: "true, not why" |
| 24–36 s | Parallel line: wedges rotate 180° about side midpoints (alternate angles) |
| 36–38 s | Rehook: back to the globe |
| 38–49 s | No parallels on a sphere; live exact sum grows 181 → 270 |
| 49–52 s | CTA "...because on a globe," loops into frame 0 |

## Build

```bash
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart
manim -r 1080,1920 --fps 60 --disable_caching scene.py TriangleShort
python3 tools/sound_design.py
ffmpeg -i <picture> -i audio/mix_premaster.wav -vf "tmix=frames=3:weights='1 2 1'" ... (see renders/ for the muxed master)
```
