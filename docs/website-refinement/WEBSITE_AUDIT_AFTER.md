# Website Audit — After

**Date:** 7 December 2026
**Scope implemented:** the refinement specification in `WEBSITE_REFINEMENT_SPEC.md`, nothing else.

---

## 1. Completed

### 1.1 Homepage hero rebuilt as a six-beat business map

- New `src/components/home/HeroStory.astro`; `Hero.astro` now contains the copy and this composition only.
- Beats: scattered notes → approved Business Context → connected surfaces → reviewed suggestion → explicit publish → customer enquiry marked **Lead**.
- Labels inside the scene state the meaning: “Scattered notes”, “Approved once”, “Every surface reads it”, “You press publish”, “A real person”.
- Owner and visitor are the only characters, each with a reason.
- The scene is `aria-hidden`; the caption and step buttons are the reading version.
- Auto-play advances 1 → 6, then stops; it pauses off-screen and in hidden tabs; a real play/pause control appears only when JavaScript is ready.
- Reduced motion: complete composition, no timer, step buttons still work without animation.
- No JavaScript: the server renders the complete composition (`data-beat="all"`), so the story is fully readable.

### 1.2 Six-movement 3D storytelling

- `StoryStage.astro` rewritten: six movements with a distinct scene state each, including a separate publishing movement and a customer-enquiry movement.
- Removed: glow ellipses, radial gradient stage background, travelling particle, floating unlabelled blocks.
- Added: legible labels, status chips (`Live`, `Draft`, `Reviewed`), approved record with stamp, explicit draft → published bar, enquiry card with lead mark, and a movement label in the scene header.
- Dependencies unchanged: CSS transforms only, no 3D library.
- Scroll handling is rAF-throttled, and all listeners have teardown before re-initialisation.
- The scene is decorative to assistive technology; the six movements are the content.
- Mobile: sticky scene, 4:3, container-query type; the visitor figure is dropped below 640 px so the enquiry card stays legible; surface cards are re-spaced.

### 1.3 Scroll-reveal system

- `global.css` now defines one motion contract with directional variants (`up`, `down`, `left`, `right`, `fade`, `image`) and a stagger token.
- `BaseLayout.astro` uses a single IntersectionObserver (threshold 0, `-8%` bottom margin) and **no scroll listener**. Content entering from above while reading upward reveals exactly like content entering from below.
- Removed permanent `will-change`.
- Coverage added to `/product` boundaries and footer, `/pricing` hero, plan cards and FAQ, `/contact` hero, form and sidebar; `/about` already used the system.
- No-JS and reduced-motion paths keep content visible.

### 1.4 About hero right column

- Replaced the fragment collage with a business illustration: owner approving a Business Context card → website / content / media → visitor enquiry arriving as a lead.
- Uses the existing character rig and card language, with staggered reveals at 90–360 ms.
- Stacks under the copy below 900 px; no absolute-positioned text.

### 1.5 Character roles

