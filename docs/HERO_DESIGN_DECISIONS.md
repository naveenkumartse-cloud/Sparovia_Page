# Hero Design Decisions — Sparovia

## Rejected alternatives

1. **Single-room counter scene (previous).** Two characters in one room, floating cards, dotted connector. Rejected: reads as assembled objects; no clear beat; owner-rejected.
2. **Hub-and-spoke "approved record" diagram.** One central record radiating to four destinations. Rejected: still a diagram, not a story; hard to read on mobile; risks exposing internal structure.
3. **Before/after split panel.** Scattered tools on the left, one clean page on the right. Rejected: only communicates "organised vs not"; misses the customer-discovery and enquiry beats; too close to the existing fragmentation section.

## Selected direction: "Five-frame journey"

A linear, editorial storyboard of five grounded moments:
1. **What you offer** — a plain list of services, written once.
2. **One approved record** — those services become one reviewed record.
3. **A page people read** — the record becomes the customer-facing page.
4. **A real question** — a visitor asks a genuine question.
5. **A real person** — that question reaches the owner as an enquiry.

Each frame is a small, self-contained scene built from real-world objects (list, record fields, mini page, form, lead card). No characters, no floating cards, no dotted connectors, no gradients.

## Why this wins
- Immediate comprehension: each frame is a recognisable object; captions are one sentence.
- Business relevance: follows the actual customer journey.
- Emotional connection: ends on "a real person, a real question".
- Originality: editorial storyboard, not a SaaS hero illustration.
- Visual sophistication: restrained palette, one cobalt accent, serif titles.
- Brand fit: uses locked palette and typography.
- Animation feasibility: lightweight CSS + one small script; no WebGL.
- Mobile adaptability: one active frame at a time with dot navigation; no squeezed columns.
- Performance: no images, no canvas; ~few KB.
- Accessibility: pausable, reduced-motion respected, keyboard-operable dots, text always visible.

## Layout
- Desktop: headline + lede on the left (≈0.95fr), five-frame strip on the right (≈1.05fr). Hero height ≈504px at 1440×900 — fits the first viewport.
- Mobile (≤760px): copy then a single active frame with dot navigation; height ≈824px at 390×844 (within one scroll).
- No `overflow: hidden` clipping of story content; container has `overflow: hidden` only on individual small scenes to keep rounded corners clean (no important content near edges).

## Motion
- Auto-advance every 2.6s; pausable; pauses off-screen and when tab hidden; reduced-motion disables autoplay (shows frame 1).
- Dot buttons allow manual jump.
- No scroll hijacking.
