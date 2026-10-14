# Median teardown: how its videos are built and packaged, and what we change

Median (@median-lab) is a Vietnamese maths and science channel whose top long videos reach 276K–522K views. This file cracks its outline, title and thumbnail tactics, sets them against our own successful and failed videos, and lists the changes. The rule changes are already made in `LONGFORM_RULES.md`, `CHANNEL_GROWTH_PLAYBOOK.md` and the two lint tools (section 7).

**Sources.**
- 27 Median transcripts supplied by the channel owner on 14 Oct 2026. They are auto-captions, mostly in Vietnamese, with recognition errors; all quotes below are my translations.
- Nine Median thumbnails with titles and view counts.
  - The views fall steadily from 522K to 276K, so the nine look like the channel's Popular tab.
  - The first, "30,000 years of maths", has its count hidden by a watch bar; it is probably the most viewed.
  - The other 18 transcribed videos are therefore probably below 276K. This is an inference, not a measurement.
- Our side: the five transcripts behind `LONGFORM_RULES.md`, and our 35-video Studio table (`courses/calculus_visual_intuition/data/long35_studio_2026-10-03.json`).

**Limits.**
- For Median we have views only: no CTR, no AVD, no retention curves. Views mix reach (topic and packaging) with retention, and the two cannot be separated.
- Median's audience is the Vietnamese general public. Ours is Class 11–12 and first-year students, mostly in India. What works there is a hypothesis here.
- The Median transcripts are third-party content, so they are not committed to this repo. Only short translated quotes appear here.

## 1. The short answer

**One promise.** Every Median video makes the same promise: *you were told this rule; here is why it has to be true*, or *why it is only a convention*.

**Topics.** The topics are objects everyone met at school:
- negative numbers and the order of operations;
- 0⁰, π and zero;
- trigonometry and the mole.

**Packaging.** Title and thumbnail name that object, plus "Why …" or "The true nature of …".

**The answer, in a fixed order:**
1. state the familiar fact;
2. crack it, with proof that the question is real;
3. give the stance and a list of questions by about 0:45;
4. make the familiar strange (history, or common explanations taken apart);
5. three or four deeper layers;
6. the viewer's own objection;
7. back to the title question, one quotable line, and a comment question.

**Against our videos.** Our successes already work this way: the 1/x exception, "an integral is not really about area", and "But WHY Even Log Needed" (5.1 % CTR, 49.6 % viewed). Our two failures do not.

**The three biggest gaps:**
1. **Packaging.** Our covers hide the topic behind a mystery number ("42", "1.4 mm/s") and have no series look. Median always shows the object, says "Why", and looks the same every time.
2. **Length and layers.** We make 3–5-minute videos with one claim. Median makes 9–13-minute videos with three or four promised layers. Average view duration comes from that length.
3. **The topic's audience.** Median's top topics are the most familiar objects there are, so the largest number of people already care about the question.

## 2. The nine top videos

| # | Title (translated) | Views | Length | Object | Hook | Thumbnail text (kicker / payload) |
|---|---|---|---|---|---|---|
| 1 | Maths after 30,000 years: how far have we come? | hidden, listed first | 19:35 | the history of school maths | "Everything you learned was once called crazy, taboo, meaningless" | 30,000 YEARS OF MATHS / IN 20 MINUTES |
| 2 | Why negative × negative = positive: a proof, not a convention | 522K | 10:04 | a rule everyone knows | Held belief, then "you never stopped to ask why", then the usual explanations questioned | WHY / NEG × NEG = POS? |
| 3 | PEMDAS: is 6 ÷ 2(1 + 2) equal to 1 or 9? | 522K | 9:55 | a viral dispute | "Half the world says 9, the other half says 1, and both followed PEMDAS" | 6 ÷ 2 (1 + 2) = ? · THE CALCULATION / THAT STARTS FIGHTS |
| 4 | Why is 0⁰ = 1? | 500K | 9:01 | a rule and its edge case | "2³ = 8, fine. 2¹ = 2, fine. 2⁰ = 1 — why?" Then: calculators disagree about 0⁰ | WHY / 0 TO THE 0 = 1 |
| 5 | The true nature of π | 418K | 11:18 | an iconic constant | "The textbook definition tells you how to measure π, not what π is" | THE TRUE NATURE / OF PI |
| 6 | Zero: the nature of nothing, and why it breaks division | 398K | 11:31 | an iconic number | "Imagine a world without zero … a hole in division nobody has patched in 1,400 years" | THE NATURE / OF ZERO (a cracked 0) |
| 7 | The essence of trigonometry: why sin and cos appear everywhere | 293K | 13:03 | a school subject | The school mnemonic, then "right triangles are only the tip of the story" | THE ESSENCE OF / TRIGONOMETRY |
| 8 | Physics after 2,500 years: what have we understood? | 278K | 23:20 | the history of physics | Aristotle to black holes | 2,500 YEARS OF PHYSICS / IN 23 MINUTES |
| 9 | The mole: the central concept of all chemistry | 276K | 9:04 | a school concept | "6.022 × 10²³ grains of rice would cover all land on Earth more than 100 m deep" | THE CENTRE / OF CHEMISTRY (a "Mol" periodic-table tile) |

