# Packaging: title and thumbnail

For `riemann_master_v1_1080p.mp4` (5:09). Every word and mark below is something the film says or
shows.

## Title

**Use:** What AI Actually Proved About the Riemann Hypothesis (52 characters)

- The film's own turn: "Now the part most headlines skip" (3:39) and "I thought it was solved. It
  isn't." (4:39). "Actually" promises that correction, and the film pays it off.
- AI is named in the narration at 0:26 ("this month, an AI narrowed down where that pattern can
  hide") and again in the promise at 0:33, so the click is answered early.
- Leads with the searched phrase "Riemann Hypothesis". Does not say "solved". Shares no words with
  the thumbnail text.

Alternatives for a title test:

- AI Proved Part of the Riemann Hypothesis: What It Means (55): the approved plan's title.
- The Riemann Hypothesis: What AI Proved, and What It Didn't (58): pairs with thumbnail A's ✓ and ?.

## Thumbnail (three variants for Test & Compare)

| File | What it shows | Text |
|---|---|---|
| `riemann_thumb_A_v1.png` (recommended first) | the film's final strip: walls pushed in to 1/8 and 7/8, every zero on the ½ line, the gap between them | 7/8 ✓ (the Lean-checked wall), 1/2 ? (not proved) |
| `riemann_thumb_B_v1.png` | the same strip with the gap's question mark | SOLVED struck out (echoing the struck "AI solves the Riemann hypothesis!" headline at 4:41), 7/8 ✓ |
| `riemann_thumb_C_v1.png` | the strip alone, larger | none |

- 1280×720 PNG, each under 0.2 MB, drawn from the film's colours: red for ruled out, teal for the ½
  line, purple for the open gap, green for checked.
- The strip is darkened from the film's mint so it holds at feed size.
- Checked at 320 px and 160 px on light and dark feeds: `riemann_thumbs_feed_check_v1.png`.
- B shows the word SOLVED only struck out, as the film strikes its fake headline at 4:41. Skip it if
  you want no "solved" anywhere in the packaging.

Rebuild: see the docstring in `thumbnails.py`.
