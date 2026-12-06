# 28 — Final Visual QA

**Date:** 5 December 2026
**Build verified:** `npm run build` — 6 pages, exit 0.
**Served for review:** `astro preview` at `http://127.0.0.1:4324`.
**Captures:** `.qa/final/` (this pass) and `.qa/redesign/` (previous build baseline).

## 1. What was inspected visually

| Width | Method | Screenshot |
|---|---|---|
| 1440 | headless Chromium render + live DOM | `hero-final-1440.png`, `hero-1440.png`, `publishing-1440c.png`, `closing-1440.png` |
| 1024 | headless Chromium render | `home-1024.png` |
| 768 | headless Chromium render | `home-768.png` |
| 390 | live browser, mobile layout | `hero-390.png` |
| 360 | live browser + DOM measurement | `home-360-preview.png` |

Also inspected: header and mobile menu, hero plate, fragmentation stage, Business
Context demo in approved state, publishing section, closing CTA, footer, product hero,
pricing page and contact page.

## 2. Defects found and repaired in this pass

| # | Defect | Fix |
|---|---|---|
| 1 | Hero character stood over the record's last row, hiding "Claims" | Character moved into the gutter (`left: -6.75rem`), hidden below 1280px; verified his right edge clears the record column. |
| 2 | Publishing character sat on top of the "Published" card, covering body copy | Moved into the copy column under the three rules, static, 126px. Verified `parent = publish-copy`, `position = static`. |
| 3 | Closing CTA card overlapped the visitor's head | Card pinned to the right edge, character justified left; measured gap 79px. |
| 4 | Hero surface cards wrapped to three lines at 1024 | Notes shortened ("Originals kept", "Headings and copy"); `min-height: 48px` added. |
| 5 | Mobile CTAs had ragged widths | Both hero buttons become full width below 520px. |
| 6 | Header had a duplicate destination ("How it works" → a missing anchor) | Removed; nav is Product · Pricing · About · Contact; the header CTA button was removed so Contact is not duplicated. |
| 7 | Mobile menu still listed "Get started" while Contact had no nav entry | Mobile list now mirrors the four primary links and marks the current page. |
| 8 | Footer stated unfinished status on every page | Replaced with a truthful commercial line. |
| 9 | Product page carried a V2–V5 roadmap and a status note | Removed; page ends on a short plan/contact band. |

## 3. Layout measurements

| Check | Result |
|---|---|
| Horizontal overflow at 1440 | `scrollWidth 1425 ≤ 1440` |
| Horizontal overflow at 390 | `scrollWidth 375 ≤ 390` |
| Horizontal overflow at 360 | `scrollWidth 345 ≤ 360`; mobile menu rendered; no element extends past the viewport |
| Hero at 360/390 | Headline 3 lines, plate full width, record fields two columns, connectors removed, character hidden |
| Hero at 768 | Single column, plate below copy, no clipping |
| Hero at 1024 | Two columns, plate 509px, no overlap; character hidden below 1280 to protect the gutter |
| Hero at 1440 | Plate 509×395, owner at x 647–765, record starts at 772 — no overlap |
| Publishing at 1440 | Character in the copy column, card untouched |
| Closing at 1440 | Character 1018 right edge, card 1098 left edge |

## 4. Interaction tests (live build)

| Test | Result |
|---|---|
| Navigation is Product, Pricing, About, Contact; no header CTA | Pass |
| Business Context demo: toggle → state `approved`, only "Approved" current, owner reacts | Pass |
| AI demo: suggest → accept → publish; publish disabled until a draft change exists | Pass (`suggested` → `accepted` → `published`) |
| Image comparison slider updates the reveal | Pass (`--pos: 20%`) |
| Sample enquiry creates one lead and a "1 new" badge | Pass |
| Story: scroll to 100% sets step 06, counter 06, `is-ended` | Pass |
| 3D renderer | **Not verified this pass** — WebGL context unavailable in the capture browser (see §6) |
| Contact validation and message preparation | Unchanged from the previous verified build; labels rewritten |
| Focus visibility, skip link | Present in CSS/markup; not screen-reader tested |

## 5. Technical checks

| Check | Result |
|---|---|
| `npm run check` (astro check) | 0 errors, 0 warnings, 0 hints (28 files) |
| `npm run build` | Success, 6 pages, ~5 s |
| Routes: `/`, `/product/`, `/pricing/`, `/about/`, `/contact/` | 200 `text/html` |
| Unknown route | 404 `text/html` (branded page) |
| Logo, favicon, 192 icon, apple icon, OG image | 200 with correct content types |
| Banned internal phrases in `dist/**/*.html` | None |
| Internal anchors (`/product#ai`, `#business-context`, `#publishing`) | Target ids exist |
| `robots.txt` | Present, allows all, no internal note |
| Canonical / sitemap | **Not generated** — requires `SITE_URL` at build time; no approved domain |
| Duplicate Product/How It Works route | None exists; content already lived on `/product` |

## 6. Performance measurements

| Asset | Size (gzip) |
|---|---|
| Initial page JS (StoryStage module) | 6 KB |
| Three.js chunk (lazy) | 186 KB (753,251 B raw) |
| Base CSS | 4 KB |
| Home CSS | 6 KB |
| Other page CSS | 1–2 KB each |
| Total `dist/` | 1.9 MB |
| Build time | ~5 s |

No Lighthouse run and no field vitals were captured. The numbers above are transfer
sizes, not runtime performance.

## 7. Accessibility — what is true and what is not claimed

Implemented: semantic landmarks, one `h1` per page, skip link, visible `:focus-visible`
outlines, `aria-live` status regions for every demo, labelled form fields with inline
errors, `aria-pressed` on the context toggle, characters exposed as `role="img"` with a
description (or `aria-hidden` when decorative), canvas `aria-hidden` with all meaning
repeated in text, reduced-motion handling in CSS and JS.

Not verified: screen-reader pass, measured contrast ratios, zoom/reflow at 200%, and
keyboard-only completion of every demo. **WCAG 2.2 AA conformance is not claimed.**

## 8. Outstanding issues

1. **3D capture blocked.** The preview browser loads the Three.js chunk but cannot
   create a WebGL context, so the scene stays on its static poster. The new end card has
   only been verified as state, not seen over a rendered final frame.
2. **Canonical and sitemap pending a domain.** The Astro config enables both only when
   `SITE_URL` is set; the shipped ZIP has neither.
3. **Contact has no send destination.** It prepares a message locally by design. A real
   address or endpoint is an owner decision.
4. **No analytics, no payment flow, no backend** — unchanged, intentional.
5. **Legal pages** (privacy, terms) do not exist and are not linked.
