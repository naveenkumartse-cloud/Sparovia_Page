# Website Production Audit — Storytelling Redesign Pass

**Date:** 7 December 2026
**Scope:** the whole marketing site (`src/pages`), the homepage sections, About, Product, Pricing, Contact, shared layout, illustration components and the build.
**Baseline:** the site as it stood after the earlier refinement pass (hero business map, six-movement `StoryStage`, About character composition).
**Method:** repository inspection, source-document review, build/typecheck, browser geometry measurements at 320/390/768/1024/1280, screenshots at 390/1024/1280, console review, and a manual review of all home sections.

---

## 1. What the site was

- Astro 6.4.8, static output, six routes (`/`, `/about`, `/product`, `/pricing`, `/contact`, `/404`).
- No UI framework, no animation library, no 3D library. Motion is CSS plus small inline scripts.
- Shared `Character` → `Actor` SVG rig with three roles (owner, team, visitor) and eleven poses.
- Homepage: hero map → six-movement dark stage → fragmentation → context demo → workflows (8) → AI demo → image compare → publish gate → enquiry demo → principles → closing.
- About: hero with an owner → record → surfaces → visitor composition.
- 1,160-line hero component (`HeroStory.astro`) and three large unused illustration components (`MiniWorld`, `Workshop`, `FacadeScene`).

## 2. Findings

| # | Severity | Finding | Evidence / file | Correction applied |
|---|---|---|---|---|
| 1 | Critical | Hero still read as an internal system diagram (scattered notes → record → surfaces → publish), not a small-business situation. The owner rejected the storytelling, not the colours. | `Hero.astro`, `HeroStory.astro`; provided screenshots | Replaced with a shop-and-customer scene (`LivingShop.astro`): owner at the counter, customer at home, enquiry crossing between them. |
| 2 | Critical | About reused the same "record → surfaces → visitor" composition as the homepage, with the same characters and props. | `about.astro` | Replaced with an overhead desk still-life: one approved page, printed copies, photo, pencil. No characters, no stage. |
| 3 | High | The dark "six movements" section explained itself ("An illustration of the six states…") and led with abstract stages (Identity, Services, Contact, Media, Enquiries) rather than a customer outcome. | `StoryStage.astro` | Reframed as one customer followed through six moments; the apology caption is gone; copy now describes what the customer and owner experience. Moved below the features. |
| 4 | High | The 3D/stage experience sat immediately under the hero and competed with the first story. | `index.astro` | Moved to position 5, after the six features. |
| 5 | High | No six-feature section in the required form; the eight-area `Workflows` grid was a generic card list and duplicated the product page. | `Workflows.astro` | Added `Features.astro`: six approved areas as an editorial index (serif names, one-line purpose, line glyphs). Removed `Workflows` from the homepage; all eight areas remain documented on `/product`. **Owner review item.** |
| 6 | Medium | Hero counter geometry hid the owner's arms, so pose changes were invisible; the counter front was a large empty panel. | `LivingShop.astro` | Counter lowered to 22% height, owner enlarged, counter handles and a wall shelf added. |
| 7 | Medium | Empty illustration rooms read as flat colour blocks, not a business. | `LivingShop.astro` | Added pegboard, apron, service board, sample shelf, hanging lamp, window, framed picture, plant, side table, rug. |
| 8 | Medium | Hero controls wrapped to three rows on phones and pushed the story down. | `LivingShop.astro` | Step labels collapse to numbers below 430px; controls stay on one row; stage capped at 620px when stacked (768px hero was 1,166px tall). |
| 9 | Medium | `AboutDesk` initially collapsed to 35px because `margin-inline:auto` + `container-type` shrink-to-fit. | `AboutDesk.astro` | Added `width:100%`; re-measured 448px desktop / 335px mobile. |
| 10 | Medium | The About note hid below a 380px container, which fired at a 1024px viewport (column width 376px). | `AboutDesk.astro` | Threshold lowered to 330px and note repositioned. |
| 11 | Low | Stray unused components and a superseded hero added weight and confusion. | `HeroStory`, `MiniWorld`, `Workshop`, `FacadeScene` | `HeroStory.astro` deleted after confirming no imports. The other three were also confirmed unreferenced but left in place (owner assets). |
| 12 | Low | Hero at 768px was 1,166px tall (single column, full-width stage). | `LivingShop.astro` | Stage capped at 620px; re-measured: 1,109px tall with a 620×492 stage. Improved, still tall. |

