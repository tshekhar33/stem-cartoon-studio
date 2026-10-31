# P05 production pack: The Sine Rule Is Hiding in a Circle

The script, storyboard and verification record are in `../../P05_sine_rule_circle.md`.

## 1. Frame-level plan (frame units)

| t (s) | Frame | Headline band | Stage | Caption band |
|---|---|---|---|---|
| 0.00 | **Frame 0** | THE SINE RULE IS / Hiding in a circle | Circle O = (CX, 1.25), R = 2.5 (BLUE glow, opacity .55); triangle ABC (INK glow), A at 120° drifting; angle arc at A (YELLOW, r .62) with a live readout "55°"; labels A, B, C (MUTE) | "GCSE Higher · Geometry" (54, MUTE): the level tag (LS §8) |
| 2.4 | Radius | ONE CIRCLE FITS / Radius R | Radius O → P(5°) (TEAL) with label "R"; A keeps drifting (live) | (level tag fades) |
| 6.6–15.8 | Slide | SLIDE THE CORNER / Angle A stays (YELLOW) | A slides 118° → 150° → 80° → 125°; ghost triangles (INK, stroke opacity .18) left at each start; the readout stays "55°" | empty |
| 15.8–19.6 | To the diameter | KEEP SLIDING / Until a diameter | The radius fades; A slides to A′ = P(35°) | empty |
| 19.6 | **Discovery 1** | A DIAMETER, SO / 90° at C (YELLOW) | Diameter BA′ (TEAL, w 7) with label "2R"; right-angle mark at C (YELLOW) | empty |
| 24.4 | Explanation | RIGHT TRIANGLE / Opposite ÷ hypotenuse | Side a = BC (BLUE, w 9) with label "a"; BC and BA′ pulse in turn | "sin A = a / 2R" (92) |
| 27.7–30.9 | Numeric check (live) | (same) | (same) | "a ≈ 4.10   2R = 5.00", then "4.10 ÷ 5.00 ≈ 0.819 ≈ sin 55°" (MUTE) |
| 31.6 | **Discovery 2** | EVERY CORNER / Same diameter | Triangle back at A = P(112°); the ghosts fade | "a / sin A = 2R" (YELLOW) |
| 33.6–37.6 | Other corners | (same) | Side b = CA, then c = AB highlighted (BLUE) | "b / sin B = 2R", then "c / sin C = 2R" |
| 38.4 | Edge case | OBTUSE CORNER? / Same sine | The triangle fades out and A reappears at 250°, then slides to 285° (minor arc); readout "125°" | "sin 125° = sin 55°" |
| 41.2 | **Payoff** | THE SINE RULE / All equal 2R (YELLOW) | The triangle fades back in at P(112°) and drifts | "a/sin A = b/sin B = c/sin C" (72) and "= 2R" (96, YELLOW) |
| 48.0 | Last frame | (same) | A at 118° | (same) |

## 2. Geometry specification (exact)

- O = (−0.405, 1.25), R = 2.5. P(t) = O + R(cos t, sin t).
- B = P(215°) = (−2.453, −0.184); C = P(325°) = (1.643, −0.184). BC is horizontal, with length a = 2R sin 55° = 4.0958.
- A on the major arc (35° < t < 215°, going through 90°): ∠A = ½ × the central angle of the minor arc BC = ½(325° − 215°) = **55°** exactly.
- A′ = P(35°) is diametrically opposite B, so BA′ = 2R = 5. ∠BCA′ = 90° (Thales).
- Obtuse case: A on the minor arc (215° < t < 325°) gives ∠A = 180° − 55° = **125°**.
- **No degenerate frame:** A never passes through B or C. The slide ranges are 80°–150° and 35°–125° on the major arc, and 250°–285° on the minor arc. Crossing between the arcs is done with a fade, never a slide.

## 3. Scene architecture (`scene.py`, class `SineRule(ShortScene)`)

