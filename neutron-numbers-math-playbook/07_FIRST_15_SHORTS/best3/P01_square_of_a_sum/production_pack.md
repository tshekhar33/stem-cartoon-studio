# P01 production pack: Why (a + b)² Isn't a² + b²

The script, storyboard and verification record are in `../../P01_square_of_a_sum.md`.

## 1. Frame-level plan (frame units)

| t (s) | Frame | Headline band | Stage | Caption band |
|---|---|---|---|---|
| 0.00 | **Frame 0** | MOST PEOPLE WRITE / "(a + b)² = a² + b²", **all in RED** (the myth colour) | Square of side a + b = 5 (a = 2, b = 3) centred at (CX, 1.05): a² = "4" and b² = "9" (BLUE fill .32); two empty rectangles with RED dashed outlines; side labels 2, 3 (MUTE) | empty |
| 0.50 | Strike | IT'S WRONG (RED) | A RED slash turns "=" into "≠" | empty |
| 0.95–4.6 | Live hold | (same) | The two gaps pulse twice (YELLOW fill 0 → .3 → 0) | empty |
| 4.6–8.3 | Counterexample | (same) | (same) | "(2 + 3)² = 25" (y −2.2), then "2² + 3² = 13" (y −3.25) |
| 8.3 | | 12 IS MISSING (YELLOW kicker) | The unit grid fades into the gaps | (same) |
| 11.0 | Build | SIDE a + b / The forgotten pieces | The rows fade; the gaps show 2 × 3 grids | empty |
| 12.6–16.0 | **Transformation** | (same) | Rectangle 1 fills YELLOW with "6"; then rectangle 2 with "6" | empty |
| 16.5 | Count | (same) | (same) | "6 + 6 = 12" (YELLOW) |
| 20.6 | **Generality** | CHANGE a AND b / The gaps never close | Labels switch to a, b, a², b², ab; a: 2 → 3.4 → 1.2, b: 3 → 1.5 → 2.6 | empty |
| 24.6 | **Payoff** | EVERY TIME / Plus two ab (YELLOW) | Both rectangles fly into the "2ab" term | "(a + b)² = a² + 2ab + b²" (2ab in YELLOW) |
| 31.4–33.0 | Last frame | (same) | Breathing morph (live) | The correct identity is the last text on screen |

**The myth rule (LS §7):** the wrong statement is shown once, in the myth colour from frame 0, struck at 0.5 s, and never the last text. The first render showed it in INK for 1.2 s; this was changed after review.

## 2. Geometry specification

- U = 1.0 unit per unit of a or b. The square has side s = (a + b)U, with its lower-left corner at (CX − s/2, 1.05 − s/2).
- **Pieces** (lower-left corner, width × height):
  - a² at (x₀, y₀ + b), a × a;
  - b² at (x₀ + a, y₀), b × b;
  - ab₁ at (x₀, y₀), a × b;
  - ab₂ at (x₀ + a, y₀ + b), b × a.
- The four pieces tile the square exactly for every a, b > 0, which is the proof for positive lengths.
- **Morph range:** a ∈ [1.2, 3.4], b ∈ [1.5, 3]. The largest s is 5.0 at the start (a = 2, b = 3; 69% of the safe width); the smallest is 3.8. a and b are never ≤ 0, so no degenerate piece is shown.
- **Label size** scales down for pieces narrower than 1.5 u, so labels never overflow.

## 3. Scene architecture (`scene.py`, class `SquareOfSum(ShortScene)`)

- **Trackers:** `a`, `b`, `fill` (0–2: how many rectangles are filled; fractional values pulse), `grid` (unit-grid opacity, numeric mode only), `letters` (0 numeric, 1 symbolic).
- **Rig:** `rig()` (`always_redraw`) builds every piece, label, dashed outline and grid from the trackers. The labels switch between numbers and letters with the `letters` tracker.
- **Payoff transform:** static copies of the two rectangles (from the final a, b) `ReplacementTransform` into the "2ab" glyphs of the identity row.
- **Local helper:** `kicker()` clamps the kicker rows exactly as `nn_kit.head()` does. Without it, a kicker swap's upward exit crossed the top safe edge (found by the gate).

## 4. Timing plan

| Beat | PoC time | Anchor word |
|---|---|---|
| Visual question | 0.0–4.6 | "Most people" (strike on "wrong") |
| Counterexample | 4.6–11.0 | "Try two and three" ("Twelve are missing" swaps the kicker) |
| Transformation | 11.0–20.6 | "Build a square" (fill 1 on "two rectangles") |
| Generality | 20.6–24.6 | "Change a and b" |
| Payoff | 24.6–31.4 | "So a plus b" |
| Sign-off | 31.4–33.0 | "Follow" |

## 5. Production checklist

- [ ] Narration (Kokoro af_heart, 1.08); word onsets; re-time.
- [ ] Sound v2: tock on the ≠ strike, tick tick on the two counterexample rows (optional; keep at most 1 cue per 4 s), chime when the 2nd rectangle fills, reveal on the identity.
- [ ] Proof → safe zone → master → tmix → mux → gates.
- [ ] Layer 3 on the master: the cell counts 6 + 6 are visible; the morph never shows a ≤ 0; "≠" is legible at 360 px.
- [ ] Owner review. New path: `renders/p01_square_of_a_sum_v1_1080x1920_60fps.mp4`.

## 6. Proof-of-concept report (2026-10-31)

| Check | Result |
|---|---|
| Command | `manim -r 540,960 --fps 30 --disable_caching scene.py SquareOfSum` |
| Output | `poc_540x960.mp4`: 540×960, 30 fps, 33.0 s, silent; `poc_contact_sheet_1fps.png` |
| Safe zone | **PASS** (10 fps), after two fixes |
| Freeze | **none** ≥ 2.5 s, after fix |
| Decode errors | 0 |
| Drift | none |
| Issues found and fixed | (1) "missing: 12" sat in the bottom 25% (gate FAIL at 8.6–11.3 s): replaced by the YELLOW kicker "12 IS MISSING". (2) A 3.3 s static hold at 1.1 s: the gaps now pulse. (3) A kicker swap crossed the top safe edge at 8.5 s: added the `kicker()` clamp. (4) The myth was in INK for 1.2 s on frame 0: now RED from frame 0 and struck at 0.5 s. (5) Labels overflowed small pieces during the morph: they now scale. (6) The headline duplicated the caption identity: the headline is now "Plus two ab". (7) The square was moved down so the top labels clear the headline band. |
| Known weaknesses | The myth headline is fitted to width, so the spacing around "≠" is tight; set it at 88 in production. The identity row is fitted to the safe width (about 0.45 u tall); acceptable, above the 40 px minimum. |
| Not done | Narration, sound, master, captions. **Not production-ready.** |