**Structure does not explain the gap between these nine and the other 18.** The other 18 cover:
- 0!, imaginary numbers, logarithms, the golden ratio and Pythagoras;
- plane and solid geometry, three probability topics, and the doomsday argument;
- exam-cheating statistics, Coriolis, SI units and what chemistry studies;
- maths vocabulary, intuition, and equations before x.

Several of them use the same template; 0! and imaginary numbers are the clearest cases. Measured on the transcripts, the two groups are built almost the same way:

| | Top 9 | Other 18 |
|---|---|---|
| Median length | 11.1 min | 10.8 min |
| Promise ("this video", "today we") at | about 35 s | about 28 s |
| Questions per minute | 0.4 | 0.3 |

The template is the channel's floor, not its ceiling. What the top nine share is **reach**: the most familiar objects (negative numbers, PEMDAS, π, zero), a public dispute (6 ÷ 2(1+2)), or a huge-scale promise (30,000 years in 20 minutes). Familiarity is not enough on its own, though: 0! is as familiar as 0⁰ and sits outside the top nine. The difference may be the public dispute: calculators actually disagree about 0⁰.

## 3. The outline formula

Times are from the top videos.

| Beat | When | What Median does | Example (translated) |
|---|---|---|---|
| **1. The familiar fact** | 0:00–0:20 | States, quickly, a fact the viewer already accepts. It is not taught, only stated. | "π is a number you learned in grade 6, 3.14 …" · "2³ is 2 × 2 × 2 = 8. Reasonable. 2¹ is 2. Also reasonable." |
| **2. The crack, and proof the question is real** | 0:10–0:40 | "But you never asked why." Then evidence that it is not obvious: authorities disagree, or the usual explanation is only a memory aid. | "Some calculators give 1, some give an error. Google says 1, Excel says error." · "Are these explanations proofs, or just ways to help you remember?" |
| **3. Stance and a list of questions** | 0:30–1:00 | Gives the *direction* of the answer at once, then lists the two to four "why" questions the video will answer. The suspense is the reasoning, not the verdict. | "Negative times negative is not a convention someone made up. It is forced, once you want negative numbers to behave like numbers." · π: "why exactly 3.14, why its digits never end, why π would differ in a universe with a different geometry" |
| **4. Make the familiar strange** | 1:00–3:00 | History of resistance, or the common explanations stated fairly and then shown to be insufficient. | "If this rule were obvious, it would not have taken more than 1,000 years for people to accept negative numbers." · The debt, number-pattern and rotation explanations: each "sounds right, but is not a proof." |
| **5. Layers** | 3:00 to about 80 % | Two to four layers, each deeper than the last, each announced with a plain value cue. | π runs: a limit of polygons → the natural unit of rotation (360° is arbitrary; radians are not) → irrational and transcendental (Lambert 1761, Lindemann 1882) → in curved space, circumference ÷ diameter ≠ π. Cues: "This is the most important part." "There is one thing about π that textbooks rarely mention." |
| **6. The viewer's objection** | about 75–85 % | Voices the smart objection a viewer would raise, and answers it. This is the late re-hook. | "You might ask: how do you know the distributive law holds for negatives? Maybe *that* is the hidden convention." · "Why not just define 1 ÷ 0 = ∞?" Then ∞ × 0 would have to equal both 1 and 2. · Excel gives −2² = +4. |
| **7. Close** | last 30–60 s | Back to the title question ("my answer is …"), one quotable line, and a comment question. | "A good expression is one the reader never has to argue about." · "Do you think 0⁰ should be 1, 0 or undefined? Tell me in the comments." · "Which rule should I explain next?" |

