# 08 — Technical and Performance Plan

**Status:** PROPOSED for owner approval. No dependency, config or source change has been made.

---

## 1. Current architecture (verified)

| Layer | Current state |
|---|---|
| Framework | Astro 6.4.8, `output: 'static'`, no adapter |
| Build | Vite via Astro; 6 pages; no JS chunks (scripts inline); CSS per page |
| Language | TypeScript in `.astro` frontmatter; `astro check` clean |
| Styling | One global CSS token file + scoped component styles |
| Fonts | `@fontsource-variable/inter`, `@fontsource/instrument-serif` (self-hosted, multiple subsets) |
| 3D | Dependency `three@0.187.0` present but **unimported**; no scene in `src/` |
| Client JS | Inline per-component scripts; no framework runtime |
| Navigation | Full document loads |
| SEO | Per-page metadata; canonical/sitemap require `SITE_URL`; `robots.txt` present |
| Hosting | Static files in `dist/`; no server, no backend, no analytics |
| Tests | None (manual QA only) |

---

## 2. Proposed minimal changes

The redesign is intentionally additive at the infrastructure level: **one dependency removed, none
added**.

| Change | Files | Why |
|---|---|---|
| Add `ClientRouter` | `src/layouts/BaseLayout.astro`, `astro.config.mjs` (only if prefetch tuning is needed) | Locked navigation requirement; official supported API |
| Lifecycle utility | new `src/scripts/lifecycle.ts` | Idempotent init + cleanup shared by all components; avoids duplicated ad-hoc listeners |
| Rewrite hero scene | new `src/components/home/LivingBusiness.astro` (+ `src/components/illustrations/room/*.astro` or one layered SVG) | Locked five-scene hero; integrated composition |
| Retire the old hero | `src/components/home/Hero.astro`, `src/components/home/StoryStage.astro` removed/replaced | The story now lives in the hero; the duplicate chapter is removed |
| Hero lifecycle | inside `LivingBusiness` | Pause offscreen/hidden, replay, reduced motion, no-JS static story |
| About identity | `src/pages/about.astro` + new `src/components/illustrations/Convergence.astro` | Distinct abstract editorial visual; no characters |
| Product demonstrations | `src/pages/product.astro` (restructure), `src/components/product/Demo*.astro` | Show the system; keep the plan foundation |
| Navigation active state | `src/components/layout/Header.astro` (+ optional client pass) | Correct `aria-current` after soft navigation |
| Page scripts to lifecycle | `BaseLayout`, `PricingTable`, `ImageCompare`, `contact` | Survive repeated navigation |
| Design tokens | `src/styles/global.css` | Spacing scale, studio surface, type scale, state tokens |
| Remove dead code | delete `MiniWorld.astro`, `FacadeScene.astro`, `SystemMap.astro` | Not imported; maintenance noise |
| Remove `three` | `package.json` + lockfile | No imports; unused install weight; no 3D in the approved direction |
| Copy corrections | all pages | `09` findings: internal language, unapproved terms |
| SEO | `astro.config.mjs` + `BaseLayout` | `SITE_URL`-driven canonical/sitemap, OG completeness |
| Hosting package | `release/` build script or documented steps | Deliverable per brief §20 |

**Not changed:** framework, rendering mode, hosting model, fonts, brand asset pipeline, pricing
values, product claims, route set.

---

## 3. Dependency decisions

| Package | Decision | Reason |
|---|---|---|
| `astro@6.4.8` | **Keep** | Meets every requirement; Astro 7 needs Node ≥ 22.23.4 and this machine has 22.23.2. No evidence of a material limitation. |
| `@astrojs/sitemap` | **Keep** | Static sitemap when the domain is approved |
| `@fontsource-variable/inter` | **Keep** | Self-hosted, no third-party request |
| `@fontsource/instrument-serif` | **Keep** | Brand display face |
| `three@0.187.0` | **Remove (proposed)** | No imports; the new hero is SVG/CSS; carrying it invites a 190 KB chunk and an unreviewable WebGL surface |
| GSAP | **Do not add** | The required motion is CSS keyframes + timers; a 70 KB animation runtime buys nothing here |
| Lottie / Rive / Spline | **Do not add** | Binary assets, reduced-motion complexity, no review path in this environment |
| React / Vue / Svelte | **Do not add** | No interactive island needs a component framework; Astro + TS is sufficient |
| Any backend, CMS, analytics, payment | **Do not add** | Outside approved scope; no requirement in this brief |