- **Trackers:** `ta` (A's angle on the circle), `show_lab` (readout opacity), `vis` (triangle opacity for the cross-arc jump). `ghosts` is a VGroup of residue triangles.
- **Rigs:**
  - `tri()` (`always_redraw`) draws the triangle, the angle arc, the computed readout and the dots.
  - `la` draws label A outside the circle, hidden on the minor arc.
- **Readout:** `round(degrees(angle_at(A, B, C)))`, computed from coordinates every frame. It is constant because the angle is exactly constant: no visual lie, and no rounding flicker (55.000…).
- **Kit:** `head`, `row`, `swap`, `glow`, `gdot`, `right_angle`, `rot`, `unit`, `ang`, `nil`, plus a local `at_left()` for holds that must stay live.

## 4. Timing plan

| Beat | PoC time | Anchor word |
|---|---|---|
| Visual question | 0.0–2.4 | "The sine rule" |
| Setup | 2.4–6.6 | "Any triangle" |
| Slide | 6.6–15.8 | "Now slide" |
| To the diameter | 15.8–19.6 | "Keep sliding" |
| Thales | 19.6–24.4 | "Now it's a diameter" (mark on "ninety") |
| sin A = a/2R | 24.4–31.6 | "In a right triangle" |
| Every corner | 31.6–38.4 | "Which means" |
| Obtuse | 38.4–41.2 | "Obtuse corners too" |
| Payoff | 41.2–46.4 | "So a over sine A" |
| Sign-off | 46.4–48.0 | "Follow" |

124 words; this is the longest pilot. If the measured narration exceeds 50 s, cut the radius beat (2.4–6.6) to a label only.

## 5. Production checklist

- [ ] Narration: Kokoro af_heart at 1.08; word onsets; replace the `self.at()` targets.
- [ ] Sound v2: tock when the readout is first seen to hold (about 9 s), chime on the right-angle mark, reveal on the payoff. 3 cues.
- [ ] Proof render → safe zone PASS → contact sheet → master 60 fps → tmix → mux (−14 LUFS, TP −2 dBFS) → gates (safe zone, freeze, decode, loudness, captions).
- [ ] Layer 3 on the master: readout never flickers; the right-angle mark is drawn only while A = A′; side labels on the right sides; no frame shows A on B or C.
- [ ] Description: a callback link to the Thales Short and the inscribed-angle Short (the series spine, `03` §6).
- [ ] Owner review. New path: `renders/p05_sine_rule_v1_1080x1920_60fps.mp4`.

## 6. Proof-of-concept report (2026-10-31)

| Check | Result |
|---|---|
| Command | `manim -r 540,960 --fps 30 --disable_caching scene.py SineRule` |
| Output | `poc_540x960.mp4`: 540×960, 30 fps, 48.03 s, silent; `poc_contact_sheet_1fps.png` |
| Safe zone | **PASS** (10 fps) |
| Freeze | **none** ≥ 2.5 s (after fix) |
| Decode errors | 0 |
| Drift | none |
| Issues found and fixed | (1) **Layer 3 fail in the first render:** moving A from the major arc to the obtuse position slid it *through B*, putting a degenerate triangle on screen. Now the triangle fades out, jumps, and fades back in, both ways. (2) The freeze gate failed on 3 holds (3.2 s, 2.7 s, 3.9 s): fixed with an A drift during the setup hold, right-angle and label pulses during the Thales hold, and an on-screen numeric check (a ≈ 4.10, 2R = 5.00, ratio 0.819 = sin 55°) during the explanation hold. (3) The R radius overlapped the angle readout: moved to 5°. (4) The kicker was too long and shrank the headline: the level tag moved to the caption band. |
| Known weaknesses (for production) | The numeric-check row is small (56). The "R" label can cross side AC when A is near 80°. The obtuse triangle is thin, so consider a wider minor-arc position. |
| Not done | Narration, sound, master, captions. **Not production-ready.** |
