# Chasing π, Episode 1: "Every circle on Earth hides the same number."

| | |
|---|---|
| Master | `../../../renders/chasing_pi_ep1_v1_1080x1920_60fps.mp4` |
| Format | Facebook reel, 1080×1920, 60 fps, 3-frame motion-blur blend, **63.0 s** (the challenge needs at least 60 s) |
| Voice | ElevenLabs voice `FSZ4QLofSALZxepAyq63`, `eleven_multilingual_v2`, stability 0.4, similarity 0.8, style 0.3, speaker boost on, speed 1.03. **One generation only** (11 lines, 853 characters); the API responses are cached in `audio/el_cache/` |
| Look | Full-bleed graph paper (no flat margins), burned-in captions, series tag "CHASING π · 1/7" |
| Sound | Sound v2: 15 cues (including a 3-2-1 countdown) and a calm pad; voice levelled by RMS |
| Status | Built and checked. **Not posted**: awaiting owner review. Post kit: `PACKAGING.md` |

## First 3 seconds (Facebook's 3-second hold)

- **Frame 0:** the headline "every circle hides the same number" is already on screen, and a wheel is already rolling, its painted rim laying a coral strip on the ground.
- **0.00–2.35 s:** the spoken claim: "Every circle on Earth hides the same number."
- **About 1.65 s:** the wheel completes one turn.
- **About 1.65–2.15 s:** three diameters drop onto the strip.
- **About 2.15 s:** "3.14…" lands with a reveal sound, before the 3-second mark.
- The hook works muted: the headline carries the claim. Captions start at 2.6 s.

## Beats

| Time | Beat |
|---|---|
| 0–2.6 s | Hook: one turn of the wheel, three diameters and a bit, 3.14… |
| 2.6–6.4 s | "Honestly? I used to think π was just a button": a π key is pressed, and the display reads 3.14159265 |
| 6.8–11.5 s | A coin, a plate and a giant wheel each roll one full turn |
| 11.8–18.8 s | "3 diameters + a little bit" on every strip; "3.14 every time" |
| 19.3–25.1 s | "here's why": the three circles fly together and zoom to the same size: "every circle is a zoomed copy" |
| 25.3–31.2 s | "double the width, double the way around": live readouts (across, around); "ratio stuck at 3.14" |
| 31.6–36.1 s | "that number has a name": π; the digits stream off the frame |
| 36.7–48.3 s | "your turn!": a 1 m bike wheel, one turn = ?; a 3-2-1 countdown |
| 48.3–51.4 s | The wheel rolls: 3.14 m |
| 51.9–63.0 s | "π > 3", "π = 3 ?" (a radius sweeps), "next episode: the hexagon", "follow for part 2", "PART 2 · TOMORROW" |

## Rebuild

```bash
cd projects/chasing_pi/ep1_every_circle
python3 ../../../tools/el_narration.py . --voice FSZ4QLofSALZxepAyq63 --speed 1.03 --stability 0.4 --style 0.3   # reuses el_cache: no new characters
manim -r 540,960 --fps 30 --disable_caching scene.py Ep1                       # proof
FB_TEXT_ONLY=1 manim -r 540,960 --fps 30 --disable_caching scene.py Ep1        # text-only proof for the safe-zone check
python3 ../../../tools/safe_zone_check.py <text-only proof> --bg-image <paper-only frame> --fps 10
manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep1                     # master (writes audio/sfx_events.json)
python3 ../../../tools/shorts_sound.py .
ffmpeg -i <master> -i audio/mix_premaster.wav -map 0:v -map 1:a -vf "tmix=frames=3:weights='1 2 1'" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -movflags +faststart -af "loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.66:attack=2:release=40:level=false" \
  -c:a aac -b:a 192k -ar 48000 -shortest ../../../renders/chasing_pi_ep1_v1_1080x1920_60fps.mp4
python3 ../../../tools/border_check.py ../../../renders/chasing_pi_ep1_v1_1080x1920_60fps.mp4
```

The paper-only frame is a one-line scene that adds `fbkit.paper()` and nothing else (`manim -s`).

## Build notes

- **Captions froze during pauses (proof v3).** Manim skips frame updates during a wait when nothing has a time-based updater, and redrawn captions do not count. The scene now sets `always_update_mobjects = True`.
- **Safe zone, new method.**
  - Objects that are meant to run off the frame (wheels, ground lines, the turn arrow, the digits ribbon) are marked with `bleed()` and hidden in a text-only proof.
  - That proof is checked against a frame of bare paper.
  - The check caught three real text problems: a readout line too wide, the "3.14 m" label, and a 1.2× pulse on "3.14". All three were fixed.
- **Headline changes inside long animations** got stretched into slow fades. They now play on their own (0.36 s).
- **π digits** on the ribbon were checked against Machin's formula (63 characters match).

## QA (final master)

| Check | Result |
|---|---|
| Container | 1080×1920, 60 fps, H.264 High, yuv420p; AAC-LC 48 kHz stereo; faststart |
| Duration | 63.017 s (3,781 frames): meets the 60 s minimum |
| Decode | 0 errors |
| Loudness | −14.7 LUFS integrated, LRA 3.0 LU, true peak −3.3 dBFS |
| Borders | `tools/border_check.py`: **PASS** on all four edges (the old house masters fail on three) |
| Safe zone (text) | `tools/safe_zone_check.py` on the text-only proof against bare paper: **PASS** |
| Static holds | none ≥ 2.5 s (`freezedetect n=0.00003 d=2.5`, proof and master) |
| Timing drift | 0 |
| First 3 s | `output/first_3s_strip.png` (6 fps): motion in every frame, 3.14 by about 2.2 s |
| Layer 3 (frames) | 1 fps contact sheet of the master reviewed (`output/contact_sheet_1fps.png`) |
| Captions | Burned in (54 chunks) and `captions.srt` (11 cues) for upload |
| Sound | 15 cues; voice RMS −21.7 dBFS (all non-silent samples), cue peak −20.5 dBFS, pad −44.5 dBFS before normalisation |
| SHA-256 | `output/upload-master.sha256` |

Not checked: no human has listened to the ElevenLabs take, and it was not checked by speech recognition. If a word sounds wrong, fix that one line: regenerating only that line costs its characters, and the cache keeps the rest.
