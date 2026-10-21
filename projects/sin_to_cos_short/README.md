# Why sin Turns Into cos: "The speed of this shadow is the other shadow."

| | |
|---|---|
| Master | `../../renders/sin_to_cos_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, about 32 s, loops |
| Look | Shorts v2 (`SHORTS_PLAYBOOK_V2.md`): midnight palette, Lexend type, every element inside the safe zone, Delta only at the hook and the payoff |
| Voice | Kokoro `af_heart`, speed 1.08 (Shorts speed) |
| Sound | Synthesized SFX and bed (`tools/sound_design.py`, Shorts mix) |
| Plan slot | `SERIES_PLAN_2026-10-22.md`, calculus lane (follows the 112K derivative Short); the owner asked for it first |

The first Short in the v2 look. The beats, and the table matching the title, hook and aha, are in `analysis/RETENTION-PLAN.md`; the facts are in `FACT-CHECK.md`.

## How the picture carries the claim
- **One rig all the way through.** A point circles. Its wall shadow (yellow) is the height, sin t. Its floor shadow (blue) is cos t.
- **The claim is visible on frame 0.** The wall shadow's speed is drawn as an arrow in the floor shadow's blue, and a blue segment on the floor has the same length.
- **The proof turns the floor segment a quarter turn** onto the speed arrow's upward part.
- **Below, two graphs trace one lap at a time:** the height (sin, yellow) and its speed (cos, blue).
- **B-roll** turns the circle into a Ferris wheel with the same centre and radius, so it never leaves the object.

## Rebuild

```bash
cd projects/sin_to_cos_short
python tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python tools/word_onsets.py h1 l1 b1 k1 k2 r1 r2 p1 p2
manim -r 540,960 --fps 30 --disable_caching scene.py SinCosShort      # proof
python ../../tools/safe_zone_check.py <proof.mp4> --bg '#14161B' --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py SinCosShort    # master (writes audio/sfx_events.json)
python tools/sound_design.py && python tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/sin_to_cos_short_v1_1080x1920_60fps.mp4
```

Fonts: install the bundled Lexend first: `mkdir -p ~/.fonts && cp ../../assets/fonts/lexend/*.ttf ~/.fonts/ && fc-cache -f` (SIL OFL 1.1, `assets/fonts/lexend/OFL.txt`).

## QA

Upload master, 2026-10-21.

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264; AAC 48 kHz stereo, 192 kb/s; faststart |
| Duration | 32.317 s (1939 frames), loops to frame 0 |
| Decode | 0 errors |
| Loudness | −14.9 LUFS integrated, LRA 2.3 LU, true peak −1.5 dBFS |
| Safe zone | `tools/safe_zone_check.py` **PASS** at 10 fps (no content in the top 10%, bottom 25%, left 5% or right 14%; nothing on the frame edge) |
| Static holds | none ≥ 2.5 s |
| Sync | worst lag 0.12 s (at 0:24) |
| Captions | `captions.srt`, 10 cues |
| SHA-256 | `output/upload-master.sha256` (`38a72662…`) |

The safe-zone gate caught three faults on the proof, all fixed before the master:
- Delta slid into the left margin as it faded out.
- The payoff highlight box reached into the button strip.
- A headline lift touched the top strip.

Not verified: how viewers respond. Record stayed-to-watch at 48 h in `POSTMORTEM.md` (gates in SERIES_PLAN_2026-10-22.md).
