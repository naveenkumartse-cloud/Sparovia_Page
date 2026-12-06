# 29 — Final Creative Direction and Design Lock

**Status:** Design lock for this pass. Implementation follows this document.
**Date:** 6 December 2026
**Scope:** Public marketing website (`src/`), not the Sparovia product application.
**Authority:** `docs/Sparovia/PRD.md` (product truth), `docs/Sparovia/DESIGN.md` (platform
visual system), `docs/website/04_MARKETING_DESIGN_SYSTEM.md` (site tokens).
Nothing in this document changes approved product scope, pricing or brand assets.

---

## 1. What was wrong with the previous state

These were the concrete defects found by inspecting the live build at 1440, 1024, 768,
390 and 360, not general impressions.

| Area | Problem |
|---|---|
| Hero | A familiar two-column SaaS arrangement: text left, one floating product card right. The card repeated the section below it and did not show the product idea spatially. |
| Product storytelling | Correct, but carried by paragraphs. Objects appeared as cards in a column rather than as a system with relationships. |
| Characters | Present but placed *beside* layouts, not *inside* an environment. Three different contexts (hero gutter, copy column, closing card) made them read as decoration. |
| 3D stage | 520vh of dark scroll for a 592px scene: the "huge dark section, tiny scene" problem. No way to choose a stage; only scroll position controlled it. |
| Image Studio | An illustrated shop facade with CSS filters. Relevant to "a business", not to image quality: no photograph, no credible sharpness difference. |
| About hero | Text only. The most brand-defining page had no visual. |
| Spacing | `--section-y` reached 8.5rem (136px) per side; hero, chapters and dark stage each added their own air. Repeated large gaps weakened section relationships. |
| Product page | Text-led chapters with small schematic mocks and no overview visual in the hero. |

## 2. Reference principles (extracted, not copied)

From the behaviours that make Apple, Google product pages, Stripe and Linear legible,
four transferable principles were applied. No layout, palette, asset or component was
copied from any of them.

1. **One idea per screen-band, shown rather than described.** Product pages earn length by
   showing the thing. Every Sparovia chapter keeps one sentence of premise and gives the
   rest of its area to a product object.
2. **Composition over cards.** Importance is expressed by scale and position on a stage,
   not by another bordered box. The hero therefore became a full-width scene, not a card.
3. **Motion tied to state, not to decoration.** Movement exists where the product has a
   state change: scattered → approved, draft → published, before → after. Nothing loops.
4. **Dense, deliberate spacing.** Related things sit closer; unrelated things get a rule.
   Section padding was reduced and separators carry the grouping instead.

## 3. The direction: one room, six states

**The Quiet Instrument**, retained: editorial serif, cobalt ink, hairline detail, light
surfaces, one dark environment. The addition is a **single miniature business room** that
the whole site reuses.

```
scattered notes ──▶ approved record (desk, owner) ──▶ surfaces (website · content · media)
                                                              │
                                                    publish gate (human)
                                                              │
                                              visitor at the shopfront ──▶ enquiry
```

The room is drawn in flat vector with a shared ground line, one light direction and one
scale for people and objects. The same environment appears in the hero (the full
journey) and on About (the shopfront view). Other sections borrow its objects rather than
inventing new illustrations.

## 4. Hero composition (locked)

- **Not** two columns with a floating card.
- An **asymmetric editorial head**: the headline occupies roughly two-thirds, the
  supporting column sits low and right behind a hairline rule. Buttons and three short
  facts live in that column.
- Below the head, a **full-width product stage** (`MiniWorld`, 1200 × 500 ratio) shows
  notes → record → surfaces → visitor. The stage carries its own caption and a
  "Sample record" chip, so the illustration is never mistaken for a live account.
- The owner character lives *inside* the stage, standing behind the desk on the ground
  line, pointing at the record. No character floats over text.
- On ≤ 820px the stage becomes a short vertical story: record first, surfaces beneath,
  visitor last. No horizontal scroll, no clipped captions.

## 5. Miniature storytelling rules

1. One ground line; every figure and object rests on it.
2. One direction of light (upper left); every shadow falls right and down.
3. Characters are the existing Sparovia family, used at one relative scale per scene.
4. Objects are diagrammatic: cards, trays, a shop window. No fake screenshots, no fake
   metrics, no invented logos.
5. Labels are lowercase mono annotations, never marketing claims.
6. Every scene is `role="img"` with a description that tells the story in words.

