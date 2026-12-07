# Scroll Motion Audit — Sparovia

## System
Single IntersectionObserver in `BaseLayout.astro`, re-initialised on `astro:page-load`. Reveal variants: default (rise), `up`, `down`, `left`, `right`, `fade`, `image` (clipped mask). Reduced-motion and no-JS both render content visible. Safety timeout reveals above-fold elements after 1.5s.

## Coverage (data-reveal present)
- Home: Hero, Fragmentation, EnquiryScene, Features, StoryStage, ContextDemo, AiDemo, ImageCompare, PublishGate, Principles, ClosingCta.
- Product: hero copy/map, Capability, SystemMap-related, "what it is not" list, footer.
- Pricing: hero, FAQ, PricingTable, purchase.
- About: hero copy/visual, distance, hold, reflect, foot.
- Contact: intro, aside, form, info.
- Shared: Capability, PricingTable, Footer.

## Patterns used
- Top-to-bottom rise (default/up) for stacked content.
- Bottom-to-top (down) where content enters from above.
- Left/right lateral entries for two-column pairs (direction follows reading order).
- Image mask (clip-path inset) for the About visual and image surfaces.
- Staggered delays (45–70ms steps) for feature/principle lists.
- Section-level entrances via the wrapping containers.

## Verification
- Logic: observer adds `.is-revealed` on intersect; above-fold elements revealed on first frame; reduced-motion reveals all immediately; no-JS shows all (`.js` class gates the hidden state).
- Horizontal overflow: none measured at 320/360/375/390/430/768/1024/1280/1440.
- Known limitation: automated browser tab reported `visibilityState: hidden`, suspending rAF/timers/IO; visual transition timing could not be observed in that environment. Manual scroll verification recommended on a visible tab.
