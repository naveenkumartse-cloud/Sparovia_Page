# 40 — Motion and Interaction Specification

## Motion system

- CSS + class swaps only. No GSAP (not installed; documented trade-off).
- `data-reveal` IntersectionObserver in BaseLayout; scroll fallback; reduced-motion collapses.
- Hero: autoplay 4.2s, stops at end; pause/resume; replay; direct stage buttons; caption `aria-live`; IntersectionObserver pauses off-screen; visibilitychange pauses; reduced-motion jumps to stage 5.
- StoryStage: scroll-line selection (last movement whose top < 52vh); rAF-throttled; click-to-set.
- No scroll hijacking; no continuous floating; no random particles.

## Interactions

- Stage buttons (hero), movement click (story), context reorganise, AI suggest→accept→publish, image comparison slider (pointer + range), pricing monthly/annual, contact composer.

## Reduced motion

- `prefers-reduced-motion: reduce` disables idle life, autoplay jumps to final state, transitions collapsed.

## Navigation

- Astro ClientRouter; scripts re-init via `astro:page-load`; cleanup on re-init.
- Back/Forward/direct URL/refresh preserved; metadata updates per page.
