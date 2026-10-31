# P13: Up 20%, Down 20%: Why You Lose  (NUM-PCT-SUCCESSIVE)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S5 mistake → refutation |
| Alignment | CCSS 7.RP.A.3 (prerequisite; used in HS modelling) · GCSE R9, R16 (Foundation and Higher) · NCERT: none in Class 10 |
| Misconception evidence | Reversible percentage changes. General difficulty with percent is **B** (Parker & Leinhardt 1995 [MC-070]; Greek undergraduate study [MC-071]); the specific "reversible change" prevalence is **C** (`misconceptions.md` 7.4) |
| Estimated length | 32 s (76 words) |
| Experiment arms | E2: misconception arm (matched pair with P04) · E8: loop ending |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H5 misconception | A bar labelled 100 already growing; headline "+20%, then −20%". "Up twenty percent, then down twenty percent. Most people say you're back where you started. You're not." | 2-2-2-2-2-2-2 | **14** |
| 2 | H1 impossible claim | "Up 20%. Down 20%. You've lost money." | 2-2-2-2-1-2-2 | 13 |
| 3 | H4 quick bet | "Up 20%, down 20%: where do you land?" | 2-2-2-2-1-2-2 | 13 |

**Selected: hook 1.**

## Script

> Up twenty percent, then down twenty percent. Most people say you're back where you started. You're not.
> Start with a hundred. Up twenty percent: a hundred and twenty.
> Now down twenty percent. But that's twenty percent of the new, bigger amount: twenty-four.
> You land on ninety-six.
> As multipliers: one point two, times zero point eight, is zero point nine six. A four percent loss, in either order.
> Repeated percentages multiply. They don't add.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–5.4 | Visual question | A horizontal bar (BLUE) of length 100 with a start tick; headline | The bar grows to 120 from t = 0.2 | "Up twenty… You're not." | none |
| 5.4–9.0 | Experiment | Readout "120"; the 20% added piece (TEAL) | | "Start with a hundred… twenty." | none |
| 9.0–15.0 | Transformation | 20% *of 120* marked: a RED piece of length 24 (longer than the TEAL 20) | The RED piece is cut from the end | "Now down… twenty-four." | tock at the cut |
| 15.0–18.0 | Discovery | The bar ends at 96, short of the start tick by 4 (YELLOW gap) | Hold 0.8 s | "You land on ninety-six." | chime |
| 18.0–26.0 | Explanation | "1.2 × 0.8 = 0.96"; then "0.8 × 1.2 = 0.96" | The two orders run side by side | "As multipliers… either order." | none |
| 26.0–30.4 | Payoff | "Percent changes multiply" | | "Repeated percentages… don't add." | reveal |
| 30.4–32.0 | Loop | Back to the 100 bar | Match cut to frame 0 | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | An increase of p% followed by a decrease of p% (or the reverse) multiplies the start value by (1 + p/100)(1 − p/100) = 1 − (p/100)², which is less than 1 for every p ≠ 0. For p = 20: 0.96, a 4% loss. |
| 2 Proof | Each change multiplies by its multiplier; multiplication is commutative. Visual classification: **illustration** of one case, plus the general algebra on screen ("1 − p²" is in the pinned comment, not the Short). |
| 3 Visual correspondence | Bar lengths are exact: 100, 120, 24, 96. The RED piece is visibly longer than the TEAL piece (24 vs 20), which carries the explanation. |
| 4 Numeric | `verify_report.md` P13: the multipliers; the identity (exact grid proof); any p ≠ 0 loses; the reverse percentage 5/6. **PASS.** |
| 5 Edge cases | p = 0: no change. p = 100: down 100% to 0, consistent with 1 − 1 = 0. "In either order": verified. Money framing: "lost money" is avoided in the narration; the script says "a four percent loss". |
| 6 Critical review | "Most people say": this is an informal claim, not a measured prevalence (C). It is acceptable as a hook in the house style, but do not cite a percentage of people. Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** use multipliers for repeated changes (GCSE R16), and reverse percentages.
- **Pinned comment:** "A price rises 10%, then falls 10%. Overall change? (−1%.)"
- **Follow-up:** RAT-PCT-MULTIPLIER (compound interest as repeated multiplication).