If the owner wants real 3D later, that is a separate approved decision with its own performance
budget and a verifiable WebGL test environment.

---

## 4. Rendering strategy

- **Static HTML per route.** All copy, headings, the hero's final frame and every demonstration's
  default state are in the HTML.
- **SVG for the world.** Inline, no external image request, no GPU context, scales crisply,
  inspectable, and the same markup serves the no-JS and reduced-motion states.
- **CSS for motion.** Keyframes scoped to `[data-scene]`, transitions on state attributes.
- **A small controller per interactive region.** No global store. State lives in data attributes on
  the component root.
- **Progressive enhancement.** Without JS: the final hero frame + all captions, the static plan
  table (both billing columns shown or monthly stated), the comparison at 50 %, the form's
  `<noscript>` guidance, working links.
- **Images:** AVIF/WebP where available, explicit `width`/`height` (no CLS), `loading="lazy"` below
  the fold, `fetchpriority="high"` only for the hero's poster if one is used (it is inline SVG, so
  none), `decoding="async"` everywhere else.
- **Fonts:** self-hosted subsets; `font-display: swap` as provided by Fontsource; `preload` only the
  two latin faces actually used above the fold; no more than two families.

---

## 5. SEO plan

| Requirement | Implementation | Verification |
|---|---|---|
| Static HTML | unchanged | `dist/**/index.html` contains the copy |
| Unique title/description | per page, reviewed for length | inspect built HTML |
| Canonical | `SITE_URL` + path | build with the approved domain, inspect `<link rel=canonical>` |
| Sitemap | `@astrojs/sitemap` when `site` set | `dist/sitemap-index.xml` exists and lists 5 public routes |
| Robots | `Allow: /`; add `Sitemap:` when available | fetch `/robots.txt` |
| Open Graph / Twitter | absolute image and URL when site set | inspect meta after build |
| Heading hierarchy | one `h1`, no skipped levels | per-page audit |
| Internal links | all resolve 200 | crawl built preview |
| Alt text | meaningful for content images; empty for decorative | inspect |
| Structured data | none until an owner-verified organisation record exists | explicit note |
| 404 | status 404, `noindex` | preview request |
| No accidental noindex | only `/404` | grep `noindex` in source |

**Not claimed:** rankings, indexing, crawl budget or Core Web Vitals "pass" without measurement.

---

## 6. Accessibility plan (WCAG 2.2 AA target, verified not assumed)

| Area | Implementation | Check |
|---|---|---|
| Keyboard | All controls native and tabbable; scene group arrow keys; skip link | Tab through every page; no trap |
| Focus visible | 2 px cobalt ring, offsets; `scroll-margin-top` under the sticky header | Visual + computed style |
| Focus not obscured (2.4.11) | sticky header ≤ 64 px; scroll padding on anchors | Keyboard test on each in-page link |
| Target size (2.5.8) | ≥ 24 px, 40–48 px for primary | Measure |
| Names/roles | `aria-pressed`, `aria-current`, labelled groups, form labels | Accessibility tree inspection |
| Form errors | inline text, `aria-invalid`, `aria-describedby`, focus to first invalid, summary | Submit empty and invalid |
| Contrast | tokens verified; non-text UI ≥ 3:1 | Compute + tool |
| Zoom / reflow | 200 % zoom, 320 px equivalent width, no horizontal scroll | Browser test |
| Motion | reduced-motion static state for every animation | Emulate in DevTools |
| Screen reader | landmarks, headings, live regions at scene boundaries | At minimum a keyboard + SR spot check; report exactly what was done |
| Semantic HTML | `header/nav/main/section/footer`, one `h1`, lists for lists | Inspect |
| Slider | labelled range, value text, keyboard arrows | Operate with keyboard |

