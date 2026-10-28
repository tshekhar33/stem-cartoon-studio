# Own-channel evidence (Neutron & Numbers), reviewed 2026-10-27

This is a read-only review of the repository's postmortems, playbooks, scripts and renders, plus the owner's reports in session. It is the only first-party performance evidence available. No YouTube Studio export, retention curves or audience geography are in the repository.

## 1. Studio numbers on record

The owner reported these from YouTube Studio; they are copied from each project's `POSTMORTEM.md`.

| Short (repo project) | Day | Views | Stayed to watch | Avg viewed | Subs / 1K engaged | Hook type |
|---|---|---|---|---|---|---|
| Thales "Always 90°" (`thales_always_90_short`, 54.5 s) | 3 | 37.7K | 58% | ≈83% | 9.5 | Instruction first ("Put this point anywhere…"); claim at ~2.5 s |
| | 5 | 78.4K | 54% | ≈83% | 9.7 | |
| | 9 | 120K | 51% | ≈83% | 9.3 | |
| Triangle "three right angles" (`triangle_270_short`, 51.9 s) | 1 | 13.3K | 64.5% | ≈81% | 4.2 | Impossible claim against the 180° rule |
| | 5 | 41.9K | 62.2% | ≈83% | 4.9 | |
| Inscribed angle v2 (`inscribed_angle_short`, 50.5 s) | 3 | 25.4K | 51% | ≈87% | 7.0 | "Look different → identical" |

Other owner statements (session, 2026-10-21):
- The first Short reached about 127K views. It is Thales: 120K at day 9.
- No later Short passed 10K except the second one.
- Almost every Short stayed below 60% stayed-to-watch, most below 55%.
- The owner called the Euclid series a fail on stayed-to-watch.
- On 2026-10-24 the owner also said the Euclid geometry series "gained me significant subs".

Channel-level figures (CHANNEL_GROWTH_PLAYBOOK.md; Studio lifetime data read on 2026-10-03):
- Long videos bring 13% of views but 37% of net subscribers: 12.8 subscribers per 1,000 views, against 3.4 for Shorts.
- Median lifetime Shorts views by lane: complex numbers 21.5K, calculus 18.5K, geometry and trig 13.5K, algebra 6.3K, physics 3.8K, exam tricks 1.6K.
- Own outliers: i^i 161K, derivative 112K, x³ cube 100K, log 59K, 0/0 54K, n! vs nⁿ 54K, uv rectangle 47K.

## 2. What the evidence supports (and how strongly)

| Finding | Evidence | Strength |
|---|---|---|
| Losses happen in the first 1–2 s, not in the body | Average viewed is 81–87% on all three measured Shorts, while stayed-to-watch is 51–64.5% | Moderate. Consistent across n = 3, but no retention curves were exported |
| An impossible claim against a known rule beat the other openings | The triangle held 62–64.5%; Thales and the inscribed angle held 51–58% | Weak. n = 1 per hook type, with different topics, ages and lengths |
| Named school rules convert to subscribers better than curiosity topics | Thales 9.3, inscribed angle 7.0, triangle (sphere curiosity) 4.9 per 1K engaged | Weak to moderate. n = 3, and Thales also had the widest reach |
| Stayed-to-watch falls as reach widens | Thales: 58% → 54% → 51% from day 3 to day 9 | One video. This is consistent with wider, colder audiences |
| A loop ending did not raise average viewed above 100% | Triangle | Weak (n = 1) |

## 3. What the evidence does not support

These claims are not supported by the data on record:
- **Any causal claim about colours, fonts or Delta.** The 2026-10-21 move to the midnight palette and Lexend was the owner's judgement ("looks AI-made"). It has not been measured yet.
- **Any claim about US/UK viewers.** The repository has no audience-geography data. Earlier work targeted Indian students (NCERT and CBSE wording, "lakh" in the owner's reports). The new primary audience (US/UK) is therefore a change of target with no baseline. Measure geography before and after.
- **Retention-curve shape.** No curves were exported, so the "middle drop" and "late drop" diagnoses cannot be checked.
- **Sound.** On 2026-10-24 the owner judged the old mix too hectic and loud. It was replaced (`SHORTS_PLAYBOOK_V2.md` §7). There is no data on the effect of either mix.

## 4. Inventory of prior Shorts (reference, not templates)

| Project | Topic | Opening (as built) | Status |
|---|---|---|---|
| `thales_always_90_short` | Thales | Instruction, then claim | Published; best subscriber converter |
| `triangle_270_short` | Sphere triangle 270° | "3 right angles?" contradiction | Published; best stayed-to-watch |
| `inscribed_angle_short` | Inscribed angle | "Look different → identical" | Published; weakest hook |
| `bpt_other_thales_short` | Basic proportionality theorem | v2 after owner rejection | Built |
| `same_area_parallelogram_short` | Same base, same parallels | "Same area?" | Built |
| `varignon_parallelogram_short` | Varignon | "Messy shape → perfect" | Built |
| `viviani_same_total_short` | Viviani | "Same total" | Built, upload on hold |
| `thales_converse_circle_short` | Thales converse | "Two straight edges drew a circle" | Built |
| `point_nine_repeating_short` | 0.999… = 1 | Delta cartoon, 67.6 s | Built |
| `sin_to_cos_short` | d/dx sin = cos | v3 (v1 rejected) | Built, awaiting upload |
| `omega_sum_short` | 1 + ω + ω² = 0 | v2 sound | Built, awaiting upload |
| `geometry_rules_long` | 7 geometry rules (16:9 long) | Long video | Built (v2) |

## 5. Gaps that block a firm diagnosis (to collect next)

1. **Per-Short retention curves** (Studio, "Audience retention"), for at least the three measured Shorts and every new one.
2. **"Shown in feed", "Viewed vs swiped away" and traffic sources** per Short. Shorts feed and browse/search behave differently.
3. **Audience geography and age**, channel-wide and per Short, for a baseline before the US/UK pivot.
4. **The day-28 numbers** for the Euclid Shorts that were uploaded later (BPT, same-area, Varignon, converse), to widen the sample beyond n = 3.
5. **The first frames of the owner's older Shorts** that held up to 95% stayed-to-watch. The owner first requested them on 2026-10-11; they are still requested.
