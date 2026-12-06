# 03 — Visual Direction: The Living Business

**Status:** PROPOSED for owner approval. Nothing in this document has been implemented.
**Authority:** locked redesign decisions (prompt §5), Sparovia product truth (Master Product
Blueprint), and the existing brand assets. Where this document conflicts with an older
`docs/website/*` specification, this one supersedes it for the redesign, subject to approval.

---

## 1. Design principles

1. **One idea per band.** A section has one headline, at most two sentences of support, and one
   visual that carries the relationship. If a second idea is needed, it gets a second band.
2. **A place, not a diagram.** The primary illustration is architecture with a floor, light and
   scale — not cards joined by dashed lines. A viewer should recognise *somewhere a business
   works* before reading a word.
3. **The message lives inside the world.** The headline may sit in the scene's air; it must never
   be stacked above a separate picture. Type is a layer of the composition, not a band above it.
4. **Motion is a change of state.** Scattered→approved, draft→published, before→after, arrived→
   received. If an animation does not explain one of those, it is removed.
5. **Craft is in the hairline.** Weight comes from proportion, rules, alignment and one decisive
   colour accent — not from shadows, glows, gradients or decorative glass.
6. **Honest artefacts.** Every demonstration shows what Sparovia actually does, labelled as an
   example in customer language. No fake metrics, customers, awards or "live" states.
7. **Quiet by default, loud once.** The logo and the hero scene are the two saturated moments.
   Every other surface stays paper-quiet so the story reads.

### Why this is not a generic SaaS layout

| Generic pattern | Sparovia rule |
|---|---|
| Centred headline + subhead + two buttons + product screenshot | Headline set into the scene's negative space; one primary action; the scene is the product idea |
| Three feature cards per row | One station of the world per band, with an annotation, not a card |
| Floating UI panels with invented metrics | Interface demonstrations with Sparovia's real vocabulary and an explicit example label |
| Gradient mesh / glow / glass | Flat paper, hairline rules, one cobalt accent, warm wood/light inside the scene |
| Scroll-triggered fade on everything | Reveal only for the first arrival of a band; state motion for demonstrations |
| Same illustration everywhere | Three distinct visual identities: room (Home), plan (Product), convergence (About) |

---

## 2. Typography

Keep the existing pairing — it is the strongest part of the current identity.

| Role | Family | Size | Rules |
|---|---|---|---|
| Display / H1 | Instrument Serif 400 (+ italic) | `clamp(2.75rem, 1.6rem + 4.4vw, 5.5rem)` | line-height 0.96, tracking −0.024em, max 14ch, italic cobalt for the emphasised clause only |
| H2 | Instrument Serif 400 | `clamp(1.9rem, 1.3rem + 2.4vw, 3.1rem)` | line-height 1.0, max 24ch |
| H3 | Inter 600 | `1.0–1.25rem` | line-height 1.25, tracking −0.01em |
| Body | Inter Variable | `0.95–1.06rem` | line-height 1.6, max 62ch |
| Lede | Inter | `clamp(1.05rem, 1rem + 0.5vw, 1.3rem)` | max 48ch, colour `--ink-soft` |
| Eyebrow | Inter 600 | 0.7rem | 0.16em tracking, uppercase, cobalt label with faint index |
| Annotation | Mono | 0.66rem | 0.08em tracking, uppercase; used for scene labels and measurements, never for body copy |
| Price | Instrument Serif | `clamp(2.2rem, 3.4vw, 2.9rem)` | tabular where aligned |

Additional rules:

- **One display size per page.** Secondary bands use H2, not a second display.
- **Sentence case** everywhere except eyebrows/annotations.
- **No more than two weights** in one block. Italic serif is an emphasis tool, not a style for
  whole paragraphs.
- **Never** set body copy in serif, mono or all caps.
- **Measure:** body ≤ 62ch, lede ≤ 48ch, annotation ≤ 40ch.
- The italic emphasis (`em`) is limited to one clause per headline and must be cobalt on paper,
  `#A9C0FF` on stage.

