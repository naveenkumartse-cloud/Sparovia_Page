# 24 — Final QA & Evidence

**Build:** `npm run build` — 6 pages, exit 0.
**Types:** `npm run check` — 0 errors, 0 warnings, 0 hints.
**Server:** static preview at `http://127.0.0.1:4330`.

## Tests executed

| Test | Expected | Result |
|---|---|---|
| Logo request | 200, `image/webp`, 480 w selected | Pass (`currentSrc` = 480) |
| Header logo size 1440 | ≈ 114 × 38 | Pass |
| Header logo size 360/390 | ≈ 90 × 30 | Pass after fix |
| Footer logo | Renders on mist surface | Pass |
| Favicon / apple icon | 200, PNG | Pass |
| OG metadata | 1200 × 630, alt, type | Pass |
| Route check | 6 routes + assets 200 | Pass |
| Context toggle | `approved`, `aria-pressed=true`, status text | Pass |
| Context character | opacity 1 after approval, reacting | Pass |
| Context chips | only “Approved” current | Pass after fix |
| AI suggest → accept | state `accepted`, draft changed, publish enabled | Pass |
| AI character reaction | `is-reacting` present on reviewing pose | Pass after root fix |
| 3D boot | three chunk requested, canvas sized 740², `is-ready` | Pass |
| 3D stages 01–06 | counter/caption/active step advance | Pass |
| Stage 2 canvas | record with filled rows and check | Pass (`story-02.png`) |
| Stage 3 canvas | record, five schematic nodes, gate | Pass (`story-03.png`) |
| Stage 4 canvas | suggestion, gate, accept token, draft | Pass (`story-04.png`) |
| Stage 5 canvas | draft left, published site right, token | Pass (`story-05b.png`) |
| Stage 6 canvas | site, visitor, enquiry bubble, lead tray | Pass (`story-06b.png`) |
| Responsive overflow 360/390/768/1024/1440 | `scrollWidth ≤ innerWidth` | Pass (e.g. 1009 ≤ 1024) |
| Pricing at 1024 | 799/1,499/2,499 → 7,990/14,990/24,990, “/ year” | Pass |
| Contact at 1024 | 3 errors on empty, Growth preselect, prepared message, “Not sent” | Pass |
| Enquiry submission | 1 lead, “1 new”, visitor reacting | Pass |
| About cast | three figures, props, captions | Pass |
| Reduced motion | 3D not booted, reveal visible | Code path + CSS; not OS-profiled |
| Logo recolouring/cropping | None beyond favicon symbol crop | Pass by asset inspection |

## Defects found and repaired in this pass

1. Header logo raced its async decode on first paint → preload added.
2. Mobile logo ignored the 30 px override because inline custom property won → direct media rule.
3. Story copy overflowed 900 px → compact copy + height-aware density.
4. Stage-one cards clipped the frame → positions pulled inward.
5. Engine nodes were generic primitives → rebuilt as content/website/components/media/visitor.
6. Stray connector diagonals in stage four → fade window shortened.
7. Stage five stacked suggestion, draft and site → keyframes separated.
8. Stage-six visitor/tray clipped → positions corrected, site shifted.
9. AI reaction never fired (queried inside the demo card) → scoped to document.
10. Context demo highlighted two states → approved-only rule.
11. Context character was invisible on first frame → transition verified after 0.5 s.
12. Tablet hero character pointed away → mirrored.

## Evidence files

- `.qa/redesign/01-hero-1440.png` — official logo, hero, context panel
- `.qa/redesign/story-02.png` … `story-06b.png` — six-stage canvas
- `.qa/redesign/ai-accepted-1440.png` — accepted draft with reviewing character
- `.qa/redesign/context-approved-1440.png` — approved record with owner
- `.qa/redesign/about-cast-1440.png` — three-role cast
- `.qa/redesign/tablet-768-hero-visual.png` — mirrored hero character
- `.qa/redesign/mobile-390.png`, `mobile-360.png` — mobile header/hero

## Not verified

- **1024 px screenshot** — layout, pricing and contact measured (no overflow, navigation correct), no image saved.
- **Motion quality** — stills cannot prove easing, blinking or nod timing.
- **WebGL failure fallback** — code path and poster exist; not exercised by disabling WebGL.
- **OS reduced-motion profile** — CSS/JS reviewed, not toggled at OS level.
- **LCP/INP** — this browser throttles frames; paint entries were unavailable. Asset budgets and
  gzip sizes are measured, runtime vitals are not.
- **Screen reader** — no NVDA/VoiceOver pass.
- Nothing outstanding for contact/pricing; both were re-run in this pass at 1024 px.

## Acceptance gates

| Gate | Status |
|---|---|
| Official logo used, proportional, consistent | PASS |
| Product narrative includes publishing and enquiry | PASS |
| 3D meaningful and rendered at six stages | PASS (stills) |
| Characters consistent and expressive | PASS |
| Animations purposeful and event-driven | PASS by implementation; motion unrecorded |
| Alignment across required widths | PASS at 360/390/768/1440; 1024 geometry only |
| Interactions truthful | PASS |
| SEO metadata intact | PASS |
| Build/type checks | PASS |
| Documentation | COMPLETE (19–24) |
| Performance vitals | UNVERIFIED |
| Accessibility conformance | NOT CLAIMED |
| Deployment | NOT PERFORMED |
