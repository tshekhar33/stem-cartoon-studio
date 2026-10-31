# P02 production pack: Every Polygon Turns You Exactly Once

The script, storyboard and verification record are in `../../P02_polygon_turns_once.md`. This pack adds the frame-level plan, the exact geometry, the scene architecture, the timing plan, the production checklist and the PoC report.

## 1. Frame-level plan (key frames; frame units, 1 unit = 120 px at 1080×1920)

| t (s) | Frame | Headline band (kicker / big) | Stage (y −1.6…4.3) | Caption band (y −3.9…−1.7) |
|---|---|---|---|---|
| 0.00 | **Frame 0** | ANY POLYGON / One full turn (112, INK) | Pentagon PENT (BLUE glow, w 6); walker (INK triangle, scale .32) on edge V0→V1, already moving | empty |
| 3.00 | First turn | AT EVERY CORNER / Add the turns | Wedge 1 at V1 appears (YELLOW, opacity .62), with a dashed extension (MUTE, .95 u) | empty |
| 9.80 | All five wedges | (same) | 5 wedges, alternating opacity .62 / .36; the walker is back at V1 | empty |
| 10.20–17.60 | Shrink | SHRINK IT / Turns stay the same | The polygon scales about its centroid to 0.012×; the wedge radius is fixed at 0.8 u; the extensions fade below s = 0.1 | empty |
| 19.00 | **Discovery** | ALL THE TURNS / One full circle | 5 wedges tile a disc of radius 1.3 u; a YELLOW ring (w 7) closes | "360°" (124, YELLOW) |
| 21.4–24.6 | Hold (live) | (same) | The disc rotates 0.35 rad (live detail; it is still exactly one turn) | "360°" |
| 25.9 | Generality | 8 SIDES? / Same again | Octagon OCT with 8 wedges (radius 0.7) | empty |
| 28.7–31.0 | Second shrink | (same) | Shrink → disc → ring | "convex: always 360°" (72, YELLOW) |
| 32.6 | **Payoff** | REGULAR DECAGON / 36° each (124, YELLOW) | Decagon DEC, 10 wedges, wedge k = 0 highlighted (.95); label "36°" inside, next to it | "360° ÷ 10 = 36°" (76, INK) |
| 33.6 | Exam line | (same) | The walker circles the decagon | + "inside: 180° − 36° = 144°" (64, MUTE) |
| 40.2 | Last frame | (same) | The walker is still moving | (same) |

**Loop:** not a loop ending (E8 exam-line arm). The last frame is the decagon payoff.

## 2. Geometry specification (exact)

- Centre C0 = (CX, 1.30) = (−0.405, 1.30).
- **PENT** (angles in degrees, radius from C0): (25°, 2.45), (100°, 2.25), (172°, 2.55), (228°, 2.30), (300°, 2.50).
  - Vertices: (1.815, 2.335), (−0.796, 3.516), (−2.930, 1.655), (−1.944, −0.409), (0.845, −0.865).
  - Exterior angles: 82.54°, 65.41°, 74.45°, 55.18°, 82.41°; the sum is 360.000000°.
- **OCT:** (10°, 2.40), (52°, 2.20), (95°, 2.50), (140°, 2.30), (180°, 2.45), (215°, 2.20), (262°, 2.50), (310°, 2.30).
  - Exterior angles: 59.57°, 26.83°, 58.95°, 31.80°, 52.14°, 22.97°, 61.20°, 46.54°; the sum is 360°.
- **DEC:** regular, radius 2.30, first vertex at 90°. Exterior angles 36° exactly.
- **Convexity** is asserted in code (every cross product of consecutive edges is > 0, counter-clockwise).
- **Wedge i** at vertex Vᵢ: `Sector(radius=r, start_angle=atan2(d_in), angle=turn(d_in, d_out), arc_center=Vᵢ)`, where d_in = unit(Vᵢ − Vᵢ₋₁), d_out = unit(Vᵢ₊₁ − Vᵢ), and turn is the signed angle.
- **Shrink:** Qᵢ = c + s·(Vᵢ − c), where c is the vertex centroid. Angles are invariant under this map, which is the whole argument.

## 3. Scene architecture (`scene.py`, class `PolygonTurns(ShortScene)`)

