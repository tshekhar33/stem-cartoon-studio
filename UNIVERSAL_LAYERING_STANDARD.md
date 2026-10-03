# Universal independent-layering standard

## Non-negotiable rule

For every video, regardless of subject, visual identity, aspect ratio, or media
type, every visible foreground component must be independently controllable at
the smallest semantically useful level. No spoken referent may be trapped inside
a flattened composite that prevents precise real-time emphasis.

Independent control includes position, scale, opacity, color, stroke, fill,
focus, blur, depth, mask, crop, trace, camera relationship, transformation, and
retirement without unintentionally changing neighboring components.

## Required decomposition

- Text: separate headings, lines, phrases, words, and—when spoken separately—individual characters or numerals.
- Equations: separate variables, coefficients, operators, powers, indices, delimiters, fractions, and meaningful term groups.
- Matrices and tables: separate brackets, entries, rows, columns, labels, highlights, and result cells.
- Geometry and graphs: separate axes, ticks, labels, points, vectors, curves, segments, vertices, faces, fills, regions, guides, and annotations.
- Diagrams and icons: separate every semantic part that may be named, compared, counted, moved, recolored, or transformed.
- 3D scenes: separate objects, sub-parts, surfaces, materials, lights, shadows, camera targets, and annotations.
- Generated images and photographs: separate foreground subjects, relevant objects, background, shadows, and emphasis regions with masks or cutouts.
- Stock footage: track each relevant subject or region with masks, mattes, crops, overlays, or motion-tracked proxies; do not burn explanatory text or highlights into the footage.
- Backgrounds: keep ambient layers separate from all teaching layers so their contrast, motion, blur, and opacity can be reduced locally behind explanations.
- Effects and transitions: keep glows, trails, particles, wipes, occluders, and motion-blur layers separate from the objects they support.

## Narration binding

Each independently controllable unit must have:

1. a stable object ID;
2. a semantic role;
3. a parent group that does not remove local control;
4. create, focus, transform, and retire states;
5. exact word-level trigger timestamps for any spoken reference;
6. a resolved resting state that stays readable while another unit is active.

When a word or phrase is spoken, emphasize only its owned layer or tightly
related layer group. Surrounding context should remain stable unless the
narration explicitly describes a global transformation.

## Implementation rule

Grouping is allowed for coordinated movement, but must never flatten or destroy
access to child layers. Render-time convenience is not a reason to merge
semantic parts. If source media arrives flattened, create masks, cutouts,
tracked overlays, or a reconstructed vector version before final animation.

## Pre-render gate

- Every visible foreground object appears in the object-lifecycle map.
- Every spoken referent resolves to an independent object ID or explicit related group.
- Local emphasis can occur without moving, scaling, hiding, or recoloring unrelated objects.
- Layer z-order and ownership remain correct at start, middle, extreme, and resolved states.
- No mask, fill, footage layer, or effect reduces the legibility of teaching content.
- The final timeline is checked at the precise word triggers, not only at scene boundaries.
