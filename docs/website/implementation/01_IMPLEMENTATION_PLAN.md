# 01 — Implementation Plan

## Page redesign plan

- Home: asymmetric editorial head + full-width Living Business diorama (5 stages), then chapters.
- Product: copy block + SystemMap platform map + 8 Capability chapters + Image Studio comparison.
- Pricing: preserved approved prices + functional selector.
- About: editorial copy + FacadeScene shopfront + beliefs + character family.
- Contact: local composer with validation.
- 404: designed, accessible.

## Component plan

- `Actor.astro` (rig) ← `Character.astro` (thin wrapper) for backwards compatibility.
- `Workshop.astro` (day/night room, stage-driven, compact crop).
- `SystemMap.astro` (Product foundation).
- `FacadeScene.astro` (About distinct visual).

## Hero scene architecture

- 5 stages: Context, Connect, Suggest, Publish, Enquiry.
- Autoplay 4.2s, stops at end; pause/resume; replay; direct stage buttons; caption live region; reduced-motion jumps to stage 5; IntersectionObserver pauses off-screen; visibilitychange pauses.

## Character animation architecture

- Single `Actor` rig with gaze, brows, mouth, two-segment arms, legs, props, poses, idle life (breath/blink/drift). Event-driven via stage class swaps. Reduced-motion guards.

## Navigation architecture

- Astro `ClientRouter` (View Transitions). Scripts re-init via `astro:page-load`. Header active state from server-rendered HTML. Back/Forward/direct URL/refresh preserved.

## Motion architecture

- CSS + class swaps only (no GSAP). `data-reveal` IO. Purposeful motion per section. `prefers-reduced-motion` honoured.

## Asset plan

- Official logo untouched. Sample photograph pair for Image Studio. No new dependencies.

## Testing strategy

- `npm run check` (types), `npm run build` (static), route checks (200/404), console/network inspection, responsive at 360/390/768/1024/1440, reduced-motion, keyboard.