**Voice.**
- First person, with opinions: "My view is this …".
- Honest about uncertainty: "I'm not sure about the dates; as far as I know …" and "This is an intuition, not a proof."
- Speaks to "you" about 2.5 times a minute.
- Calm pace, a soft music bed, and no hype words.

**What Median does not do.**
- No faces and no characters. Diagrams are simple and monochrome, and the narration carries the video.
- It sometimes opens with a greeting. The 522K negative-numbers video begins: "Hello everyone. Today we continue with something that seems completely obvious." The held belief and the "why" follow within 10 seconds.

## 4. How Median packages

**Thumbnails.** All nine follow the same grammar:
1. **Background.** Black and monochrome. The only "colour" is a white glow on the hero object.
2. **One hero object** the viewer already knows: 0⁰, π, a cracked 0, an equation, a periodic-table tile, or a timeline of icons. It sits centre or right, about half the frame height, with faint construction lines (circles, grids) behind it.
3. **Two lines of text, bottom left.**
   - A **kicker** in light capitals: WHY / THE TRUE NATURE OF / THE CALCULATION / 2,500 YEARS OF.
   - A **payload** in heavy capitals that names the object or the claim.
   - Three to seven words in total. The size difference keeps it readable.
4. **The same wordmark** in the same corner on every thumbnail, so the series is recognisable in a feed.
5. **The text restates the title.** It does not add a second message.
6. **None of the usual decoration:** no faces, red arrows, circles, emoji or shouting adjectives.

The curiosity comes from a familiar object that looks slightly wrong (NEG × NEG = POS?, 0⁰ = 1, 6 ÷ 2(1+2) = ?) paired with "why". It never comes from hiding what the video is about.

**Titles.** Three forms:
- **Familiar object, plus stance.** "[Why / The (true) nature of / The essence of] [familiar object] – [stance or promise]". For example: "Why Negative × Negative = Positive – A Proof, Not a Convention"; "Zero – The Nature of 'Nothing' and Why It Breaks Division"; "The Essence of Trigonometry – Why Sin and Cos Appear Everywhere".
- **Dispute.** "[the equation] – 1 or 9?"
- **Scale.** "[Field] after N years – how far have we come?", with "N years in N minutes" on the thumbnail.

Some titles reach viewers outside Vietnam in English. Either the channel added translations or YouTube translated them. In both languages they read cleanly, because they are plain questions.

## 5. Median against our videos

| Median tactic | Our successes (V3, V4, V6, *But WHY Even Log Needed*) | Our failures (V1, V2) | Our rule before today | Verdict |
|---|---|---|---|---|
| Open on a familiar fact | V6 states the power rule; V3 says "integral = area"; V4 says "a point has no slope" | V1 opens on box bookkeeping, a fact nobody holds; V2 opens on a syllabus | A1 | Aligned |
| Prove the question is real | V6: "the formula fails on an area that clearly exists" | V1 asks "do the new surfaces change the answer?", which has an obvious answer | B4 bans obvious questions but gave no fix | **Add the fix:** show a disagreement or an internal contradiction |
| Give the stance early | V4 at 0:24 ("not a rule for moving exponents"); V6 promises at 0:35 but names ln only at 2:06 | none | A3 (promise) | **Add:** stating the answer early is fine; the suspense can be the why |
| Promise as a list of why-questions | V4 | V2 lists topics ("vector addition, multiplication by a number, and coordinates") | B2 banned "today" and "in this video" outright | **Refine B2:** ban topic agendas, allow listed why-questions |
| Make the familiar strange (history, common explanations taken apart) | not used | not used | not covered | **Add** as an optional beat, used only to raise the stakes |
| Layers with value cues | V6: does the area exist → which logarithm → why did the formula break | V2 is a list of operations | A8 | Aligned. **Add** plain cue lines |
| The viewer's objection, late | V6's "+C" twist | — | not explicit | **Add** to the structure template |
| Close on the title question, a quotable line, a comment question | V6 | V2 ends on its best question | A12 | Aligned. **Add** the comment question |
| 9–13 minutes | ours run 3–5 minutes | — | (AVD target only) | **New experiment** (section 6) |
| Lowest-floor objects | ours are Class 11–12 objects | — | the floor tiers | **Clarify the tiers** (below) |

**Where Median breaks our rules, and what we change:**

