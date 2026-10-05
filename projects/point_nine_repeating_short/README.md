# 0.999… = 1: vertical Short (Delta cartoon style)

A 67.6-second, 1080×1920, 30 fps YouTube Short.

- **Picture:** Manim CE 0.21. Shared code lives in `../../src/`:
  - `characters/delta.py` (Delta, extended with acting beats)
  - `components/zoom_number_line.py` (exact decimal-zoom road)
  - `components/function_road.py`
- **Voice:** local Kokoro TTS (`af_heart`). The channel's earlier macOS Samantha voice
  cannot run in this Linux environment, so the voice does **not** match earlier uploads.
- **SFX:** synthesized locally from scene-timed events. No music. No external assets.

## Rebuild (exact commands)

```bash
pip install manim kokoro-onnx soundfile          # plus system: ffmpeg, texlive, dvisvgm, libpango1.0-dev
# Kokoro model files (GitHub release thewh1teagle/kokoro-onnx model-files-v1.0):
#   kokoro-v1.0.onnx, voices-v1.0.bin
python3 tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin   # audio/narration.wav + audio/timeline.json
manim -r 540,960  --fps 30 --disable_caching scene.py PointNineShort    # proof
manim -r 1080,1920 --fps 30 --disable_caching scene.py PointNineShort   # master picture; also writes audio/sfx_events.json
python3 tools/mix_audio.py                                              # audio/mix_premaster.wav
ffmpeg -i <master picture>.mp4 -i audio/mix_premaster.wav -map 0:v -map 1:a \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -movflags +faststart \
  -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k -ar 48000 -shortest \
  ../../renders/point_nine_equals_one_short_v1_1080x1920.mp4
python3 tools/make_captions.py                                          # captions.srt (sidecar, not muxed)
```

The scene reads `audio/timeline.json`. Regenerating the narration automatically
re-times every visual beat.

## Files

| File | Purpose |
|---|---|
| `script.md` | Locked narration and Kallaway structure map |
| `storyboard.md` | Shot list |
| `analysis/RETENTION-PLAN.md` | Topic and trend evidence, opening table, rehooks |
| `FACT-CHECK.md` | Claim-by-claim check |
| `PACKAGING.md` | Titles, description, cover, pinned comment |
| `design/` | Art direction and style manifest |
| `QA-REPORT.md` | Gates run on the master, with results |
| `captions.srt` | Sidecar captions |
