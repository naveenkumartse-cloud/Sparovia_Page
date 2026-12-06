# 11 — Performance Report

**Status:** PARTIAL — asset budgets measured; Core Web Vitals could not be measured reliably
in the available preview environment.

> **Update — 5 Dec, redesign pass.** Initial JS is now 8.07 KB gzip (six-stage scene adds
> ~2.4 KB). CSS is 10.79 KB gzip. The header logo is served from a 23.9 KB 480 w WebP
> derivative; the 114 KB original is retained as the source and is not fetched. Three.js
> remains 191.19 KB gzip, lazy. LCP/INP remain unmeasured because the browser throttles
> frames and paint entries are unavailable.

## 1. Targets vs reality

| Metric | Target | Measured | Status |
|---|---|---|---|
| LCP | ≤ 2.0 s | Not measured | NOT MEASURED |
| CLS | ≤ 0.02 | Layout-shift observation returned 0.000, but observer delivery was unreliable | UNVERIFIED (likely very low) |
| INP | ≤ 200 ms | Not measured | NOT MEASURED |
| Initial JavaScript | ≤ 60 KB gz | **8.07 KB gz** | VERIFIED (within budget) |
| 3D chunk | ≤ 220 KB gz | **191.19 KB gz** (753,251 B raw) | VERIFIED (within budget) |

Targets are the prompt's agreed budgets, not claimed results.

## 2. Initial transfer observed (local static server, desktop)

Resource Timing totals from the loaded homepage:

| Type | Transfer |
|---|---|
| JavaScript | 3.6 KB (StoryStage module; Three.js not yet requested) |
| CSS | 11.4 KB (both stylesheets) |
| Fonts | 92.3 KB (Inter latin + Instrument Serif regular/italic) |
| Total observed | ~107 KB |

Navigation timing on that load: TTFB ≈ 11 ms, DOMContentLoaded ≈ 255 ms, load ≈ 256 ms.
These are local, unthrottled numbers and are not production latency claims.

## 3. JavaScript budget breakdown

| File | Raw | Gzip |
|---|---|---|
| `StoryStage…js` (page scripts, incl. demos) | 7,503 B | 3,331 B |
| Inline scripts (reveal, header, demos) | 4,923 B | 2,339 B |
| **Initial total** | **12,426 B** | **5,670 B** |
| `three.module…js` (lazy) | 753,251 B | 191,189 B |

The 3D chunk is requested only after the stage approaches the viewport.

## 4. CSS and fonts

| Asset | Gzip |
|---|---|
| `index.css` (homepage sections) | 6.5 KB |
| `BaseLayout.css` (tokens, header, footer) | 4.3 KB |
| Product page CSS | 2.4 KB |
| Pricing / About / Contact CSS | 1.2–2.0 KB each |

Fonts: only latin subsets are fetched at runtime (verified by resource entries); other
subsets exist in `dist` but are not downloaded. Three font files total ≈ 92 KB.

## 5. Optimisation decisions

- No animation library; CSS transforms only.
- Three.js isolated in one lazy chunk; no addons, no textures, no models, no post-processing.
- DPR capped at 1.75; renderer paused offscreen.
- SVG for all illustrations and characters (no raster requests except the social image).
- System fallbacks declared for both font families.
- No layout-shifting embeds; canvas frame and hero panel use explicit aspect/min dimensions.
- Static HTML, one stylesheet per page group, no client framework hydration.

## 6. Why LCP/INP were not measured

The available Chromium preview delivered neither `paint` nor `largest-contentful-paint`
entries (both empty), and IntersectionObserver callbacks were also not delivered. A
Lighthouse/WebPageTest run was not available in this environment, and installing a browser
automation dependency solely for measurement was not justified without authorization.

**Do not treat the targets as achieved.** To close this gap, run Lighthouse (mobile and
desktop) against the production build on the final hosting origin, then update this report.

## 7. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Three.js chunk on slow 3G | Stage appears late | Poster is shown first; chunk only loads near the section |
| Transparent layered planes | GPU fill cost on low-end devices | Small canvas, DPR cap, no shadows/post FX |
| 420vh scroll section | Long scroll before next section | Mobile/reduced-motion collapse; stage is skippable |
| Font payload (92 KB) | Slight LCP delay | Only latin subsets; could subset further |
| Long homepage HTML | Parse time | Static, no hydration; CSS ~11 KB gz |
