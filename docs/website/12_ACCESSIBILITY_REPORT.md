# 12 — Accessibility Report

**Target:** WCAG 2.2 AA. **Status:** PARTIAL — implemented features below; no axe, Lighthouse
or screen-reader audit was run, and **no compliance is claimed**.

## 1. Implemented

### Structure and navigation
- One `<h1>` per page; section `<h2>`; feature `<h3>`; footer column headings `<h2>`.
- `<header>`, `<nav aria-label>`, `<main id="main">`, `<footer>`, `<section aria-labelledby>`.
- Skip link as the first focusable element, visible on focus.
- Sticky header does not cover anchored targets: `scroll-padding-top` includes header height.
- Mobile menu uses native `<details>/<summary>` — keyboard and screen-reader semantics without JS.

### Text and colour
- Body text `#475569` on white ≈ 7.6:1; headings `#172033` ≈ 15:1.
- Primary button white on `#315FEA` ≈ 5.7:1.
- Stage text `#F4F7FF` on `#08152D` ≈ 16:1; secondary `#A8B7D4` ≈ 9:1.
- Status is never conveyed by colour alone: chips include words ("Published", "Not public",
  "Proposed"), error fields include text, draft/public panels are labelled.
- Focus indicator: 2px cobalt outline, 3px offset; white on dark sections.

### Images and illustrations
- Characters use `role="img"` + descriptive `aria-label` when meaningful, `aria-hidden`
  when decorative.
- The 3D canvas is `aria-hidden`; the five stages exist as a semantic numbered list.
- The facade comparison is a `figure` with a caption and a labelled range input.
- Decorative SVG line work is `aria-hidden` / `role="presentation"`.

### Forms (contact)
- Every input has a visible `<label>`; required fields are marked in text, not colour.
- Errors are written into adjacent elements referenced by `aria-describedby`, and
  `aria-invalid="true"` is applied on failure; focus moves to the first invalid field.
- Status/result panels use `role="status" aria-live="polite"`.
- The prepared message is a labelled read-only textarea; copy and download are explicit.
- `<noscript>` explains the limitation without JavaScript.

### Interactive demonstrations
- All controls are native `<button>` or `<input type="range">`.
- Context toggle exposes `aria-pressed`; billing toggle does the same for both options.
- AI publish is a genuinely `disabled` button until a draft change exists.
- Suggestion appearance is announced via `role="status"`; hidden panes use `hidden` or
  `aria-hidden` appropriately.
- Reveal animation never hides content permanently: a scroll/time-based fallback reveals
  anything in view, and `.js` gating means no-JS users see everything.

### Motion
- `prefers-reduced-motion: reduce` collapses all animation/transition durations.
- 3D is not booted under reduced motion; if the preference changes, the render loop stops
  and the static poster is shown.
- No autoplaying video, audio, flashing or parallax.

### Reflow and zoom
- Fluid type and single-column fallbacks; no fixed-width content below 320px.
- `overflow-x: clip` on body prevents accidental horizontal page scroll.
- Tables live in a labelled, focusable scroll region rather than forcing page overflow.

## 2. Observed checks

| Check | Method | Result |
|---|---|---|
| One h1 per page | DOM query | Pass (home and pricing verified; all pages authored with one) |
| No horizontal overflow at 1440 | DOM geometry | Pass (scrollWidth ≤ clientWidth) |
| No horizontal overflow at 390 | Rendered mobile screenshot | Pass visually |
| Mobile navigation control size | CSS review | 44×44px summary target |
| Touch targets | CSS review | Buttons ≥ 40px; links padded; range full width |
| Form validation association | Interaction test | Errors for name/email/message; focus to name |
| Keyboard-native controls | Markup review | All controls native; no div-buttons |
| Reduced-motion preference | CSS/JS review | Implemented; not exercised with OS profile |
| Screen-reader walkthrough | Not performed | NOT VERIFIED |
| Automated axe/Lighthouse audit | Not available | NOT VERIFIED |

## 3. Known gaps and risks

1. **No independent screen-reader test.** Landmarks and labels are present, but reading
   order and announcement verbosity were not verified with NVDA/VoiceOver.
2. **Live-region behaviour** depends on changes occurring while the region is present;
   AI and context statuses should be spot-checked with a screen reader.
3. **Scroll-reveal transitions** are visual only; content is present in the DOM, but a
   screen reader navigating quickly may hear content before it is painted.
4. **Character labels** are descriptive but not essential; more could be marked decorative
   if testing shows announcement noise.
5. **The 3D section** is long. Keyboard users are not trapped, but the sticky panel has no
   focusable content of its own.
6. **Small-text contrast** `#64748B` on `#F3F6FA` is approximately 4.55:1 — close to the
   4.5:1 threshold; measure on device and darken if any use falls below.

## 4. Next step to claim conformance

Run axe DevTools and Lighthouse accessibility on `/`, `/product`, `/pricing`, `/about`,
`/contact` at 390px and 1440px, plus a keyboard-only and NVDA/VoiceOver pass. Fix findings,
then update this document. Until then, the site is built toward WCAG 2.2 AA, not certified.
