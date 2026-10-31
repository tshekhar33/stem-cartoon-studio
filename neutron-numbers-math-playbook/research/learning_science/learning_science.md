# Learning science for Neutron & Numbers Shorts

Status: v1.0, complete for the requested scope; for review. Compiled 2026-10-27 to 2026-10-31 by the Learning-Science Researcher role. Source register: `../source_register/learning_sources.csv` (IDs in square brackets, e.g. [LS-001]).

## How to read this file

Each principle has: claim, key sources, effect size (only when a search extract showed it), boundary conditions, a design rule for a 30–60 s math Short, and an evidence label.

Evidence labels:
- **A (strong):** at least one meta-analysis or a large, consistent experimental literature. The direction of the effect is not in serious dispute.
- **B (mixed):** real experimental support, but with important moderators, reversals, failed replications or small samples.
- **C (extrapolation):** the rule is our inference for 30–60 s vertical feed video. No study has tested it in that format.

Verification tags on citations:
- **[verified]:** authors, year and venue were confirmed by web search in this session. An effect size is only quoted when a search extract showed it. "(secondary)" means a citing paper or summary reported it, not the abstract itself.
- **[partly verified]:** the paper's existence and venue were confirmed through citing papers, but some details (volume, pages, DOI) come from memory.
- **[model-knowledge-unverified]:** known from training data only and not confirmed in this session. Do not quote these numbers publicly without checking them.

## The transfer problem (read first)

Almost all of the evidence below comes from:
- university students, or sometimes school students, in lab or classroom settings;
- lessons of several minutes up to about an hour, with a test soon afterwards;
- learners who were required to pay attention.

A YouTube Short differs in four ways. It lasts 30–60 s. It is watched voluntarily, in a feed, often muted, and often only partly. Nobody tests the viewer. And the viewer can swipe away at any moment.

What probably transfers: the principles about the **cognitive architecture of processing**. These include limited working memory, the cost of split attention, transient speech, redundant text, extraneous detail, and the benefit of signalling. They describe how any learner processes words and pictures at the same moment. Short duration does not remove them; it arguably makes them more binding, because there is no time to recover from overload.

What is a hypothesis: any claim that a Short produces durable *learning*, rather than exposure, interest or a feeling of understanding. Claims about the best length, hook timing, and whether a *covert* prediction (no typed answer) gives the pretesting benefit are also hypotheses. These should be tested with the channel's own analytics and, where possible, small comprehension checks (see `analytics/experiments/`).

---

## 1. Mayer's multimedia principles

Umbrella sources: Mayer, *Multimedia Learning* (3rd ed., Cambridge UP, 2021) [model-knowledge-unverified edition details]. Also Mayer & Fiorella (eds.), *The Cambridge Handbook of Multimedia Learning* (3rd ed., 2022); its chapters on reducing extraneous processing, social cues and transient information were seen in search results [verified chapter existence; LS-001].

### 1.1 Coherence (cut extraneous material) — see also §12, seductive details

- **Claim:** People learn better when interesting but irrelevant words, pictures, sounds and music are left out.
- **Sources:** Rey (2012), *Educational Research Review* 7(3), 216–237, doi:10.1016/j.edurev.2012.05.003 [verified; LS-010]. Sundararajan & Adesope (2020), *Educational Psychology Review* 32, 707–734 [verified; LS-011]. Moreno & Mayer (2000), "A coherence effect in multimedia learning: The case for minimizing irrelevant sounds…", *Journal of Educational Psychology* 92(1), 117–125 [verified; LS-127]. Across two experiments, groups that received background music did worse on retention and transfer than groups without it. Sounds also hurt in Exp. 2 (abstract).
- **Effect size:** Sundararajan & Adesope report g ≈ −0.33 for adding seductive details: 68 effects from 58 studies (secondary). Rey (2012) reports medium negative effects on retention and transfer (secondary summaries disagree on the exact values).
- **Boundaries:** The effect varies. One single experiment (plate tectonics, N = 132) found no consistent harm [LS-012]. The authors' press summary says the effect was larger on paper than on screen. Moderators such as format and timing are reported inconsistently across summaries.
- **Design rule (math Short):** Every on-screen object must be part of the mathematics or point at it. No background music under spoken derivation steps; if music is needed for the brand, use it only in the first and last 2 s, ducked well below speech. No decorative particles or confetti while an equation is being read. A joke is allowed only if it *is* the misconception being fixed.
- **Label:** **A** for the direction (extraneous material does not help, and often hurts). **B** for any specific size.

### 1.2 Signalling (cueing)

- **Claim:** Cues that highlight the organisation and key elements help learning. Examples: highlighting, arrows, colour-coding a term in both the equation and the diagram, and verbal emphasis.
- **Sources:** Schneider, Beege, Nebel & Rey (2018), *Educational Research Review* 23, 1–24 [verified; LS-013]. Richter, Scheiter & Eitel (2016), *Educational Research Review* 17, 19–36, doi:10.1016/j.edurev.2015.12.003 [verified; LS-014]. Alpizar, Adesope & Wong (2020), meta-analysis of the signalling principle [title verified; venue model-knowledge-unverified; LS-015].
- **Effect size:** Schneider et al.: 103 studies, N = 12,201. Reported g+ ≈ 0.53 for retention and g+ ≈ 0.33 for transfer (secondary). Richter et al.: r = 0.17, 95% CI [.11, .22], for text–picture signalling on comprehension/transfer (abstract). Alpizar et al.: d ≈ .38 (secondary).
- **Boundaries:** The benefit is mainly for **low prior knowledge** learners (Richter et al.) and may shrink or reverse for experts (expertise reversal). Too many signals stop being signals.
- **Design rule:** Use one consistent colour per quantity across the whole series; for example, *x* is always the same hue in the equation, the graph and the diagram. Highlight the term being spoken *at the moment* it is spoken. At most one moving pointer or highlight at a time. Remove a highlight once its point is made.
- **Label:** **A**.

### 1.3 Redundancy (do not add verbatim on-screen text to narrated graphics)

- **Claim:** If graphics are narrated, adding the same words as on-screen text tends not to help, and can hurt.
- **Source:** Adesope & Nesbit (2012), *Journal of Educational Psychology* 104(1), 250–263, doi:10.1037/a0026147 [verified; LS-016]. This is a meta-analysis of 57 independent studies, mostly with post-secondary participants.
- **Effect size / pattern:** Spoken+written beat spoken-only overall. But the advantage appeared mainly for **low prior knowledge** learners, **system-paced** material and **material without pictures**. Showing **key terms** rather than verbatim text accounted for much of the spoken+written advantage. Once animation or diagrams are present, the case for full on-screen text weakens.
- **Boundaries:** Viewers who watch Shorts muted, and deaf or hard-of-hearing viewers, need text. Captions that the viewer turns on are a different case from burned-in subtitles the designer forces on everyone.
- **Design rule:** Do not burn in full verbatim subtitles over animated mathematics. Put only the **mathematical objects** on screen (the equation, the key term, the number). Upload accurate caption files so viewers can turn captions on. Test whether the platform's muted-autoplay viewing makes short key-phrase captions worth it (hypothesis, label C).
- **Label:** **B** (moderated by pictures and prior knowledge; the muted-feed context is untested).

