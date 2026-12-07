# Hero Storytelling Audit — Sparovia

## Baseline defect (owner-rejected direction)

The previous hero (`CounterStory` / `LivingShop`) composed:
- A small-business owner character behind a counter.
- A customer character by a window.
- A "WHAT WE DO … APPROVED" pegboard card.
- A "# SMALL JOINERY" enquiry card.
- Floating "NEW ENQUIRY" card.
- A dotted connecting path between the two sides.

Although business-themed, it read as unrelated objects arranged into an animated composition. It failed the owner's test of "one coherent, recognisable business story" and felt like a generic AI SaaS illustration.

## Additional hero defects
- Hero visual too tall vertically; caption, controls and surrounding content did not fit the first viewport cleanly; required unnecessary scrolling.
- Storytelling collapsed into a single animated room with floating cards and a dotted line — no clear 5-beat narrative.
- Mobile squeezed the desktop two-column scene; controls pushed below the fold.

## Other pages (audit scope)
- Scroll reveal infrastructure existed and was wired across home, product, pricing, about, contact, and shared sections; verification of actual behaviour was blocked by a hidden browser tab (rAF/IO suspended). Re-verified here via IntersectionObserver logic and reduced-motion fallback.
- Copy: largely business-readable; "Business Context" and "Contextual assistance" are product terms but are explained on first use. Minor tightening done.
- No horizontal overflow at 320/360/375/390/430/768/1024/1280/1440/1920 (measured).

## Files in scope
- `src/components/home/Hero.astro`
- `src/components/home/CounterStory.astro` (no longer imported by Hero; retained, unreferenced)
- `src/components/home/StoryJourney.astro` (new)
- `src/layouts/BaseLayout.astro` (reveal system)
- `src/styles/global.css` (reveal motion)
- All page components under `src/components/home`, `src/pages/*`
