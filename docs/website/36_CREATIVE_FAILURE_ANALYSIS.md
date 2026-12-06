# 36 — Creative Failure Analysis

**Date:** 6 December 2026
**Subject:** The website as it stood after the previous pass (build at 02:07, screenshots in
`.qa/round2/`).
**Purpose:** Establish, from observation rather than taste, why the hero still read as a
generic SaaS page. This analysis drives the reset in docs 37–41.

---

## 1. What was actually on screen

At 1440 the hero was: a 13ch serif headline on the left, a right-hand column of lede,
two buttons and three facts, then a full-width panel 1104 × 460 containing four groups of
objects laid out left to right — three dashed note cards, a desk with a record card and a
character, three white rows labelled Website / Content / Media, and a shopfront arch with
a character.

At 390 the same content became a vertical stack of cards; the characters were 64px wide.

## 2. Ten questions, answered honestly

| # | Question | Answer |
|---|---|---|
| 1 | Does the hero have a recognizable creative concept? | **No.** It has a *diagram*: four zones connected by dashed lines. A diagram is not a place, and no viewer recognises the scene as somewhere a business exists. |
| 2 | Is the product visually understandable? | Partly. The record → surfaces idea is legible, but only because the objects are labelled in English. Remove the labels and nothing remains. |
| 3 | Do the characters have personalities? | **No.** All three share one construction and differ only by hair and shirt colour. There is no face acting, no posture language, no prop that says what they do. |
| 4 | Are they doing meaningful things? | **No.** The owner points at a card; the visitor holds a phone next to an arch. Both are static poses. |
| 5 | Do they interact with each other? | **No.** They are in different zones, at different scales, with no line of sight. Nothing in the composition implies a relationship. |
| 6 | Do they interact with the environment? | Barely. The desk occludes the owner's legs, which helps, but no hand touches an object and no object responds. |
| 7 | Does the environment tell a business story? | **No.** There is no room: no floor plane, no walls, no architecture, no depth. The "environment" is a background gradient with a grid. |
| 8 | Is the composition memorable? | **No.** Four evenly sized clusters in a row is the default dashboard rhythm. Nothing has dominance; the eye has no path. |
| 9 | Does the animation have a beginning and an ending? | The 3D stage had six beats, but it could not be rendered in the QA browser, and its fallback was a small schematic. The hero had no sequence at all. |
| 10 | Is the visual language consistent across sections? | **No.** The hero used white product cards; section 01 used a 1:1 card scatter; section 02 used a mock app panel; the dark stage used an abstract 3D schematic; About used a separate shopfront drawing. Five dialects of one idea. |

## 3. Root causes

1. **The stage was a UI diagram, not a world.** Cards, rows and status chips are the
   vocabulary of a product screenshot. Reusing that vocabulary as the hero's illustration
   guarantees the "SaaS demo" read, no matter how the objects are arranged.
2. **Scale was decorative, not spatial.** Objects were sized to fill their zone rather than
   to sit at a consistent distance from a viewer. There was no floor line shared by the
   whole scene and no perspective, so nothing could look *placed*.
3. **Characters were props.** A single rig with eight arm swaps cannot act. There was no
   gaze system, no eyebrow or mouth state, no elbow, no walk, no reaction to state change.
   Breathing and a tilt are not performance.
4. **No sequence.** Interaction changed a toggle (scattered/approved) in one section but the
   hero itself never advanced. A story needs a first frame, a middle and a last frame.
5. **Five illustration dialects.** Each section invented its own picture because there was
   no shared world to reuse.
6. **Composition by grid.** Every section was either 50/50, 60/40 or a 3-column grid. The
   page had no asymmetric or immersive moment, so nothing felt art-directed.

## 4. What is worth keeping

- The product truth, the copy voice and the section order.
- The editorial type pairing, cobalt ink, hairline rules and light surfaces.
- The dark storytelling environment as a *concept* (it was the right instinct, wrong
  medium for verification).
- The real-photograph Image Studio comparison added in the previous pass.
- The interaction honesty rules: sample data labels, no fake backend, no invented metrics.

## 5. Consequences for this reset

- The hero must be a **place**: one room, one floor plane, one light direction, three
  people at one scale, doing three different jobs.
- Characters need a **rig** with gaze, brows, mouth, elbows and walking, driven by story
  state, not by a looping float.
- The story needs **five stops** with a first and a last frame, operable by the visitor.
- One world must serve the hero, the dark chapter, Product and About through **palette and
  camera changes**, not new drawings.
- The dark stage must be verifiable in this environment; a WebGL scene that cannot be
  rendered here cannot be reviewed, and an unreviewed hero visual is a liability.

The card stage in `MiniWorld.astro` is therefore retired from the homepage hero. It is not
preserved "because it already exists".