1. **"Tier 0 is never taught" against Median's school-level topics.**
   - The tiers classify *sentences*, not *topics*.
   - A school-level object with a deep "why" (−×− = +, 0⁰, π) is allowed, and it reaches the largest audience.
   - Teaching the object itself is still banned. Median never explains *how* to multiply negatives; it only proves *why* the rule holds.
   - Our V1 and V2 taught the object.
2. **Greetings and "today".**
   - A 522K video opens with "Hello everyone. Today …". A greeting costs one or two seconds; it is a WARN, not a FAIL.
   - What failed V2 was a topic agenda. That stays a FAIL.
3. **Thumbnail text that repeats the title.**
   - Our gate forbade it. Median always does it.
   - It is now a test, not a rule.
4. **"0–3 words on the thumbnail".**
   - Median uses a kicker and a payload, three to seven words, and stays readable because of the size difference.
   - New limit: a kicker of up to 3 small words, plus a payload of up to 4 words or one equation.
5. **Mystery-number covers.**
   - "42" and "1.4 mm/s" say nothing about the topic. Median always shows the object.
   - New rule: the object, or the equation the viewer recognises, must be on the cover.
6. **Withholding the answer.** Both approaches work. Median states it early; our V6 held it back behind a promise.

**Where we are ahead of Median, and should stay ahead:**
- Visual proofs: our audience asks for them by name.
- Characters, as in the Newton film.
- Checkable numbers.
- One tight claim per short video.

## 6. What we change

### Packaging (CTR)

1. **One series template for long videos.** Navy background, one hero object, kicker and payload bottom left, one yellow accent, and the series mark top right.
   - Mock-ups for three videos that hold viewers but get few clicks are in `renders/packaging_mocks_v1/` (source: `courses/calculus_visual_intuition/packaging/mock_covers.py`). A 160-px strip there checks legibility at feed size.
   - The three:

     | Current title | Viewed | CTR | Impressions | Proposed title | Cover |
     |---|---|---|---|---|---|
     | *This One Theorem Connects All of Calculus* | 53.0 % | 4.4 % | 18.5k | "Why Does Integration Undo Differentiation?" | WHY DOES / ∫ UNDO d/dx? |
     | *How Can You Measure Speed at One Exact Instant* | 40.8 % | 3.1 % | 13.9k | "How Is Speed at One Instant Not Just 0 ÷ 0?" | SPEED AT ONE INSTANT / 0 m ÷ 0 s = ? |
     | *0.999 Is Not Less Than 1* | 42.3 % | 2.6 % | 13.9k | "Why 0.999… Is Exactly 1 (and Why It Feels Wrong)" | WHY / 0.999… = 1 |

   - Test each new thumbnail with YouTube Test & Compare against the current one. Change titles separately, one at a time, so each result can be read.
   - The mock-ups are drafts for review. Nothing has been uploaded.
2. **Titles.** Use "Why [object] [does or is …]", optionally with " – [stance]", in 40–60 characters. Drop hype words.
   - In our own table, hype titles have the lowest median CTR, 3.0 %.
   - But wording alone separates very little: the medians across all our title styles run only from 3.0 % to 3.7 %.
   - So the thumbnail and the topic are the bigger levers.

### Retention (% viewed)

3. **Use the seven beats of section 3.** They are now the template in `LONGFORM_RULES.md` §6.
4. **Prove the question is real within 30 seconds.** Show that a calculator, a textbook, the comments section or history disagrees. Or show the formula contradicting itself, as V6 does.
5. **Put the viewer's objection at 75–85 %.** It is the late re-hook.
6. **End with a comment question,** either a poll ("1, 0 or undefined?") or "which rule next?". The answers feed A10 (topics from real questions).

### AVD

7. **AVD = % viewed × length.**
   - The tank video holds 47.8 % of 3:19, which is 95 seconds.
   - A 9-minute video held at our median of 33 % would give about 3 minutes.
   - The experiment: one 8–10-minute layered video on a topic with at least three genuine sub-questions. Pass the 30-second test first, then compare AVD and % viewed against our 3–5-minute videos.
   - Candidates:
     - "What e really is": the compound-interest limit → the function that is its own slope → e^{iπ};
     - "Why i^i is a real number": our 161k Short, which needs complex exponentials, then logarithms, then the branch choice;
     - "Why 0/0 can be any number": limits → three different answers → what L'Hôpital really does.
8. **Never pad.** Each layer must be a genuinely deeper question. A topic with one claim stays at 3–5 minutes.

### Topics (reach)