- **Trackers:**
  - `s` (scale), `wr` (wedge radius), `nshow` (number of wedges revealed; fractional values fade the newest), `op` (rig opacity for polygon swaps), `rot` (live rotation of the disc), `u` (walker position along the perimeter in edge units), `walk` (walker opacity).
  - `self.P` is the active vertex list and `self.hi` the highlighted wedge.
- **Rigs** (`always_redraw`):
  - `rig()` draws the polygon glow, the wedges and the extensions from the current trackers.
  - `walker()` draws the heading triangle. It turns smoothly over the first 12% of each edge, by exactly the exterior angle.
- **Polygon swaps:** fade `op` to 0, switch `self.P` and reset the trackers, fade `op` back. No geometric morph between different polygons: a morph through non-convex shapes would put a false picture on screen.
- **Kit:** `head`, `row`, `swap`, `glow`, `nil`, `unit`, `ang`, and `ShortScene.at()` for narration sync.
- **Production change:** replace each `self.at(t)` with word-onset times from `audio/word_onsets.json` (the omega_sum pipeline) and add `self.cue()` at the storyboard's cue points.

## 4. Timing plan

| Beat | PoC time (storyboard estimate) | Anchor word for production re-timing |
|---|---|---|
| Visual question | 0.0–3.0 | "Walk" (0.0) |
| Experiment | 3.0–9.8 | "At each corner" |
| Transformation | 9.8–17.6 | "Here's the trick" |
| Discovery | 17.6–24.8 | "Squeeze it" (ring closes on "circle") |
| Generality | 24.8–32.0 | "Five sides" |
| Payoff | 32.0–38.6 | "So a regular decagon" |
| Sign-off | 38.6–40.2 | "Follow" |

The script has 91 words; at about 2.7 words per second that is 34 s of speech plus about 6 s of holds. Re-time from the real narration.

## 5. Production checklist

- [ ] Narration: Kokoro af_heart, speed 1.08 (`make_narration.py`, copied from `projects/omega_sum_short/tools/`). Do not use macOS `say`.
- [ ] Word onsets (`word_onsets.py`, `word_times.py`); replace `self.at()` targets with them; scene drift log empty.
- [ ] Sound v2 cues (`audio/sfx_cues.json`): tock at the first turn, chime when the ring closes, reveal at "36°". 3 cues in total, about 1 per 13 s.
- [ ] Proof render 540×960 at 30 fps → safe zone PASS, contact sheet reviewed.
- [ ] Master 1080×1920 at 60 fps → `tmix` → mux with loudnorm −14 LUFS / TP −2 dBFS → AAC 192 kb/s, 48 kHz.
- [ ] Gates on the master: safe zone PASS (10 fps), no freeze ≥ 2.5 s, 0 decode errors, loudness in range, captions (SRT) capped at the next phrase onset.
- [ ] Layer 3 re-check on the master: contact sheet every 0.5 s; wedges tile without gaps or overlap at the discovery; the readout "360°" is exact.
- [ ] Owner review before upload. New render path: `renders/p02_polygon_turns_v1_1080x1920_60fps.mp4` (never overwrite).
- [ ] Pinned comment: practice question plus the proof by interior angles (`../../P02_polygon_turns_once.md`).

## 6. Proof-of-concept report (rendered and inspected 2026-10-31)

| Check | Result |
|---|---|
| Command | `manim -r 540,960 --fps 30 --disable_caching scene.py PolygonTurns` (Manim CE 0.21.0) |
| Output | `poc_540x960.mp4`: 540×960, 30 fps, 40.2 s, silent; `poc_contact_sheet_1fps.png` |
| Safe zone | `tools/safe_zone_check.py --bg-image … --fps 10`: **PASS** |
| Freeze | `freezedetect n=0.00003 d=2.5`: **none** |
| Decode errors | 0 |
| Timing drift | none (the scene's drift log is empty) |
| Layer 3 (PoC frames) | Wedges are computed; the disc closes as one full turn; the readout "360°" is exact; no degenerate polygon on screen; only convex polygons shown |
| Issues found and fixed | (1) The first render had wedges (r 0.55) and walker too small for a 360 px feed: now r 0.8, walker ×1.6, polygons +9%. (2) The headline "= 360°" duplicated the caption "360°": the headline now reads "One full circle". (3) The decagon had no visible 36° label: added inside the polygon, clear of the headline. (4) 0.4 s late against the 38.6 s mark: fixed. |
| Not done | Narration, sound, master render, captions. The PoC is **not production-ready**. |
