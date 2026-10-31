# P08: When the Average Misleads  (STA-MEDIAN-OUTLIER)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S6 real world → model |
| Alignment | CCSS HSS-ID.A.3 (Algebra I) · GCSE S4 · NCERT 13.4 (retained, grouped data) |
| Misconception evidence | The mean as computation only: **A** (Mokros & Russell 1995 [MC-059]; Pollatsek et al. 1981 [MC-060]). Mean vs median with skewed data: **C** (`misconceptions.md` 6.6) |
| Estimated length | 37 s (97 words) |
| Title change | The backlog's "Why the Average Salary Lies" was changed: "lies" overclaims (honesty 1 in the rubric) |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H7 real question | Seven salary blocks on a beam, one very far right; headline "Average: 83k". "The average pay here is eighty-three thousand. Six of these seven people earn under forty." | 2-2-2-2-2-1-2 | **13** |
| 2 | H5 misconception | "The average salary lies." | 1-2-2-1-1-1-2 | 10 |
| 3 | H4 quick bet | "Mean or median: which tells the truth?" | 1-1-2-2-1-2-2 | 11 |

**Selected: hook 1.** The numbers are on frame 0 and the contradiction is immediate. Units are "k" (thousands), with no currency, so the Short is neutral between US and UK.

## Script

> The average pay here is eighty-three thousand. Six of these seven people earn under forty.
> Put the salaries on a beam. The mean is the point where it balances.
> At first, everyone earns between twenty-five and thirty-nine thousand. The beam balances at thirty-two.
> Now the top salary jumps to nearly four hundred. The balance point chases it, all the way to eighty-three.
> The median, the middle person, doesn't move. Still thirty-two.
> One extreme value drags the mean, but not the median. When there's an outlier, the median tells you more about a typical person.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–4.6 | Visual question | A number line 0–400 k (compressed, labelled); blocks at 25, 28, 30, 32, 34, 36, 396; mean marker "83" (YELLOW triangle fulcrum) | The fulcrum is already sliding into place at t = 0 | "The average pay… under forty." | none |
| 4.6–9.0 | Model | The beam (INK) resting on the fulcrum | The beam tilts and settles | "Put the salaries… balances." | none |
| 9.0–15.4 | Experiment (before) | Rewind: the 7th block back at 39; axis 0–50 k; fulcrum at 32; median marker (TEAL bar) on the 4th block, 32 | The axis zooms in | "At first… thirty-two." | tock as it balances |
| 15.4–22.6 | Transformation | Block 7 slides out to 396; the axis zooms out to keep it visible; the fulcrum follows to 83 | The beam stays level (the fulcrum is computed as the mean each frame) | "Now the top salary… eighty-three." | none |
| 22.6–27.0 | Discovery | The median bar stays on 32; highlight | Hold 0.8 s; the median bar pulses | "The median… thirty-two." | chime |
| 27.0–35.4 | Explanation and payoff | Caption: "mean 83 · median 32"; "outlier: the median is more typical" | | "One extreme value… typical person." | reveal |
| 35.4–37.0 | Sign-off | Hold | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For the data set {25, 28, 30, 32, 34, 36, 396} (thousands): mean = 83, median = 32. With 39 in place of 396: mean = median = 32. The mean is the balance point: the deviations sum to zero. In general, the median is resistant to extreme values and the mean is not. |
| 2 Proof | Direct computation. The balance property: Σ(xᵢ − x̄) = Σxᵢ − n·x̄ = 0, which is the equilibrium condition of equal unit weights on a weightless beam. Visual classification: **illustration** of a computed fact, with an exact model (the beam). |
| 3 Visual correspondence | The fulcrum is computed every frame as the mean of the block positions. The axis rescale is labelled at every zoom state, so the distances are not misleading. Check on the render that the axis labels never disappear during the zoom. |
| 4 Numeric | `verify_report.md` P08: before and after values; 6 of 7 below half the new mean; deviations sum to 0; 1,000 random sets. **PASS.** |
| 5 Edge cases | "Under forty": the six values 25–36 are all under 40, true. "Nearly four hundred": 396, true. "More typical" is a judgement, worded as "tells you more about a typical person" rather than "the correct average". An even-sized data set is not shown. |
| 6 Critical review | Does the Short imply the mean is wrong? No: it says the mean is dragged, and it names when the median is better. Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** choose the right average; read news "average" figures critically.
- **Pinned comment:** "Which average for house prices in a street with one mansion? (Median.)"
- **Follow-up:** STA-MEAN-BALANCE ("The mean is where data balances") and STA-BOXPLOT.