### 1.4 Spatial and temporal contiguity

- **Claim:** Put words next to the parts of the picture they describe (spatial). Present narration at the same time as the matching animation, not before or after it (temporal).
- **Source:** Ginns (2006), *Learning and Instruction* 16(6), 511–525 [verified; LS-017]. This meta-analysis covers both effects (about 50 studies, secondary).
- **Effect size:** Spatial split-attention d ≈ 0.85 (95% CI 0.68–1.02), as reported by citing papers. Effects were larger for high-complexity material (d ≈ 0.78) than low-complexity material (d ≈ 0.28, n.s.) (secondary).
- **Boundaries:** The gain is largest when the material is complex and the elements must be mentally integrated. For trivial content the gain is small.
- **Design rule:** Write a label *on* the angle, side or region it names, never in a legend at the bottom. In vertical 9:16 format, keep the equation and the diagram within one eye-fixation zone. Do not put the equation at the top and the figure at the bottom with the caption bar in between. Narration lands on the same frame as the transformation it describes, synced to about 0.2 s (the sync tolerance is our production standard, not a research value).
- **Label:** **A**.

### 1.5 Segmenting

- **Claim:** Breaking a continuous presentation into meaningful segments helps, even when the system sets the pace.
- **Source:** Rey, Beege, Nebel, Wirzberger, Schmitt & Schneider (2019), *Educational Psychology Review* 31, 389–419, doi:10.1007/s10648-018-9456-4 [verified; LS-018]. It covers 56 investigations and 88 comparisons.
- **Effect size:** Small-to-medium effects on retention and transfer. Segmenting also lowered overall cognitive load and lengthened learning time. The effect held for system-paced segmentation as well (abstract).
- **Boundaries:** On retention, learners with **higher** prior knowledge benefited more. Part of the benefit may come from extra processing time, which a 45 s Short cannot give.
- **Design rule:** A Short is one segment, so do not cram two ideas into it. Inside the Short, mark 3–4 beats with a visible boundary: a 0.5–1 s hold with the key result kept on screen, so the viewer gets a micro-pause to consolidate. Across the series, split multi-step topics into numbered parts, not one rushed Short.
- **Label:** **A** for segmenting. **C** for the micro-pause version inside a Short.

### 1.6 Pre-training

- **Claim:** Learners do better on a complex explanation if they already know the names and characteristics of its key parts.
- **Sources:** Mayer, Mathias & Wetzell (2002), *Journal of Experimental Psychology: Applied* 8, 147–154 [verified; LS-019]. Mayer's *Multimedia Learning* chapter "Pre-training principle" [verified chapter; LS-001].
- **Effect size:** Median d = 0.85 across 5 tests, as reported in Mayer's chapter (secondary).
- **Boundaries:** The evidence comes mainly from mechanical and science systems with many named parts, and a small number of experiments. It helps learners with low prior knowledge.
- **Design rule:** Do not define vocabulary inside the 45 s argument. Either (a) assume a prerequisite Short and link it, e.g. "What is a radian? (Part 0)", or (b) use the first 3 s to name and colour the one or two parts that will matter ("this is the hypotenuse — orange"). Keep a series-wide "Part 0" library of definition Shorts.
- **Label:** **B** (a small evidence base; transfer to math notation is plausible but untested).

### 1.7 Modality (narration rather than on-screen text with graphics)

- **Claim:** With a graphic or animation, words are better spoken than printed on screen.
- **Sources:** Ginns (2005), *Learning and Instruction* 15(4), 313–331, doi:10.1016/j.learninstruc.2005.07.001 [verified citation; effect size not shown in extract; LS-020]. Wang, Xie & Li (2016), *Advances in Psychological Science* 24(3), 335 [verified; LS-021] (91 studies). Leahy & Sweller (2016), *Instructional Science* 44(1), 107–123 [verified; LS-022].
- **Effect size:** Wang et al. (2016): d = 0.24 for retention and d = 0.25 for transfer, favouring narration. The effect was strongest for **system-paced**, **dynamic** and **short** materials. They found no reverse modality effect in their pool (abstract). Ginns (2005) effect size: not confirmed here.
- **Boundaries:** For **long** spoken passages, transient speech overloads working memory and the effect **reverses**: written text beats audio (Leahy & Sweller 2016; transient-information effect, §2).
- **Design rule:** Narrate, and keep the spoken sentences short. One clause per visual change. If a statement must be held in mind while the next one plays (a definition, a condition such as "for x > 0"), leave it on screen as text. Shorts are system-paced, dynamic and short, which are the conditions where modality held up best.
- **Label:** **A** for short narrated animations. Long narration is a known exception.

### 1.8 Personalisation (conversational style)

- **Claim:** Conversational, second-person, polite wording helps more than formal third-person wording.
- **Source:** Ginns, Martin & Marsh (2013), *Educational Psychology Review* 25, 445–472 [verified; LS-023].
- **Effect size:** Retention d = 0.30 and transfer d = 0.54 (abstract).
- **Boundaries:** Effects were small and non-significant in studies longer than 35 minutes. Short studies are where the effect held, which suits Shorts. Little evidence exists for non-English materials or for adolescents.
- **Design rule:** Script in "you / we": "You've probably been told…", "Let's check." Do not use slang the voice cannot carry (it ages badly and depends on region; US, UK and Indian audiences differ). Be polite, never mocking: "a lot of people write this" rather than "only idiots write this".
- **Label:** **A**.

### 1.9 Voice (including synthetic vs human voices)

- **Claim (original):** People learn better from a friendly human voice than from a machine voice.
- **Original sources:** Mayer, Sobko & Mautone (2003), *Journal of Educational Psychology* 95, 419–425 [verified; LS-024]. Exp. 2 found human > machine-synthesised voice on transfer; a secondary source reports an effect size of about .79 (secondary). Atkinson, Mayer & Merrill (2005), *Contemporary Educational Psychology* 30(1), 117–139 [verified; LS-025].
- **Newer evidence with modern TTS:**
  - Craig & Schroeder (2017), *Computers & Education* 114, 193–205, doi:10.1016/j.compedu.2017.07.003 [verified; LS-026]. The modern engine (NeoSpeech "Kate") outperformed a classic engine on transfer and training efficiency. Learners rated it similar to the human voice for facilitating learning and credibility. *Caveat:* most of the accessible summaries are from a TTS vendor (ReadSpeaker).
  - Craig & Schroeder (2019), *Journal of Educational Computing Research* 57(6), 1534–1548, doi:10.1177/0735633118802877 [verified; LS-027]. With no visible agent, the human voice raised perceived humanness and engagement, but learning did not differ (secondary).
  - Chiou, Schroeder & Craig (2020), *Computers & Education* 146, 103756 [verified; LS-028]. Voice quality did **not** significantly affect learning, but it **did** affect trust and perceptions of the agent (abstract).
  - Schroeder, Chiou & Craig (2021), "Trust influences perceptions of virtual humans, but not necessarily learning", *Computers & Education* 160, 104039 [verified via CV listing; LS-029].
  - Dinçer (2022), *Journal of Pedagogical Research* 6(3), 17–26, doi:10.33902/jpr.202214591 [verified; LS-030]. No significant difference between a modern machine voice and a human voice.
  - Netland, von Dzengelevski, Tesch & Kwasnitschka (2025), *Computers & Education* [verified; LS-031]. N = 447. AI-generated instructional videos (AI voice/avatar) produced **similar exam learning** to human-made videos, with a **small but significant** preference for the human-made ones.
  - Industry evidence (low tier): TechSmith (2025), 768 workers. Audio quality mattered more than whether the voice was human or AI [LS-032].
- **Boundaries:** The old voice effect was found with robotic 1990s–2000s synthesis. With modern neural TTS, *learning* differences mostly disappear in these studies, but *trust and liking* still differ. All are short lab studies with adults; none is a feed video for teenagers.
- **Design rule:** Use one high-quality, natural-prosody TTS voice, and keep it consistent across the whole series. Voice continuity is a trust asset (this matches the repository rule to preserve `audio/narration.aiff` voice continuity). Fix mispronunciations of mathematical terms ("radian", "sine", "vertex", "θ") with a pronunciation lexicon. Never ship a robotic-sounding take. Audio cleanliness (no clipping, consistent loudness) matters more than human-versus-synthetic. Be transparent about AI narration where platform policy requires it.
- **Label:** **B** (learning: modern TTS ≈ human. Trust: human or high-quality voices are favoured).

### 1.10 Image (speaker's image on screen)

- **Claim:** Adding the speaker's image to the screen does not reliably improve learning.
- **Sources:** Mayer's Cambridge Handbook chapter on social cues (personalisation, voice, image) [verified chapter; LS-001]. Alemdag (2022), *Education and Information Technologies* 27(9), 12713–12742, doi:10.1007/s10639-022-11154-w [verified; LS-033]: 20 experiments. Henderson & Schroeder (2021), systematic review, *Computers and Education Open* [verified; LS-034]. Polat (2023) review of 41 studies [venue not captured; LS-035].
- **Effect size:** Alemdag: instructor presence had **no significant effect on learning**, but **raised cognitive load and motivation** (abstract). Henderson & Schroeder: no consistent, compelling evidence for including an on-screen instructor.
- **Boundaries:** Social and attentional cues help when the figure **gestures or looks at** the relevant content (Polat 2023, secondary). The instructor's hand in the video was a positive moderator (secondary).
- **Design rule:** A cartoon character or mascot earns screen time only when it **points at, holds, or moves** the mathematical object. Otherwise it leaves the frame or shrinks to a corner icon during the explanation. Do not keep a talking head on screen while an equation is being read.
- **Label:** **B**.

---

## 2. Cognitive load theory and the transient-information effect

- **Claim:** Working memory is very limited for new information. Instruction should cut extraneous load (presentation that does not serve learning), manage intrinsic load (the number of interacting elements), and use freed capacity for schema building.
- **Sources:** Sweller (1988), *Cognitive Science* 12(2), 257–285, doi:10.1207/s15516709cog1202_4 [verified; LS-040]. Sweller, van Merriënboer & Paas (2019), "Cognitive architecture and instructional design: 20 years later", *Educational Psychology Review* 31(2), 261–292 [verified; DOI model-knowledge-unverified; LS-041].
- **Transient-information effect:** When information moves from a permanent form (a printed diagram or text) to a transient one (speech, or animation that disappears), learning can fall, especially when the segments are **long** or **complex**.
  - Leahy & Sweller (2011), *Applied Cognitive Psychology* [partly verified; LS-042].
  - Leahy & Sweller (2016), *Instructional Science* 44, 107–123 [verified; LS-022]. Long audio text was inferior to equivalent visual text, a reversal of the modality effect. Shortening the auditory text restored a traditional modality effect.
  - Wong, Leahy, Marcus & Sweller (2012) [partly verified; LS-043]. Origami hand-movement task. Long-section animations lost their advantage over static graphics; short sections kept it (secondary).
  - Later replication with knot-tying (103 ten-year-olds): long animations did not always lose their advantage [LS-044]. This makes the effect **B**, not A.
- **Effect size:** Not captured.
- **Boundaries:** Element interactivity matters. With low-interactivity content (a single fact), transience costs little.
- **Design rules:**
  1. **Persistent residue:** every completed step stays visible (smaller and greyed if needed) until the final result is shown. Nothing the viewer needs later disappears.
  2. **Short audio chunks:** keep spoken units to about one clause (roughly 8–12 words; production heuristic, label C) per visual change.
  3. **One new element at a time:** the next transformation starts only after the previous one has finished moving.
  4. **End frame:** hold the full result for 1.5–2 s, so a viewer can pause and screenshot it.
- **Label:** CLT core **A**. Transient-information effect **B**. Numeric chunk limits **C**.

## 3. Dynamic vs static visualisations: when animation helps

- **Claim:** On average, animations beat static pictures by a small-to-moderate amount. The advantage is larger when the animation **represents the change being learned** (it is representational, not decorative) and for procedural or motor knowledge.
- **Sources:**
  - Höffler & Leutner (2007), *Learning and Instruction* 17(6), 722–738, doi:10.1016/j.learninstruc.2007.09.013 [verified; LS-045]. 26 studies, 76 comparisons.
  - Berney & Bétrancourt (2016), *Computers & Education* 101, 150–167, doi:10.1016/j.compedu.2016.06.005 [verified; LS-046]. 61 studies, 140 comparisons, N = 7,036.
  - Castro-Alonso, Wong, Adesope, Ayres & Paas (2019), *Educational Psychology Review* 31(2), 361–387 [verified; LS-047]. 46 studies, 82 effects, N = 5,474.
  - Tversky, Morrison & Bétrancourt (2002), *International Journal of Human-Computer Studies* 57, 247–262 [verified; LS-048].
- **Effect sizes:**
  - Höffler & Leutner: overall d = 0.37 (95% CI 0.25–0.49); representational animations d = 0.40; procedural-motor knowledge d = 1.06; highly realistic video d = 0.76.
  - Berney & Bétrancourt: overall g = 0.226 (95% CI 0.12–0.33). System-paced g = 0.309. With auditory commentary g = 0.336. Without accompanying text g = 0.883.
  - Castro-Alonso et al.: overall g = 0.23; larger in male-skewed samples (g = 0.36). Educational level and domain also moderated the effect.
- **Boundaries:** Tversky et al. argue that many "animation wins" compared animations with weaker static materials. Animations can be too fast or complex to perceive (the *apprehension* principle), and many processes are mentally represented as discrete steps. Their *congruence* principle: the structure of the graphic should match the structure of the concept.
- **Design rule:** Animate **only the change that is the mathematics**: a vertex dragged while the angle sum stays fixed, a dilation scaling all lengths by k, a slope triangle sliding along a line, a parameter sweeping in y = a(x − h)² + k. Do not animate things that are static concepts (the definition of a term). Move one thing at a time, at a speed the eye can follow, then hold. Narrate it (the commentary moderator) and keep on-screen text minimal (the "no accompanying text" moderator).
- **Label:** **A** for a small average benefit. **A** for "representational, not decorative". The motion-pace rules are **B/C**.

## 4. Prediction before the answer: pretesting, generation and hypercorrection

### 4.1 Pretesting / prequestions

- **Claim:** Trying to answer before instruction, even unsuccessfully, improves later memory for that information, provided the correct answer follows.
- **Sources:**
  - Richland, Kornell & Kao (2009), *Journal of Experimental Psychology: Applied* 15(3), 243–257 [verified; LS-050].
  - Carpenter & Toftness (2017), *Journal of Applied Research in Memory and Cognition* 6, 104–109, doi:10.1016/j.jarmac.2016.07.014 [verified; LS-051]. A **video** study: 85 students; 2 prequestions before each of 3 segments. It improved both prequestioned **and** new material.
  - Toftness, Carpenter, Lauber & Mickes (2018), *JARMAC* 7, 370–378 [verified; LS-052]. With longer authentic lecture videos the benefits were limited to prequestioned information.
  - St. Hilaire, Chan & Ahn (2024), *Psychonomic Bulletin & Review*, preregistered meta-analysis [verified; LS-053].
  - Pan & Carpenter (2023), *Educational Psychology Review* 35(4), 97 (review) [verified; LS-054].
- **Effect size:** St. Hilaire et al.: specific effect g ≈ 0.54 (k = 97); general effect on non-prequestioned material g ≈ 0.04 (k = 91).
- **Boundaries:** The benefit is mostly **specific to the prequestioned information**. Most work is in labs, and the participants *wrote* answers. Whether a feed viewer's silent guess counts as a retrieval attempt is **untested**.
- **Design rule:** Open with the exact question the Short answers, e.g. "Is 0.999… less than 1?" or "Which is bigger: sin 30° in a small triangle or in a huge one?". Give 1.5–2 s of on-screen choices (A/B) before any explanation. Ask "comment your guess", which turns a silent guess into an overt one (hypothesis). The prequestion must target the key idea, because the effect barely spreads to other content.
- **Label:** **A** for specific benefit in labs. **C** for covert guessing in feeds.

### 4.2 Generation effect

- **Claim:** Information you generate is remembered better than information you only read.
- **Sources:** Bertsch, Pesta, Wiscott & McDaniel (2007), *Memory & Cognition* 35(2), 201–210, doi:10.3758/BF03193441 [verified; LS-055]. McCurdy et al. (2020), *Psychonomic Bulletin & Review*, meta-analysis on generation constraint [verified title; LS-056].
- **Effect size:** About 0.40 (445 effect sizes, 86 studies). Variability across moderators was substantial. Tighter generation constraints affect the size of the effect (McCurdy et al.).
- **Boundaries:** Most studies use word lists or simple facts. Generation must be feasible: if the viewer cannot produce anything, the benefit falls back on pretesting mechanisms.
- **Design rule:** Leave a constrained gap the viewer can fill, e.g. "3² + 4² = 9 + 16 = __". Pause about 1 s, then reveal. Use feasible, tightly constrained gaps, not open "derive this" prompts.
- **Label:** **A** for the basic effect. **C** for transfer to passive video.

### 4.3 Prediction specifically, and the role of surprise

- **Sources:** Brod, Hasselhorn & Bunge (2018), *Learning and Instruction* 55, 22–31, doi:10.1016/j.learninstruc.2018.01.013 [verified; LS-057]. Brod & Breitwieser (2019), *npj Science of Learning* 4, doi:10.1038/s41539-019-0056-y [verified; LS-058]. Brod (2021), "Predicting as a learning strategy", *Psychonomic Bulletin & Review* [title verified; volume and pages unverified; LS-059].
- **Findings:** Predicting, compared with post-hoc evaluation, improved learning of geography facts. Pupil-measured surprise appeared **only when a prediction had been made**, and its size tracked learning. Making a prediction raised curiosity about numerical facts.
- **Design rule:** Make the viewer commit to a prediction *before* the visual payoff. The surprise depends on the commitment.
- **Label:** **B** (a strong mechanism from a few labs).

### 4.4 Hypercorrection

- **Claim:** Errors made with **high confidence** are more likely to be corrected after feedback than low-confidence errors.
- **Sources:** Butterfield & Metcalfe (2001), *Journal of Experimental Psychology: Learning, Memory, and Cognition* 27(6), 1491–1494, doi:10.1037/0278-7393.27.6.1491 [verified; LS-060]. Metcalfe (2017), "Learning from errors", *Annual Review of Psychology* 68, 465–489, doi:10.1146/annurev-psych-010416-044022 [verified; LS-061].
- **Mechanism:** The mismatch between confidence and the correct answer drives attention to the feedback.
- **Boundaries:** Most evidence is with general-knowledge facts in adults. Feedback must be immediate and clear. Explaining the reasoning behind an error helps (Metcalfe).
- **Design rule:** Choose misconceptions that students hold *confidently*, such as (a+b)² = a² + b², 0.999… < 1, or "a bigger triangle has a bigger sine". State the wrong answer as the tempting one ("most people say…"). Show *why* it fails with a counterexample, then give the correct rule. Never leave the wrong statement as the last thing on screen.
- **Label:** **A** for factual hypercorrection. **B** for conceptual math misconceptions.

## 5. Curiosity and the information-gap theory

- **Claim:** Curiosity arises when attention falls on a gap in one's knowledge. It needs some prior knowledge and a gap that seems closeable. Curiosity states improve memory for the target information, and even for incidental information.
- **Sources:**
  - Loewenstein (1994), "The psychology of curiosity: A review and reinterpretation", *Psychological Bulletin* 116(1), 75–98 [venue confirmed via secondary sources; DOI 10.1037/0033-2909.116.1.75 model-knowledge-unverified; LS-062].
  - Kang, Hsu, Krajbich, Loewenstein, McClure, Wang & Camerer (2009), *Psychological Science* 20(8), 963–973 [verified; LS-063]. Curiosity correlated with caudate activity; curious participants spent scarce tokens or time to see answers. Higher curiosity was associated with better recall of answers, particularly after an incorrect guess, 1–2 weeks later.
  - Gruber, Gelman & Ranganath (2014), *Neuron* 84(2), 486–496, doi:10.1016/j.neuron.2014.08.060 [verified; LS-064]. Better memory for answers people were curious about **and** for incidental faces shown during high-curiosity states, at immediate and one-day tests.
  - Wade & Kidd (2019), *Psychonomic Bulletin & Review*, doi:10.3758/s13423-019-01598-6 [verified; LS-065]. Curiosity was best predicted by a learner's *estimate* of being close to knowing. Curiosity itself gave only a small boost to learning.
- **Effect size:** Mostly correlational within subjects, so no pooled effect size.
- **Boundaries:** These are trivia paradigms with adults. Curiosity is correlated with memory, but causality is weaker (Kang et al. is correlational). A gap that is too large (no prior knowledge) or too small produces little curiosity.
- **Design rules:**
  - Open with a gap the viewer *feels* close to closing: a familiar object and a surprising claim ("Every triangle's angles add to 180°… so why does this one on a ball add to 270°?").
  - Close the gap inside the same Short. An unresolved cliff-hanger used as a retention trick gives curiosity without learning and risks trust (§14).
  - Use the curiosity window: the key fact should come during or right after the gap, not after a long detour.
- **Label:** **B**.

## 6. Expectancy violation and surprise as triggers for learning

