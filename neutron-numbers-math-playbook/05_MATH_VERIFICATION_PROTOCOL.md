# 05: Mathematical verification protocol

**Status:** in force from 2026-10-27, for every Neutron & Numbers video, Short or long.

**Rule:** a concept that is not marked PASS does not enter production. An unresolved mathematical error blocks approval, whatever the hook or retention score.

The per-video checklist is `verification/VERIFICATION_CHECKLIST.md`. Every concept's filled-in review lives in `verification/concept_reviews/<concept_id>.md`, or inside the pilot file for the first 15.

## Who verifies

Ideally three roles: the author, a verifier and a critical reviewer. When one person (or one AI session) does all three, the review record must say so. Separate passes are recorded as separate passes; they are not described as independent external verification. The owner, or a mathematically trained second reader, signs off before upload whenever possible.

## The six layers

### Layer 1: Statement accuracy
- Write the exact statement, with quantifiers ("for every point P on the circle except A and B…").
- List every assumption: the domain, the type of number (real, integer, complex), and what the figure must satisfy (convex, non-degenerate, Euclidean plane).
- Units: angles in degrees or radians, and say which. State lengths and areas in consistent units.
- Compare against a Tier-1 reference (a textbook, the awarding-body wording, or a standard reference) and record which one.
- **Fail signs:** a missing condition ("the angle in a semicircle is 90°" without saying where the vertex is), an "always" that has exceptions, a curriculum-specific convention stated as universal.

### Layer 2: Conceptual proof
- Give a legitimate proof, or name the standard proof with a reference. A visual proof counts only if every step is a valid geometric fact, and the picture is general rather than a lucky special case.
- Classify the video's visual as one of:
  - **proof**: the animation itself establishes the general claim;
  - **illustration**: it shows the claim for cases while the narration gives or names the proof;
  - **intuition**: it builds a feel, with an approximation or limiting argument shown informally.
- Use that word in the review, and never present an illustration as a proof.
- An empirical check ("we measured 20 positions") is not a proof. Narrate it as evidence, then give the reason.

### Layer 3: Visual correspondence
- The geometry is computed, not hand-placed. Points that should lie on a circle are generated from the circle's equation. Angles are computed from coordinates. Readouts display computed values.
- **Exactness labels:**
  - "=" only for exact equality;
  - "≈" for decimals, with a stated precision;
  - live readouts round consistently and say they are rounded.
- **No visual lie:**
  - angles that look 90° must be 90°;
  - "equal" lengths must be equal to the pixel;
  - a limit must not be shown as reached unless the claim is about the limit;
  - a degenerate configuration (a collapsed triangle, a point on an endpoint) must not appear while the claim is on screen.
- Scale and aspect: no non-uniform scaling on geometric figures. If a graph's axes use different scales, label them.
- Check every frame where a claim is on screen. Use proof contact sheets at 0.5 s steps, plus every transition.

### Layer 4: Numerical or symbolic validation
- Re-derive every number shown or spoken, with SymPy or by independent arithmetic. Save the script or the calculation in the review: `verification/concept_reviews/<id>_check.py` or inline.
- Random-instance checks for "always" claims: sample at least 1,000 random valid configurations and report the maximum error. This supplements Layer 2; it never replaces it.
- Check every displayed decimal against a high-precision value.

### Layer 5: Edge cases
For each item, write "applies (how handled)" or "n/a":
- zero; negative values; equality cases (when an inequality becomes =);
- degenerate shapes (collinear points, zero-area triangle, a point at an endpoint, coincident points);
- domain restrictions: division by zero, square roots of negatives, log of non-positives, tan at 90°;
- undefined expressions, boundaries and open versus closed intervals;
- special cases of a general formula (e.g. the isosceles case, the right-angle case);
- hidden geometric assumptions: convexity, orientation, "between", Euclidean versus spherical (cf. the 270° triangle Short);
- rounding: does a rounded readout ever contradict the claim (e.g. "89.9°")?

### Layer 6: Critical review (try to break it)
- Read the script as an intelligent, sceptical student. Where could they leave believing something false?
- Typical traps:
  - over-generalising from one picture;
  - "always" when it means "for this family";
  - the converse confused with the theorem;
  - correlation presented as cause in data stories;
  - a sign error in a "simplified" step;
  - an analogy carried past where it holds;
  - a probability argument that assumes independence or equal likelihood without saying so.
- Check the hook against the payoff: the payoff must prove what the hook claims, not a weaker statement.
- Check every spoken number against the screen and the captions.

## Output and status

Each review records:
1. The exact statement.
2. Prerequisites and assumptions.
3. The proof (or a reference), plus the visual's classification (proof / illustration / intuition).
4. The visual explanation and the frame checks done.
5. The edge-case table.
6. References.
7. The verification method (proof read, SymPy or numeric script, random-instance test, frame review).
8. Reviewer findings, numbered, each with its resolution.
9. **Status:**
   - **PASS**: all layers are clear. Production may proceed. The status is re-checked against the final narration and the final render.
   - **REVISE**: a fixable issue (wording, a missing condition, a visual inaccuracy). Re-review after the fix.
   - **FAIL**: the claim is false or misleading, or cannot be shown honestly in the format. Do not produce it; record why.

**PASS is checked twice:**
- at script stage, before animation;
- again on the final render, against the frames, the narration and the captions.

A script-stage PASS does not cover changes made later.

## Worked example: Thales' theorem (the standard to match)

| Item | Record |
|---|---|
| Statement | Let A and B be the ends of a diameter of a circle. For every point P on the circle with P ≠ A and P ≠ B, the angle APB = 90°. Converse: if the angle APB = 90°, then P lies on the circle with diameter AB. |
| Assumptions | Euclidean plane. A, B and P are distinct. P is not A or B: there the "angle" is undefined, because a side has zero length. |
| Proof | Let O be the centre, so OA = OB = OP. Triangles AOP and BOP are isosceles, so ∠OAP = ∠OPA = α and ∠OBP = ∠OPB = β. The angle sum of triangle APB gives 2α + 2β = 180°, so ∠APB = α + β = 90°. The converse follows from the circumcircle of a right triangle (its hypotenuse is a diameter). |
| Visual classification | Proof, if the animation shows the two isosceles triangles and the angle sum. An illustration, if it only sweeps P with a live 90° readout. |
| Visual checks | P is generated as O + r(cos θ, sin θ), with θ kept away from 0 and π by at least 3° while the readout shows. The readout is computed from vectors and shows "90°", never a rounded 89.9°. A and B are exactly diametrically opposite. |
| Numeric | 10,000 random θ in (0, π) ∪ (π, 2π): the maximum deviation of the angle APB from 90° is below 1e-9 rad (floating point). |
| Edge cases | P → A or B: the angle is undefined, so it is excluded and the animation stops short. P below the diameter: still 90°. A point inside or outside the circle: the angle is obtuse or acute. That is the natural rehook, and it must be stated correctly. |
| Critical review | Do not say "any triangle in a semicircle". Say "any point on the circle, with the diameter as one side". Do not imply that the converse is the same theorem. |
| Status | PASS for the statement above. |

## Tooling

- **SymPy and NumPy** are available in the studio environment. Scripts go in `verification/concept_reviews/`.
- **Frame checks:** use `tools/safe_zone_check.py` for composition, and contact sheets (the pilot render scripts) for the mathematics on screen.
- **Spoken numbers:** for the narration-versus-screen-versus-captions check, compare against `captions.srt`.
