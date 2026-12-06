# 05 — Character Design System

**Status:** IMPLEMENTED — original vector characters, one shared construction.
**Asset:** `src/components/ui/Character.astro` (inline SVG, no external art, no licence dependency).

## 1. Purpose

The characters are illustrative storytelling devices for the product narrative. They are
**not** customers, testimonials, employees, mascots or evidence of adoption. Every figure
that carries meaning has a text alternative; decorative figures are `aria-hidden`.

## 2. Family

| Role | Component value | Visual identity | Narrative function |
|---|---|---|---|
| A — Small business owner | `role="owner"` | Short dark hair, cobalt blazer, white collar, dark trousers | Establishes context, presents the approved record, controls publishing |
| B — Business team member | `role="team"` | Bun, deep-navy sweater, magenta lanyard + badge, laptop | Reviews suggestions, manages content, works at the publishing gate |
| C — Website visitor | `role="visitor"` | Curly bob, light jacket, cobalt tote, phone | Explores the site, submits a genuine enquiry |

## 3. Shared construction (viewBox 240 × 376)

| Element | Specification |
|---|---|
| Ground shadow | Ellipse 62 × 8 at y=358, ink at 9% |
| Head | Rounded rect 76 × 86, rx 36, centred at x=120; ears r=6.5 |
| Neck | 22 × 26 rounded rect in a darker skin shade |
| Torso | Single hard-edged path from shoulders (y≈196) to hips (y≈276); one shade overlay at 55% on the right |
| Arms | 15px round-capped strokes; hands r=8 circles; accessories drawn above the torso |
| Legs | 18 × 62 rounded rects; shoes 27 × 15 |
| Face | Two 3.4r eyes, 2.4px brows and smile, nose stroke, 22% blush |
| Line work | No outline; consistent 1.6–2.4px detail strokes |
| Palette | Cobalt `#315FEA`, deep navy `#1E2B4A`, magenta accent `#C206C9`, three skin tones, three hair tones, neutral trousers |
| Silhouette | Wide head-to-shoulder ratio, short legs; readable at 110px wide |

All three figures use the same head geometry, eye spacing, mouth curve and body
proportions. Only hair, clothing, accessories and skin/hair tones vary — the consistency
rule that prevents "a different character in every section".

## 4. Poses

| Pose | Arms | Props | Used in |
|---|---|---|---|
| `idle` | Both down, hands at hips level | none | Fragmentation, About hero |
| `point` | Left down; right raised to shoulder height with extended index | none | Hero (approving the context), publishing gate |
| `working` | Both forward over a laptop | Laptop with a document | AI demonstration, Product |
| `enquiry` | Left down; right holding a phone | Phone, optional tote | Enquiry scene, contact, closing CTA |

Poses are combinations of arm paths and props in one component, not separate drawings.
The `width` prop scales the whole figure; CSS `width: 100%` lets a parent wrapper control
placement. Parent components **must** wrap the figure in a positioned element (Astro
scoped styles do not reach a child component's SVG root).

## 5. Prop details

- **Laptop:** 108 × 52 dark shell, white screen with a cobalt rule and content lines.
- **Phone:** 34 × 54 dark shell, white screen, cobalt title line, magenta status dot.
- **Badge:** white card on a magenta lanyard, worn on the team member only.
- **Tote:** pale blue bag with a cobalt strap, visitor only.

## 6. Accessibility rules

- Provide `label` whenever the figure adds meaning: e.g. "Illustration: a business owner
  presenting their approved business context."
- Omit `label` only for purely decorative instances (currently none on story sections).
- Never place essential information only inside an illustration. Section copy always
  states the same idea in text.
- Animation is decorative and never blocks reading; `prefers-reduced-motion` removes it.
- Characters are not buttons and never receive focus.

## 7. Usage discipline

- Maximum two animated characters visible in one viewport.
- One character per scene; the cast row is the only place all three appear together.
- Never place a character beside unrelated copy; each instance has a narrative role
  documented in `03_PAGE_AND_COMPONENT_MAP.md`.
- Characters are not used on Pricing (a commercial page) or in form controls.
- No speech bubbles with invented customer quotes.