**Honest limitation:** no screen-reader session has been run in this project. Stage B must either
run one (NVDA on Windows is available to the owner) or state that only structural/keyboard checks
were done.

---

## 7. Performance plan and measurement

### 7.1 Budgets (targets, not results)

| Metric | Target | Where measured |
|---|---:|---|
| LCP (mobile, initial load) | ≤ 2.0 s | Lighthouse, throttled mobile |
| CLS | ≤ 0.02 | Lighthouse / observed |
| INP | ≤ 200 ms | Lighthouse (lab proxy); field data unavailable |
| Initial JS (gzip) | ≤ 60 KB | Sum of scripts on first load |
| 3D chunk | ≤ 220 KB gz | N/A — no 3D shipped |
| Total page weight (home, gz, excl. fonts) | ≤ 120 KB | Build measurement |

### 7.2 Method (must be stated in the report)

- Build with the approved `SITE_URL`; serve `dist/` with `astro preview` on `127.0.0.1`.
- Chrome DevTools Lighthouse, **Mobile**, "Simulated throttling", clear storage.
- Run each page 3× and report the median, plus the raw run range.
- Measure gzip with the same level used for reporting (level 9) and state it.
- Soft navigations are **not** new LCP candidates; report them separately as "soft navigation
  completed in X ms" from the router's timing, not as LCP.
- Fonts: report the two latin face sizes actually fetched.
- Images: report the real image bytes on the page.
- Record the machine (CPU/RAM), OS, browser version and Node version.
- If a target is missed, report the cause and a remedy; do not restate the target as a result.

### 7.3 Known risks to the budget

1. The hero SVG is inline HTML; five frames can bloat the document. Mitigation: one architecture
   layer, per-scene groups toggled by CSS (`hidden`/`opacity`), target ≤ 30 KB raw for the scene.
2. The Product page's demonstrations could each ship JS. Mitigation: one small controller per
   demo, shared helpers, no frameworks.
3. Instrument Serif + Inter across many subsets. Mitigation: preload only the latin variable
   faces; the browser fetches others only if needed.
4. Inline CSS per page grows with the design. Mitigation: keep component styles scoped; move shared
   primitives to `global.css`; measure per page.

---

## 8. Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Logo colour conflict unresolved | High | Brand inconsistency | Owner decision before Phase 2; do not recolour the asset |
| No genuine Image Studio photograph | High | Truth/brand problem | Owner supplies a licensed image; otherwise keep the current honest label and state the limitation |
| Contact has no destination | High | Commercial dead end | Owner supplies email/booking; until then the composer stays honest and is not presented as sending |
| Hero story becomes "diagram with people" again | Medium | Fails the core creative requirement | Scene review gate after implementation; characters must act on props; no release until the story reads without captions |
| Client router breaks page scripts | Medium | Silent functional failure | Lifecycle contract + the 14-case navigation test |
| SVG complexity bloats HTML / slows INP | Medium | Performance target miss | Layer budget, measurement, defer non-critical scene groups |
| "Illustrative" labels drift into internal jargon | Medium | Brand/credibility | Content audit gate before build |
| Pricing terms conflict with owner intent | Medium | Legal/commercial | Remove unapproved terms or obtain written approval |
| No domain → no canonical/sitemap | High | SEO incomplete | Owner supplies domain; build with `SITE_URL`; do not claim SEO completeness without it |
| Accessibility regressions in new controls | Medium | WCAG failure | Keyboard + reduced-motion + contrast checks on every new control |

---

## 9. Verification commands (Stage B)

```bash
npm run check
npm run build
npm run preview -- --host 127.0.0.1 --port 4324
# route + asset HTTP checks
# 14-case navigation test in Chromium
# keyboard, reduced-motion, 200% zoom checks
# Lighthouse mobile ×3 per page (median reported)
# gzip measurement of dist/
# hosting ZIP built from dist/ only, tested on a plain static server
```

No test is deleted or weakened to obtain a pass. If a check cannot run, it is reported as not run.
