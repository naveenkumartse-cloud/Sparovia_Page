# 30 — Hero and Miniature Storytelling

**Date:** 6 December 2026
**Files:** `src/components/home/Hero.astro`, `src/components/illustrations/MiniWorld.astro`,
`src/pages/about.astro`, `src/pages/index.astro`
**Evidence:** `.qa/round2/hero-1440.png`, `.qa/round2/stage-1440f.png`,
`.qa/round2/hero-390-top.png`, `.qa/round2/hero-360.png`, `.qa/round2/about-1440b.png`

---

## 1. What replaced what

**Removed**

- The two-column grid with a `plate` card on the right.
- The hero's floating card contents (record rows + four surface rows + publish footer) as
  the *only* visual.
- The owner character standing in the gutter outside the composition.
- The separate hero-facts border block under the buttons.

**Added**

- `MiniWorld` — one reusable miniature scene, `variant="hero" | "about"`.
- Asymmetric hero head: headline left (max 13ch), supporting column right, separated by a
  hairline, sitting on the same baseline as the third headline line.
- Full-width stage with its own caption and sample-record chip.

## 2. Hero text, as shipped

- **Headline:** "Your business, written once. Used everywhere."
- **Supporting:** "One approved record of who you are, what you offer and how you sound —
  reused across your website, content, images and enquiries."
- **Primary:** "See how it works" → `#story`
- **Secondary:** "See plans" → `/pricing`
- **Facts:** Built for small businesses · Hosting included · You press publish

No metric, customer, rating or outcome is claimed. "This is a hypothesis" style internal
language is absent.

## 3. Scene construction

The stage is a 1200 × 500 coordinate space, rendered responsive with percentage
positions and a shared ground line at 17% from the bottom.

| Zone | Content | Notes |
|---|---|---|
| Scattered notes (2.5%–22%) | Three dashed cards: *Notes app*, *Old website*, *Photo folder* | Rotated ±4°, no shadows above the ground |
| Approved record (26%–48%) | A desk with legs; the record sheet on top with Identity / Services / Claims and an "Approved" chip; the owner behind it pointing | The card sits on `bottom: 100%` of the desk so it never floats |
| Surfaces (52.5%–78.5%) | Website (Live), Content (Draft), Media (Reviewed) | One row each, with state text, not colour alone |
| Visitor (82%–97%) | A shopfront arch with glass, light band, a visitor with a phone and an "Enquiry" bubble | Bubble outside the glass so it is not clipped |

Dashed hairlines connect the four zones and are `vector-effect: non-scaling-stroke` so
they stay 1px at any width. The "Sample record" caption sits inside the stage.

## 4. Character integration

The owner is a real `<Character>` instance inside the desk zone:

- rendered at 58% of the desk zone width so the head aligns with the record card's upper
  third;
- `z-index: 1` with the desk at `z-index: 2`, so the desk and card occlude the lower body
  and the figure reads as *standing behind a counter*, not pasted on top;
- feet on the ground line, shadow drawn inside the character SVG, no extra drop-shadow
  beyond a soft 10/14px ambient.

The visitor is placed at the same relative scale (72% of the shopfront zone) with the same
ground line, so the two people belong to one world.

## 5. The About variant

The About hero uses the same component with `variant="about"`: a shopfront elevation with
a sign, a shop window (mullions, shelf with two objects, warm interior glow, counter, two
pendant lamps), a door, the owner inside and the visitor at the door. Four pill
annotations — Identity, Services, Content, Enquiries — pin the product vocabulary to the
building without claiming anything about the company.

The About hero is deliberately **not** the homepage layout: the visual is beside the copy,
not below it.

## 6. Responsive results (measured in the running build)

| Width | Document width | Horizontal overflow | Stage |
|---:|---:|---|---|
| 1440 | 1425 | none | 1104 × 460, four zones, characters visible |
| 1024 | — | none | stage scales, notes and shopfront intact |
| 768 | — | none | vertical stage: record (owner beside it, 64px column), surfaces stacked, visitor row |
| 390 | 375 | none | 335 × 557 stack, caption below |
| 360 | 345 | none | 335 × 557 stack, no clipped text |

At ≤ 820px the stage hides the decorative ground grid, the wires and the scattered notes,
and becomes a three-row story. Nothing essential disappears: the record, the surfaces and
the visitor are all still shown, and the section copy describes the same sequence.

## 7. What this does not do

- It is not a live product screenshot, and it is labelled "Sample record".
- It does not animate beyond the characters' breathing and the entrance reveal.
- It does not claim the illustrated workflow is a measured outcome.
