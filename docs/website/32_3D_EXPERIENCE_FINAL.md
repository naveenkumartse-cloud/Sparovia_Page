# 32 — 3D Experience: Composition, Narrative and Fallback

**Date:** 6 December 2026
**File:** `src/components/home/StoryStage.astro`
**Evidence:** `.qa/round2/story-1440c.png` (static composition at 1440),
`.qa/round2/story-390.png` (mobile), `.qa/round2/story-1440.png` (before this pass)

---

## 1. Narrative (unchanged in geometry, now fully legible in fallback)

| Stage | Scene | Copy |
|---|---|---|
| 01 | Six fragments float apart | "Six fragments, no shared home" |
| 02 | The fragments converge into one record; fields fill; a check appears | "One approved record" |
| 03 | Engine nodes appear and connectors draw from the record | "Everything that reads it" |
| 04 | A suggestion card appears behind a gate; a green acceptance token | "A suggestion at your gate" |
| 05 | A publishing token crosses from draft to public; the site frame turns green-edged | "You press publish" |
| 06 | The published site enlarges; a visitor appears; an enquiry bubble reaches the lead tray | "A customer can act" |

Camera keys follow the same beats: neutral wide → closer on the record → offset toward the
engine → centred on draft and gate → settle right with the published site.

## 2. Composition changes in this pass

| Property | Before | After | Reason |
|---|---|---|---|
| Section height | `520vh` | `420vh` | Six stages do not need five screens of scroll |
| Grid columns | `0.86fr / 1.14fr` | `0.8fr / 1.2fr` | Give the scene more of the width |
| Frame max height | `70vh` | `min(78vh, 660px)` | The scene was visibly small in a large dark section |
| Inactive stage opacity | `0.34` | `0.52` | 0.34 failed readability on `#08152d` |
| Stage list | static `<li>` | `<button>` with `aria-current` | Make the story explorable |
| Static composition | small abstract sketch | full six-beat scene | It is what most users without WebGL actually see |

## 3. The static composition

The fallback is a 660 × 520 SVG that mirrors the 3D choreography:

- **Scattered** — three dashed, slightly rotated cards with a mono label.
- **Approved record** — a card with four labelled fields and a green "APPROVED" chip.
- **Surfaces** — website, media and enquiry objects on the right.
- **Gate** — a dashed line down to a "YOU PUBLISH" pill, then "A VISITOR CAN ACT".

It renders identically at any width, in reduced motion, and on mobile. Connector paths
carry `fill="none"` — without it, open paths paint as black wedges (a defect caught and
fixed in this pass).

## 4. Performance behaviour (unchanged, verified by reading the code)

- Three.js is a dynamic import inside a proximity/IntersectionObserver boot, so it never
  loads at first paint.
- `powerPreference: 'low-power'`, `setPixelRatio(min(dpr, 1.75))`.
- Rendering skips frames when the section is more than ~200px outside the viewport.
- `renderer.dispose()` on `pagehide`.
- Scene geometry is boxes, lines and circles only; no textures, no post-processing.

Measured final build: `three.module` chunk 753,251 bytes raw / **191,199 bytes gzip**,
loaded lazily. The home page's own module (which contains the story scroll logic) is
17,380 raw / **6,228 bytes gzip**.

## 5. Verified vs not verified

**Verified in this environment**

- Section height, sticky behaviour, stage switching from scroll position, and the stage
  buttons (rects measured: section 4,032px at 960px viewport, sticky 960px, frame 592px
  before the width change).
- The static composition at 1440 and 390: all six beats visible, no clipped labels,
  connectors correct after the `fill` fix.

**Not verified here**

- The WebGL scene itself. The preview browser cannot create a WebGL context, so
  `.story-frame` never receives `is-ready` and the canvas stays at opacity 0. The geometry,
  materials and choreography therefore ran in code review only this pass. Capturing stages
  01–06 on a WebGL-capable machine remains outstanding and is recorded in doc 35.

This is a limitation of the verification environment, not a known defect in the scene.
