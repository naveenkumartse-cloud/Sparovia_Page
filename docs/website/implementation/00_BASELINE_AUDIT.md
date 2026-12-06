# 00 — Baseline Audit

**Date:** 6 December 2026
**Project:** Sparovia official marketing website (`D:\Naveen\Sparovia_Page`)
**Framework:** Astro 6.4.8, static output, TypeScript, vanilla Three.js (retained as lazy chunk)

## Existing architecture

- Astro static site, 6 routes: `/`, `/product`, `/pricing`, `/about`, `/contact`, `/404`.
- Single layout `BaseLayout.astro` (header + footer + SEO + reveal script).
- Components grouped under `src/components/{home,illustrations,layout,pricing,product,ui}`.
- Styles in `src/styles/global.css` (tokens + primitives).
- Assets in `public/brand`, `public/media`.

## Current routes and components (after the Living Business reset)

- Home: `Hero` (5-stage diorama + Workshop SVG), `Fragmentation`, `ContextDemo`, `Workflows`, `StoryStage` (night Workshop, 5 movements), `AiDemo`, `ImageCompare`, `PublishGate`, `EnquiryScene`, `Principles`, `ClosingCta`.
- Product: hero with `SystemMap` + Capability chapters + Image Studio comparison.
- Pricing: plans table + monthly/annual selector.
- About: FacadeScene shopfront + beliefs + character family.
- Contact: local composer (no backend).
- 404: designed not-found.

## Animation architecture

- CSS + class swaps (no GSAP installed). `data-reveal` IntersectionObserver in BaseLayout.
- Hero: autoplay 4.2s, pause/resume, replay, direct stage buttons, caption live region, reduced-motion jumps to stage 5.
- StoryStage: scroll-line stage selection, click-to-set, HUD counter/bar/scene label.
- Actor rig: gaze, brows, mouth, two-segment arms, legs, props, poses, idle life, reduced-motion guards.

## Interaction behaviour

- Stage selection, context reorganisation, AI suggestion → accept → publish, image comparison slider, enquiry → lead. All local, no backend.
- Pricing monthly/annual selector functional.

## Performance characteristics

- Three.js retained as lazy chunk (not used on homepage after reset; StoryStage is SVG).
- Fonts: Inter Variable + Instrument Serif via fontsource.
- No new dependencies added.

## Existing defects (resolved in this pass)

- Hero read as generic SaaS split hero → rebuilt as Living Business diorama.
- Workshop reused across pages → Product now uses SystemMap; About uses FacadeScene (distinct).
- No client-side navigation → Astro ClientRouter added.
- Banned internal phrases → verified absent from `dist`.
- Image Studio now uses genuine photograph pair with honest before/after.

## Reusable assets

- Official logo (`public/brand/sparovia-logo*.webp`), sample photograph pair (`public/media/image-studio-*.jpg`), Actor rig, Workshop, SystemMap, FacadeScene.

## Required changes (completed)

- Navigation without full-page reloads (ClientRouter).
- Distinct About visual.
- Product preserves SystemMap foundation.
- Documentation set (37–41 + implementation + final report).
- Production build + hosting ZIP.