---

## 3. Colour

### 3.1 Core palette (retained, with one addition)

| Token | Value | Use |
|---|---|---|
| `--cobalt` | `#315FEA` | Primary action, links, approved state, brand emphasis |
| `--cobalt-hover` / `--press` | `#244ED6` / `#1C40B8` | Hover / pressed |
| `--cobalt-tint` | `#EDF2FF` | Selected column, quiet brand wash |
| `--ink` | `#172033` | Headings, primary text |
| `--ink-soft` | `#475569` | Body text |
| `--ink-faint` | `#64748B` | Notes, annotations |
| `--paper` | `#FFFFFF` | Reading surfaces |
| `--line` / `--line-strong` | `#E3E7ED` / `#CBD5E1` | Hairlines / control borders |
| `--success` | `#15803D` | Approved / published / valid |
| `--warning` | `#B45309` | Draft / needs review |
| `--danger` | `#B91C1C` | Validation only |
| `--ai` | `#C206C9` | **AI suggestion only** — never decoration |
| `--stage` | `#08152D` | One dark chapter (story/Product map), not the whole site |

### 3.2 New "studio" surface (the addition)

| Token | Value | Use |
|---|---|---|
| `--studio` | `#F7F1E6` | Warm paper behind the miniature world and the About convergence |
| `--studio-deep` | `#EFE7D7` | Workshop wall/floor base, scene ground |
| `--wood` | `#C9A876` | Scene material only (desk, counter) |
| `--brass` | `#B08A4A` | Scene material accents; never a UI accent |

**Rule:** the warm studio surface is *material*, not a brand colour. It never colours buttons,
links, chips or text. It is what makes the world feel like a room instead of a UI.

### 3.3 Logo colour conflict — decision required (CONFLICT)

- The brief (§14) locks the icon and wordmark to **`#2563EB`**, no purple, no gradient, tagline
  `#1F2937`.
- The supplied asset (`public/brand/sparovia-logo.webp`) is a **gradient lockup** (blue → violet →
  magenta), and `docs/website/19` records preserving it because no flat variant was supplied.
- The current UI accent is `#315FEA`, not `#2563EB`.

Stage A cannot resolve this without the owner. **Proposed handling:** keep the supplied asset
untouched in Stage B (do not redraw or recolour), document the conflict, and apply the locked
rule only if a flat `#2563EB` variant is supplied. No gradient is introduced anywhere else in the
interface.

### 3.4 Contrast

| Pair | Ratio | Note |
|---|---:|---|
| `#FFFFFF` on `#315FEA` | ≈ 5.9:1 | passes AA for normal text |
| `#475569` on `#FFFFFF` | ≈ 7.6:1 | body |
| `#64748B` on `#FFFFFF` | ≈ 4.8:1 | ≥ 4.5 only for ≥ 14 px; use for notes at ≥ 13 px |
| `#F4F7FF` on `#08152D` | ≈ 16:1 | stage |
| `#A8B7D4` on `#08152D` | ≈ 8.4:1 | stage secondary |
| `#C206C9` on `#FBEEFB` | ≈ 4.6:1 | AI chip text — verify per use |
| `#B45309` on `#FDF4E7` | ≈ 5.2:1 | draft chip |

Contrast is computed, not assumed; Stage B re-verifies with a tool and records the method.

---

## 4. Spacing and rhythm

A single 4 px-based scale replaces the ad-hoc paddings in today's components.

| Token | Value | Use |
|---|---|---|
| `--space-1` | 0.25rem | icon gap |
| `--space-2` | 0.5rem | inside a control |
| `--space-3` | 0.75rem | label → field |
| `--space-4` | 1rem | paragraph → paragraph |
| `--space-5` | 1.5rem | heading → body |
| `--space-6` | 2rem | block separation |
| `--space-7` | 2.5rem | band internal split |
| `--space-8` | 3.5rem | before a major rule |
| `--space-9` | 5rem | band padding (min) |
| `--space-10` | 7rem | band padding (max) |
| `--section-y` | `clamp(3.25rem, 2.2rem + 3.6vw, 5.5rem)` | one rhythm for every band |
| `--header-h` | 64px | compact, sticky |
| `--shell` | 1240px (reading), 1440px (wide scenes) | two containers only |

