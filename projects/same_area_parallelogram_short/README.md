# Same base, same parallels, same area: "Same area. Same area. Same area."

| | |
|---|---|
| Master | `../../renders/same_area_parallelogram_short_v1_1080x1920_60fps.mp4` |
| Format | Vertical Short, 1080×1920, 60 fps with a 3-frame motion-blur blend, 34.2 s, seamless loop |
| Voice | Kokoro `af_heart`, speed 1.08 (same voice and settings as Thales v2, triangle 270°, inscribed v2, Varignon, BPT v2) |
| Sound | Synthesized SFX and a 100 BPM bed (`tools/sound_design.py`), loudness-normalised to −14 LUFS |

Built to the house formula in `../../RETENTION_PLAYBOOK.md` (BPT v1 owner-review lesson):

- **Contradiction hook, payoff on screen from frame 0.** The stack leans on each "Same area." and the count stamps `24 = 24 = 24`.
- **One big object:** a 6 × 4 stack of squares fills the frame. No letters.
- **Rhythmic stamps at measured onsets** (`audio/word_onsets.json`, made by `tools/word_onsets.py`).
- **Classroom rule:** base × height.
- **One-move proof:** cut the end triangle and slide it, which gives a 6 × 4 rectangle.
- **Honest limit:** lift the top line and you get 30 ≠ 24.
- **Loop:** the last frame is frame 0.

## Beats

| Time | Beat |
|---|---|
| 0–2.3 s | "Same area?" The stack leans on each spoken "Same area." (0.04, 0.87, 1.61 s) and stamps `24 = 24 = 24` |
| 2.6–6.4 s | It leans further. A yellow ripple counts all 24 squares, and "24 squares" stamps on "twenty-four" (5.2 s) |
| 6.7–9.9 s | The "same base" gold line and the "same height" coral arrow stamp on the words. The stack swings to nearly upright and back |
| 10.3–14.5 s | Lock-in: "every book says **base × height**". Stamps on "base" and "height" flash the base line and the height arrow. Delta reacts on "I never saw why" |
| 14.6–18.0 s | The steps smooth into a slanted parallelogram ("parallelogram" stamp) |
| 18.0–19.8 s | "one cut": a dashed cut, and the coral end triangle drops off |
| 19.8–22.5 s | "slide it": the triangle slides to the other end and fits (flash) |
| 22.7–26.6 s | "rectangle" and its grid, then `6 × 4 = 24` stamped on "Six", "four" and "never changed" |
| 27.1–28.3 s | "the catch?" The stack returns |
| 28.4–32.3 s | Lift the top line: 5 rows give `30 ≠ 24`. "height is the secret", then back to 4 rows |
| 32.8–34.2 s | CTA. The stack straightens back to frame 0 under "Same area?" (loop) |

## Rebuild

```bash
cd projects/same_area_parallelogram_short
python tools/make_narration.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin --voice af_heart --speed 1.08
python tools/word_onsets.py h1 h2 h3 l1 b1a b1b b1c b1d b2
manim -r 540,960 --fps 30 --disable_caching scene.py SameAreaShort            # proof
manim -r 1080,1920 --fps 60 --disable_caching scene.py SameAreaShort          # master (also writes audio/sfx_events.json)
python tools/sound_design.py && python tools/make_captions.py
ffmpeg -i <master.mp4> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" \
  -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -movflags +faststart \
  -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k -ar 48000 -shortest \
  ../../renders/same_area_parallelogram_short_v1_1080x1920_60fps.mp4
```

## Build notes

- **AnimationGroup leftovers.** `LaggedStart` adds its own `Group` of the ripple squares to the scene, and `self.remove(sq)` does not remove that Group. Remove it explicitly, or a static staircase stays behind every later beat.
- **Frozen waits.** A static `wait()` freezes the last drawn frame. After `tracker.set_value()` outside a `play`, call `grid.update()`, or the old state stays on screen.
