# P11: 99% Accurate, and Most Positives Are Wrong  (PRB-CONDITIONAL)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S3 prediction → transformation (natural-frequency grid) |
| Alignment | CCSS HSS-CP.A.3, A.5, B.6 · GCSE P9 (Higher only) · NCERT: none |
| Misconception evidence | Confusing P(A\|B) with P(B\|A): **A** (Falk 1986 [MC-055]; `misconceptions.md` 6.4) |
| Estimated length | 44 s (105 words) |
| Title change | The backlog title "A 99% Accurate Test Can Be Wrong Most of the Time" **failed layer 1**. The test is right for 99% of people. What is wrong most of the time is a *positive* result. Renamed. |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H4 quick bet | A grid of people icons; caption "1 in 1,000 have it · test 99% accurate · you test +"; chips "99% / 50% / 9%". "A disease affects one person in a thousand. A test is ninety-nine percent accurate. You test positive. What's the chance you're sick?" | 1-2-2-2-2-1-1 | **11** |
| 2 | H1 impossible claim | "You test positive. You're probably still healthy." | 2-2-1-1-1-1-2 | 10 |
| 3 | H5 misconception | "Most people say 99%. It's about 9%." | 1-2-1-2-1-1-2 | 10 |

**Selected: hook 1.**
- All three hooks score low on tension and readability: the setup needs numbers.
- Hook 1 is the only one with full honesty (the rarity is stated), so it is selected.
- **Risk flag:** the opening line is about 20 words. This is the pilot most at risk of pattern A in `08`. Re-cut option: frame 0 shows the chips, and the narration starts at "You test positive."

## Script

> A disease affects one person in a thousand. A test is ninety-nine percent accurate. You test positive. What's the chance you're sick?
> Picture a hundred thousand people. One hundred are sick. The test catches ninety-nine of them.
> Ninety-nine thousand nine hundred are healthy. But one percent of them test positive too. That's almost a thousand people.
> So all the positives: ninety-nine sick people, and nine hundred ninety-nine healthy ones.
> Your chance of being sick: ninety-nine out of ten ninety-eight. About nine percent.
> When a condition is rare, most positive results are false alarms. Always ask: how many healthy people test positive too?
> Follow, and remember.

Spoken numbers: "nine hundred ninety-nine" and "ten ninety-eight" are US forms; UK speakers say "nine hundred and ninety-nine". The on-screen numerals (999, 1,098) carry the meaning in both varieties. Accept the voice's US reading (`04` §4).

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–7.2 | Visual question | Icon grid (MUTE); the three facts; chips | The facts appear on their words | "A disease affects… sick?" | tick, tick |
| 7.2–13.6 | Experiment | The grid becomes a proportional area: "100,000"; a thin strip "100 sick" (RED); inside it "99 +" (YELLOW) | The strip zooms (labelled, with a scale note) | "Picture a hundred thousand… ninety-nine of them." | none |
| 13.6–22.0 | Transformation | The healthy block "99,900"; a 1% sliver "999 +" (YELLOW) | The sliver lights up | "Ninety-nine thousand… a thousand people." | tock |
| 22.0–27.6 | Discovery | All positives gathered into one bar: 99 (sick) + 999 (healthy) | The two YELLOW pieces slide together | "So all the positives… healthy ones." | chime |
| 27.6–34.4 | Explanation | "99 / 1,098 ≈ 9%" | | "Your chance… nine percent." | reveal |
| 34.4–42.4 | Payoff | "Rare condition: most positives are false" | | "When a condition is rare… positive too?" | none |
| 42.4–44.0 | Sign-off | Hold | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | With prevalence 1/1,000, sensitivity 99% and specificity 99%: P(sick \| positive) = 99/1,098 ≈ 9.0%. "99% accurate" is defined on screen as 99% of sick people test positive and 99% of healthy people test negative. |
| 2 Proof | Bayes' theorem, or natural frequencies on 100,000 people (both computed). Visual classification: **proof** by exact counting. |
| 3 Visual correspondence | Area pieces are proportional, except where the 100-person strip is magnified. The magnification is labelled ("zoomed ×50"), so there is no visual lie. Percentages are rounded and marked ≈. |
| 4 Numeric | `verify_report.md` P11: natural frequencies; 99/1,098 exactly; the Bayes formula; a Monte Carlo of 1,000,000 people; the edge case at 1% prevalence (50%); overall accuracy is 99%. **PASS.** |
| 5 Edge cases | The answer depends heavily on prevalence (at 1% it is 50%), so the Short states 1 in 1,000 first and the payoff names "rare". There is no medical advice beyond the arithmetic. |
| 6 Critical review | The original title overclaimed (caught by verification). The new title, "Most Positives Are Wrong", is true *for this setting*. The description must say "for a rare condition". Pass, with the condition in the description. |
| **Verdict** | **PASS (script stage)**, with the title change. |

## Payoff and follow-up

- **Payoff:** solve two-way-table conditional probability (GCSE Higher P9; CCSS S-CP.A.4–5) and avoid the test-result fallacy.
- **Pinned comment:** "Same test, but 1 in 100 are sick. Chance you're sick if positive? (50%.)"
- **Follow-up:** PRB-TREE ("Why tree diagrams multiply"), drawn on the same numbers.