- `AiDemo`: team member → **owner** (the decision is the owner's).
- `PublishGate`: team member → **owner**, pose `press`.
- Product AI mock keeps the **team member** for a content workflow.
- Hero now uses owner + visitor only; About uses owner + visitor.
- No new characters or illustration styles introduced.

### 1.6 Homepage order

`Hero → StoryStage (six movements) → Fragmentation → ContextDemo → Workflows → AiDemo → ImageCompare → PublishGate → EnquiryScene → Principles → ClosingCta`.
“See how it works” now lands on the six-movement section (`#story`); the fragmentation section keeps its content under a new anchor (`#starting-point`).

## 2. Verified

| Check | Result |
|---|---|
| `npm run check` | 0 errors, 0 warnings, 0 hints (33 files) |
| `npm run build` | exit 0, 6 pages generated |
| No document-level horizontal overflow | `/` at 320, 360, 390, 768, 1440; `/product` at 320, 768; `/pricing` at 320, 390; `/contact` at 390; `/about` at 390, 1440 |
| Hero step interaction | Clicking “Review” set beat 4, updated the caption, moved `aria-pressed`, and paused auto-play |
| Pricing comparison table | Intentionally scrolls inside a labelled `role="region"` with `tabindex="0"`; page width unaffected |
| Console on `/` (dev) | Vite/Astro debug lines only, no errors |
| Visual inspection | Hero at 1440, 768 and 390; story scene states 1, 4, 6 at 1440 and 6 at 390; About at 1440 and 390; Pricing at 390; Contact at 390; Product at 768 |

Build weight on this machine (gzip level 9):

| Asset | Raw | Gzip |
|---|---:|---:|
| `dist/index.html` (markup, inline SVG/CSS, page scripts) | 131,587 B | 18,307 B |
| `dist/about/index.html` | 30,022 B | 6,172 B |
| `dist/product/index.html` | 40,371 B | 8,504 B |
| `dist/pricing/index.html` | 27,058 B | 5,280 B |
| `dist/contact/index.html` | 24,324 B | 6,645 B |
| Only external JS (`ClientRouter`) | 15,900 B | 5,541 B |

The homepage HTML is ~10.6 KB gzip lighter than the audited baseline (28,930 B) because the 861-line workshop SVG is no longer in the hero. There is no 3D chunk.

## 3. Partially completed / not observed

- **Reveal animations were not watched running.** The automated browser tab reports `document.visibilityState === "hidden"`, which suspends rAF/IntersectionObserver, so scroll-triggered reveals never fired during screenshots. Visual screenshots were taken after forcing `is-revealed`; the trigger logic was verified in code but not observed live. This must be checked in a visible browser.
- **Auto-play timing was not observed**: it uses `setTimeout` and is paused in a hidden tab. The state machine and click interaction were verified; the 4.2 s cadence was not.
- **Reduced-motion rendering was not visually observed** (no emulation tool in this environment). It is implemented in CSS and in both scripts, and the code paths were read.
- **Six-movement scroll synchronisation was not observed live** for the same visibility reason; scene states were inspected by setting them directly.

## 4. Known remaining issues (not fixed in this pass)

| # | Issue | Severity | Reason left |
|---|---|---|---|
| R1 | Logo lockup is gradient violet while the documented brand rule calls for flat cobalt | Medium | Owner-supplied asset; brand decision |
| R2 | Contact page cannot send: no verified email or endpoint | High (business) | No destination supplied; the composer is honest about it |
| R3 | No canonical URL/sitemap/OG URL unless `SITE_URL` is set | Medium (SEO) | Domain is an owner decision |
| R4 | Homepage now tells the story twice in adjacent sections (visual hero, then six written movements) | Medium (editorial) | Deliberate reinforcement; shortening the six-movement intro is a copy decision |
| R5 | Step chips are 36 px high (meets WCAG 2.2 AA 24 px, below 44 px AAA) | Low | Compact rail; revisit if the owner prefers larger controls |
| R6 | Story scene labels are 8–11 px on phones | Low–Medium | The scene is supplemental; written movements carry the content |
| R7 | Pricing allowances remain “indicative” | — | Approved wording, unchanged |
| R8 | No automated tests, axe, Lighthouse or screen-reader run | Medium (process) | Not part of the toolchain; not installed without approval |
| R9 | Unused `MiniWorld.astro` / `FacadeScene.astro` remain in `src` | Low | Not deleted; not built into the output |

## 5. Requires owner approval

1. Confirm the hero/story sequence and whether the six-movement section should be shortened to avoid repeating the hero.
2. Logo colour: keep the supplied gradient lockup or supply a flat `#2563EB` asset.
3. Canonical domain for `SITE_URL` (enables sitemap, canonical and absolute OG URL).
4. A real contact destination (email or booking URL) so the composer can offer a genuine send path.
5. Sign-off for a visible-browser motion review and, if wanted, adding Lighthouse/axe to the project.

## 6. Product truth

No capabilities, customers, results, testimonials, awards, integrations or contact details were added. The new copy states only: one approved Business Context, surfaces that read from it, suggestions that become drafts, publishing as a separate human action, and enquiries arriving as leads. Image work is not represented as changing reality.
