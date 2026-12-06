# Packaging: Walk a Circle in This City and π Comes Out as 4 (film 1)

The upload sheet for the built film (3:30). The title and thumbnails were drafted on 5 Dec 2026 before the recording;
the description, chapters and cards below use the measured times of the cut.

## Title

**In This City, Pi Equals 4 (And It's Not a Trick)** (48 characters, vidIQ 93). This is the recommended title, set
on 6 Dec 2026 after the owner's 28-day Studio read (`CHANNEL_GROWTH_PLAYBOOK.md` section 11):
- It uses the phrase the neighbouring videos use ("pi equals 4"), so YouTube can place it beside them in Suggested,
  where our CTR is 0.92 %.
- Its claim, "not a trick", is the one thumbnail A's green tick makes.
- It is the channel's own "(And It's Not a Trick)" form from 1/2 = 3.

| Title | vidIQ |
|---|---|
| In This City, Pi Equals 4 (And It's Not a Trick) | 93 (recommended) |
| Walk a Circle in This City and π Comes Out as 4 | 88 (the A/B alternative: the film's own first line) |
| Why Pi Equals 4 in This City (And Breaks Geometry) | 87 (Studio's suggestion) |
| The Simple Grid That Breaks the Rules of Pi | 84 (Studio's suggestion) |

The film itself says nothing that depends on the title. The hub's end screen and film 2's script still call it "the
city where π = 4".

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

**Each thumbnail is in the first seconds of the film** (as built):
- A, the city with the diamond and Pip walking it: 0:00–0:05.
- C, the counter at 4.00000: from 0:09.
- B, the three circles with their counters: 0:19–0:27, the promise.

## Description (paste as is)

```
In a city where you can only walk the streets, a circle comes out as a diamond and π comes out as exactly 4. It's not the staircase trick: we changed the rule for distance, and π changed with it.

Change the rule again and π changes again. A king on a chessboard gets 4. A city with streets in three directions gets exactly 3. Slide smoothly between the rules and π falls to 3.14159 at straight lines, then climbs back to 4. In 1932 Stanisław Gołąb proved that every rule like these gives a π between 3 and 4, and ours is the only one that's the same in every direction.

0:00 Pip walks a circle and π comes out as 4
0:31 A circle is a rule (and so is distance)
1:21 Every rule, its own π: a king, the slide, triangle streets, Gołąb
2:25 The only round one
3:04 Can you write π down?

The whole series, one branch of maths per film: [playlist link]
All of Math Explained in 8 Minutes With One Number: [link]

What would π be in your city? Tell me in the comments.

#mathematics #pi #geometry
```

## The rest of the upload

- **Tags:** pi equals 4, pi = 4, taxicab geometry, what is pi, why is pi 3.14, pi is 4, chessboard distance, metric
  geometry, unit circle, golab theorem, map of maths, visual math, neutron and numbers.
- **Captions:** upload `projects/pi_city/captions.srt` (45 cues from the measured word times; Gołąb, 1932, 3.14159
  and 32 ÷ 8 = 4 shown correctly).
- **Pinned comment:** "Before 2:00, guess: what is π in a city whose streets run three ways? Then tell me what π would be in your city." (the mid-film question as a prediction, per section 11 of the growth playbook)
- **Cards:**
  - 0:31 (the circle as a rule): the hub film, All of Math Explained in 8 Minutes With One Number;
  - 3:04: the series playlist.
- **End screen (3:18–3:30):** left slot the next film (film 2, the fraction that fakes π; until it is out, the hub),
  right slot the series playlist; plus Subscribe. The film keeps both slots clear and labels them.
- **Settings:** Education; English; embedding and Shorts remixing allowed; publish to subscriptions. Altered or
  synthetic content: answer it honestly against YouTube's examples.
