# Packaging: title, thumbnail and YouTube metadata

For `radians_master_v1_1080p.mp4` (5:14). Copy the blocks below into YouTube Studio as they are.

## What Veritasium's packaging does, and what we take from it

These are patterns from well-known Veritasium uploads, for example "The Bizarre Behavior of
Rotating Bodies", "Math's Fundamental Flaw", "The Most Misunderstood Concept in Physics",
"Why No One Has Measured The Speed Of Light" and "The Big Misconception About Electricity".
The titles are recalled; view counts were not re-checked in this session. Derek Muller explains
his reasoning in [My Video Went Viral. Here's Why](https://www.veritasium.com/videos/2019/5/23/my-video-went-viral-heres-why).

1. **A familiar object with something wrong with it.** The title names something the viewer
   already trusts (electricity, the speed of light, maths itself) and says it hides a flaw,
   a misconception or a strange behaviour. The viewer clicks to find out whether they are wrong.
2. **The thumbnail and title split the work.** The thumbnail shows one object, very large, with
   0–3 words or none, often marked with a red circle or arrow. The title adds the tension. They
   never say the same thing twice.
3. **The thumbnail is a question you can see.** A spinning handle, a light bulb with an odd
   label: something you look at twice. Text, when there is any, states the contradiction, not
   the topic.
4. **The claim is literally delivered.** Derek defends bold packaging only when the video pays
   it off; the opening line restates the promise straight away.
5. **A human reaction.** Many thumbnails include Derek's face looking at the object. We have no
   presenter, so the object carries the whole frame (as the channel playbook asks).

What we do not copy: "No one", superlatives and "misconception" framing that our
`CHANNEL_GROWTH_PLAYBOOK.md` bans or that this video does not literally prove. The video says
outright that degrees do not make calculus wrong, so the title says it breaks a *rule*.

## Title

**Use:** Your Calculator Has a Setting That Breaks a Calculus Rule (57 characters)

- Object the viewer owns (their calculator) plus one tension (it breaks a rule they use).
- It matches the first line of the narration word for word, so the click is paid off in 3 s.
- No word repeats the thumbnail text. Passes the playbook title gate.

Alternatives for a title test, if Studio offers one:

- Why Calculus Needs Radians Instead of Degrees (45): the search-friendly version.
- The Calculator Setting That Breaks a Calculus Rule (50).

## Thumbnail (three variants for Test & Compare)

| File | Idea | Text |
|---|---|---|
| `thumbnail_A_v1.png` (recommended first) | Calculator in DEG, the switch circled in red, sin(0.01) = 0.0001745 on the display | sin′ ≠ cos, with a red ≠ |
| `thumbnail_B_v1.png` | Same calculator, the size of the error | 57× off |
| `thumbnail_C_v1.png` | Same calculator, a red arrow to the DEG switch | none |

All three are 1280×720 PNG (under 2 MB), use the film's own calculator and palette, keep one red
accent, and were checked at 160 px wide. Rebuild: see the docstring in `thumbnails.py`.

## Description

```
Switch your calculator to degrees and sin(0.01) comes out 57 times smaller. That 57 is why the derivative of sin x is cos x only in radians. Here is where it comes from, on one unit circle.

A radian is not an arbitrary unit: it is the distance you walk around a circle of radius one. Once the angle is a distance, sin x ≈ x for small angles, the slope of sine is cosine, and in degrees every derivative picks up a factor of π/180 (about 1/57.3). We check the rule at 0°, 90° and 180°, follow that factor through four derivatives, test the pendulum formula T = 2π√(L/g), and finish with e^(iθ) walking the unit circle at speed one.

Chapters
0:00 The calculator test
0:23 Why the 57 matters
0:50 A radian is a distance
1:32 Why sin x ≈ x only in radians
1:53 Why the slope of sine is cosine
2:35 The 180° test
2:54 Where 57.3 comes from
3:21 Four derivatives later
3:34 The pendulum formula
4:12 The whole argument on one circle
4:50 Radians, e^(iθ) and i^i

Watch next: i to the power i, explained [add link]

Study quoted at 0:30: Ben-Zion et al. (2025), arXiv:2503.01525. 70.7% of 769 university students said d/dx sin x = cos x also works in degrees.

#calculus #radians #math
```

The first two lines carry the search terms people type (radians, degrees, derivative of sin x,
cos x) and are what shows before "more". The chapter times are the film's own cut points; each
chapter is at least 10 s, as YouTube requires.

## Tags

```
radians,radians vs degrees,why radians,why use radians in calculus,what is a radian,derivative of sin x,derivative of sine is cosine,d/dx sin x = cos x,small angle approximation,sin x approx x,unit circle,57.3 degrees,pi/180,degree mode vs radian mode,calculator degree mode,calculus,trigonometry,class 11 maths,class 12 maths,JEE maths,pendulum formula,Euler formula,e^(i theta),visual calculus,Neutron and Numbers
```

About 455 of YouTube's 500 tag characters once Studio quotes the multi-word tags. Tags matter
far less than the title, thumbnail and description; they mainly catch misspellings.

## Other Studio settings

- Category: Education. Video language and caption language: English.
- Captions: upload `radians_captions_en.srt` (105 cues, made from the word timings of your
  recording, so they match the voice exactly). Uploaded captions are indexed for search;
  auto-captions often garble maths words like "sine" and "radian".
- Cards: one card to the i^i video at 5:06, as the complex plane appears and e^(iθ) starts walking toward i.
- End screen: needs 5–20 s after the last word; the current master ends 0.5 s after it (see
  the end-screen card in the thread).
- Pinned comment: "Before the reveal at 0:20, what did you guess the degree answer would be?"
- Audience: not made for kids.

## After publishing (playbook section 7)

Day 3 and day 7: if CTR is below 3.5% after 5,000 impressions and no test is running, swap
to the next thumbnail. House target: 4.5% CTR in week one, 40% average viewed.
