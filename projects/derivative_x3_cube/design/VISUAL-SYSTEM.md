# Visual system — "Nudge Studio"

## Canvas and safe areas

- Canvas 1920 × 1080, 30 fps (proof 960 × 540, **same** 30 fps and same time-based updaters)
- Horizontal safe margin 96 px · vertical safe margin 54 px
- Reserved bottom UI band: y > 950 (no essential evidence)
- End-screen reserve (last 9 s): x 1130–1824, y 160–840 stays calm

## Semantic palette

| Role | Color | Redundant cue |
|---|---|---|
| Background | void `#0C0813` → `#261B38` radial | — |
| Structure / ink | bone `#F4EEE4` | weight and size |
| Context | bone at 28–35% | opacity, dashed outline |
| **Nudge / what survives** | chartreuse `#D8F43D` (lit `#EFFF7A`, shade `#93AE1C`) | emissive glow + thickness |
| Negligible (rods, speck, dx², dx³) | ghost bone, dashed outline | dash + 28% opacity; dissolves to dust |
| Cube body | porcelain lilac: top `#ECE6F4`, left `#B9B0CC`, right `#8E84A8` | shading by face orientation |
| Resolved result | the accent itself (3x² *is* the slabs) | persists as the title equation |
| Invalid / error | none used (no red anywhere in this film) | — |

Max two saturated accents on any frame: only chartreuse is saturated. Grayscale audit: the slabs stay findable by luminance (accent is brighter than all faces).

## Typography

| Role | Typeface | Min size at 1080p |
|---|---|---:|
| Readout numerals, titles | Inter Display ExtraBold / Bold | 96 px (readout), 56 px (heads) |
| Variables x, d | STIX Italic | 56 px |
| Digits and operators in equations | STIX Regular | 56 px |
| Labels, dimensions, units | IBM Plex Mono Medium | 26 px |

No text on rounded cards or pills. Open typography only; enclosing shapes appear only where they encode a measured region (the accounting bar, the magnifier lens, the graph panel).

## Geometry (world units; 1 unit ≈ 190 px at the hook camera)

- Cube side 2, anchored at the origin corner; slab thickness 0.01 (to scale, ≈ 1.9 px)
- Main curve width 5 px; tangent width 4 px, extended line (not the secant-like point segment)
- Point radius ≥ 9 px; arrowheads ≥ 14 px; dimension brackets 2 px with 10 px end ticks
- Lens diameter 280 px; macro magnification up to 25×

## Screen-space invariants

| Dynamic object | Extreme state | Minimum visible treatment |
|---|---|---|
| Slab at true scale | thickness → 0.001 (A3) | emissive edge ≥ 2 px glow so it never vanishes before its cue |
| Speck | 0.01³ at hook zoom | only shown in macro view, ≥ 40 px |
| Tangent at x=2 / x=3 | slope 12 → 27 | drawn 460 px long regardless of slope |
| Accounting bar sliver | 0.0001% of the bar | magnified inset with leader; never drawn as sub-pixel alone |
| dx slider | → 0 | ghost terms fade with it; the surviving token never moves |

## Layout zones

| Zone | Owner | Bounds (px) | Purpose | Allowed content | Exit rule |
|---|---|---|---|---|---|
| STAGE | cube | x 96–1090, y 140–900 | active geometry | cube, slabs, rods, lens, dims | camera moves; nothing else |
| READOUT | numbers | x 96–760, y 60–260 | volume / gain | V, ΔV counters | digits retire before the table/ledger owns the lane |
| LEDGER | equations | x 1130–1824, y 220–760 | calculations and derivation | one persistent equation lineage | atomic swap to GRAPH |
| GRAPH | plot | x 1020–1824, y 150–800 | V(x), tangent, slope triangle | axes, curve, point, tangent | retires fully before the counting boxes |
| CALLOUT | local | ≤ 230 px from target | dimension labels | mono labels with leaders | retire with their owner |
| COUNT STAGE | boxes | x 480–1440, y 300–960 (Act 6 only; stage is empty of geometry) | `x³ =` prefix, factor boxes, dx chip, braces, tally dots, n·xⁿ⁻¹, whole-n tag | centred rows at y 450 / 720 / 820 / 900; no inherited geometry | retires before the rectangle bridge (left-centre) |
| END RESERVE | none | x 1130–1824, y 160–840 | YouTube end screen | empty | — |

## Figure–explanation contract

- Maximum figure-to-label centre distance 30% of frame width (576 px); local labels within 12% (230 px) or a leader.
- Minimum negative space between unrelated objects 2% of frame width (38 px).
- Equation-token focus: the spoken token lifts 8 px and brightens; siblings hold.
- Overflow policy: fit text to its zone width (scale down ≤ 15%, then re-lay out); the bounds registry fails the audit if any registered text box leaves the safe area or overlaps another.

## Transition rules

- Scene ownership is exclusive: an outgoing zone owner fully retires (≥ 0.25 s) before the incoming owner enters. The **cube is the only inherited object** across act boundaries.
- Compatible morphs: dimension label "2" → "x" (same slot), slab → flat square (same body, 3D peel). Everything else retires then enters.
- Open paths never receive fill; curves fade by stroke alpha.
- Dimming: non-focus objects to 35% (spotlight), never lower than 18%.
- Removal: ghosts dissolve to dust (particles) over 0.5 s, owner-local.

## Motion on holds

Every hold longer than 0.75 s carries a closed, non-destructive cycle that never moves the reading target: ±2.5° camera orbit breathing (6 s), emissive pulse (1.6 s), "?" breathing, a specular band that crosses the cube every 7 s. In Act 6 (no cube) the same idea runs on the factor boxes: a band sweeps across them, clipped to their outlines, every 1.9–2.0 s. Twelve landing sentences also take a 2.2% camera punch-in with bloom swell and a chroma burst. No composition is identical for more than 1.4 s (checked with freezedetect on the delivered file).

## Perceptual checks

- [ ] Adjacent lines use separated hues (accent vs bone only)
- [ ] Coincident lines also differ by thickness/dash
- [ ] Grayscale hierarchy readable
- [ ] No red used decoratively (none used)
- [ ] Labels keep ≥ 38 px clear space around geometry
- [ ] Every text block fits its owning zone at every transition state (bounds audit)
- [ ] Physical markers computed from object geometry (dimension brackets use projected box edges)
