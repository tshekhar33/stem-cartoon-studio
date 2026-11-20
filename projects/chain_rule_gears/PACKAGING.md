# Packaging: The Chain Rule Is Way Weirder Than You Think

Drafted 20 Nov 2026 from the owner's Studio chain (package 3 title and cover; hook version 2; Studio's script word for
word). **Nothing is published.** The owner decides. The film is built (3:14); see `FINAL-QA-REPORT.md`.

**Title (44 characters):** The Chain Rule Is Way Weirder Than You Think (`title_lint.py`: PASS with both covers)

It reuses the wording of the channel's 4.17 % click-through package ("way weirder than you think") and is not a
"Why…" title (those averaged under 2 %).

## Covers (`covers.py`, `renders/chain_rule_gears_v1/covers/`)

| Cover | What it shows | Lint |
|---|---|---|
| A (package 3, chosen) | `THEY MULTIPLY?!`; three cyan gears of 60, 30 and 6 teeth, ×2 and ×5 on the meshes, the final gear ringed in orange with ×10 | PASS |
| B (package 2 design) | `IT'S JUST GEARS`; dy/dx = dy/du · du/dx set large, the two du terms looped in green and joined, ×5 under dy/du and ×2 under du/dx, faint amber gears behind | PASS |

Both are drawn from `gears.py`, so 2 × 5 = 10 is the train's real ratio. Run A against B in Test & Compare under the one
title. Both read at 160 px (`legibility_160px.png`); `feed_check_light.png` shows them in a light feed with the title.

## Chapters (measured from the recording, after the payoff silences)

```
0:00 They multiply
0:23 The linear illusion
1:06 The variable gearbox
1:56 Why rates multiply
2:42 When space bends
```

**Pinned comment (draft):** "Quick check: a 40-tooth gear drives a 10-tooth gear, which drives a 30-tooth gear. One turn
of the first: how many turns of the last? (Hint: the middle one cancels.)" (Answer: 4/3, since 40/10 x 10/30 = 40/30.)

**End screen:** left slot, best for viewer ("Neutron & Numbers"); right slot, "Watch next": the owner's choice. The close
pitches curved space; "Why Derivatives Are Actually Stretch Factors" (the prequel) fits too.

## Still to do

- The queried lines were recorded as Studio wrote them (`research/STUDIO-AI-REVIEW.md`); the screen shows the true
  relations. The owner names the next video for the right end-screen slot.
- Before upload: run prompt 5 of `CHANNEL_GROWTH_PLAYBOOK.md` section 9 with the chapters above for the description,
  hashtags, tags and pinned comment; Claude checks it against the film.
