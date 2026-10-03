# Visual system

## Canvas and safe areas

- Canvas:
- Frame rate:
- Horizontal safe margin:
- Vertical safe margin:
- Reserved bottom UI/caption band:

## Semantic palette

| Role | Color | Redundant cue |
|---|---|---|
| Background |  |  |
| Structure |  |  |
| Context |  | Lower opacity |
| Input/change |  |  |
| Active relationship |  |  |
| Resolved result/model |  |  |
| Invalid/error |  |  |

## Typography

| Role | Typeface | Minimum 1080p size |
|---|---|---:|
| Equations |  |  |
| Explanatory labels |  |  |
| Classroom writing |  |  |

## Geometry

- Main curve width:
- Comparison-line width:
- Active-line width:
- Point radius:
- Arrow minimum length:
- Inset threshold:

## Screen-space invariants

| Dynamic object | Extreme state | Minimum visible treatment |
|---|---|---|
|  |  |  |

## Layout zones

| Zone | Owner | Bounds | Purpose | Allowed content | Exit rule |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Figure–explanation contract

- Figure zone:
- Explanation zone:
- Maximum center-to-center distance:
- Minimum negative space between unrelated objects:
- Equation-token focus treatment:
- Overflow policy:

## Physical anchor contract

| Marker | Target object | Geometry-derived source | Extreme-state check |
|---|---|---|---|
|  |  |  |  |

## Transition rules

- Compatible transforms:
- Sequential replacements:
- Stroke/fill behavior:
- Dimming behavior:
- Removal rules:

## Perceptual checks

- [ ] Adjacent lines use separated hues.
- [ ] Coincident lines also differ by non-color cues.
- [ ] Grayscale hierarchy is readable.
- [ ] Red is not used decoratively.
- [ ] Labels maintain clear negative space around geometry.
- [ ] Every text block fits inside its owning zone at all transition states.
- [ ] Physical markers are calculated from object geometry, not eyeballed.
