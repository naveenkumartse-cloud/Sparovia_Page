# 06 — Character Animation Specification

**Status:** IMPLEMENTED in CSS; reduced-motion behaviour implemented; not observed with an
OS-level reduced-motion profile (see `12_ACCESSIBILITY_REPORT.md`).
**Scope:** `src/components/ui/Character.astro` only. No animation library, no sprite sheets.

## 1. States

| State | Trigger | Visual | Timing |
|---|---|---|---|
| Breathe | `motion` prop = true | Whole figure rises 3px and settles | 6.5s, ease, infinite |
| Blink | `motion` prop = true | Eyelid rectangles scale from 0 to 1 over two 2% windows | 7.2s, infinite |
| Point gesture | Pose `point` | Raised arm rotates 6° from the shoulder | 4.6s, infinite |
| Prop float | Any pose with a prop | Prop group rises 2px | 5.4s, infinite |
| Hover / focus | Buttons and links only | Colour, border and 3px arrow shift | 180–200ms |

Animation is opt-in (`motion`), so static sections do not move. Animated instances:
hero owner, About cast owner. All other figures are still.

## 2. Transform origins

- Figure: `transform-origin: 120px 350px` (feet) so breathing does not slide the figure.
- Eyelids: `transform-origin: 120px 137px`.
- Pointing arm: `transform-origin: 151px 204px` (shoulder).
- Props: translated only; no rotation.

## 3. Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
  }
  .js [data-reveal] { opacity: 1; transform: none; }
}
```

The 3D scene is not booted when reduced motion is set at load, and the render loop stops
if the preference changes to reduced. The static poster remains the fallback.

## 4. Performance

- Every figure is inline SVG (no image request, no raster decode).
- Only `transform` and `opacity` are animated; no layout-triggering properties.
- Blink uses two small rectangles, not a filter.
- The whole character component adds no client-side JavaScript — motion is CSS only.
- At mobile widths, decorative figures are hidden or reduced in size to protect paint cost.

## 5. Interaction and accessibility

- Figures are `role="img"` with a concise label when meaningful, otherwise `aria-hidden`.
- Animation does not convey state; all meaning is in the adjacent copy.
- Characters never animate in response to pointer position (no tracking, no distraction).
- No audio, no parallax, no scroll-triggered character loops beyond the reveal of the
  containing section.
