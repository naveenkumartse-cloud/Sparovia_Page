# 21 — 3D Storyboard & Design

**Status:** IMPLEMENTED — six stages rendered and inspected. Chunk 191.19 KB gzip (budget 220 KB).

## Narrative

The scene explains the product thesis in six movements. Each movement has one composition and
one sentence in the copy column; nothing essential exists only in WebGL.

| Stage | Scroll | Objects | Meaning | Camera |
|---|---|---|---|---|
| 01 Fragmented reality | 0–17% | Six tilted cards: identity lines, media frame, enquiry form | Identity, services, content, images, website and enquiries are separate | Wide, z 9.9 |
| 02 Business Context | 17–33% | Cards collapse into one 2.75 × 3.5 record with six filling field rows, approved check | Reviewed facts become one stable record | Push in, z 8.3 |
| 03 Experience Engine | 33–50% | Record + five schematics: content stack, website page, component blocks, media frame, visitor marker; connectors draw | Supported areas read from the same record | Pull back, z 9.4, pan right |
| 04 Human-controlled AI | 50–67% | Record left; suggestion card (magenta) right; gate line with cap; green accept token; draft card below | Suggestion → review → accept → draft. The gate is human-owned | z 8.9, centred on gate |
| 05 Explicit publishing | 67–83% | Draft left, published website right, green edge and travelling token between | Draft ≠ public; publishing is one deliberate action | z 8.7, level |
| 06 Genuine enquiry | 83–100% | Website large, visitor figure, enquiry bubble travelling to a lead tray with a green row | A visitor reads the site and sends a real enquiry; that can become a lead | z 8.7, framed wide |

## Art direction

- Palette: stage navy, cobalt structure, white typography bars, one magenta AI card, green only
  for approval/published/lead status.
- Materials: matte standard panels with thin illuminated edges; flat bars for content; no
  textures, models, particles, bloom or post-processing.
- Geometry is schematic, not decorative: every object maps to a named product concept.
- Motion is scroll-driven. Ambient motion is limited to a slow record tilt, node rotation and
  gate cap drift; no continuous camera orbit, no objects floating without a state change.

## Choreography system

- Each object owns six keyframes (position, rotation, scale, opacity) interpolated by scroll
  position, so the scene is a deterministic function of scroll.
- Cross-fades are eased; components leave before the next composition enters.
- The record’s rows fill sequentially in stage two; connectors draw only during stage three;
  the publish token moves only during stage five; the enquiry bubble only during stage six.
- Camera has six position/target keyframes and eases between them.

## Fallback and access

- Static SVG poster shows six stages, including the approved check, the published site and the
  lead path. It remains for mobile, reduced motion and WebGL failure.
- Canvas is `aria-hidden`; the six stages are a semantic ordered list with captions; an
  `aria-live` line names the active stage.
- Boot occurs near the section, DPR capped at 1.75, offscreen rendering skipped, reduced motion
  skips boot entirely.
- A scroll listener repaints the current stage immediately, so the visual cannot lag the text
  when the frame loop is throttled.

## Verification

- Canvas 740 × 740 at 1440; `is-ready` applied; three module loaded on proximity.
- Stages 02–06 captured (`story-02`, `story-03`, `story-04`, `story-05b`, `story-06b`).
  Stage 01 was observed live with six cards inside the frame.
- Stage text, counter, active step and caption change together (verified by DOM reads).
- Poster is replaced once the renderer is ready.
- Defects fixed: clipped cards, connector bleed into stage four, stage-five overlap, visitor
  and tray clipping.

## Outstanding

- Frame-by-frame animation quality and camera easing were not recorded; only stills and DOM
  state were checked.
- WebGL fallback was confirmed by code path and DOM, not by disabling WebGL in a separate run.
