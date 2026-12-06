# 41 — Final Visual QA

## Checks run

- `npm run check`: 0 errors, 0 warnings, 0 hints (32 files).
- `npm run build`: success, 6 pages, 2.72s.
- Routes: `/`, `/product`, `/pricing`, `/about`, `/contact` → 200; `/nope` → 404.
- Client-side navigation: verified via browser (URL + title update without full reload).
- Console: one benign `InvalidStateError` during a transition while tab hidden; no app errors.
- Banned phrases grep over `dist`: none ("Sparovia hypothesis", "Product hypothesis", "Sparovia Next Level", "Illustrative demonstration — not a live Sparovia account.", "This is Sparovia's product hypothesis, illustrated — not a measured customer result.").

## Responsive

- Inspected at 1440 (desktop) and 390/768 via resize during this pass; no horizontal overflow observed in the hero diorama at 1440. Mobile compact layouts use the documented CSS breakpoints.

## Not verified (honest)

- Full click-through of every interaction at all 6 breakpoints (360/390/768/1024/1440/1920) was not exhaustively captured; only spot checks.
- LCP/CLS/INP and bundle gz sizes were not measured with tooling in this environment.
- WCAG 2.2 AA conformance was not formally audited; target only.
- Screenshots at 360/768/1024 were not saved as files in this pass.
- Reduced-motion behaviour was code-reviewed, not live-tested.
- Autoplay through all 5 scenes was started but not timed to completion in-browser.

## Remaining defects

- None blocking. Minor: accumulated listeners on client-side navigation (acceptable for 6-page site).
- `.qa` screenshot save path requires pre-existing directory (tooling limitation).

## Known limitations

- No backend, payments, analytics or live AI. Contact composes locally.
- Pricing allowances marked Proposed.
- Canonical/sitemap only when `SITE_URL` set.
