# Website Test Report

**Date:** 7 December 2026
**Environment:** Windows, Git Bash; Node 22.23.2; dev server `astro dev --host 127.0.0.1 --port 4321`; local Chromium preview.
**Repository state:** not a git repository — no commit, push or deploy was performed.

---

## 1. Static and build checks (run, with results)

```
$ npm run check
> astro check
Result (33 files):
- 0 errors
- 0 warnings
- 0 hints
exit code 0

$ npm run build
13:41:45 [build] ✓ Completed in 1.87s
13:41:45 [build] 6 page(s) built in 1.95s
13:41:45 [build] Complete!
exit code 0
```

An earlier build during this pass emitted a CSS syntax error (stray `}` left when the old About illustration CSS was removed). It was repaired at the source; the subsequent build is clean and no minify warnings remain. The final build after the last mobile spacing repair also exited 0.

## 2. Build weight (gzip level 9)

| Asset | Raw | Gzip |
|---|---:|---:|
| `dist/index.html` | 131,587 B | 18,307 B |
| `dist/about/index.html` | 30,022 B | 6,172 B |
| `dist/product/index.html` | 40,371 B | 8,504 B |
| `dist/pricing/index.html` | 27,058 B | 5,280 B |
| `dist/contact/index.html` | 24,324 B | 6,645 B |
| `dist/_astro/ClientRouter...js` (only external JS) | 15,900 B | 5,541 B |

No Three.js chunk, no animation library. Stated performance targets (LCP, CLS, INP) were **not measured**; no Lighthouse, WebPageTest or field data was collected.

## 3. Browser checks

Server readiness: `curl` returned `200 text/html` for `/` and `/about` before inspection.

### 3.1 Horizontal overflow

Measured `document.documentElement.scrollWidth - window.innerWidth` and inspected every element in `main` for a right edge beyond the viewport.

| Page | Width | Page overflow | Elements beyond viewport |
|---|---:|---|---|
| `/` | 320 | none (−15 px) | none |
| `/` | 360 | none (−15 px) | none |
| `/` | 390 | none (−15 px) | none |
| `/` | 768 | none (−15 px) | none |
| `/` | 1440 | none (−15 px) | none |
| `/product` | 320 | none | none |
| `/product` | 768 | none | none |
| `/pricing` | 320 | none | comparison `table` only, inside `.table-scroll` (`overflow-x:auto`, `tabindex=0`, `role=region`) |
| `/pricing` | 390 | none | same |
| `/contact` | 390 | none | none |
| `/about` | 390 / 1440 | none | none |

Widths 375, 390, 430, 1024, 1280 were **not all tested individually**; 320/360 bracket the small end and 768/1440 the large end. This is reported as partial coverage.

### 3.2 Interaction

- Clicked the hero step **“Review”**: `data-beat` became `4`, the caption changed to the beat-4 text, `aria-pressed` moved to “04 Review”, and the play control reported paused. This confirms the control wiring, caption mapping and pause-on-interaction behaviour.
- Pricing monthly/annual, comparison table region, contact composer and demos were **not re-tested**; they were not modified in this pass.

### 3.3 Visual inspection (screenshots)

| Evidence file | What it shows |
|---|---|
| `.qa/refine-hero-final-1440.png` | Hero copy + business map at beat 3, 1440 wide |
| `.qa/refine-hero-768.png` | Hero at tablet width with the four-column map |
| `.qa/refine-hero-390-mid.png` | Hero map stacked on a phone, with surfaces and publish step |
| `.qa/refine-story-scene4-1440.png` | Six-movement scene, suggestion/review state |
| `.qa/refine-story-scene6-1440.png` | Six-movement scene, publish + enquiry/lead state |
| `.qa/refine-story-mobile-6c.png` | Six-movement scene on a phone, final spacing |
| `.qa/refine-about-1440.png`, `.qa/refine-about-390.png` | About hero illustration, desktop and phone |
| `.qa/refine-pricing-390.png` | Pricing hero and plan card on a phone |
| `.qa/refine-contact-390.png` | Contact hero on a phone |
| `.qa/refine-product-768.png` | Product hero and platform map at tablet width |

Notes from inspection:
- Hero at 1440 fits within a 960 px viewport with the scene complete; the story panel is 467 px tall and the hero 668 px.
- The scene has no clipping or overlapping text at the inspected states.
- The mobile hero stacks copy → notes → context → surfaces → publish → enquiry, in reading order.
- The mobile six-movement scene initially clipped the enquiry card and then overlapped the publish bar. Two repairs were measured: the visitor grid became `30% / minmax(0,1fr)` with the figure dropped below 640 px (card right edge 341 px, scene right edge 355 px), and the mobile surface positions/enquiry offset were changed to `9/27/43 %` and `bottom: 22%`. Final measured gaps: media card bottom 215 px → enquiry card top 224 px; enquiry card bottom 278 px → publish bar top 286 px. No overlap.

### 3.4 Console

`preview_logs` on `/` showed only Vite/Astro debug messages (`[vite] connected`, `[astro] Initializing prefetch script`) and successful module/font requests. No errors or failed requests.

## 4. What could not be verified

1. **Scroll reveal animation playback.** The automated browser tab is `visibilityState: "hidden"`, which suspends `requestAnimationFrame` and IntersectionObserver delivery. `[data-reveal]` elements stayed at `opacity: 0` until forced with `classList.add('is-revealed')` for screenshots. The trigger could not be observed live in this environment.
2. **Hero auto-play timing** (4.2 s cadence, stop at the last beat). Timers do not run while the tab is hidden; only the state machine and click path were verified.
3. **Reduced-motion rendering.** No reduced-motion emulation was available. Both scripts and the CSS branch on `prefers-reduced-motion`, but the rendered result was not seen.
4. **Six-movement scroll synchronisation.** Same visibility limitation; states were inspected by setting `data-scene` directly.
5. **Accessibility conformance.** No axe, Lighthouse, keyboard-only walkthrough or screen-reader session was performed. No WCAG conformance is claimed.
6. **Performance metrics.** LCP/CLS/INP were not measured. Only transfer sizes are reported.

## 5. Regression risk

- The homepage hero no longer uses `Workshop.astro`; the component is still used on the Product page, so the build exercised it.
- Section anchor `#story` moved from `Fragmentation` to `StoryStage`. No other link referenced `#story` (search confirmed two references, one of which was the section itself).
- `About` no longer has its convergence script; the global reveal observer handles the new illustration. A dead reduced-motion rule left after the CSS removal caused a build warning and was fixed.
- New page-level reveals on `/pricing` and `/product` mean those blocks depend on the shared observer. If it fails, the inline safety net only fires when the module did not run at all; a silent observer failure would leave them hidden. This is an accepted risk, to be re-checked in a visible browser.
