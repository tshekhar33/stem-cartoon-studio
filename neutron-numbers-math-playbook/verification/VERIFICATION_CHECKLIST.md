# Verification checklist (copy into `verification/concept_reviews/<concept_id>.md`)

**Concept ID:**
**Working title:**
**Script version / render version checked:**
**Reviewer(s) and passes:** (say plainly if one person did every pass)

## 1. Statement
- [ ] Exact statement, with quantifiers:
- [ ] Assumptions (domain, number type, figure conditions, units):
- [ ] Tier-1 reference:

## 2. Proof
- [ ] Proof, or a named standard proof with a reference:
- [ ] The visual is: ☐ proof ☐ illustration ☐ intuition. The narration uses matching language.
- [ ] Any empirical check is narrated as evidence, not proof.

## 3. Visual correspondence (on the proof render, then on the final render)
- [ ] Geometry computed, not hand-placed. Constrained points are generated from their constraint.
- [ ] "=" only for exact equalities; "≈" with stated precision; rounding never contradicts the claim.
- [ ] No degenerate configuration while a claim is on screen.
- [ ] Uniform scaling on figures; different axis scales are labelled.
- [ ] Contact sheet at 0.5 s steps reviewed, plus every transition.

## 4. Numeric / symbolic
- [ ] Every shown or spoken number re-derived (script or working attached):
- [ ] Random-instance test for "always" claims (N ≥ 1,000; max error):

## 5. Edge cases (write "applies: how handled" or "n/a")
| Case | Note |
|---|---|
| Zero | |
| Negatives | |
| Equality case | |
| Degenerate shape | |
| Domain restriction / undefined | |
| Boundary / endpoints | |
| Special cases | |
| Hidden assumptions (convexity, Euclidean, between…) | |
| Rounding | |

## 6. Critical review
- [ ] Hook claim = what the payoff proves (not a weaker statement).
- [ ] Converse vs theorem kept apart.
- [ ] No over-generalisation from one picture.
- [ ] Analogies stop where they stop holding.
- [ ] Spoken numbers = screen = captions.
- Findings (numbered, each with its resolution):

## Status
☐ PASS ☐ REVISE ☐ FAIL. Date: Reason:
