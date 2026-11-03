# Editing notes for the hyperbolic functions film

**Sources.** These notes come from three places:
- our own measured study of the reference (`../calculus_what_is/research/REFERENCE-STUDY.md`);
- what the calculus film taught us when we built and audited it;
- a short web review of explainer-editing advice, listed at the end.

**The reference recording.** The owner's screen recording of the reference (Median, "Giải tích là gì?") is not in this session's container. This new session started with a fresh disk. The frame-level numbers below are the ones measured from it on 1 Nov 2026. If the owner re-uploads the recording, the study can be redone frame by frame.

## 1. What the reference does that we keep

1. **Long continuous takes.** The camera drifts and pushes in, and there are few hard cuts. The maths stays on screen while it changes.
2. **The maths becomes the set.** A curve turns into ground the figure stands on.
3. **Restrained character time.** About 12 % of the reference is figure time, spent only where a body helps: carrying, pushing, pointing.
4. **A converging table or picture in every part.**
5. **Real-time motion.** There is no cartoon snap, and holds keep a little sway.

## 2. What the calculus film taught us (from its stills review and audits)

| Problem we saw | Rule for this film |
|---|---|
| Plots sat in the left two thirds with an empty right third until a card arrived. | Compose to the centre. Graphs fill the frame, and formulas sit in the space the graph leaves, never in a floating card by default. |
| Several labels at 20–26 px were unreadable on a phone. | No text under 30 px at 1080p. Formulas are 60–110 px, set in Latin Modern (the textbook face the owner's thumbnail reference uses). |
| Cards and panels piled up (table, slider, inset, labels). | One focal element at a time. A new element replaces the old one rather than joining it. |
| Two near-freezes (empty pre-roll, static end screen). | Every shot starts with something already moving, and every hold has drift. The audit gate stays at 0 freezes. |
| Shots were joined by pans and dissolves, so they read as cuts. | Join with a **transform**: the object of one beat becomes the object of the next (a curve flips into the next curve; the circle morphs into the hyperbola; the hyperbola becomes the circle again at the end). |
| Captions covered the bottom of the frame. | Keep the bottom 13 % free of key text: YouTube captions and the progress bar sit there. |

## 3. Web review: what the editing advice agrees on

The sources are creator guides, not controlled studies, so we treat them as heuristics:
- **Reset attention regularly.** Pattern interrupts are a change of visual, audio or pace. Suggested intervals run from 15–30 s to 30–60 s for explainers, and the first one should land around 25–35 s. *Our plan:* a word-keyed change every 3–6 s inside a beat, and a new space or representation every 20–40 s (the act structure below).
- **Use motion graphics where they explain.** Their biggest effect is in hooks and explainer sections. Over-flashy animation reads as cheap. *Our plan:* no motion without meaning, and every flip, sweep and morph is the maths.
- **Ask before you reveal.** Make viewers curious before showing the answer. *Our plan:* a "?" beat before each answer the narration sets up ("Why?", "So why is this one special?").
- **Show one idea several ways.** Algebraic, geometric and intuitive views of the same idea. *Our plan:* each formula is colour-linked to its graph or geometry, and both are on screen at once.
- **Keep the house style consistent.** One palette, one type system, one animation speed across every scene.

## 4. Pattern-interrupt map (from the measured narration)

| Time | New space or representation |
|---|---|
| 0:00 | Cold open: the payoff picture (a lantern sweeping a hyperbolic sector over a night lake) |
| 0:06 | Chalkboard: "the worst possible way" |
| 0:26 | The board formula falls back; the lake world and the geometry behind it appear |
| 0:30 | Three curves from one: flips in the mirror and in the water |
| 0:44 | cos x and its mirror (even) |
| 1:02 | Pip's elastic: the halfway trick on an arbitrary f |
| 1:32 | The proof on the board (terms swap) |
| 1:57 | e^x: the two halves, Pip marking halfway points |
| 3:02 | Taylor series cards, split by parity |
| 3:31 | Differentiate: the power drops and the factorial cancels |
| 3:55 | Geometry: circle and hyperbola, one sign apart (the morph) |
| 5:20 | "Satisfying, but…": other travellers on the hyperbola |
| 5:38 | The lantern sweeps area on the circle |
| 6:32 | The lantern sweeps area on the hyperbola |
| 7:04 | Euler beside ours |
| 7:58 | y → iy: the hyperbola becomes the circle |
| 8:13 | The coin: circle on one face, hyperbola on the other |

## Sources

- Wyzowl, "Stop the Scroll: 9 Proven Ways to Grab Attention Fast": https://wyzowl.com/catch-attention/
- AIR Media-Tech, "Why motion graphics can double your YouTube retention": https://air.io/en/audience-growth/why-investing-in-motion-graphics-can-double-your-viewer-retention
- Autonolab, "Pattern interrupts: resetting attention every 30 seconds": https://blog.autonolab.com/blog/2025-10-01-pattern-interrupts-resetting-attention-every-30-seconds/
- Creator Essentials glossary, "Pattern Interrupt": https://www.creatoressentials.com/glossary/pattern-interrupt/
- Cursa, "Pacing and Beat Design: Writing YouTube Scripts That Move": https://cursa.app/en/page/pacing-and-beat-design-writing-youtube-scripts-that-move
- QuantumSketch, "Animations for Your Math YouTube Channel": https://blog-quantumsketch.pages.dev/math-youtube-animations/
- Manim video skill notes (Hermes agent docs): https://hermes-agent.nousresearch.com/docs/user-guide/skills/bundled/creative/creative-manim-video
- Hyperbolic sector area references: GeoGebra, "Exploring areas with hyperbolic and trigonometric functions": https://www.geogebra.org/m/uv8zutze; University of Melbourne applets: https://melbapplets.ms.unimelb.edu.au/2023/02/01/exploring-areas-with-hyperbolic-and-trigonometric-functions/
