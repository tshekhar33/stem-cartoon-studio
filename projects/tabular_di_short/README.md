# Tabular integration by parts (the DI method): YouTube Short, "lightning" neon

| | |
|---|---|
| Master | `../../renders/tabular_di_short_v1_1080x1920_60fps.mp4` (43.05 s; 1080×1920, 60 fps); proof `output/proof_540x960_30fps.mp4` |
| Voice | Owner-supplied ElevenLabs take, voice "Dan, Friendly Relaxed" (`audio/source/owner_vo.mp3`, 44.9 s). For energy it was sped up 8% with pitch kept (`audio/source/owner_vo_x1.08.wav`, `ffmpeg -af atempo=1.08`). `tools/owner_vo.py` aligned all 95 words: "dv" is aligned letter by letter, a new fallback in the tool. `tools/tighten_vo.py --cap 0.3` capped the pauses inside lines. 42.7 s, plus a 0.35 s tail into the loop |
| Script | Rewritten for retention (see the chat of 2026-11-24): a 13-word contradiction hook over the finished table, no algebra read aloud, re-hooks at about 10, 20 and 26 s, the why (each diagonal is one round; every round brings a minus), and a loop ending. 95 words |
| Look | Owner's choice, "lightning": near-black indigo `#0B0A1F`, a faint drifting violet grid and sparks (full bleed). D in electric cyan `#22E4FF`, I in spark yellow `#FFD23F`, diagonals as violet lightning bolts with a white core, minus signs in hot pink `#FF3D7F`. Every glyph has a two-layer stroke glow |
| Energy | As in the Thales Short: something moves on every word. Headers slam in (shake and punch-in), entries drop with an overshoot, the 0 "dies" in a pink burst, the bolts fire with sparks, pairs collide and burst, x² sin x flies home to the integral |
| Status | Built. **Not posted**; owner review first |

## Beats
| Time | Beat |
|---|---|
| 0–5.5 s | Frame 0: the finished table firing its bolts in turn, the answer pulsing, a wall of messy u/dv algebra scrolling behind. On "without" the wall drops away; NO u and NO dv stamp in |
| 5.5–5.9 s | Rewind: everything flies out |
| 5.9–13.1 s | D and I slam in; x² → 2x → 2 → 0 (pink burst on "dies"); sin x → −cos x → −sin x → cos x on each "again" |
| 13.4–18.9 s | + − + pop on the words; "?" appears beside them on "secret" (open loop) |
| 19.3–22.9 s | Three lightning diagonals; each product drops into the answer; (−)(−) = + flash; + C |
| 23.2–26.7 s | The bolts re-flash on "three… three"; the answer is framed on "integral" |
| 27.1–32.5 s | The table dims to 10%; d/dx; the answer's terms throw out their derivatives; the ±2x cos x and ±2 sin x pairs collide and burst; x² sin x grows on "except" and lands on the integral at the top |
| 33.0–40.7 s | "Why?": the "?" pops; ∫u dv = uv − ∫v du replaces the integral at the top; rounds 1, 2, 3 badge the bolts; the minus pulses and ×(−1) chips run down the sign column; + − + pulse; "?" becomes ✓ |
| 41.1–43.0 s | "That's how one little table does…": back to frame 0 (wall, firing bolts), so the last word runs into the first |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 43.05 s (YouTube Short; finalize.py's 61 s gate is the Facebook rule and fails by design) |
| Frames, decode errors | 2,583; 0 |
| Border check | PASS (edges median std 7.3–8.0; flat below 4) |
| Text safe zone (text-only proof, 10 fps) | **FAIL, transient**: 4 frames at 4.0 s (the NO u stamp's slam, left), 5 at 4.9 s (NO dv slam, right), 4 at 32.4 s (the spark burst at the integral, top). Each is about 0.4 s of a stamp or spark crossing the line. Fix: start the stamps at 1.4× instead of 1.8×, and shrink the burst radius at the headline |
| Still holds ≥ 2.5 s | 0 |
| Loudness, LRA, true peak | −16.5 LUFS, 3.6 LU, −3.8 dBFS |
| Drift from the word clock | none |
| Captions | burned in; `captions.srt` (10 cues) |
| SHA-256 | `c698ec054b5bd9fad855b81009700175e512cedd81cb238fea4ac8a6d22d1dcb` |

## Commands
```
ffmpeg -i audio/source/owner_vo.mp3 -af atempo=1.08 -ar 44100 -ac 1 audio/source/owner_vo_x1.08.wav
python3 tools/owner_vo.py projects/tabular_di_short projects/tabular_di_short/audio/source/owner_vo_x1.08.wav
python3 tools/tighten_vo.py projects/tabular_di_short --cap 0.3 --long 0.5 --long-before except
python3 tools/shorts_sound.py projects/tabular_di_short
cd projects/tabular_di_short
GRID_STILLS=0,4.95,9.3,20.3,28.9,32.3,38,42.9 manim -r 540,960 --fps 1 --disable_caching scene.py TabularDI
FB_TEXT_ONLY=1 manim -r 270,480 --fps 10 --disable_caching scene.py TabularDI    # then tools/safe_zone_check.py against a plain #0B0A1F frame
manim -r 540,960 --fps 30 --disable_caching scene.py TabularDI                   # preview
manim -r 1080,1920 --fps 60 --disable_caching scene.py TabularDI                 # master
python3 ../chasing_pi/finalize.py . <master.mp4> tabular_di_short_v1_1080x1920_60fps --cover 0.8
```
finalize.py's 61 s gate is the Facebook rule. This is a 43 s YouTube Short, so that gate fails by design; the other gates apply.
