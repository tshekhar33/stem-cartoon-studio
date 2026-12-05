# Packaging: Walk a Circle in This City and π Comes Out as 4 (film 1, draft)

Drafted on 5 Dec 2026, before the recording. The description, chapters and cards are written once the film is cut and
timed; this sheet holds the title, the thumbnails and the reasons for them.

## Title

**Walk a Circle in This City and π Comes Out as 4** (47 characters, vidIQ 88, `title_lint` PASS).

## The search we are entering ("pi = 4", vidIQ, 5 Dec 2026)

| Video | Views | Its frame |
|---|---|---|
| Sabine Hossenfelder, "π=4" (Short, 2024) | 1.6M | "π = 4" above her face, framed by a circle inside a staircase |
| Behind The Numbers, "This drawing proves pi equals 4… so where's the trick?" (Short, 24 Nov) | 250K | "π = 4 ?" in red over a round circle |
| Red The Math, "I Proved Pi = 4" (Short, 13 Nov) | 160K | "or is it?" |
| bprp, "The famous pi=4 'proof'" (2025) | 46K | a staircase round a circle, "π=4", a puzzled face, "?" |

The topic is live (two of these are under a month old, with vidIQ outlier scores of 3.8 and 4.9), and every one
of them frames π = 4 as a trick with a question mark. This film says the opposite: in a city where distance is
counted in blocks, π = 4 is true. The thumbnails carry that difference: no staircase, no round circle, no question
mark.

## Thumbnails (Test & Compare; A as the default)

| Variant | File (1280×720, in `renders/pi_city_v1/covers/`) | Idea |
|---|---|---|
| A, diamond city | `cover_A_diamond_city_1280x720.jpg` | the hub's city with its diamond "circle", Pip walking a street, "π = 4" and a green tick: the one result that says "true" where the others say "?" |
| B, three circles | `cover_B_three_circles_1280x720.jpg` | three rules, three circles: the diamond (π 4.00000), the round one (π 3.14159), the triangle-street hexagon (π 3.00000). The film's payoff as a question |
| C, Pip + counter | `cover_C_pip_counter_1280x720.jpg` | Pip, big and surprised, points at the series counter reading π 4.00000 above the city |

- All three pass `title_lint` with no shared words, a load of 1 to 2, and read at 160 px (`legibility_160px.png`).
- Series mark: the small map top right, geometry lit, a sixth of a turn on from the hub's.
- Rebuild: `.venv/bin/python projects/pi_city/covers_city.py`.

**Rule for the build.** Each thumbnail's picture must be on screen in the first seconds of the film:
- the city, the diamond and Pip walking (A), and the counter at 4.00000 (C), in the cold open;
- the three circles side by side (B) when Gołąb's range lands (r6–r7).

Duration on the mock-ups is the planned 3:30. Update `DURATION` in `covers_city.py` once the film is cut.
