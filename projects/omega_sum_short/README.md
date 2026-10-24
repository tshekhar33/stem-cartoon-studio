# Why the Cube Roots of 1 Add Up to 0 ("Each of these cubes to one. Together, they add up to zero.")

| | |
|---|---|
| Master | `../../renders/omega_sum_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps, 3-frame motion-blur blend, 36.0 s, loops |
| Series | "Complex Numbers Are Geometry", episode 1 (`SERIES_PLAN_COMPLEX.md`, Season 1 "Multiplying is turning") |
| Look | Shorts v2 (`SHORTS_PLAYBOOK_V2.md`): midnight vignette, neon strokes, Lexend on a shared baseline (ω in Commissioner Bold), safe zone, Delta only at the hook and the payoff |
| Voice | Kokoro `af_heart`, speed 1.08 (Shorts speed) |
| Sound | Synthesized SFX and bed (`tools/sound_design.py`, Shorts mix) |

The beats and the table matching the title, hook and aha are in `analysis/RETENTION-PLAN.md`. The facts are in `FACT-CHECK.md` and the upload text in `PACKAGING.md`.

## How the picture carries the claim
1. **Hook.** Three blue arrows (1, ω, ω²) slide tip to tail and close a triangle, so the sum is 0. Frame 0 shows "each one cubed = 1 / sum = 0".
2. **Lock.** "1³ = ω³ = (ω²)³ = 1": so how can they cancel?
3. **B-roll.** A hard cut to a three-way tug of war, then a hard cut back. The three pulls are the three arrows, and the knot is the centre.
4. **Build.** Multiplying by ω turns an arrow a third of a turn. Three thirds bring it home: ω³ = 1.
5. **Rehook (48–69%).**
   - The guess: "Do the four fourth roots cancel too?"
   - Yes: the square closes, then the pentagon.
6. **Aha.**
   - Turn the whole picture one step. The arrows only swap places, so the total can't move.
   - A turn moves every point except the centre: test dots sweep away, the centre stays.
   - So the total is the centre: 0. This is the exam proof, ωS = S, so S = 0, drawn.
7. **Payoff and loop.** The triangle closes again with the exam line "1 + ω + ω² = 0". The star reopens to frame 0.

## Rebuild

```bash
cd projects/omega_sum_short
python tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python tools/word_onsets.py h1 l1 b1 c1 c2 r1 r2 p1 p2 cta
python tools/word_times.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin   # word starts (reference for the cues in scene.py)
manim -r 540,960 --fps 30 --disable_caching scene.py OmegaSum      # proof
python ../../tools/safe_zone_check.py <proof.mp4> --bg-image ../../assets/backgrounds/midnight_vignette_1080x1920.png --fps 10   # must print PASS
manim -r 1080,1920 --fps 60 --disable_caching scene.py OmegaSum    # master (writes audio/sfx_events.json)
python tools/sound_design.py && python tools/make_captions.py
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../renders/omega_sum_short_v1_1080x1920_60fps.mp4
```

Fonts: install the bundled fonts first: `mkdir -p ~/.fonts && cp ../../assets/fonts/lexend/*.ttf ../../assets/fonts/commissioner/*.ttf ~/.fonts/ && fc-cache -f`. Both are SIL OFL 1.1. Lexend has no Greek, so `scene.py` sets ω in Commissioner through `t2f`.

## QA

QA_TABLE

Not verified: how viewers respond. Record stayed-to-watch, average viewed, subscribers per 1,000 engaged and the practice-question comments at 48 h in `POSTMORTEM.md`.
