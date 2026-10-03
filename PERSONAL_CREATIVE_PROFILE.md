# Shekhar's math-video creative profile

This file contains stable personal preferences. Project-specific art direction
belongs in that project's `design/ART-DIRECTION-BRIEF.md` and
`design/STYLE-MANIFEST.json`.

## Desired viewer experience

- The first five seconds expose the real mathematical puzzle and a visible
  contradiction, experiment, or prediction.
- Narration and visual operations feel causally locked, not merely simultaneous.
- Mathematical objects persist and transform; the video should not feel like a
  sequence of attractive slides.
- Long explanations contain active, meaningful visual holds without distracting
  the viewer from reading.
- The finished work should feel like a carefully directed premium educational
  film, with 3Blue1Brown-level conceptual continuity but an original identity.

## Visual preferences

- Prefer open compositions, physical geometry, measured diagrams, controlled
  negative space, and equations that grow from the figure.
- Build every visible foreground component—not merely the currently important
  ones—as an independently addressable layer at the smallest semantically useful
  level. This applies to every topic and every visual medium. Follow
  `UNIVERSAL_LAYERING_STANDARD.md`.
- Let spoken words control those layers in real time: create, emphasize, zoom,
  recolor, trace, transform, or retire the exact object being named while the
  rest of the composition stays stable and readable.
- Prefer object-local focus and semantic camera moves over scaling an entire
  matrix, equation, diagram, or scene. Preserve object identity across each
  focus change so explanation feels continuous rather than slide-based.
- Use subject-derived dynamic backgrounds and material texture when they remain
  subordinate to the explanation.
- Use more than one light/dark visual family across the channel.
- Prefer restrained, mature palettes with contrast-safe ink and limited accents.
- Let camera changes, material response, strokes, cuts, folds, flow, and
  accumulation control attention.

## Avoid

- Generic navy background plus neon cyan/gold/magenta Manim styling.
- Glowing rings, decorative particles, persistent rails, status dashboards,
  rounded text cards, pill labels, and headings that restate the narration.
- Color fills that reduce text contrast or obscure geometry.
- Text touching text, leaders, curves, axes, braces, or frame boundaries.
- Broad crossfades between unrelated scenes in the same screen zone.
- Complete formulas appearing before their spoken dependencies.
- Flattened foreground text, equations, matrices, figures, images, footage, or
  composite assets that prevent word-level highlighting of their independently
  discussed parts.
- Static teaching states, random motion, or background movement used to disguise
  missing explanation.

## Interaction defaults

- `AUTO`: infer the strongest style and proceed; ask only about a true blocker.
- `STYLE CHECK`: after inspecting the project, offer three complete identities
  and ask no more than three short questions.
- When speed is requested, use versioned narration-locked reels, render one
  proof, batch corrections, and render the master once.
- Keep progress updates short and report outcomes rather than renderer logs.

## Variation policy

Before choosing a new identity, inspect `STYLE_HISTORY.json`. The new video must
change at least three of:

- substrate or light/dark mode;
- dominant hue family;
- typography pairing;
- mathematical background behavior;
- transition vocabulary;
- focus device;
- composition architecture.

Do not change semantic color roles midway through one video merely to create
variety.

## Release expectation

Deliver upload master, proof, cover, captions when applicable, editable source,
fact check, contact sheets, transition audit, QA report, and postmortem. No
master is approved with incorrect mathematics, synchronization failure,
overlap, clipping, unreadable fills, unexplained long low-motion intervals, or
decode errors.
