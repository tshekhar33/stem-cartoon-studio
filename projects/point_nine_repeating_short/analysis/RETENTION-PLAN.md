# Retention plan — 0.999… = 1 (Short, ~67 s)

## Topic choice and the trend check

- **Planned method:** use `yt-dlp` to scan trending and recent math Shorts. **Blocked.** The
  session's network policy returns HTTP 403 for `www.youtube.com`, as well as
  `trends.google.com`, `reddit.com` and `wikipedia.org`. No YouTube metadata was fetched.
- **Fallback evidence (web search, 5 Oct 2026):** 0.999… = 1 is a live 2026 talking point:
  - La Brújula Verde, March 2026: "How can 0.999… equal 1?"
  - A Scientific American piece on the debate, republished in March 2026.
  - It is a perennial viral argument on Shorts and TikTok.
  The other trending item was the "8 ÷ 2(2+2)" order-of-operations fight. It was rejected
  because it is a notation argument, not a "why", and algebra is the channel's
  6.3k-median lane.
- **Topic gate (`CHANNEL_GROWTH_PLAYBOOK.md` §2), 5/5:**
  - Students already use repeating decimals.
  - The "why" is a constant real question.
  - One motion (zoom into the gap) carries the answer.
  - Small channels regularly get outliers on it.
  - The contradiction fits in three tokens: `0.999… = 1`.
- **Lane:** calculus & analysis. Limits and completeness are the hidden mechanism. That
  lane has the second-best Shorts median (18.5k). The CTA ramps into the channel's
  derivative outlier (112k).

## Opening contract

| Time | Open question | Visible object / quantity | Action | Evidence delivered | Setup cost |
|---|---|---|---|---|---|
| 0.0–3.7 | Does 0.999… reach 1? | Coral decimal stream racing a teal **1**; coral point sliding toward 1 on the road | Nines append every ~0.3 s with ticks; "=" stamps at "exactly" | Claim stated with the object on frame 0 (voice + visual hook) | 2 objects |
| 3.9–5.9 | Is it only "approximately"? | Headline `0.999… = 1` | `≈` appears and is struck out; `=` returns with yellow underline | Not ≈, but = | 0 new |
| 6.3–10.9 | Why believe a stranger? | Delta's thought bubble `0.999… < 1` | Bet shown, Delta confesses ("I did too"); lens enters | Contrast + proof tease ("one zoom") | 1 character, 1 lens |
| 11.4–15.4 | What would make them different? | Yellow measured gap between coral and teal points | Point returns to 0.9; gap bracket and "gap" label | Premise: different ⇒ a gap | 1 bracket |
| 15.7–23.2 | How big is the gap? | Ledger `1 − 0.9 = 0.1`, `1 − 0.99 = 0.01`, … | Each nine: point jumps 10× closer, then a ×10 zoom re-opens the gap | **First checkable micro-payoff at ~17 s**: subtraction you can verify | 1 ledger |
| 23.5–29.8 | What if the nines never stop? | Zoom counter ×10⁴ → ×10¹⁰, row `1 − 0.999… < 10⁻¹⁰⁰` | Zoom runs on; gap beaten by every named number; point merges; zoom back to ×1 | Gap = 0 (0.9 s silent hold on the merged point) | 0 new |

The invariant across every handoff is the **gap below 1**. It is drawn as the bracket,
written as the ledger value, and set by the zoom factor. All three come from the same
number, 10⁻ⁿ.

## Rehooks

- **R1, 30.7 s:** "Still think there's room in there? Try to squeeze a number in." It keeps
  the same object and changes the test from measuring to squeezing (same object, harder
  test).
- **R2, 44.3 s:** "And you can check this in three seconds." It promises a calculator-level
  check, then delivers the ⅓ tiling on the same road.

## Payoff budget

- **Body 2:** the first digit is forced, then the second, then the third, then the rest.
  The result rewrites x as 0.999…, and the "<" is struck out. Each step gets its own
  digit roll and lock.
- **Body 3:**
  - ⅓ = 0.333… is shown with a ⅓ segment on the road.
  - "× 3 both sides" is shown by tiling three segments.
  - 3 × ⅓ = 1 lands on the teal point.
  - 3 × 0.333… = 0.999… gets a 0.9 s hold.
- **Close:** a ghost point creeps (it never arrives), then disappears. Two names label one
  point. ℝ marks the honest limit.

## Narration gate

- First-person line: "I did too."
- Honest limit: "in the real numbers".
- No phrases from the banned list.
- 0.9 s silences sit after the three key visual changes (24–30 s, 43 s, 56 s).
- The ending lands on the next question (the derivative), not a recap.

## Unverified

These are retention hypotheses, not measured outcomes. After publishing, record the
following from YouTube Studio in `POSTMORTEM.md`:

- Viewed vs swiped-away.
- Average percentage viewed.
- The first big dip in the retention curve.