- **Claim:** Events that violate expectations make learners focus on, explore and learn about the violating object.
- **Sources:** Stahl & Feigenson (2015), *Science* 348(6230), 91–94, doi:10.1126/science.aaa3799 [verified; LS-066]. 110 eleven-month-olds; infants learned new information about objects that broke expectations, and explored them more (hypothesis testing). Brod et al. (2018) [LS-057]: surprise, measured by pupils, predicted learning after predictions in older learners.
- **Effect size:** Not captured.
- **Boundaries:** The core evidence is in **infants** and physical-object expectations. Extrapolating to adolescent mathematics is **C**. Surprise helps only if it is followed by an explanation; a violation without one is just a trick.
- **Design rule:** Build Shorts around a **genuine** mathematical surprise that is then explained. Examples: 0.999… = 1; points on a circle giving 1, 2, 4, 8, 16, then **31** regions (Guy 1988 [LS-090]); the Monty Hall answer; the birthday paradox; sin 30° being the same for every right triangle with a 30° angle. The surprise must come *after* a prediction (§4.3). Never fake a surprise with a mathematically false "gotcha".
- **Label:** **B** for prediction-linked surprise in older learners. **C** for the infant-based generalisation.

## 7. Refutation texts and conceptual change for misconceptions

- **Claim:** Explicitly stating a common misconception, refuting it, and giving a coherent correct explanation works better than giving the correct explanation alone.
- **Sources:**
  - Schroeder & Kucera (2022), *Educational Psychology Review* 34(2), 957–987, doi:10.1007/s10648-021-09656-z [verified; LS-067].
  - Danielson et al. (2024/2025), "The effectiveness of refutation text in confronting scientific misconceptions: A meta-analysis", *Educational Psychologist* 60(1), doi:10.1080/00461520.2024.2365628 [verified; LS-068]. Preregistered; 76 studies.
  - Guzzetti, Snyder, Glass & Gamas (1993), *Reading Research Quarterly* 28, 116–159 [verified via reference lists; LS-069].
  - Tippett (2010), review of two decades of refutation text research, *International Journal of Science and Mathematics Education* [partly verified; LS-070].
  - Zengilowski et al. (2021), critical review of the refutation text literature, *Educational Psychologist* 56(3), 175–195 [partly verified; LS-071].
  - Posner, Strike, Hewson & Gertzog (1982), *Science Education* 66(2), 211–227, doi:10.1002/sce.3730660207 [verified; LS-072] (conceptual change theory: dissatisfaction, then intelligible, plausible and fruitful alternatives).
  - Video-specific: Muller, Bewes, Sharma & Reimann (2008), "Saying the wrong thing: improving learning with multimedia by including misconceptions" [partly verified, venue unconfirmed; LS-073]. N = 364 physics students. The misconception-refuting video gave effect sizes of about 0.79 (dialogue about 0.83) versus plain exposition (secondary); low-prior-knowledge students gained most.
  - Math-specific: Adams, McLaren, Durkin, Mayer, Rittle-Johnson, Isotani & van Velsen (2014), *Computers in Human Behavior* 36, 401–411, doi:10.1016/j.chb.2014.03.053 [verified; LS-074]. With decimal erroneous examples (find, explain and fix the error), there was no difference immediately but **d = .62 on a one-week delayed test**.
- **Effect size:** Schroeder & Kucera: g = 0.41 (44 comparisons, n = 3,869), consistent across contexts. Danielson et al.: a consistent significant advantage, and none of 26 moderators changed it.
- **Boundaries:** Most studies use **science** texts, not mathematics. Zengilowski et al. raise methodological confounds; for example, refutation texts are often longer or better written than the control texts. Barbieri et al. (2023) found incorrect-only worked examples did *less* well than correct-only examples (§8). So the error must be paired with the correct model.
- **Design rule (the "refutation Short" template):**
  1. **Activate:** "Many people think (a+b)² = a² + b²."
  2. **Refute explicitly:** "That's false." Show a numeric counterexample: (2+3)² = 25, but 4 + 9 = 13.
  3. **Explain why with a picture:** the square of side a+b has two extra a·b rectangles.
  4. **State the correct rule, and end on it:** (a+b)² = a² + 2ab + b².
  - The wrong statement appears once, is clearly marked as wrong (a strike-through, a consistent "myth" colour), and is never the final frame or the thumbnail text on its own.
- **Label:** **A** for refutation text in science. **B** for math and video transfer.

## 8. Worked examples and the expertise-reversal effect

- **Claim:** For novices, studying worked examples beats solving equivalent problems unaided. As expertise grows, the same guidance becomes redundant and can hurt (expertise reversal). Gradually fading the worked steps bridges the two.
- **Sources:**
  - Sweller & Cooper (1985), *Cognition and Instruction* 2, 59–89 [verified; LS-075] (algebra).
  - Barbieri, Miller-Cotto, Clerjuste & Chawla (2023), "A meta-analysis of the worked examples effect on mathematics performance", *Educational Psychology Review* 35, article 11, doi:10.1007/s10648-023-09745-1 [verified; LS-076].
  - Renkl & Atkinson (2003), *Educational Psychologist* 38, 15–22 [verified; LS-077]. Atkinson, Renkl & Merrill (2003), *Journal of Educational Psychology*, on fading plus self-explanation [verified via snippet; LS-078].
  - Kalyuga, Ayres, Chandler & Sweller (2003), "The expertise reversal effect", *Educational Psychologist* 38(1), 23–31 [verified; LS-079]. Kalyuga (2007), *Educational Psychology Review* 19(4), 509–539, doi:10.1007/s10648-007-9054-3 [verified; LS-080].
- **Effect size:** Barbieri et al.: g = 0.48 on mathematics outcomes (43 articles, 55 studies, 181 effects, mostly middle-school algebra and geometry). **Correct-only** examples gave larger effects than incorrect-only or mixed examples. Adding self-explanation prompts *reduced* the effect in that pool. The effect was medium whether examples were used for initial acquisition or practice.
- **Boundaries:** Expertise reversal: material that helps novices can hurt more knowledgeable learners. Fading benefits near transfer reliably and far transfer less so (Atkinson et al. 2003).
- **Design rules:**
  - The default Short is **one fully worked, correct example**, with every algebraic step shown (no skipped steps), each step tied to a visual reason.
  - Use paired examples across a series, so a later Short shows a near-variant with one step blanked for the viewer to predict (fading plus prediction).
  - For "advanced" Shorts (Algebra II, GCSE Higher, NCERT Class 10 board-level), skip the basic steps the audience already has (expertise reversal). Signal the intended level in the title or first frame, e.g. "GCSE Higher".
  - Use incorrect examples only inside the refutation template (§7), always next to the correct model.
- **Label:** **A**.

## 9. Visual proofs and "proofs without words": benefits and the risk of over-generalising

