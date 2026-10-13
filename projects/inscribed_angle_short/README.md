# Inscribed angle theorem: "Five angles. Five spots. All exactly 35°."

| | |
|---|---|
| Format | Vertical Short, 1080×1920, 60 fps with a 3-frame motion blur blend, 49.4 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 |
| Sound | Synthesized SFX and music bed (`tools/sound_design.py`) |

v2 (2026-10-13) replaces the hook with a contradiction and a stack payoff: "These five angles look different. They're identical." The five wedges fly together and overlap exactly by 2.7 s. Master: `../../renders/inscribed_angle_short_v2_hook_1080x1920_60fps.mp4`. v1 is kept.

This is the first Short built on the new hook rules (`../../RETENTION_PLAYBOOK.md`, Thales lesson):

- **Frame 0:** big plain words "5 spots. 1 angle.", five coral angles fanning out from one spot, and a sound hit.
- **First 3 spoken words:** "Five angles. Five spots."
- **Loop:** the last line, "Follow, and remember.", runs into frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–4 s | Hook: five angles fan out; live readouts stamp 35° |
| 4–6 s | Drag one; its readout stays locked at 35° |
| 6–10 s | Lock-in: "the rule behind Thales' 90°" |
| 10–19 s | Radii, equal-length tick marks, isosceles x/x and y/y |
| 19–26 s | The x-wedges slide to the centre (translation plus a 180° rotation about the midpoint of OA), filling 2x; the same for 2y |
| 26–36 s | center = 2x + 2y, edge = x + y, so the edge angle is exactly half: 70° → 35° at every point |
| 36–43 s | The chord opens to a diameter; live readouts go to 180° and 90°: "= Thales" |
| 43–48 s | Honest limit: a point below the chord measures 145° |
| 48–49 s | Loop |

## Build

```bash
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart
manim -r 1080,1920 --fps 60 --disable_caching scene.py InscribedShort
python3 tools/sound_design.py
# then mux with tmix=frames=3 and loudnorm I=-14
```
