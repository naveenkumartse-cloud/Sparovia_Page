# Website Refinement Specification (locked)

**Date:** 7 December 2026
**Status:** locked for implementation. This pass refines the existing site; it does not redesign it.

---

## 1. Product truth this work must express

- Sparovia is a Business Experience Platform built on **Business Context First**.
- A business establishes its information once, **reviews and approves it**, and that record is the source for its website, content, media and enquiries.
- AI may **suggest**; a person decides. Accepting a suggestion changes a **draft**.
- **Publishing is a separate, deliberate human action.**
- A website form submission is an **enquiry** and becomes a **lead**. A click is not a lead.
- Image work improves how a photograph reads; it does not change what it shows.
- No customers, testimonials, results, awards, partnerships or capabilities are invented.

## 2. Homepage hero — six-beat business map

**Decision:** replace the miniature-room hero with a labelled, animated business map based on the second reference image's concept (scattered notes → approved context → connected surfaces → reviewed suggestion → explicit publish → customer enquiry).

| Beat | What changes on screen | Meaning |
|---|---|---|
| 1 Scattered | Four note cards (notes app, old website, photo folder, contact card) at full strength; context card pending | The business has no single source |
| 2 Context | Notes dim; Business Context card becomes solid with an **Approved** stamp; owner poses approving | The facts are reviewed once |
| 3 Connected | Website / Content / Media surfaces appear with statuses | Every surface reads the record |
| 4 Review | A suggestion card appears, labelled “Human review → accepted into a draft” | Assistance stays a proposal |
| 5 Publish | Draft → Published strip appears; content becomes Live | Publishing is deliberate |
| 6 Enquiry | Visitor and enquiry card appear, marked **Lead**, with “A click is not a lead” | The business outcome |

Rules:
- The illustration is labelled in words; the scene is `aria-hidden` and the caption is the reading version.
- No looping past the outcome: auto-play advances 1 → 6 and stops. Off-screen and hidden tabs pause.
- A visible play/pause control with an accurate accessible name; step buttons with `aria-pressed`.
- Reduced motion: no timer, the complete composition is shown, step buttons switch state without animation.
- No JavaScript: the server renders the **complete** composition, so nothing is lost.

## 3. Six-movement 3D storytelling (CSS-composited, no library)

The existing CSS-3D scene is retained as the mechanism; its content and states are rebuilt.

| Movement | Scene state | Copy focus |
|---|---|---|
| 01 Fragmented information | Five fragments scattered across the frame | Identity, services, photos, contact, enquiries live apart |
| 02 One approved Business Context | Fragments converge and fade; one record with Approved stamp | Review and approval, once |
| 03 Connected experiences | Website / Content / Media cards with statuses, connected to the record | One record, many surfaces |
| 04 Assistance with a human decision | Suggestion panel (magenta reserved for AI signal) | Suggest → review → draft |
| 05 Publishing is deliberate | Draft → Published bar; content becomes Live | Publishing is a separate action |
| 06 A real customer enquiry | Visitor + enquiry card + Lead | A question, not a click |

Rules:
- The scene is decorative (`aria-hidden`); the six written movements carry all information.
- No glow blobs, no travelling particle, no decorative gradient; flat cards, hairlines, quiet status chips.
- Scroll drives the state through `requestAnimationFrame`; listeners are torn down on re-init.
- Reduced motion: the final state is shown, transitions are disabled, movements remain clickable.
- Mobile: the scene is sticky, 4:3, with container-query typography; labels stay legible and the text list is the primary reading experience.

## 4. Character placement map

| Location | Role | Justification |
|---|---|---|
| Home hero | Owner, visitor | Owner approves the record; visitor sends the enquiry |
| Six movements scene | Visitor | The receiving end of the story |
| Fragmentation | Owner | Surrounded by the disconnected information |
| ContextDemo | Owner | Organising the record |
| AiDemo | **Owner** (changed from team) | The AI decision is the owner's |
| PublishGate | **Owner**, pose press (changed from team) | Publishing is the owner's action |
| EnquiryScene | Visitor | Submits the enquiry |
| About hero | Owner, visitor | Approves the context; receives the outcome |
| Contact hero | Visitor | Preparing to get in touch |
| ClosingCta | Visitor | Asking the question |
| Product AI mock | Team member | Content workflow work, not the publishing decision |

No new characters, no decorative placements. `Actor.astro` and `Character.astro` are unchanged.

## 5. Scroll reveal contract

- Attribute `data-reveal` with an optional direction: `up` (default), `down`, `left`, `right`, `fade`, `image`.
- One IntersectionObserver, threshold 0, root margin `-8%` bottom. No scroll listener.
- Reveals once per element; because the observer is edge-based, an element entering from the top while scrolling up reveals exactly like one entering from the bottom.
- Stagger via `--reveal-delay`; durations 0.7 s (image 0.9 s) with the existing ease-out token.
- Content is only hidden when the `js` class is present; without JavaScript every reveal stays visible.
- Reduced motion reveals everything immediately.
- Applied to: homepage sections, product chapters and boundaries, pricing hero/plans/FAQ, about sections, contact hero/form/sidebar.

## 6. About hero

A refined composition in the right column: the owner approving a Business Context card → “read by every surface” (Website / Content / Media) → visitor enquiry marked as a lead. Built from the same card language and the same character rig; staggered reveals; stacks vertically under 900 px.

## 7. Mobile-first rules

- Single-column flow by default; multi-column only from 760 px (hero map) and 900 px (page grids).
- No fixed minimum heights that force scrolling inside a card; no absolute-positioned text over images.
- Controls ≥ 36 px high with 44 px where the control is a menu or primary action; no horizontal page overflow.
- Hero map is a four-column panel from 760 px, a vertical narrative stack below it.
- Six-movement scene is sticky at `header + 8px` on phones and below 900 px, 4:3, with cqi-based type.
- Images and characters never overlap headings, copy or controls.

## 8. Design system

Existing tokens only: cobalt `#315FEA`, magenta `#C206C9` reserved for AI, ink `#172033`, paper/mist surfaces, stage `#08152D`. Type: Instrument Serif display + Inter reading. Radii, shadows, spacing and easings from `global.css`. No new gradients, glow, neon, glassmorphism, icons, fonts or colours. The one grid-paper background is a flat one-pixel line pattern, matching the drafting language, not a glow.

## 9. Accessibility requirements

- Scene illustrations hidden from assistive technology; written content duplicates nothing.
- No auto-updating live regions.
- Step buttons use `aria-pressed`; the play control is hidden until JavaScript is ready.
- Heading hierarchy preserved (one `h1` per page, sections `h2`, cards `h3`).
- Reduced motion honoured in every new component.
- Focus styles unchanged and visible on light and dark surfaces.

## 10. Performance limits

- No new dependencies, no 3D library, no animation framework.
- Initial JS unchanged except the new hero module; the hero illustration is HTML/CSS (no extra SVG payload).
- The old 861-line workshop SVG was removed from the homepage hero (it remains in the Product map).
- No permanent `will-change`.

## 11. Explicitly excluded

- No new pages, backend, checkout, CMS, analytics, auth or integrations.
- No copy invented about customers, results or capabilities.
- No logo change, no palette change, no font change.
- No deployment, no commit/push.
- No Lighthouse/axe installation.
- No removal of unused illustration components (not required, not proven unused by any build input).
