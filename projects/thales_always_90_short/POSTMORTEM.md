# Postmortem: Thales "Always 90°" (published v2, af_heart, 54.5 s)

## YouTube Studio (reported by the channel owner, 2026-10-11)

| Metric | Value | Reading |
|---|---|---|
| Views | 37.7K | |
| Engaged views | 19.6K (52%) | Half of impressions were never hooked |
| Stayed to watch (vs swiped away) | **58%** | The channel's best Shorts reach 95%. **Hook problem** |
| Average view duration | 45 s of 54.5 s (≈83%) | Body and proof retain very well |
| Subscribers | 187 (5.0 per 1,000 views; 9.5 per 1,000 engaged) | Above the playbook target of ≥3 |

## Diagnosis (hypotheses, not proven)

1. Frame 0 reads as textbook: a thin circle, small A/B labels, and `∠P = 90°` notation.
2. The first spoken words are an instruction ("Put this point anywhere…"). The tension ("always ninety") only arrives at ~2.5 s.
3. The diagram is small and low-contrast at phone size.
4. There is no loop ending.

## Action

The hook rules were added to `RETENTION_PLAYBOOK.md` and first applied in `projects/inscribed_angle_short`. Compare stayed-to-watch for:

- the triangle Short (a contradiction hook)
- the inscribed angle Short (a plain-words claim at frame 0)

## Update 2026-10-13 (day 5, uploaded 2026-10-08)

| Metric | Value |
|---|---|
| Views | 78.4K |
| Engaged | 38.8K (49.5%) |
| Stayed to watch | 54% (58% at day 3; it drifts down as reach widens) |
| Average view duration | 45 s of 54.5 s (≈83%) |
| Subscribers | 376 (4.8 per 1,000 views; 9.7 per 1,000 engaged) |

## Update 2026-10-17 (day 9)

| Metric | Value |
|---|---|
| Views | 120K (1.2 lakh) |
| Engaged | 55.8K (46.5%) |
| Stayed to watch | 51% (58% → 54% → 51% as reach widens) |
| Average view duration | 45 s of 54.5 s (≈83%), unchanged |
| Subscribers | 517 (4.3 per 1,000 views; 9.3 per 1,000 engaged) |
| Since 2026-10-13 | +41.6K views, +141 subscribers (3.4 per 1,000 views; 8.3 per 1,000 engaged) |

- Thales brought 74% of the subscribers from the three measured Shorts (517 of 698).
- It passed 100K views, so the series-plan gate fires: make a same-object follow-up now.