Rules:

- Related items closer than unrelated ones: 8–12 px inside a group, 24–32 px between groups,
  a rule + 24 px before a new idea, `--section-y` between ideas.
- No band exceeds 5.5 rem per side; no full-viewport empty padding.
- Vertical rhythm is checked at 1440, 1024, 768 and 390. On mobile the band padding reduces to
  the same token's lower bound — never a second hand-written value.
- Radii: 4 px (chips, fields), 8 px (controls), 12 px (panels), 16 px (stage). No pills except
  status chips and scene buttons, which are explicitly small controls.

---

## 5. Visual hierarchy

A page reads in this order, and every band must be able to answer "what is the one thing here?":

1. **Eyebrow** — where we are in the argument (index + label).
2. **Statement** — one sentence, serif, the point.
3. **Support** — at most two sentences, sans, ≤ 48ch.
4. **Object** — the scene, demo or table that proves the statement.
5. **Annotation** — one mono label that names what the object is.

Hierarchy mechanics:

- Size contrast is decisive: display ≈ 3× body; H2 ≈ 2× body; annotation ≈ 0.65× body.
- Dominance comes from **area and position**, not from borders. One object per band occupies
  ≥ 55 % of the band width on desktop.
- No band contains more than one bordered panel. If two panels are needed, one is flattened to a
  rule-bounded region.
- Colour hierarchy: ink → ink-soft → ink-faint; cobalt marks action and approved state only.

---

## 6. Illustration style — the world

### 6.1 Scene grammar

| Rule | Specification |
|---|---|
| Projection | Two-and-a-half-D: front-facing architecture with a receding floor. No true perspective camera, no isometric 45° grid |
| Ground | One floor line shared by every object and figure; nothing floats |
| Light | One source, upper-left. Shadows fall right and down, never both ways |
| Scale | One figure scale per scene (owner 1.0, team 0.96, visitor 0.92 at the same depth) |
| Line | Hairline strokes at 1–2 px in a 1200-unit viewBox; no thick outlines |
| Material | Flat fills with a single soft gradient only for glass, light beams and lamp glow |
| Palette | Warm architectural neutrals + cobalt for the approved/interactive object + magenta only for an AI suggestion |
| Text in scene | Mono annotations only; no paragraphs, no fake marketing copy inside the illustration |
| Density | One story object per station; negative space is part of the composition |

### 6.2 The three visual identities

| Page | Visual identity | Camera | Material |
|---|---|---|---|
| Home | **The room** — a working workshop with three stations and three people | Closer, eye-level, moves with the story | Daylight warm studio, one dark scene only if a band needs it |
| Product | **The plan** — the same workshop seen as an annotated system map | Pulled back, flatter, measured | Cool paper, cobalt annotations, thin measurement rules; no story movement |
| About | **The convergence** — no room, no characters; fragments of paper, a photo, a service list and a rule assembling into one column | No camera; a still composition with one slow assembly | Warm studio paper + cobalt structure, editorial whitespace |

This satisfies the locked rule that the homepage staging is not reused as the default artwork for
Product and About, while keeping one brand world.

### 6.3 Iconography

- Line icons at 1.5 px, 16/20 px sizes, drawn on the same 24-unit grid; no filled decorative
  icon sets.
- Icons appear for operations (Image Studio), states (draft/published) and navigation only.
- No emoji, no glossy 3D icons, no icon inside a coloured circle unless it is a status.

---

## 7. Character direction

The current rig is a good foundation but cannot perform. The redesign specifies a **performance
rig**, not a new art style.