9. **Keep Class 11–12 "why" topics as the core,** and run a reach test with lower-floor objects our audience also cannot explain.
   - Candidates: 0! = 1, a⁰ = 1, why ÷ 0 is undefined, why π never ends.
   - Prefer objects with a visible dispute (calculators, the internet, textbooks disagreeing). Median's 0! video, which has no such dispute, sits outside its top nine.

## 7. Rule changes made with this teardown

- **`LONGFORM_RULES.md`:**
  - the tiers now classify sentences, not topics;
  - A3 allows the answer early;
  - B2 bans topic agendas, and a greeting is only a warning;
  - B4 gives its fix;
  - §6 is the seven-beat template, with a layered 8–12-minute variant;
  - the V3 note is corrected (its length suggests it is a *Why Integrals Are More Than Just Area* upload, not the 3:19 tank hit).
- **`CHANNEL_GROWTH_PLAYBOOK.md` §3–4:**
  - the title–thumbnail overlap rule becomes a test;
  - thumbnail text allows kicker plus payload;
  - the object must be shown;
  - one series template.
- **`courses/calculus_visual_intuition/tools/title_lint.py`:**
  - word overlap with the thumbnail is a WARN;
  - thumbnail load (words of three or more letters, plus 1 for an equation) over 7 FAILs, and over 4 WARNs;
  - the three proposed titles are added.
- **`courses/calculus_visual_intuition/tools/hook_lint.py`:**
  - a greeting is a WARN;
  - an agenda sentence that asks a "why" question counts as a promise, not a FAIL.
  - Its calibration on the five fixtures is unchanged.

## 8. Using Median's colours and title pairing on our channel

**Can we copy them?**
- **The colour scheme: yes.** A black, monochrome look is generic: no one owns black with white text.
- **The title forms: yes.** "Why X?", "What X really is", and an equation dispute are generic too.
- **What we must not copy** is Median's trade dress as a whole:
  - its wordmark;
  - the exact layout and glow;
  - its exact phrases, such as "A Proof, Not a Convention".

  Our covers keep our own series mark and our own wording, so a viewer can never mistake one of our videos for theirs.

**Colour is decided by a test, not by taste.**
- `renders/packaging_mocks_v2/` renders every cover in three schemes, one per Test & Compare slot, so colour is the only thing that changes:

  | Slot | Scheme |
  |---|---|
  | A | navy with a yellow accent: our palette |
  | B | black monochrome: the Median look |
  | C | black with one yellow accent: a hybrid |

- `feed_compare_dark_mode.png` and `feed_compare_light_mode.png` show each cover the way the app shows it: thumbnail, a title wrapped to two lines, and the channel name.
- **The plan:**
  1. Run the A/B/C test on the three re-packaged videos.
  2. Test & Compare judges by watch-time share, which is the right target.
  3. Lock the scheme that wins on at least two of the three as the series look.
- **A dark-mode warning.**
  - Most phone viewers use the dark theme, where the feed background is near-black.
  - Pure-black covers (B, C) lose their edge against it. They must rely on a bright hero object and large text, which is exactly what Median does.
  - Navy (A) keeps a visible edge.
  - This is a reason to test, not a verdict.

**Title pairing.** The title is the full question. The thumbnail is its core: a small kicker, then the object or equation. Repeating words is allowed (`title_lint.py` only warns). Pairings for upcoming videos:

| Video | Title | Thumbnail (kicker / payload) |
|---|---|---|
| Newton (re-package) | Why Doesn't the Moon Just Fall Into the Earth? | WHY DOESN'T / IT FALL? (with the Moon as the hero object) |
| Divergence theorem (re-do) | Why Can a Surface Know What's Inside It? | WHY / ∮E·dA = q/ε₀ ? (Gauss's law, which Class-12 students already use) |
| e | What the Number e Really Is (It's Not Just 2.718) | WHAT e REALLY IS / 2.718… |
| i^i (our 161k Short) | Why i^i Is a Real Number – A Proof, Not a Trick | WHY / i^i = 0.2079 |
| 0/0 | Why 0/0 Can Be Any Number, Yet Is Undefined | 0 ÷ 0 = ? |
| x³ (our 100k Short) | Why the Derivative of x³ Is 3x² – Seen on a Cube | WHY / d/dx x³ = 3x² |

All six pass `title_lint.py`; some draw only overlap warnings. Do not re-title *The Exception Everyone Memorizes*: it is a proven winner, and any change should go through Test & Compare first.
