# 20 — Final Production Visual Audit

**Method:** production build served at `127.0.0.1:4330`, rendered in Chromium at 1440, 1024,
768, 390 and 360 px. Screenshots in `.qa/redesign/`. Evidence is from the rendered page, not
from reading CSS alone.

## Baseline (before this pass)

| # | Finding | Severity |
|---|---|---|
| B1 | Header/footer used a hand-drawn SVG approximation, not the official logo | Critical |
| B2 | No favicon or social image derived from the real brand asset | High |
| B3 | 3D told five abstract movements; publishing and enquiry were absent | Critical |
| B4 | 3D nodes were generic cubes/octahedra with no product meaning | High |
| B5 | Character family had four poses; no gaze, no reaction to interactions | High |
| B6 | Story copy overflowed a 900 px viewport; steps collided with the frame note | High |
| B7 | Two stage-one cards clipped the 3D frame edge | Medium |
| B8 | Engine connector lines lingered into the AI stage as stray diagonals | Medium |
| B9 | Stage five overlapped the AI suggestion, draft and published site | Critical |
| B10 | Mobile header logo stayed 114 × 38 and crowded the menu | High |
| B11 | Context demo highlighted “Structured” and “Approved” simultaneously | Medium |
| B12 | AI character reaction selected from the wrong DOM root, so it never fired | Medium |
| B13 | Hero character at tablet pointed away from the record into empty space | Medium |
| B14 | Stage-six visitor and lead tray clipped the frame edges | Medium |

## What was inspected

- Every route: home, product, pricing, about, contact, 404.
- Header, footer, hero, fragmentation, context demo, workflows, all six 3D stages, AI,
  image comparison, publishing, enquiry, principles, CTA, About cast.
- Logo at 1440, 768, 390, 360; footer; favicon and OG assets.
- Interactive states: context approved, AI suggested/accepted/published, enquiry submitted,
  pricing toggle (previous build), contact validation (previous build).

## Resolutions

| # | Resolution | Evidence |
|---|---|---|
| B1 | Official lockup replaces the SVG in `Logo.astro`; original untouched | `01-hero-1440.png`, `about-cast-1440.png` |
| B2 | 32/180/192/512 icons from the supplied symbol; 1200 × 630 OG lockup | assets in `public/`, sizes recorded in doc 19 |
| B3 | Six-stage story: fragmentation → context → engine → AI gate → publishing → enquiry | `story-02`…`story-06b.png` |
| B4 | Nodes rebuilt as content stack, website page, component blocks, framed media and visitor marker | `story-03` (engine frame) |
| B5 | Seven poses + gaze + event-driven nod/lift reactions | `ai-accepted-1440.png`, `context-approved-1440.png`, `about-cast-1440.png` |
| B6 | Compact copy, shorter step text, height-aware density, two-line heading | `story-05b.png` |
| B7 | Fragment positions pulled inside the camera width | live stage 01 |
| B8 | Connector fade window shortened to 2.85–3.05 | `story-04` (no stray diagonals) |
| B9 | Stage five keyframes rebuilt: suggestion exits, draft left, site right, publish token between | `story-05b.png` |
| B10 | Mobile lockup 90 × 30, menu control 44 × 44 | `mobile-360.png`, `mobile-390.png` |
| B11 | Only “Approved” is current after approval | `context-approved-1440.png` |
| B12 | Reaction lookups scoped to `document` | interaction test: `is-reacting` present, state `accepted` |
| B13 | Character mirrored at ≤920 px and chip moved into flow | `tablet-768-hero-visual.png` |
| B14 | Visitor moved inward, site shifted left, draft faded back | `story-06b.png` |

## Remaining visual limitations

- Screenshot capture in this environment occasionally composites one frame behind the DOM;
  the counters, active step and canvas were cross-checked with direct evaluation.
- The 1024 px layout was inspected through geometry (no overflow, navigation intact) but no
  screenshot was saved for it.
- The animation itself (blink, breathing, nod, camera easing) is verified by code and class
  state, not by frame-by-frame capture; still images cannot prove motion.
- The Freebuff overlay badge appears over the top-left corner in several screenshots; it is
  the agent UI, not part of the site.