### 7.1 Cast

| Role | Silhouette | Props | Job in the story |
|---|---|---|---|
| Owner | Shorter, broader, rolled sleeves, apron | The approved record, a pen, the publish key | Decides; approves; publishes |
| Team member | Taller, slim, hair tied back, headphones | Folder/tray, tablet | Organises, drafts, reviews a suggestion |
| Visitor | Coat, bag strap, phone in hand | Phone, then a paper enquiry | Arrives, reads, asks, leaves with an answer |

Distinct silhouettes at 64 px wide. No two roles share the same outline.

### 7.2 Rig requirements

- Separate groups: head, neck, torso, upper arm ×2, forearm ×2, hand ×2, thigh ×2, shin ×2, foot ×2.
- Independent gaze (pupil offset), brow state, mouth state, and a head turn of ±12°.
- Hip and shoulder counter-rotation for walking; a two-frame contact pose is enough at this scale.
- Props attach to hands, not to the scene, when a character carries them.
- Feet stay on the ground line; the body's vertical offset is 0 except during a step.

### 7.3 Performance rules

- Every movement has a **reason in the story**: pick up, place, turn to look, hand over, press.
- Timing: anticipation 120 ms → action 320–480 ms → settle 200 ms. No constant idle loops
  beyond a slow breath and a blink.
- A character never walks through furniture; paths are drawn between stations.
- A character's gaze follows the object they act on; when addressed, they turn to the other person.
- No character appears on About. Product uses characters only inside demonstrations where they
  perform a real step, never as a large decorative figure.

---

## 8. Image direction

- **Real photography only.** No generated stand-ins for a "before/after" claim, no stock people
  pretending to be customers.
- Preferred subjects: interior of a real small business, a workspace with tools and material, a
  product made by the business. Natural light, no heavy filters, no text baked into the image.
- Crop: 16:9 for the studio comparison; 4:3 for editorial bands; never crop a person's head.
- Treatment: no duotone, no cobalt tint, no border. A 1 px hairline frame is allowed.
- Alt text describes the subject and the state ("Original photograph: workshop interior, softer
  detail"), not the marketing point.
- The Image Studio must use the **same original** on both sides of the comparison and disclose
  the comparison's nature in plain customer language.

---

## 9. Page identity summary

| Page | One-line identity | Dominant visual |
|---|---|---|
| Home | "Your business, understood once and used everywhere — watch it happen." | The living room, five scenes |
| Product | "This is the system, station by station." | Annotated plan + real interface demonstrations |
| Pricing | "Clear plans, honest limits." | Plan columns, one comparison table, no theatre |
| About | "Why we build it this way." | The convergence: fragments becoming structure |
| Contact | "Start with the problem, not a form." | A quiet composer and a clear next step |
| 404 | "This page isn't part of the business." | One line, three routes, no illustration |

---

## 10. Responsive direction

| Width | Composition |
|---|---|
| ≥ 1280 | Integrated hero: type in the scene's air at left, room bleeding to the right edge, control rail along the bottom |
| 1024–1279 | Type overlaps less; room crops from the right; controls stay a single row |
| 768–1023 | Scene becomes a 4:3 window below the type; three stations reframed (desk left, record centre, counter right); captions below |
| 390–767 | Scene becomes a tall 4:5 **per-scene composition**: the camera frames one station per scene, characters at ≥ 72 px, controls as a scrollable five-step rail below, caption beneath. Not a shrunken desktop scene |
| 360 | Same as 390 with a tighter gutter; touch targets ≥ 44 px |

Rules:

- Never scale desktop artwork down: each breakpoint declares its own camera crop and figure
  scale in the scene component.
- Text never overlaps a character or a key prop at any width.
- No horizontal page scroll; a control rail may scroll horizontally with snap and a visible
  edge fade, and must remain keyboard-operable.
- Images use `object-fit: cover` with an art-directed `object-position`, not a squashed aspect.
