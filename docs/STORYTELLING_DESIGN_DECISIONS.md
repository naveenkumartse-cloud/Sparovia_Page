# Storytelling Design Decisions

**Date:** 7 December 2026
**Constraint:** preserve Sparovia's brand, approved product truth, pricing and architecture. No new palette, no new dependencies, no fabricated proof.

---

## 1. Decision standard

Each direction was judged on: business relevance, comprehension without prior knowledge, originality, brand fit, production feasibility in Astro/CSS/SVG, mobile behaviour, and cost.

## 2. Homepage hero

### Alternatives considered

**A. Recut the existing business map** — fewer labels, warmer colours, better copy.
Rejected: the owner's objection is the metaphor, not the palette. A cleaner diagram is still a diagram.

**B. Cinematic full-bleed animation of one business** — camera moves through a shop; scroll-driven.
Rejected: would require a 3D/WebGL pipeline or large video, hurts mobile and performance, and scroll hijacking is excluded.

**C. A single illustrated scene with two places and a paper trail (chosen).**
The shop counter on the left, a customer at home on the right, the same service list in the record and on the customer's screen, an enquiry that crosses the divide and lands on the counter as a note.

Why it wins:
- Instantly legible: a counter, a customer, a phone, a note. No product vocabulary needed.
- Every moving object has a business meaning: papers resolve into the approved record; the customer appears when the site is live; the enquiry note appears on the counter.
- It is one composition, so the story is spatial rather than a sequence of UI cards.
- Built from existing characters, HTML/CSS/SVG; no new dependency and a 4 KB gzip increase.

### The five beats

1. **Scattered facts** — notes on the pegboard, loose sheets on the counter, the owner searching.
2. **One record** — the owner approves one service board; the notes fade, the board appears.
3. **Found** — the customer arrives, phone in hand; the site's service list is shown in an anchored browser card.
4. **Enquiry** — the customer sends one enquiry; a dashed route crosses to the shop and the lead note appears on the counter.
5. **Real job** — the owner turns to it; the customer still holds the phone. Caption names the outcome.

### Rules honoured

- The scene is `aria-hidden`; the caption is real text and is server-rendered in the complete state.
- Autoplay runs once and stops at the outcome; pauses off-screen and in hidden tabs; play/pause and five step buttons.
- `prefers-reduced-motion` shows the complete state with no timers or transitions.
- No glow, particles, gradient effects, WebGL or scroll hijacking.

## 3. About hero

### Alternatives considered

**A. A different character scene** (owner in a workshop, team at a desk).
Rejected: still a character scene; the brief explicitly forbids reusing the composition with new poses.

**B. A "wall of doors, one key" metaphor** (one key opens every tool).
Rejected: charming, but it explains *access*, not *consistency*, and a wall of doors reads as rooms again.

**C. An overhead desk still-life (chosen).**
One approved record page, a printed website page, a content card, a photograph, a pencil and a paperclip, arranged as the physical copies of one page. Caption inside: "One page you approve. Everything else is a copy."

Why it wins:
- A different medium and viewpoint from the hero (top-down, no people), so About has its own identity.
- It literally shows why a business should not explain itself to every tool: the copies all derive from one page.
- Supports the headline's "every tool it uses" without showing tools or internal architecture.

## 4. The six-state section

Audit verdict: the section's *content* (fragmentation → record → surfaces → review → publish → enquiry) is the product truth, but its framing was abstract and self-referential.

Decision: **keep the scene, change the story it tells.** It is now "One customer, followed through" — six moments from "A customer looks you up" to "A question becomes a conversation". The caption that apologised for the illustration is gone. It sits after the six features, not under the hero.

Rejected: deleting it (loses the only explanation of the review/publish chain), and rebuilding it in WebGL (cost, no user benefit, no library present).

## 5. Homepage order

Chosen:

1. Hero story
2. The starting point (fragmentation)
3. Genuine enquiries (customer-facing demo)
4. Six approved features
5. One customer, followed through (stage)
6. Business Context demo
7. Contextual AI
8. Media / Image Studio
9. Publishing
10. Principles
11. Closing CTA (contact + plans)

Rationale: promise → problem → what a customer gets → what you can use → the fuller story → the mechanics → the close. The stage no longer competes with the hero.

Trade-off: the eight-area `Workflows` grid is no longer on the homepage. Its content is preserved on `/product`, and the "one record read by every part" idea is stated in the features footer. Flagged for owner approval because it removes a previously approved homepage section.

## 6. Feature presentation

Six items, editorial rows: mono index, line glyph, serif name, one-line practical purpose. No cards, no icons-as-illustration, no feature grid. The section states that all six read the same record, which is the actual differentiator.

Features chosen (all approved, all on `/product`): websites and landing pages; content without code; photography and images; contextual AI; publishing; enquiries.

## 7. Characters

| Role | Where | Job |
|---|---|---|
| Owner | Hero, Fragmentation, Context, AI, Publish | Decides, approves, publishes |
| Visitor | Hero, Enquiry demo, Stage, Closing, Contact | Reads, asks, enquires |
| Team | Product page only | Prepares content |

About now has no characters. Nothing was added for decoration.

## 8. What was deliberately not done

- No new colours, fonts, gradients, glass or glow.
- No video, Lottie, Three.js or scroll-jacking.
- No customer names, logos, quotes or results.
- No internal architecture explanation.
- No pricing or plan changes.
- No canonical domain invented; no contact endpoint invented.
- No deployment, commit or external service.

## 9. Owner decisions still open

1. Approve the removal of the eight-area workflow grid from the homepage (still on `/product`).
2. Approve the About still-life direction (no characters).
3. Hero length on tablets (≈950px stacked) versus moving the illustration beside the copy earlier.
4. Whether the stage section earns its place now that the hero tells a customer story.
