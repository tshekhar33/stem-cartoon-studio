# Thales' theorem: "Always 90°" (vertical Short)

- **Format:** 59.8 s, 1080×1920, 30 fps.
- **Style:** same studio style as the 0.999… Short.
- **Voice:** Kokoro `af_heart` (v2, the 0.999… voice; v1 used `am_michael`). Generated with `tools/make_narration.py --voice am_michael`.
- **Narration:** the script lives in the `LINES` list of `tools/make_narration.py`.
  Per-line timings are written to `audio/timeline.json`.
- **Geometry:** everything is driven by θ = ∠POB. α = θ/2 and β = 90° − θ/2 are computed,
  not hand-placed.

Build (same as `../point_nine_repeating_short/README.md`):

```bash
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin
manim -r 1080,1920 --fps 30 --disable_caching scene.py ThalesShort
python3 tools/mix_audio.py
# ffmpeg mux, loudnorm to -14 LUFS
```

Output: `../../renders/thales_always_90_short_v1_1080x1920.mp4`

Not verified:
- The narration was not checked by ASR or by a human listener.
- Word cue times are estimated in proportion to character position (about ±0.3 s).