- **Claim (benefit):** Visual arguments can make *why* a result is true intelligible and convincing. Small studies with secondary and university students report gains in understanding and proof skills.
- **Claim (risk):** Students already over-trust empirical and pictorial evidence. One picture is one case. Without an explicit account of generality, learners may (a) take a specific diagram as proof for all cases, (b) generalise wrongly from a pattern, or (c) fail to read the picture at all.
- **Sources:**
  - Nelsen, *Proofs Without Words* (MAA, 1993; and later volumes) [verified as a recognised collection; Nelsen himself notes the pictures are not formal proofs; LS-081].
  - Hanna & Sidoli (2007), "Visualisation and proof: a brief survey of philosophical perspectives", *ZDM* 39, 73–78, doi:10.1007/s11858-006-0005-0 [verified; LS-082].
  - Inglis & Mejía-Ramos (2009), "On the persuasiveness of visual arguments in mathematics", *Foundations of Science* 14(1–2) [verified; LS-083]. A visual argument **with a short accompanying text** was rated significantly more persuasive by mathematicians and students than the image alone.
  - Bardelle (2010), "Visual proofs: an experiment", CERME6 Proceedings, 251–260 [verified; LS-084]. Students struggled with visual proofs because of limited geometric knowledge and hard-to-read images.
  - Healy & Hoyles (2000), "A study of proof conceptions in algebra", *JRME* 31(4), 396–428 [verified; LS-085]. Empirical arguments dominated high-attaining 14–15-year-olds' own proofs.
  - Chazan (1993), *Educational Studies in Mathematics* 24, 359–387 [verified; LS-086]. Geometry students viewed empirical evidence as proof and deductive proof as "just evidence".
  - Mason & Pimm (1984), "Generic examples: Seeing the general in the particular", *ESM* 15 [verified; LS-087]. Learners may not see a particular example as representing the general case.
  - Presmeg (2006), PME Handbook chapter on visualisation research, 205–235 [verified; LS-088].
  - Small PWW intervention studies: An-Najah University Journal for Research – B, 26(2), N = 153, quasi-experimental (gains in mathematical thinking and achievement) [authors not captured; LS-089]. A search summary also described a mixed-methods study with 25 Turkish ninth-graders reporting better understanding of where formulas come from. Its citation could not be pinned down, so it is not in the register.
  - Guy (1988), "The strong law of small numbers", *American Mathematical Monthly* 95, 697–712 [verified; LS-090] (patterns that hold for small cases and then fail, e.g. 1, 2, 4, 8, 16, 31 circle regions).
- **Effect size:** No meta-analysis of proofs without words was found. Intervention studies are small and quasi-experimental.
- **Boundaries:** The benefit depends on the learner having enough geometric knowledge to *read* the diagram (Bardelle).
- **Design rules:**
  1. **Generic, not particular:** label sides with letters (a, b, n), not only numbers. Then **morph the parameter** (animate a and b changing) so the viewer sees that the argument does not depend on the specific picture. This is one place where animation does real work (§3).
  2. **Say the generality aloud and on screen in one line:** "This works for any a and b, because we only used the fact that both pieces are squares." This uses the text-plus-image persuasion effect (Inglis & Mejía-Ramos).
  3. **Name the status:** "The picture shows *why*; the algebra shows it *always* works." Add a one-line algebraic check where feasible.
  4. **Inoculate:** run occasional "pictures can lie" Shorts, such as the missing-square puzzle or the 31-regions pattern, so the audience learns that a convincing picture is not a proof.
  5. **Readability first:** high contrast, few elements, and pre-training of the shapes (§1.6).
- **Label:** **B** (benefit: weak to moderate evidence. Risk of over-generalisation: well documented in the proof literature).

## 10. Dual coding (Paivio)

- **Claim:** Verbal and non-verbal (imagery) information are processed in separate but linked systems. Information encoded in both is more retrievable. This is the theoretical root of Mayer's multimedia principle (words plus pictures beat words alone).
- **Sources:** Paivio (1971), *Imagery and Verbal Processes*; Paivio (1986), *Mental Representations* [model-knowledge-unverified; LS-091]. Clark & Paivio (1991), "Dual coding theory and education", *Educational Psychology Review* 3(3), 149–170 [verified; LS-092].
- **Effect size:** Clark & Paivio is a theoretical review. For the applied "multimedia principle", Mayer reports large median effects, but the figure was not confirmed in this session.
- **Boundaries:** Dual coding is a framework, not a single tested effect. Popular "learning styles" claims are **not** dual coding and are not supported. Pictures help only if they are relevant and integrated (contiguity, coherence).
- **Design rule:** Every Short pairs **one** spoken statement with **one** visual representation of the same idea at the same time. Example: "the gradient is rise over run" said exactly as a rise arrow and a run arrow are drawn on the line. Do not show a picture that says something different from the narration.
- **Label:** **A** for words plus relevant pictures beating words alone. **B** for dual coding theory as the explanation.

## 11. Video length, engagement, and short-form / micro-learning video

- **Sources:**
  - Guo, Kim & Rubin (2014), "How video production affects student engagement: An empirical study of MOOC videos", ACM Learning@Scale, 41–50, doi:10.1145/2556325.2566239 [verified; LS-093]. 6.9 million edX viewing sessions. Engagement was measured as watch time and attempts at follow-up problems, **not learning**. Shorter videos were much more engaging, with a sharp drop after about 6 minutes (secondary). Khan-style tablet drawing and informal talking heads were more engaging than polished lecture recordings.
  - Brame (2016), *CBE—Life Sciences Education* 15(4), es6, doi:10.1187/cbe.16-03-0125 [verified; LS-094]. Guidance: keep videos brief and goal-focused, use signalling, pair them with guiding questions.
  - Duration evidence is inconclusive. A Harvard CHDS brief finds no conclusive evidence for an optimal duration [LS-095]. A UBC review blog notes that the 5–15 minute guideline is "more received wisdom than well supported" [LS-096]. Zhang, Wang, Bem-Haja, Li, Shi & Chiu (2026, arXiv:2608.06932) is a bibliometric mapping of 2,169 educational short-video records [verified; LS-097]. Representative duration was available for only 511 records. It cautions against a universal length rule and against pooling studies just because they are labelled "short video".
  - Short-form / TikTok-specific:
    - A 2025 systematic review of TikTok in higher education, *Interactive Learning Environments*, doi:10.1080/10494820.2025.2564736 [verified URL; authors not captured; LS-098]. It mostly covers quasi-experimental, small, short-term studies in language learning, business and medicine, many of them about students *making* videos.
    - Stavrinou et al. (2025), "The Reel Deal: LLM-generated short-form educational videos", CHIGreece 2025, doi:10.1145/3749012.3749048 [verified; results not confirmed; LS-099].
    - An observational study of fraction videos on TikTok (*EMTEIA*, Brazil) [LS-100]. Clips under 1 minute drew the most views and the best retention metrics, but this is **platform retention, not learning**.
    - A microlearning meta-analysis in higher education (Senandheera et al. 2024, *Journal of Multidisciplinary & Translational Research*): mean difference 12.6 exam points favouring microlearning (n = 344 vs 310) [LS-101]. This is a small, lower-tier venue.
  - Video in general (not short-form): Noetel, Griffith, Delaney, Sanders, Parker, del Pozo Cruz & Lonsdale (2021), "Video improves learning in higher education: A systematic review", *Review of Educational Research* 91(2), 204–236, doi:10.3102/0034654321990713 [verified; LS-103]. 105 randomised trials, N = 7,776. Replacing existing teaching with video gave g = 0.28; **adding** video to existing teaching gave g = 0.80. Video was more effective for skills than for knowledge. The authors flag possible publication bias. This supports Shorts as an **addition** to teaching, not a replacement.
  - Possible cost of feed context: Chiossi, Haliburton, Ou, Butz & Schmidt (2023), "Short-form videos degrade our capacity to retain intentions", CHI '23, doi:10.1145/3544548.3580778 [verified; LS-102]. N = 60. A TikTok-style condition impaired prospective memory; Twitter and YouTube conditions did not.