## 6. Character integration

| Role | Where | What they do |
|---|---|---|
| Owner | Hero stage, About hero, Business Context demo, Fragmentation | Establish and approve the record; present it. |
| Team member | AI suggestion, Publishing | Review a suggestion; hold the gate. |
| Visitor | Hero stage, About hero, Enquiry | Arrive, discover, send an enquiry. |

Poses stay within the existing eight (`idle`, `point`, `working`, `reviewing`,
`approving`, `discovering`, `browsing`, `enquiry`). Motion is a slow breath plus one
event-driven reaction when the surrounding interaction changes state. Reduced motion
removes the breath.

## 7. 3D narrative (locked)

Six stages, unchanged in geometry and camera: fragments → record → engine → suggestion
and gate → publish → published experience and enquiry. Changes in this pass:

- Section height **520vh → 420vh**; frame max-height raised to `min(78vh, 660px)`.
- The written stage list is now a **set of buttons** that move the same native scroll
  position the scene reads. Keyboard reachable, no trap, no scroll hijack.
- The static composition (no WebGL / reduced motion / mobile) was redrawn to show the
  whole story — scattered inputs, the record, three surfaces, the publish gate and the
  visitor — instead of a small abstract sketch.
- Inactive stage copy opacity raised from 0.34 to 0.52 for legibility on the dark stage.

## 8. Product page

Eight chapters in a fixed order (Context, Projects, Builder, CMS, Media, AI, Publishing,
Leads), each with one premise, three to five points and one object. The hero gained a
**platform map**: Establish → Build → Ship, with a dashed "Human decision" gate. It is a
blueprint, deliberately different in character from the homepage's miniature room.

## 9. Image Studio

A real sample photograph (a joinery workshop interior) with an honest pair:

- **Enhanced / web ready** — the source file, resized to 1200 × 675 and saved at quality 88.
- **Original / noisier** — a *deliberately degraded copy* of the same photograph:
  380px round-trip, 2.1px gaussian blur, contrast 0.76, saturation 0.72, ±17 luminance
  grain, JPEG quality 62.

The caption states this plainly: illustrative comparison on a sample photograph, not a
customer project and not a live processing result. Seven approved operation names are
shown as chips; no extra operation is implied. Comparison is a clip-path divider driven
by an accessible range input and by pointer dragging.

## 10. About page

The hero gains the **shopfront view** of the same miniature world: sign, window with
mullions, counter and pendant lights, owner inside, visitor at the door, and four pinned
annotations (Identity, Services, Content, Enquiries). No company history, team size,
customers, awards or results are claimed.

## 11. Spacing rules

| Token / area | Previous | Now |
|---|---|---|
| `--section-y` | `clamp(4.5rem, 3rem + 6vw, 8.5rem)` | `clamp(3.25rem, 2.25rem + 4vw, 5.75rem)` |
| `.section--tight` | `clamp(3rem, 2rem + 3.5vw, 5rem)` | `clamp(2.5rem, 1.9rem + 2.4vw, 3.75rem)` |
| `--header-h` | 72px | 66px |
| Hero block | up to 4.5rem / 5.5rem | up to 3.75rem / 3.5rem |
| Story stage | 520vh | 420vh |

Rules: 0.35–0.5rem inside a control group; 0.75–1rem between a heading and its body;
1.2–1.6rem before a rule; section padding from the token. No section may exceed one
viewport of padding.

## 12. Interaction design

Purposeful only: stage selection (3D), context reorganisation, AI suggestion → accept →
publish, image comparison, enquiry → lead. Each has a visible affordance, a live status
message, keyboard operation and a state that survives without animation.

## 13. Responsive behaviour

- 1440 / 1024: asymmetric head + full-width stage; product map beside copy.
- 768: heads stack; stage becomes vertical; product map moves under the copy.
- 390 / 360: single column, full-width buttons under 520px, stage as a compact stack,
  comparison tags moved outside the clipped layers so they never cut off.

## 14. Performance and accessibility constraints

- Three.js stays a lazy chunk, loaded on proximity, paused offscreen, DPR capped at 1.75.
- No new dependency was added in this pass. No web font was added.
- Every scene is described in text; no information exists only in an animation.
- Target WCAG 2.2 AA is a **target**, not a claim. See `35_FINAL_VISUAL_AND_TECHNICAL_QA.md`
  for what was and was not verified.