## 3. Character inventory

| Asset | Current location | Intended role | Issue found | Decision |
|---|---|---|---|---|
| Owner | Hero counter | Approves the record, receives the enquiry | Arms hidden by counter | Kept; counter lowered |
| Visitor | Hero at home | Reads the website, sends the enquiry | Appears only from beat 3 (correct) | Kept |
| Owner | Fragmentation | Stands among the pieces | Posed idle; no action | Kept as a still illustration |
| Owner | Context demo | Approves the record on click | None | Kept |
| Owner | AI demo | Decides on a suggestion | Role corrected in the earlier pass | Kept |
| Owner | Publish gate | Presses publish | None | Kept |
| Visitor | Enquiry demo | Sends the example enquiry | None | Kept |
| Visitor | Story stage | Asks the question | None | Kept |
| Visitor | Closing CTA, Contact | Asks a question | None | Kept |
| Team | Product page | Content workflow | Only place the team member belongs | Kept |
| — | About hero | — | Character composition duplicated the homepage | **Removed**; About is character-free |

No decorative or random character placements were added. Hero uses two characters; every other section uses at most one.

## 4. Content and truth audit

- No customer, testimonial, logo, award, statistic, integration or outcome was added.
- The illustrated business is unnamed ("A small joinery"), so it cannot be mistaken for a customer.
- The six features map to approved V1 areas documented on `/product`: Website and landing pages, CMS/content, Media/Image Studio, Contextual AI, Publishing, Enquiries. Internal architecture, data structures and workflows are not described.
- Pricing, plan names and exclusions are untouched.

## 5. Mobile and layout

Measurements (`documentElement.scrollWidth - innerWidth`, all `-15` = no overflow):

| Width | Home | About |
|---|---|---|
| 320 | no overflow | not re-measured |
| 390 | no overflow, stage 335×310 | no overflow, desk 335×399 |
| 768 | no overflow | — |
| 1024 | no overflow, desk 376 wide | no overflow |
| 1280 | no overflow | no overflow |

Known issue at review time: the hero is tall when stacked (922px at 320; 1,109px at 768 after the 620px stage cap). This is a deliberate story-first hero, but it is tall.

## 6. Accessibility observations

- The hero scene and the story scene remain `aria-hidden`; the captions, step buttons and written moments carry the information.
- Step buttons are 32–36px tall (≥WCAG 2.2 AA 24px target).
- Caption text is 0.82rem; body copy 0.9–1rem.
- No automated axe run, keyboard walkthrough or screen-reader session was performed. No conformance is claimed.
- The `prefers-reduced-motion` path renders the complete hero scene and disables the pose transitions.

## 7. Performance observations

- Homepage 131,725 B raw / 18,695 B gzip (baseline before this pass: 131,587 / 18,307).
- About 15,750 / 4,073 (the character composition removed ~14 KB).
- No 3D or animation dependency was added; the new hero is HTML/CSS/SVG.
- No Lighthouse or field measurement was taken.

## 8. Defects left open

1. The 3D/stage scene is still a composited set of cards rather than a literal business transformation; the copy now carries the outcome.
2. The homepage no longer shows the eight-area workflow grid (content lives on `/product`).
3. No canonical domain (`SITE_URL`), no real contact destination, gradient logo vs flat-cobalt rule.
4. Hero/story copy still overlaps conceptually.
5. Scroll-reveal triggering and autoplay timing could not be observed in the automated (hidden) browser tab.