- **Effect size:** No meta-analytic effect size for a 30–60 s video's effect on learning was found.
- **What transfers:** "Shorter is more engaging" (watch-through) is well supported for MOOCs and is consistent with platform data. "Shorter teaches better" is **not** established. Rapid context switching in a feed may reduce what is retained.
- **Design rules:**
  - One idea per Short. The Short is an entry point and a retrieval cue, not a full lesson.
  - Close the loop: a playlist or series link to the full explanation, practice items, or a longer video.
  - The goal metric is "can state the key idea" (a comprehension check), alongside retention graphs.
  - Avoid features that maximise context switching, such as rapid jump cuts unrelated to the mathematical step.
- **Label:** Engagement–length relation **B**. Learning benefit of 30–60 s Shorts **C**.

## 12. Seductive details

- **Claim:** Interesting but irrelevant additions (anecdotes, images, sounds) reduce learning of the core content.
- **Sources:** Harp & Mayer (1998), "How seductive details do their damage: A theory of cognitive interest in science learning", *Journal of Educational Psychology* 90(3), 414–434 [verified; LS-128]. Rey (2012) [LS-010], Sundararajan & Adesope (2020) [LS-011] and Moreno & Mayer (2000) [LS-127]: see §1.1.
- **Mechanism and boundaries (Harp & Mayer, via secondary summaries):** Seductive details placed **early** prime an unsuitable schema that the learner then uses to organise the lesson. Adding highlighting, learning objectives or signalling did **not** remove the harm. The original material was a lightning lesson with university students.
- **Design rule:** See §1.1. A "fun fact" or real-world hook is fine only if it **is** the mathematics. For example, "your phone's GPS solves this triangle" is acceptable if the Short then uses that triangle; a "cool fact about Pythagoras' cult" is not. Never put an off-topic hook in the first seconds, which is exactly where it does most damage (Harp & Mayer's early-placement finding).
- **Label:** **A** (direction); **B** (size).

## 13. Spaced and interleaved exposure across a series

- **Claims:**
  - **Spacing:** Spreading exposures over time produces better long-term retention than massing them. The best gap grows with how long the material must be retained.
  - **Retrieval practice:** Being tested, and answering, beats re-studying.
  - **Interleaving:** Mixing problem types that must be told apart beats blocking by type, especially when the categories look alike.
- **Sources:**
  - Cepeda, Pashler, Vul, Wixted & Rohrer (2006), "Distributed practice in verbal recall tasks: A review and quantitative synthesis", *Psychological Bulletin* 132(3), 354–380, doi:10.1037/0033-2909.132.3.354 [verified; LS-110]. 839 assessments in 317 experiments. The gap that maximises retention increased as the retention interval increased.
  - Dunlosky, Rawson, Marsh, Nathan & Willingham (2013), *Psychological Science in the Public Interest* 14(1), 4–58, doi:10.1177/1529100612453266 [verified; LS-114]. Distributed practice and practice testing rated **high utility**; interleaving rated **moderate**, because evidence was more limited.
  - Adesope, Trevisan & Sundararajan (2017), "Rethinking the use of tests: A meta-analysis of practice testing", *Review of Educational Research* 87(3), 659–701, doi:10.3102/0034654316689306 [verified; LS-115]. 118 articles, 272 effects. Practice tests beat restudying and all other comparison conditions.
  - Brunmair & Richter (2019), "Similarity matters: A meta-analysis of interleaved learning and its moderators", *Psychological Bulletin* 145(11), 1029–1052, doi:10.1037/bul0000209 [verified; LS-111]. 59 studies, 238 effects. The overall effect was moderate; g = 0.42 is reported by a citing paper (secondary). Interleaving helped more when categories were **similar to each other** and **varied within**, and for more complex material. A corrigendum notes it showed only a **small** positive effect for mathematical tasks on procedural knowledge.
  - Rohrer & Taylor (2007), "The shuffling of mathematics problems improves learning", *Instructional Science* 35(6), 481–498, doi:10.1007/s11251-007-9015-8 [verified; LS-113].
  - Rohrer, Dedrick, Hartwig & Cheung (2020), "A randomized controlled trial of interleaved mathematics practice", *Journal of Educational Psychology* 112(1), 40–52 [verified; LS-112]. 787 grade-7 students in 54 classes. Scores were 61% vs 38% on a test one month later, d = 0.83. Interleaving took more time.
- **Boundaries:**
  - These are *practice* and *study* schedules that the learner or teacher controls. A Shorts channel cannot control *when* a viewer sees anything; the recommendation algorithm decides, and viewers arrive mid-series.
  - Interleaving's benefit in mathematics comes from learners having to *choose the method*. A single Short that only shows one method gives no interleaving benefit.
- **Design rules (series level; implementation label C):**
  1. **Planned callbacks:** each core idea gets 2–4 later "remember this?" appearances inside other Shorts, at widening gaps (for example, about one week, then about one month; the exact gaps are a heuristic). Example: the (a+b)² area picture reappears inside the quadratics Shorts.
  2. **Retrieval Shorts:** a "10-second quiz" format: pose a question from an earlier Short, pause, then reveal. These are the closest a channel can get to practice testing.
  3. **"Which tool?" Shorts:** show three look-alike problems (Pythagoras vs SOH-CAH-TOA vs similar triangles; mean vs median; P(A and B) vs P(A or B)). The viewer must pick the method before any solving. This is interleaving where it matters most: on confusable categories.
  4. **Playlists in order:** numbered parts and pinned links give viewers who *do* binge a spaced, ordered path. Measure whether they use it.
- **Label:** **A** for spacing, testing and math interleaving as learning effects. **C** for how far a Shorts series can deliver them.

## 14. Trust and credibility of educational video

- **Evidence found:**
  - **Voice quality affects trust more than learning:** Chiou et al. (2020) [LS-028]; Schroeder et al. (2021) [LS-029] (§1.9).
  - **A consistent presenter predicts channel popularity:** Welbourne & Grant (2016), "Science communication on YouTube: Factors that affect channel and video popularity", *Public Understanding of Science* 25(6), 706–718, doi:10.1177/0963662515572068 [verified; LS-120]. A consistent presenter across videos was a major driver of channel popularity. This is popularity, not measured trust.
  - **People judge online credibility by heuristics:** Metzger & Flanagin (2013), "Credibility and trust of information in online environments: The use of cognitive heuristics", *Journal of Pragmatics* 59, 210–220, doi:10.1016/j.pragma.2013.07.012 [verified; LS-121]. The specific heuristic list (reputation, endorsement, consistency, expectancy violation, persuasive intent) is model-knowledge-unverified.
  - **Learners are poor judges of quality:** health-professions students *overrated* the source credibility and educational quality of low-quality YouTube videos compared with experts (*Frontiers in Education*, 2024, doi:10.3389/feduc.2024.1354827) [verified; authors not confirmed; LS-124]. So viewers will not reliably catch our errors; we must.
  - **Accuracy of existing math videos:** Thurm (2025), *Frontiers in Education*, doi:10.3389/feduc.2025.1509019 [verified; LS-122]. It reviewed the 150 most-viewed English explanation videos on fraction multiplication, Pythagoras and intersecting linear functions. They were generally mathematically accurate, but often weak on conceptual meaning, linking representations and real-world connections. This is the gap the channel can fill. By contrast, Şengil Akar (2023) found frequent inaccurate representations in Turkish preschool counting videos [LS-126].
  - **What students like:** Shoufan (2019), *Computers & Education* 134, 132–144, doi:10.1016/j.compedu.2019.02.008 [verified; LS-123]. Students' reasons for liking or disliking videos clustered as: explanation, technical presentation, content, voice and language, efficiency, interestingness. Student ratios tracked online like ratios (R² ≈ .91).
  - **Authority cues:** Inglis & Mejía-Ramos (2009), *Cognition and Instruction* 27(1), 25–50 [verified; LS-129]. A mathematical argument was rated more persuasive when attributed to an expert mathematician, mainly when there was already uncertainty about it.
  - **AI-voice disclosure:** only industry or radio research was found. Listeners could not tell AI voices from human ones blind, and disclosure shifted opinions in both directions [LS-125; T4]. No peer-reviewed study of disclosed AI narration in *educational* video was found.
- **Boundaries:** There is no direct study of trust in 30–60 s math Shorts. Popularity, liking and persuasiveness are proxies for trust, not measures of it.
- **Design rules:**
  1. **Zero-error gate:** every Short passes the repository's verification and concept review before publishing. A single viral error costs more trust than a good video earns. Precision words matter: "for a right-angled triangle", "in degrees", "for x ≠ 0".
  2. **Deliver what the title promises within the video:** no clickbait gap left open (§5). A gap left open is an expectancy violation against the channel.
  3. **A consistent identity:** the same voice, palette, characters and series numbering (Welbourne & Grant; voice continuity, §1.9).
  4. **Show the receipts lightly:** name the curriculum strand in the description (e.g. "GCSE Higher: circle theorems", "NCERT Class 10 Ch. 10"). Pin a corrections comment, and keep a public corrections log.
  5. **Disclose AI narration** as YouTube's synthetic-content policy requires. That policy is model-knowledge-unverified, so check the current rules before launch. Monitor comments for trust reactions rather than assuming a direction.
  6. **Conceptual "why", linked representations:** Thurm (2025) shows this is what popular videos lack. It is a differentiator and plausibly a credibility builder (hypothesis).
- **Label:** **B** for voice affecting trust and learners misjudging quality. **C** for the specific Shorts trust rules.

## 15. The design rules with the strongest evidence (ranked)

These are ranked by the strength of the underlying evidence, not by expected effect in a Short. Every rule still carries the transfer caveat at the top of this file.

| # | Design rule for a Neutron & Numbers Short | Basis | Label |
|---|---|---|---|
| 1 | **Cut the extraneous:** no background music under narration, no decorative motion, no off-topic facts or hooks, especially at the start. | Moreno & Mayer 2000; Harp & Mayer 1998; Rey 2012; Sundararajan & Adesope 2020 (g ≈ −0.33) | A |
| 2 | **Label on the object, speak on the frame:** put text next to what it names, and time the narration to the visual change. | Ginns 2006 (spatial d ≈ 0.85, larger for complex material) | A |
| 3 | **Narrate the visuals; show mathematics, not sentences:** key terms and equations on screen, no burned-in verbatim subtitles. Provide captions viewers can turn on. | Ginns 2005; Wang et al. 2016 (d ≈ 0.24–0.25); Adesope & Nesbit 2012 | A (modality) / B (redundancy) |
| 4 | **Signal with consistent colour and timed highlights:** one hue per quantity across the series; highlight what is being said, one cue at a time. | Schneider et al. 2018 (g ≈ 0.53 / 0.33); Richter et al. 2016 | A |
| 5 | **One fully worked, correct example, every step shown:** fade steps in follow-up Shorts, and tag the level to respect expertise reversal. | Barbieri et al. 2023 (math g = 0.48); Sweller & Cooper 1985; Kalyuga et al. 2003 | A |
| 6 | **Animate only the change that *is* the concept:** one motion at a time, with completed steps staying on screen (no transient loss). | Höffler & Leutner 2007 (d = 0.37; representational 0.40); Berney & Bétrancourt 2016; Castro-Alonso et al. 2019; Leahy & Sweller 2016 | A (B for transience) |
| 7 | **Refute the misconception explicitly:** name the tempting wrong idea, break it with a counterexample, explain with a picture, end on the correct rule. | Schroeder & Kucera 2022 (g = 0.41); Danielson et al. 2024; Muller et al. 2008 (video); Adams et al. 2014 (math, delayed d = .62) | A (science text) / B (math video) |
| 8 | **Conversational, second-person, polite script.** | Ginns, Martin & Marsh 2013 (retention d = 0.30, transfer d = 0.54; robust in short lessons) | A |

**Next tier: strong lab evidence, uncertain transfer to the feed.**
- **Open with a prequestion on the key idea, then reveal:** St. Hilaire et al. 2024, g ≈ 0.54 for the specific item; Carpenter & Toftness 2017 used video. Untested for silent guessing in a feed.
- **Series-level spacing, retrieval Shorts and "which tool?" interleaving:** Cepeda et al. 2006; Adesope et al. 2017; Rohrer et al. 2020, d = 0.83. The channel cannot control when viewers watch.
- **Segmenting into visible beats:** Rey et al. 2019.
- **Pre-training "Part 0" Shorts:** Mayer et al. 2002.

**Explicitly unproven (label C):** that a 30–60 s Short produces durable learning on its own; any optimal length; that curiosity hooks or surprise improve retention for adolescents in a feed; and that AI-narration disclosure helps or hurts trust.

---

## Appendix: verification summary and register legend

**Register tiers** (column `tier` in `learning_sources.csv`):
- **T1:** peer-reviewed meta-analysis or systematic review.
- **T2:** peer-reviewed primary study or journal review.
- **T3:** book, handbook chapter, conference proceedings, or a recognised professional body (EEF, NCETM, APA).
- **T4:** preprint, thesis, industry report, blog, teaching resource, or low-tier venue.

**Counts as of 2026-10-31:** 179 register rows (106 learning-science LS-xxx, 73 misconception MC-xxx).
- 137 are **verified**: authors, year and venue confirmed by search.
- 41 are **partly verified**: existence confirmed, but some details (DOI, pages, co-authors, or the exact finding) come from citing papers or memory. The `evidence_quality` column says which.
- 1 is **model-knowledge-unverified**: Paivio's 1971/1986 books.
- 11 further inline details in the two markdown files are tagged model-knowledge-unverified (several DOIs, YouTube's synthetic-content policy, two teacher-reported misconceptions, and similar). Re-check any number before quoting it on screen or in a description.

Recompute the counts from the playbook root with:

```
python3 -c "import csv;r=list(csv.DictReader(open('research/source_register/learning_sources.csv')));import collections;print(collections.Counter(x['evidence_quality'].split(';')[1].strip().split(' ')[0] for x in r))"
```
