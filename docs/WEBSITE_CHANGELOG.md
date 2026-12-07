# Website Changelog

All changes from the storytelling redesign pass, 7 December 2026. No product, pricing, brand-token or dependency change.

## Added

| File | What it is |
|---|---|
| `src/components/home/LivingShop.astro` | New hero: a shop counter and a customer at home, five beats, play/pause and step controls, reduced-motion and no-JS complete states, runtime pose changes on the shared actor rig. |
| `src/components/home/Features.astro` | Six approved features as an editorial index with line glyphs, hairline rules and a single-source footer. |
| `src/components/about/AboutDesk.astro` | About hero visual: overhead desk still-life of one approved page and its printed copies. Container-query sizing, staggered reveals. |
| `docs/WEBSITE_PRODUCTION_AUDIT.md` | Findings, severity, evidence, character inventory. |
| `docs/STORYTELLING_DESIGN_DECISIONS.md` | Alternatives, selection rationale, open owner decisions. |
| `docs/WEBSITE_CHANGELOG.md` | This file. |
| `docs/PRODUCTION_VALIDATION_REPORT.md` | Validation table, commands, limitations. |

## Changed

| File | Change |
|---|---|
| `src/components/home/Hero.astro` | Renders `LivingShop`; illustration column widened (0.92 / 1.24 at ≥900px). |
| `src/pages/index.astro` | New order: Hero → Fragmentation → EnquiryScene → Features → StoryStage → ContextDemo → AiDemo → ImageCompare → PublishGate → Principles → ClosingCta. `Workflows` removed from the homepage. |
| `src/components/home/StoryStage.astro` | Reframed as "One customer, followed through": new eyebrow (04), heading, six customer-facing moments, new scene badges; removed the "illustration of the six states" caption; old `Five pieces, no shared home` badge replaced. |
| `src/pages/about.astro` | Character composition replaced with `AboutDesk`; ~300 lines of old illustration CSS removed; `Character` import removed. |
| `src/components/home/EnquiryScene.astro` | Eyebrow 07 → 02. |
| `src/components/home/ContextDemo.astro` | Eyebrow 02 → 05. |
| `src/components/home/AiDemo.astro` | Eyebrow 04 → 06. |
| `src/components/home/ImageCompare.astro` | Eyebrow 05 → 07. |
| `src/components/home/PublishGate.astro` | Eyebrow 06 → 08. |
| `src/components/home/Principles.astro` | Eyebrow 08 → 09. |
| `src/components/home/ClosingCta.astro` | Eyebrow 09 → 10. |

## Removed

| File | Reason |
|---|---|
| `src/components/home/HeroStory.astro` | Superseded by `LivingShop`; confirmed unreferenced before deletion. |

Confirmed unreferenced and deliberately left in place: `src/components/illustrations/MiniWorld.astro` (1,073 lines), `Workshop.astro` (1,025), `FacadeScene.astro` (76). They are legacy assets the owner may want to keep; deleting them is a separate decision.

## Behaviour

- Hero autoplay: 2.6 s to the second beat, 4.2 s per beat, stops at beat 5; pauses when the stage leaves the viewport or the tab is hidden and resumes when visible; pause/play and step buttons; reduced motion renders the finished state; the server renders the finished state too.
- Step buttons collapse to numbers below 430px so the controls stay on one row on phones.
- The hero stage is capped at 620px when the layout stacks (tablet and phone), so it no longer stretches to the full column.
- Poses are swapped at runtime on the shared rig: owner idle → approving → idle → reach → approving; visitor browsing → enquiry → enquiry. Arm and head transitions come from the existing actor CSS.

## Measurements

| Route | Raw | Gzip |
|---|---:|---:|
| `/` | 131,725 B | 18,695 B |
| `/about` | 15,750 B | 4,073 B |
| `/product` | 40,371 B | 8,504 B |
| `/pricing` | 27,058 B | 5,280 B |
| `/contact` | 24,324 B | 6,645 B |

Homepage increased by ~400 B gzip versus the previous pass while replacing the diagram and adding the scene; About lost ~2 KB gzip.

## Not changed

Brand tokens, typography, header/footer, navigation, Product, Pricing, Contact content, forms, demos, metadata strategy, `astro.config.mjs`, `package.json`, dependencies.
