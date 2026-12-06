# Packaging: This Fraction Fakes π to 6 Decimal Places (film 2)

The upload sheet for the built film (3:20). Upload `renders/pi_fraction_v1/pi_fraction_upload_master_v2.mp4` (not v1). The chapters, cards and end screen use the measured times of the cut
(`audio/timing.json`, after the pause edit).

## Title

**This Fraction Fakes π to 6 Decimal Places** (41 characters, vidIQ 91). It is the film's own first line, so the click
is confirmed in the first second.

| Title | vidIQ |
|---|---|
| This Fraction Fakes π to 6 Decimal Places | 91 (recommended) |
| This Fraction Fakes Pi to 6 Decimal Places (Then It Jams) | 90 (the A/B alternative) |
| Why 355/113 Is Almost Exactly Pi | 75 (the search phrase; too close to the four results below) |

No format tag in the title (section 11 of `CHANNEL_GROWTH_PLAYBOOK.md`). "6 decimal places" is exact: 355/113 =
3.14159292…, π = 3.14159265…; the first seven digits agree (3.141592), that is six decimal places.

## The search we are entering ("355/113", vidIQ, 6 Dec 2026)

| Video | Views | Its frame |
|---|---|---|
| MindYourDecisions, "The Most Accurate Pi Value In Ancient Times" (25:52, 2025) | 514K | history: Zu Chongzhi and Liu Hui |
| Vsauce2, "The (Nearly) Perfect Pi Approximation" (Short, 2022) | 4.4M | admiration: 22/7 is only okay, 355/113 is amazing |
| Euclidea, "The Pi Fraction Nobody Talks About" (12:42, Sep 2026) | 6.6K | the 3.4 m belt round the Earth, the 292 |
| Math Insights, "Why 355/113 is Almost Equal to Pi" (9:14, Nov 2026) | 41 | continued fractions, Euclid's rectangles |

Every one of them admires the fraction. This film catches it: one digit gives it away, the machine that made it jams,
and a game shows why no fraction can ever win. The thumbnails carry that difference: a red ≠, a red digit, a red
lamp. The film is also a third of their length (3:20, against 9 to 26 minutes).

## Thumbnails (Test & Compare; A as the default)

| Variant | File (1280×720, in `renders/pi_fraction_v1/covers/`) | Idea |
|---|---|---|
| A, the fake | `cover_A_the_fake_1280x720.jpg` | 355/113 ≠ π, big; under it the two decimal rows, the matching block green, the eighth digit red. Pip gasps |
| B, the jam | `cover_B_the_jam_1280x720.jpg` | the fraction machine with 355/113 in its window, JAMMED and its lamp red; Pip at the crank; the decimals, seven digits green and one red |
| C, the magnifier | `cover_C_magnifier_1280x720.jpg` | the two decimal rows, huge, and a magnifier on the first digit that differs; Pip points at it |

- A and C pass `title_lint`. B warns that it repeats one title word ("fraction", in the machine's label): a test,
  not a rule; the label is the machine's name in every film.
- All three read at 160 px (`legibility_160px.png`): "355/113 ≠ π" in A, the red lamp in B, the ring in C.
- Drawn with the film's own kit, so each thumbnail is a frame of the film:
  - A is frame one (0:00–0:07, the digits typing and ≈ turning into ≠);
  - B is the hook's jam (0:16);
  - C is the hook's digits board with the error made visible (0:00–0:07).
- Series mark: the small map top right, its numbers region lit.
- Rebuild: `PYTHONPATH=src .venv/bin/python projects/pi_fraction/covers_fraction.py`.

## Description (paste as is)

```
355/113 matches π to six decimal places, closer than any fraction with a smaller bottom number. So why is it so good, and why can no fraction ever equal π exactly?

Pip's fraction machine plays a measuring game: measure π with a stick, then the stick with what's left, and so on. It fits 3 times, then 7, 15, 1, and then 292 times. That 292 is the secret: stop just before it and almost nothing is left over. Mathematicians call the game a continued fraction.

Build a fence round the Earth with 355/113 instead of π and it comes out about 3.4 m too long. To do better you need 52163/16604.

Then the game on a square: the diagonal against the side gives 1, then 2, 2, 2 forever, so the diagonal is never a fraction of the side. In 1761 Johann Lambert proved that π's game never ends either.

0:00 This fraction fakes π
0:32 A measuring game
1:22 How close is close?
1:45 A game no fraction can win
2:52 A size, or a move?

The whole series, one branch of maths per film: [playlist link]
Film 1, In This City, Pi Equals 4 (And It's Not a Trick): [link]
All of Math Explained in 8 Minutes With One Number: [link]

Does the game ever end with nothing left over? Guess in the comments before 2:09.

#mathematics #pi #fractions
```

## The rest of the upload

- **Tags:** 355/113, pi fraction, pi approximation, continued fraction, why is pi irrational, 22/7, Zu Chongzhi,
  milu, square root of 2 irrational, Lambert pi irrational, map of maths, visual math, neutron and numbers.
- **Captions:** upload `projects/pi_fraction/captions.srt` (41 cues from the measured word times; 355/113, 22/7,
  292, 52163/16604, 16,000, 1761 and Zu Chongzhi shown correctly).
- **Pinned comment:** "Before 2:09, guess: does the measuring game ever end with nothing left over? Yes or no, and
  for which numbers?" (the film asks the same at 1:51, on screen and in the voice; section 11 of the growth playbook
  wants the question mid-film, as a prediction).
- **Cards:**
  - 0:32 (the measuring game): film 1, In This City, Pi Equals 4;
  - 2:52 (a size, or a move?): the series playlist.
- **End screen (3:09–3:20):** left slot the next film (film 3, the five-hour clock; until it is out, the hub), right
  slot the series playlist; plus Subscribe. The film keeps both slots clear and labels them ("Next: the clock where
  2 × 2 = −1", "The whole series").
- **Playlist:** add to "Map of Maths" after film 1 (section 11: series playlists).
- **Settings:** Education; English; embedding and Shorts remixing allowed; publish to subscriptions. Altered or
  synthetic content: answer it honestly against YouTube's examples.
