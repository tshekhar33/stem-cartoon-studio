# Derivative Short (9:16 vertical recut)

Vertical Shorts cut of the 30-second derivative film. The opening definition is replaced by a prediction bet in the first 3 seconds: *shrink the gap to 0, does the line spin, vanish or settle?* Same position curve f(t) = 0.075(t+1.5)² − 0.55, same instant t₀ = 0.15, same Delta and FunctionRoad components.

## Render

From this folder, with Manim CE 0.21 (`pip install manim` in a venv; needs `libpango1.0-dev`, `pkg-config`, TeX Live with `dvisvgm`):

```
manim -ql --fps 30 -r 540,960  scene.py DerivativeShort   # preview
manim -qh --fps 30 -r 1080,1920 scene.py DerivativeShort  # master
```

Preview (silent): `../../renders/shorts/derivative_short_9x16_v1_preview_540p30.mp4`.

## Status and open gates

- **No narration yet.** `audio/narration.aiff` from the 16:9 film is not in this repository, and the Short's hook lines are new anyway. Record or synthesize `script.md` in the same narrator voice, then mux; `captions.srt` already matches the picture timing.
- Master (1080×1920) not rendered; waiting on review of the preview and the voice track.
- Geometry checked: moving point is evaluated on f; secant slope is (f(t₀+h) − f(t₀))/h = 0.2475 + 0.075h; tangent uses f′(t₀) = 0.2475. Readouts: h = 1.9 → 0.39, 0.6 → 0.29, 0.15 → 0.26, 0.03 → 0.25, 0.01 → 0.25.
- ffmpeg `freezedetect` (n=0.001, d=1.4) flags 16.9–18.4 s and 26.4–28.6 s. Both contain real local motion (≈900 and ≈3,200 changed pixels per second at 540p: the slowing secant and live readout, then the tangent/f′ pulse). Treat as a low-motion review item, not a frozen frame.
