# 27 — 3D Story: Final Narrative

**Date:** 5 December 2026
**Implementation:** `src/components/home/StoryStage.astro` (Three.js 0.187, lazy-loaded,
scroll-scrubbed, static poster fallback).

## 1. The required arc, mapped to the scene

| Movement | Required beat | Scene content (unchanged geometry) | Copy (rewritten) |
|---|---|---|---|
| 01 | A business has disconnected information | Six floating panels: text pages, media frames, enquiry forms | **Six fragments, no shared home** — identity, services, content, images, the website and enquiries start apart. |
| 02 | Transformation: Business Context | One record panel; six fields fill in; a green check draws | **One approved record** — you review your facts once. They become a single Business Context. |
| 03 | Connection: Business Experience Engine | Five schematic nodes (content stack, website page, component blocks, framed media, visitor marker) joined to the record by connectors | **Everything that reads it** — website, components, content, media and visitor experience draw from that record. |
| 04 | Intelligence: human-controlled AI | Suggestion card, human gate, accept token, draft panel | **A suggestion at your gate** — AI proposes wording. You review it; accepting changes a draft, not the site. No autonomous publishing is shown. |
| 05 | Control: publishing | Draft panel, publish token travelling to the public site, green edge on the site | **You press publish** — draft and public stay separate until you make the decision. |
| 06 | Completion: a coherent experience | Published site, visitor with phone, enquiry bubble travelling to the lead tray | **A customer can act** — the live experience earns a genuine enquiry. The story is complete. |

The scene is unchanged in geometry, camera path and lighting: it already carried these
beats. The work in this pass was narrative clarity and the ending.

## 2. The ending

Previously the animation simply stopped at stage six; the page then moved on to the AI
section with no conclusion. Two changes:

1. **A settled final composition.** The last camera keyframe holds the published site
   centred, the visitor standing in front of it, the enquiry bubble beside the form and
   the lead tray receiving it. Nothing fades to black.
2. **An end card in the frame.** At the final stage the frame gains `is-ended`, which
   fades in a card at the lower right:

   > **Where it lands**
   > One business, finally telling the same story everywhere.
   > *See where you stay in control →* (links to the Contextual AI section)

The card gives the section a conclusion and a deliberate transition to the next
section. It is plain HTML over the canvas, so it also appears for users whose WebGL ran
and then failed, and it is keyboard-reachable only when visible (`pointer-events` and
opacity are tied to `is-ended`).

## 3. Motion, fallback and reduced motion

- The scene advances only with scroll position (`progress = target`); there is no
  autonomous camera animation and no scroll hijack.
- Ambient rotation is extremely small (record ±0.04 rad) and the render loop exits when
  the section is offscreen (`rect.bottom > -200 && rect.top < innerHeight + 200`).
- Device pixel ratio is capped at 1.75.
- Three.js is imported dynamically only when the section approaches the viewport.
- No WebGL, a failed import, or `prefers-reduced-motion: reduce` at boot leaves the
  static SVG poster in place. On ≤860px the canvas is not booted at all; a static
  composition is shown.
- Every stage's meaning is in the written step list, so no information exists only in
  the canvas.

## 4. Verification

- Stage state machine: scrolling to the end sets the active step to **A customer can
  act**, counter `06`, and adds `is-ended` to the frame. Verified in the running build
  by DOM inspection.
- The renderer itself could **not** be captured in this environment: the Three.js chunk
  loads (HTTP 200) but the preview browser fails to create a WebGL context, so
  `.story-frame` never reaches `is-ready` and the poster is shown instead.
- Rendered stills of stages 01–06 exist from the previous build in `.qa/redesign/`
  (`story-01.png` … `story-06b.png`). They show the same scene because the scene code
  was not modified. They are **not** re-captures of this build.
- Consequence: the new end card has not been seen over a live 3D frame; it has been
  verified as DOM/CSS state only. This is recorded as an outstanding item in doc 28.

## 5. Why not replace the 3D with a simpler illustration

The scene does explain something a static diagram cannot: sequence, cause and the
hand-off between record, suggestion, draft, publish and enquiry. With a static poster
fallback and a written six-stage list, it earns its weight. The 186 KB gzip chunk is
lazy and never blocks first paint.
