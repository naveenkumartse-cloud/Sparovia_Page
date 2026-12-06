# 13 — QA & Defect Report

**Build:** `npm run build` — 6 static pages, exit 0
**Types:** `npm run check` — 0 errors, 0 warnings, 0 hints
**Server:** static `dist/` preview at `http://127.0.0.1:4324` (an earlier instance asked for
port 4322 but silently fell back to 4324 because the port was occupied; QA was re-run
against 4324 once the production HTML was confirmed).

## 1. Routes and assets

| URL | Status |
|---|---|
| `/` | 200 |
| `/product` | 200 |
| `/pricing` | 200 |
| `/about` | 200 |
| `/contact` | 200 |
| `/404` | 200 (static 404 page) |
| `/favicon.svg` | 200 |
| `/og.jpg` | 200 |
| `/robots.txt` | 200 |

## 2. Functional tests performed

| Test | Expected | Observed |
|---|---|---|
| Business Context button | state `approved`, `aria-pressed=true`, status updates | Pass; toggling back returns `scattered` |
| AI Suggest | suggestion visible, publish still disabled | Pass |
| AI Accept | draft text changes, "Draft changed — not published", publish enabled | Pass |
| AI Publish | state `published`, chip "Published", publish disabled | Pass |
| Image comparison range = 80 | `--pos: 80%` | Pass |
| Enquiry submit | lead visible, "1 new", reset visible | Pass |
| Enquiry reset | lead hidden, "0 new" | Pass |
| Pricing annual toggle | 7,990 / 14,990 / 24,990, "/ year", annual note | Pass |
| Pricing back to monthly | 799 / 1,499 / 2,499, "/ month" | Pass |
| Plan CTAs | `/contact?plan=…` for all three | Pass |
| FAQ disclosure | native `<details>` opens | Pass |
| Contact empty submit | 3 errors, focus on name | Pass |
| Contact valid submit | result visible, message contains name/business/email/plan, download blob created | Pass |
| `?plan=growth` preselection | Growth selected | Pass |
| Mobile menu | native disclosure, links present | Pass (markup/DOM) |
| 3D boot near section | Three chunk requested, canvas 567×567, `is-ready` | Pass after proximity fallback |
| 3D stage progression | counter 01 → 02 → 04 → 05 while scrolling | Pass |
| 3D fallback | poster present when canvas not ready | Pass |

## 3. Defects found and repaired

| ID | Defect | Root cause | Fix | Retest |
|---|---|---|---|---|
| D1 | Build failed: `@astrojs/sitemap` not installed | Config imported an integration before it existed | Installed `@astrojs/sitemap@3.7.7` | Build 0 |
| D2 | `astro check` failed with 2346 parse errors in `product.astro` | Apostrophe inside a single-quoted JS string | Used a double-quoted string | Check 0 |
| D3 | 3D never initialised; poster remained; observers delivered no callbacks | Boot depended solely on IntersectionObserver | Proximity boot on scroll + initial call; visibility computed from the section rect in the render loop | Canvas 567×567, `is-ready`, chunk loaded |
| D4 | Character positioning ignored; figures rendered in normal flow | Astro scoped styles do not reach a child component's SVG root | Wrapped every `Character` in a parent-owned `<div>`; SVG width 100% | Fragmentation character centred; hero character beside panel |
| D5 | Reveal animation could leave whole sections invisible when observers were throttled | Content hidden by `.js` CSS and revealed only by IO; safety net disabled after module `ready` | Added scroll/time `revealInView()` fallback | Sections render after scroll |
| D6 | 3D headline nearly invisible on the dark stage | `.story` lacked `.stage`, so global `h2` colour (`--ink`) won | Added `stage` class; computed colour `rgb(244,247,255)` | Contrast verified |
| D7 | Hero character covered the context panel and footer note | Absolute placement over a 404px panel | Panel and character placed side by side; AI note moved into panel; breakpoints adjusted | Geometry: 13px edge overlap only, no text covered |
| D8 | About character covered the quote card's second line | Character overlapped a 270px card | Card moved left; character reduced and moved right/down | Visually reviewed |
| D9 | Type errors: `THREE` namespace and material casts in the 3D script | Type-only namespace usage after dynamic import; wrong cast | Imported specific Three types; gated materials cast to `MeshBasicMaterial` | Check 0 |

## 4. Responsive testing status

| Width | Method | Result |
|---|---|---|
| 390 | Rendered mobile screenshot | Hero clean, navigation switches to menu, no overflow |
| 1440 | Rendered desktop sections + geometry | Hero, fragmentation, context, workflows, pricing, about reviewed |
| 320 / 360 / 430 | CSS review only | Fluid grid; not individually rendered |
| 768 / 1024 / 1280 / 1920 | CSS review only | Breakpoints 560/760/860/900/960/1080 applied; not all rendered |

An attempt to automate all widths with iframes timed out (each iframe booted the full page);
it was abandoned rather than reported as a pass.

## 5. Screenshot evidence (`.qa/`)

- `home-chunk1b.png` — hero, fragmentation, context demo at 1440
- `pricing-full.png` — full pricing page at 1440
- `about-full.png` — full About page, including the cast
- `mobile-390-hero.png` — mobile hero at 390
- `stage-3d-step5.png` — dark stage typography and five-step list
- `home-1440-hero.png`, `prod-hero-fill.png`, `home-1440-top.png` — earlier hero states

Full-page capture of the 10,000px+ homepage and captures after programmatic scrolling were
unavailable/blank in this environment. Those sections were verified functionally and by
computed geometry, not visually.

## 6. Remaining known limitations

1. No Lighthouse/axe run; LCP/INP unmeasured (`11`, `12`).
2. No screen-reader or OS reduced-motion profile test.
3. The rendered 3D scene was not visually inspected frame-by-frame.
4. Canonical domain, sitemap, legal pages and a production enquiry destination are blocked
   on owner input.
5. The contact form cannot deliver a message by design; this is stated in the UI.
6. `.starter_ref/` remains for traceability (git-ignored); it is not part of the build.

## 7. Build/lint/type summary

```
npm run check  → 0 errors, 0 warnings, 0 hints
npm run build  → 6 pages, complete, exit 0
```

No ESLint configuration exists in this project; none was added, since no requirement
specified one.
