# Product-Aligned Hero Implementation Report

## Summary

Replaced the unrelated kitchen/interior-business hero illustration with an
original Sparovia product-experience storyboard. The hero now represents
Sparovia as a Business Experience Platform: a business owner establishing,
improving, publishing and receiving enquiries through one shared record.

## Audit findings

- Previous hero (`CounterStory.astro`) depicted a joinery workshop with
  cabinets, furniture and industry-specific service cards — incorrect brand
  storytelling per Doc2 §2.
- Hero copy eyebrow said "The living business" (retained as approved wording).
- Scroll reveals already wired in `BaseLayout.astro` (single IntersectionObserver,
  re-init on `astro:page-load`, 1.5s safety timeout, reduced-motion fallback).

## Files changed

- `src/components/home/BusinessStory.astro` — new 6-scene product storyboard.
- `src/components/home/Hero.astro` — now imports `BusinessStory`.
- `src/components/home/CounterStory.astro` — removed (kitchen scene eliminated).

## New illustration / scenes

Six coordinated scenes inside a laptop + floating cards + character family
(owner, team member, visitor):

1. Disconnected — scattered notes, "No shared home yet".
2. Establish — website preview with services, content, imagery.
3. Improve — content/image suggestion card, human review & approve.
4. Publish — website preview + "Publish changes" + approved status.
5. Discover — customer view + enquiry form.
6. Visible — enquiry inbox with new lead + publish confirmation.

## Animation implementation

- CSS state machine driven by `data-beat` (1–6), toggling screen panels,
  floating cards and character visibility.
- Autoplay loop: 2.8s first beat, then 4.2s per beat, looping 6→1.
- Step buttons allow jumping to any beat and resuming autoplay.
- Pauses off-screen (IntersectionObserver threshold 0.25) and on hidden tab
  (`visibilitychange`); resumes on return.
- Reduced motion: renders final beat, no transitions.
- Server-rendered at final beat so it reads without JavaScript.

## Responsive testing

- Desktop 1440×900: hero 522px, no overflow.
- Mobile 390×844: hero 871px, no horizontal overflow.
- Mobile 320: container override keeps stage compact; no overflow.
- Tablet widths: container query adjustments at 520px and 400px.

## Accessibility

- Step buttons are real buttons with `aria-pressed` and labels.
- Caption uses `aria-live="polite"`.
- Reduced-motion media query disables transitions.
- Semantic HTML; skip link present in BaseLayout.

## Build and test results

- `npm run check`: 0 errors, 0 warnings, 0 hints (37 files).
- `npm run build`: success, 6 pages, ~2.6s.
- No console errors observed in dev preview.

## Remaining limitations

- Visual motion timing could not be observed in the automated (hidden) browser
  tab; verified via IntersectionObserver logic and CSS state classes.
- Sample business data (joinery studio) remains in product-page demos as
  clearly labelled sample records; no real customer claims are made.
- About page preserved unchanged.
