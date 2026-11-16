# The Grid Machine, Episode 1 (remake): "These four numbers just flattened an entire sheet into one line."

| | |
|---|---|
| Master | `../../../renders/grid_machine_ep1_v2_1080x1920_60fps.mp4` (61.8 s; 1080×1920, 60 fps); proof `output/proof_540x960_30fps.mp4` |
| Voice | Owner-supplied ElevenLabs take (`audio/source/owner_vo.mp3`, 48.0 s, voice "Jerry B."). The take left out "Rewind." and both "Pull." lines; `lines.json` matches what was said. `tools/owner_vo.py` force-aligned all 108 words (PocketSphinx, offline), cut the take per line and re-spaced it with the silent beats in `lines.json`: 61.4 s, plus a 0.35 s tail into the loop |
| Script | `SCRIPT.md` (why the remake, beats, delivery notes) |
| Look | Midnight palette (`src/shorts_style.py`): a full-bleed sheet warping on a dark vignette. A test against the cream-paper series |
| Status | Built and checked. **Not posted**; owner review first. v1 (`../ep1_never_meet`) stays unposted |

## Beats
| Time | Beat |
|---|---|
| 0–4.0 s | Frame 0: the sheet collapsing under 2 3 / 4 6; AREA meter 0.90 → 0 on "line"; Pip on the lever |
| 4.6–8.1 s | Rewind to a clean grid; the machine loads 2 1 / 1 3; the yellow square pulses ("Watch the yellow square") |
| 8.1–10.3 s | Pip pulls the lever (clunk); the warp starts |
| 10.3–16.4 s | Every square stretches the same way; the meter climbs to 5; five gold unit squares count in on "exactly five" |
| 17.4–20.9 s | "Five. Where is that hiding in these four numbers?" The numbers pulse |
| 22.2–30.9 s | Diagonal 2·3 throws six coral tiles; diagonal 1·1 one teal tile; the teal tile cancels a coral one (pop); the five left land on the five gold squares |
| 30.9–39.6 s | Rewind; 2 3 / 4 6 load word by word; GROW · SHRINK; 3-2-1 |
| 39.6–45.8 s | 12 coral tiles, 12 teal tiles, cancelling in pairs; "→ 0" before the lever |
| 45.8–54.5 s | Lever: both arrows turn onto one line, the square becomes a sliver, AREA 0; the sheet stretches flat; sparks run along the line |
| 56.9–61.8 s | "That zero has a name: the determinant" (the meter reads DETERMINANT 0). "And it's exactly why…": rewind, Pip pulls again, and the reel ends on frame 0's picture, so it loops |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration (ffprobe) | 61.77 s (gate ≥ 61 s) |
| Frames, decode errors | 3,706; 0 |
| Border check | PASS (right edge flat in 21.8% of frames while the sheet is collapsed; limit 50%) |
| Text safe zone (text-only proof against `BgOnly`, 10 fps) | PASS |
| Still holds ≥ 2.5 s | 0 |
| Loudness, LRA, true peak | −15.3 LUFS, 6.6 LU, −3.8 dBFS (gate ≤ −1) |
| Drift from the word clock | none |
| Captions | burned in; `captions.srt` (9 cues) |
| SHA-256 | `138628af638c1286181c913136f2070ecf2bfc0e35984b39c6b8e1d377eef54b` |

## Commands
```
python3 tools/owner_vo.py projects/grid_machine/ep1_v2_flatten projects/grid_machine/ep1_v2_flatten/audio/source/owner_vo.mp3
python3 tools/shorts_sound.py projects/grid_machine/ep1_v2_flatten
cd projects/grid_machine/ep1_v2_flatten
manim -r 1080,1920 -s --disable_caching scene.py BgOnly                                         # safe-zone reference
FB_TEXT_ONLY=1 manim -r 270,480 --fps 10 --disable_caching scene.py Ep1v2
python3 ../../../tools/safe_zone_check.py <text-only.mp4> --bg-image <BgOnly.png> --fps 10 --list
manim -r 540,960 --fps 30 --disable_caching scene.py Ep1v2                                      # preview
manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep1v2                                    # master
python3 ../../chasing_pi/finalize.py . <master.mp4> grid_machine_ep1_v2_1080x1920_60fps --cover 1.5
```
