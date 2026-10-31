# P02: Every Polygon Turns You Exactly Once  (GEO-ANG-POLYSUM) · one of the best 3

| Field | Value |
|---|---|
| Family | Geometry That Explains Itself |
| Structure | S1 impossible result (an invariant that sounds too strong) |
| Alignment | CCSS HSG-CO.C.10 (Geometry; triangle angle sum; the polygon extension is a common Geometry task) · GCSE G3 (Foundation and Higher) · NCERT: none in Class 10 (Class 8 prerequisite) |
| Misconception evidence | "The exterior sum depends on the number of sides": **C** (teacher experience; no research source in `misconceptions.md`) |
| Estimated length | 40 s (103 words) |
| Experiment arms | E1: reveal arm · E8: exam-line ending |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H2 instruction with stakes | An irregular convex pentagon with a walker arrow already moving along one edge. Kicker "ANY POLYGON", headline "One full turn". "Walk around any polygon, and you turn exactly once." | 2-2-2-2-2-2-2 | **14** |
| 2 | H1 impossible claim | "Every polygon hides the same 360°." | 2-2-1-2-1-2-2 | 12 |
| 3 | H3 rule, then exception | "Triangle: 180. Hexagon? Watch." | 1-1-2-2-1-2-2 | 11 |

**Selected: hook 1.** It is the Thales-type opening ("put this point anywhere"), which on record had the best subscriber conversion (OWN, n = 1). The walker is moving on frame 0.

## Script (exact narration)

> Walk around any polygon, and you turn exactly once.
> At each corner, you turn by the outside angle. This one. This one. Add them all up.
> Here's the trick: shrink the shape. The corners rush together, but every turn stays the same size.
> Squeeze it to a point, and the turns fit together into one full circle. Three-sixty degrees.
> Five sides, eight sides, it doesn't matter. For any convex polygon, the outside angles add to three-sixty.
> So a regular decagon? Three-sixty over ten: thirty-six degrees at every corner.
> Follow, and remember.

## Storyboard (frame-level plan in `best3/P02_polygon_turns/production_pack.md`)

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–3.0 | Visual question | Convex pentagon (BLUE), walker arrow (INK) on edge 1. Headline "One full turn" | The walker moves along edge 1 from t = 0 | "Walk around… exactly once." | none |
| 3.0–9.8 | Experiment | At each corner the extension of the edge is drawn dashed (MUTE) and the exterior wedge fills (each corner its own hue at 0.55 opacity, YELLOW outline) | The walker turns at each corner by the exterior angle; each wedge stays (residue) | "At each corner… Add them all up." | tock at the first turn only |
| 9.8–17.6 | Transformation | Pentagon plus 5 wedges | The pentagon scales about its centroid toward 0.02×; the wedges ride on their vertices and stay the same size | "Here's the trick… stays the same size." | none |
| 17.6–24.8 | Discovery | The 5 wedges meet at one point and tile a full disc; a YELLOW ring closes; readout "360°" | The ring sweeps closed; hold 0.8 s with a slow ring shimmer | "Squeeze it… Three-sixty degrees." | chime at the ring close |
| 24.8–32.0 | Explanation (generality) | Re-expand to a different convex octagon; the wedges re-form and shrink again to a full disc | One morph (pentagon → octagon), one shrink | "Five sides… add to three-sixty." | none |
| 32.0–38.6 | Payoff | Regular decagon; caption "360° ÷ 10 = 36°"; exam line "inside: 180° − 36° = 144°" | The decagon draws; one wedge labelled 36° | "So a regular decagon?… every corner." | reveal (once) |
| 38.6–40.2 | Sign-off | Hold, with the walker circling the decagon | | "Follow, and remember." | |

## Visual mechanics

- **The compression:** the theorem *is* the transformation. Scaling about a point preserves angles, so the wedges keep their size while the polygon vanishes.
- **Wedge geometry:** wedge i sits at vertex Vᵢ, between the extension of edge (Vᵢ₋₁Vᵢ) and edge (VᵢVᵢ₊₁). In the limit the wedges are translated copies around one point, ordered by edge direction. The directions of the edges of a convex polygon rotate monotonically, so the wedges tile exactly one full turn without overlap.
- **Generality:** a second, different polygon (n = 8) repeats the shrink (LS §9 rule 1).
- **Residue:** the wedges stay on screen from first turn to discovery (LS §15 rule 6).

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For every convex polygon, the exterior angles (one at each vertex, between a side and the extension of the previous side) sum to 360°. Corollary: the interior angles sum to (n − 2)·180°. References: GCSE G3 wording ("sum of the interior and exterior angles of polygons"); standard Geometry texts. |
| 2 Proof | (a) Total turning: walking once around a convex polygon, the heading rotates monotonically by one full turn. (b) Elementary: an interior angle plus an exterior angle = 180° at each vertex, and the interior sum is (n − 2)·180° by triangulating from one vertex, so the exterior sum = n·180 − (n − 2)·180 = 360. Visual classification: **illustration with a valid reason**. The shrink shows the wedges assembling; the reason narrated is "every turn stays the same size", and the monotone-direction fact is implicit. The full proof (b) goes in the pinned comment. |
| 3 Visual correspondence | Wedges are computed from vertex coordinates; the scale is uniform about the centroid; the wedge radius is constant in screen units (so they stay visible), with the angles exact. The readout "360°" is exact, not rounded. |
| 4 Numeric | `verify_report.md` P02: 1,000 random convex polygons (n = 3–12), max error 1.7e−13°; the shrink keeps every angle; the interior identity. **PASS.** |
| 5 Edge cases | **Non-convex:** a reflex corner turns the walker the *other* way. The signed total is still 360°, but the unsigned exterior angles total 475° for the test dart. So the script says "convex". **Self-crossing star:** 720°, excluded by "polygon" in its school meaning plus "convex". **Degenerate:** collinear vertices (a 0° turn) are not shown. **Regular decagon:** 36° exact. |
| 6 Critical review | The hook says "any polygon" before "convex" appears at about 30 s. Is that an overclaim? The walk statement ("you turn exactly once") **is** true for any simple polygon, counting left turns minus right turns, so the hook is honest. The narrower convex condition is attached to the *outside-angle sum* line, where it matters. Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** any polygon's angles without memorising a formula; the interior formula falls out.
- **Pinned comment:** "Each interior angle of a regular 12-gon? (Answer: 150°.)"
- **Follow-up:** GEO-ANG-TRISUM ("Why every triangle adds to 180°") as the special case, and a non-convex "the walker turns back" Short for GCSE Higher.
