# Website Audit — Before

**Date:** 7 December 2026
**Subject:** the repository as it stood before this refinement pass.
**Method:** direct source reading (33 Astro files), `npm run check`, `npm run build`, measured build output, and browser inspection of `/`, `/about`, `/product`, `/pricing`, `/contact` at 320–1440 px with the local preview browser. Historical reports in `docs/website/` and `docs/website-redesign/` were read as history, not as truth.

---

## 1. Architecture (verified)

| Fact | Value |
|---|---|
| Framework | Astro **6.4.8**, `output: 'static'` |
| Router | `ClientRouter` already enabled in `BaseLayout.astro` |
| Dependencies | `astro`, `@astrojs/sitemap`, two `@fontsource` families. **No Three.js** (the earlier 3D dependency had already been removed) |
| Routes | `/`, `/product`, `/pricing`, `/about`, `/contact`, `/404` |
| Scripts | Page-level TypeScript modules, initialised on `astro:page-load` |
| Styles | One token sheet (`src/styles/global.css`) plus scoped component CSS |
| Tests / lint | None configured. `astro check` is the only static gate |
| Git | **Not a git repository**; nothing was committed |

## 2. Homepage composition (before)

`Hero → Fragmentation → ContextDemo → Workflows → AiDemo → ImageCompare → PublishGate → EnquiryScene → StoryStage → Principles → ClosingCta`

### 2.1 Hero

- A **two-column head** (serif headline, lede, two buttons) beside a 16:10 card containing `Workshop.astro` — an 861-line SVG miniature joinery room with three characters.
- Five stages labelled `Context / Connect / Suggest / Publish / Enquiry`, derived from product states rather than a story. **Scene 1 was “Context”, not the fragmented starting point**, so the problem the hero opens with was asserted in a caption, never shown.
- Auto-play looped indefinitely every 3.8 s, including past the final outcome; pause state was not announced back to the visitor.
- The caption sat *below* the illustration; the illustration itself did not carry labels or business meaning on its own. Three characters stood in the room simultaneously with no specific task connecting them to the current stage.

### 2.2 Six-movement story (`StoryStage`)

- Only **five** movements, with CSS-transformed cards floating in a dark scene, decorative radial glows, a travelling “enquiry particle”, and no explicit publishing step (Publish appeared as a gate at stage 4; stage 5 was “enquiry”).
- The scene was exposed to assistive technology as a second copy of the story (image + all labels), with no `aria-hidden` and an unlabelled character image.
- Scroll listeners (`scroll`, `resize`) were added with no teardown, although the page uses `ClientRouter`.
- Scene labels used fixed pixel sizes; at 320–390 px they rendered at ~6–8 px.

### 2.3 Demonstrations

`Fragmentation`, `ContextDemo`, `Workflows`, `AiDemo`, `ImageCompare`, `PublishGate`, `EnquiryScene` are honest, self-labelled local interactions. They were preserved.

## 3. Scroll reveal system (before)

- `[data-reveal]` existed and used a single IntersectionObserver.
- Only one motion: `translateY(16px)`; no directional variants, no image/clip reveals.
- A second `scroll` listener looped over every target and called `getBoundingClientRect()` on each event; a 900 ms and a 2200 ms timeout forced reveals.
- Coverage was partial: `index` sections mostly had it, but `/product` chapters only through `Capability`, `/pricing` only one element, `/contact` two.
- Elements had a permanent `will-change` on every reveal target.

## 4. About page hero (before)

- The right column contained a “convergence” illustration of five absolutely positioned paper fragments around a cobalt spine.
- In the rendered page it read as an **empty right column**: the fragments animated into a narrow vertical stack at 24 % width, leaving large dead space, and it contained no characters or recognisable business story.
- It also had no keyframe/observer teardown unlike the rest of the page.

## 5. Characters (before)

One SVG rig, three roles (owner, team, visitor). Appearances:

