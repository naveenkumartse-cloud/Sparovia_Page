# 23 — Visual Implementation Report

**Build:** production, 6 routes, exit 0. **Checks:** `astro check` 0/0/0.
**Served:** `http://127.0.0.1:4330`.

## Changed files

| File | Change |
|---|---|
| `src/components/ui/Logo.astro` | Rewritten around the official lockup; responsive `srcset`; 90–114 px |
| `src/layouts/BaseLayout.astro` | Logo preload, PNG icon links, OG dimensions/alt |
| `src/components/layout/Header.astro`, `Footer.astro` | New logo sizes and spacing |
| `src/components/home/StoryStage.astro` | Six-stage scene, new geometry, camera, choreography, scroll repaint, copy |
| `src/components/ui/Character.astro` | Seven poses, gaze, head tilt, event reactions |
| `src/components/home/ContextDemo.astro` | Owner review character, reaction, chip-state fix |
| `src/components/home/AiDemo.astro` | Reviewing pose, reaction hook (corrected root) |
| `src/components/home/EnquiryScene.astro` | Visitor motion and submit reaction |
| `src/components/home/Hero.astro` | Gaze direction, tablet mirroring, chip flow, mobile eyebrow |
| `src/components/home/Fragmentation.astro`, `PublishGate.astro`, `src/pages/about.astro`, `src/pages/contact.astro` | Motion on figures |
| `package.json` | Unchanged — no new dependencies |

**Removed:** `public/favicon.svg` (recreated mark).
**Added:** `public/brand/*`, four PNG icons, regenerated `public/og.jpg`.

## Measurements after the pass

| Asset | Raw | Gzip |
|---|---|---|
| Initial JS (StoryStage module + inline) | 22,637 B | **8,071 B** |
| Three.js chunk (lazy) | 753,251 B* | **191,189 B** |
| CSS, homepage (two files) | 55,439 B | **10,789 B** |
| Fonts fetched at runtime (3 latin files) | ~92 KB | — |
| Header logo (480 w WebP) | 23,866 B | — |
| Original lockup (source, not fetched) | 114,444 B | — |
| Social image | 42,730 B | — |

\* Three chunk raw size is reported by the bundler; gzip measured directly from `dist`.

Initial transfer ≈ 135 KB with the logo and fonts, excluding the lazy 3D chunk. Previous
initial JS was 5.67 KB gzip; the six-stage scene adds ~2.4 KB. Still far inside the 60 KB budget.

## Responsive render results

| Width | Rendered | Result |
|---|---|---|
| 360 | Screenshot | Logo 90 × 30; menu control 44 px; `scrollWidth` 345 ≤ 360; eyebrow simplified |
| 390 | Screenshot | Logo 114 × 38 before the mobile fix, 90 × 30 after; no overflow |
| 768 | Screenshot | Mobile navigation, single-column hero, mirrored owner pointing at the record, stacked footer |
| 1024 | Geometry check | No horizontal overflow; desktop navigation and two-column layouts active |
| 1440 | Screenshots | Header, hero, context, AI, About cast, six 3D stages |

## Interaction results

- Context demo: `approved`, owner visible and reacting, only “Approved” current.
- AI: `suggested → accepted`, draft text changes, publish enabled, character reacting.
- Enquiry: submit adds one illustrative lead (previous build; component unchanged apart from
  the reaction hook).
- Pricing and contact flows are unchanged from the verified build; no source edits touched
  their logic.
- 3D: stage counter, caption, active step and canvas all advance with scroll (02–06 captured).

## Composition decisions

- Official lockup lives only on light surfaces; the dark stage is reserved for the story.
- The copy column now leads with a two-line statement and six compact movements; at 900 px and
  below the lede and footnote step aside so the list and frame fit a single viewport.
- The hero character mirrors on narrow layouts so its gesture continues to address the record.
- 3D objects are schematic product concepts, not arbitrary primitives.

## Remaining issues

- The supplied lockup includes a tagline that is very small at 30–38 px; legibility of that line
  is limited by the asset, not the CSS.
- Only one (light) logo variant exists, so no dark-surface usage is possible yet.
- Screenshot capture lags the DOM by a frame in this environment; stills were cross-checked
  against computed state.
- Motion (easing, blink, nod) is not proven by stills.
