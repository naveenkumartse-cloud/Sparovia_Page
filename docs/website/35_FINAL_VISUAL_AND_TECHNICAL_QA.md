# 35 — Final Visual and Technical QA

**Date:** 6 December 2026
**Build under test:** production `dist/` from the working tree, Astro 6.4.8, 6 pages.
**Method:** production build served by `astro preview` on `127.0.0.1:4324`, inspected in
Chromium at 1440, 1024, 768, 390 and 360 CSS px, plus DOM measurements. Screenshots in
`.qa/round2/`.

---

## 1. Technical results

| Check | Command / method | Result |
|---|---|---|
| Type + template diagnostics | `npm run check` | **0 errors, 0 warnings, 0 hints** (30 files) |
| Production build | `npm run build` | **exit 0**, 6 pages in ~3–5 s |
| Routes | GET on the preview server | `/`, `/product/`, `/pricing/`, `/about/`, `/contact/`, `/404.html`, `/robots.txt` → **200** |
| Unknown route | `GET /does-not-exist` | **404** (branded page) |
| Assets | GET logo, icons, OG image, media pair, Three.js chunk | all **200** |
| Banned internal phrases | `grep` over `dist/**/*.html` for the five removed strings | **none found** |
| ZIP integrity | `zipfile.testzip()` | **None** (clean) |
| ZIP served on a plain static server | HTTP checks from `.qa/zip-test` | 9/9 routes and assets **200** |

### Build output (measured with gzip level 9)

| Asset | Raw | Gzip |
|---|---:|---:|
| `index` page CSS | 37,134 B | **6,310 B** |
| Base layout CSS | 15,548 B | 4,121 B |
| `MiniWorld` CSS | 13,677 B | 3,122 B |
| Product page CSS | 13,752 B | 2,678 B |
| Story module JS (scroll + stage buttons) | 17,380 B | **6,228 B** |
| `three.module` (lazy, separate chunk) | 753,251 B | **191,199 B** |
| Whole `dist/` | 2,108,887 B | — |

Initial page weight (HTML + base CSS + page CSS + story JS, before fonts) is roughly
**13–14 KB gzip**; Three.js remains a separate lazy chunk. The two sample photographs add
220 KB, both `loading="lazy"` below the fold.

## 2. Visual review, section by section

| Question | Finding |
|---|---|
| Is the hero original? | Yes — asymmetric head over a full-width miniature stage. No floating card, no second column of UI. |
| Is the product understandable? | The stage shows notes → one approved record → three surfaces → visitor; the caption names it a sample. |
| Does the miniature environment make sense? | All objects share one ground line and light direction; the desk occludes the owner's legs, so the figure stands behind it. |
| Are characters integrated? | Owner and visitor are placed on the ground line at consistent relative scale inside the scene; no character overlaps body copy. |
| Does 3D have a beginning and an end? | Six written stages, a scene that opens scattered and closes on a published site and an enquiry, plus an end card with a link. |
| Is the 3D scene substantial? | Section is 420vh (was 520vh) and the frame up to 660px; the fallback composition now fills the frame. |
| Is Image Studio relevant? | Yes — a real workshop photograph, degraded copy vs source, labels and an honest caption. |
| Does Product explain capabilities? | Eight chapters with one premise and one object each, plus a platform map in the hero. |
| Does About have a meaningful visual? | Yes — the shopfront view of the same world, beside the copy. |
| Is spacing improved? | Section padding 136 → 92px max; hero, product and about heads tightened; the story lost 100vh. |
| Is it cohesive? | One palette, one type pairing, one character family, one hairline language across six pages. |
| Is mobile usable? | 360/390 stacked, full-width buttons, stage as a compact story, no horizontal overflow. |

## 3. Accessibility observations (not a conformance claim)

Verified by inspection:

- Every control is native (`button`, `a`, `input[type=range]`, `details`, `summary`).
- Focus is visible on light and dark surfaces (`:focus-visible`, 2px, 3px offset).
- Status changes use `role="status"` / `aria-live="polite"` and text, not colour alone.
- The hero and About scenes are `role="img"` with descriptive labels; the 3D canvas is
  `aria-hidden` with the story duplicated in text.
- Reduced motion disables transitions, character breathing, the 3D scene and scroll
  smoothness, and shows the static composition.
- The comparison's range input is labelled; the visual divider is `aria-hidden`.
- Contrast of body copy on `#fff` (`#475569`) and of headings (`#172033`) is comfortable;
  the dark stage's secondary text was raised to `#a8b7d4`, and inactive stage steps from
  0.34 to 0.52 opacity.

**Not done:** no screen-reader session, no automated axe/Lighthouse audit, no 200% zoom
pass, and no formal WCAG 2.2 AA conformance claim. Those remain open and are not implied by
this document.

## 4. Known limitations and outstanding work

1. **WebGL scene not visually captured.** The preview browser could not create a WebGL
   context, so `.story-frame` never reached `is-ready`; only the fallback composition was
   seen. Geometry and camera code were reviewed but not rendered. Capture on a
   WebGL-capable machine before launch.
2. **No canonical URL or sitemap in the package.** The canonical domain is not approved;
   `SITE_URL` must be supplied at build time (see hosting instructions).
3. **Contact does not send.** It validates and prepares a message by design; there is no
   endpoint.
4. **No legal pages** (privacy, terms) exist or are linked.
5. **No automated tests.** The repository has no test suite; interactions were exercised
   manually in the preview.
6. **Photographs are generated samples**, labelled as illustrative in the UI and in doc 33.
7. **Not deployed.** Nothing was published, pushed or committed (the workspace is not a
   git repository).

## 5. Reproduction

```bash
npm run check
npm run build
npm run preview -- --host 127.0.0.1 --port 4324
# screenshots: .qa/round2/*.png
python .qa/prepare_image_studio.py   # regenerates the image-studio pair
python .qa/make_zip.py               # rewrites release/Sparovia-Website-Hosting.zip
```