| Section | Role | Verdict |
|---|---|---|
| Home hero | owner + team + visitor simultaneously | Three figures in one room with no individual task tied to the beat |
| Fragmentation | owner | Meaningful: the owner surrounded by scattered information |
| ContextDemo | owner | Meaningful: the owner organising the record |
| AiDemo | **team** | Wrong role: the decision belongs to the owner |
| PublishGate | **team** | Wrong role: publishing is the owner's decision |
| EnquiryScene | visitor | Meaningful |
| Product AI mock | team | Acceptable: content workflow |
| Contact | visitor | Meaningful |
| ClosingCta | visitor | Meaningful |
| About | none | The page that explains the philosophy had no illustration |

## 6. Responsive findings (measured in the local browser)

- 320 px: no document-level overflow on `/`, `/product`, `/pricing`.
- The pricing comparison table is 641 px wide but sits inside `.table-scroll` (`tabindex="0" role="region"`), so it scrolls without breaking the page.
- Hero: the 16:10 stage had `min-height: 380px`; below 900 px it became a single column with copy centred, but the miniature room was not designed for small widths and its labels became unreadable.
- `StoryStage`: the scene was sticky above the copy on mobile with fixed-size text, so the illustration could not be read on a phone.
- No horizontal page overflow was observed, but several sections had never been checked below 900 px.

## 7. Accessibility findings

- The six/five-movement scene was announced twice (visual copy + scene text).
- The hero caption was an `aria-live` region updated every ~4 s, which would repeatedly interrupt a screen-reader user.
- Hero illustrations lacked an accessible name in the story scene.
- Controls were native (`button`, `details`, `input[type=range]`), labels present, visible focus styles present, reduced-motion rules present across components.
- No axe, Lighthouse or screen-reader run exists in the project history; none was performed in this pass either.

## 8. Content and product truth

Correct and preserved: Business Context First, human review, draft ≠ published, “a click is not a lead”, no fabricated customers, testimonials or metrics, “improve quality, not reality”.

Gaps rather than lies:

- The homepage said publishing was separate but did not *show* draft → published → enquiry as one sequence.
- The hero and the six-movement section told overlapping stories in different words.
- The About page asserted its philosophy without a visual that explained it.

## 9. Assets worth preserving (kept)

- Editorial type pairing (Instrument Serif + Inter), paper/ink palette, cobalt ink.
- The logo asset, favicons, OG image, sample images.
- `Actor.astro` character rig and the `Character` API.
- `Workshop.astro` (used by the Product system map and elsewhere) — not deleted.
- `ContextDemo`, `AiDemo`, `ImageCompare`, `PublishGate`, `EnquiryScene`, `PricingTable`, contact composer and validation.
- All route metadata, 404, robots.

## 10. Defects addressed in this pass

| # | Defect | Severity |
|---|---|---|
| D1 | Hero never showed the fragmented starting point; the illustration did not explain the business | High |
| D2 | Hero animation looped past the outcome and had no labelled business meaning inside the scene | High |
| D3 | 3D story had five movements, no explicit publish beat, and decorative glow/particle effects | High |
| D4 | Story scene duplicated the narrative for assistive technology | Medium |
| D5 | Reveal system was one-directional, partial across pages, and ran a scroll handler per frame | Medium |
| D6 | About hero right column read as empty and had no business content | High |
| D7 | AI review and publishing showed the wrong character role | Medium |
| D8 | Mobile legibility of the story scene | High |
| D9 | No teardown for `StoryStage` listeners under `ClientRouter` | Medium |
| D10 | Unused/dead illustration components still in the source tree | Low |

## 11. Out of scope for this pass (left unchanged)

- Logo colour (gradient lockup) vs the documented flat-cobalt rule — owner decision.
- No verified contact destination; the composer remains local-only.
- No canonical domain (`SITE_URL` unset), so canonical/sitemap/OG URL remain absent by default.
- No Lighthouse/axe/screen-reader toolchain in the repository.
- Dead components `MiniWorld.astro`, `FacadeScene.astro` were not removed (no deletion without evidence of no further use).
