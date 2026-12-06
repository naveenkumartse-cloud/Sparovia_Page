# 03 — Page & Component Map

## Routes

| Route | Source | Purpose | Primary components |
|---|---|---|---|
| `/` | `src/pages/index.astro` | Complete narrative + interactive demos | Hero, Fragmentation, ContextDemo, Workflows, StoryStage, AiDemo, ImageCompare, PublishGate, EnquiryScene, Principles, ClosingCta |
| `/product` | `src/pages/product.astro` | Approved V1 areas, guardrails, exclusions, roadmap | `Capability` × 8, `Character` |
| `/pricing` | `src/pages/pricing.astro` | Locked plans, comparison, allowances, FAQ | `PricingTable` |
| `/about` | `src/pages/about.astro` | Product thesis, beliefs, character family, status | `Character` × 4 |
| `/contact` | `src/pages/contact.astro` | Honest message composer + guidance | `Character`, form + local script |
| `/404` | `src/pages/404.astro` | Not-found recovery | shared layout |

## Shared layout

| Component | File | Notes |
|---|---|---|
| Document shell | `src/layouts/BaseLayout.astro` | Meta, canonical/OG, skip link, header, footer, reveal + scroll script |
| Header | `src/components/layout/Header.astro` | Sticky, desktop nav, native `<details>` mobile menu |
| Footer | `src/components/layout/Footer.astro` | Real navigation + policy/checkout gaps stated |
| Logo | `src/components/ui/Logo.astro` | Layered gradient mark; light/dark variants |
| Character | `src/components/ui/Character.astro` | One figure system, three roles, four poses |
| Capability | `src/components/product/Capability.astro` | Reusable product-area block with visual slot |
| Pricing | `src/components/pricing/PricingTable.astro` | Billing switch, cards, table, allowances, CTA |

## Homepage scene → component → evidence

| Scene | Component | Interaction | Key files |
|---|---|---|---|
| Hero | `home/Hero.astro` | none (character motion) | icon-less context panel, publish chip |
| 01 Fragmentation | `home/Fragmentation.astro` | none | six disconnected cards, character |
| 02 Business Context | `home/ContextDemo.astro` | Toggle scattered → approved | `data-context-demo` |
| 03 Workflows | `home/Workflows.astro` | none | eight areas + guardrails |
| 3D interlude | `home/StoryStage.astro` | Scroll-driven 5 stages | `three` lazy chunk, poster |
| 04 Contextual AI | `home/AiDemo.astro` | Suggest → accept/reject → publish | `data-ai-demo` |
| 05 Image Studio | `home/ImageCompare.astro` | Range slider before/after | `FacadeScene.astro` |
| 06 Publishing | `home/PublishGate.astro` | none (explains the gate) | draft/public panels |
| 07 Enquiries | `home/EnquiryScene.astro` | Submit example → lead, reset | `data-enquiry-demo` |
| 08 Principles | `home/Principles.astro` | none | six constraints |
| 09 CTA | `home/ClosingCta.astro` | links to contact/pricing | stage variant |

## Assets

| Asset | Type | Origin | Notes |
|---|---|---|---|
| Characters | inline SVG | Original for this project | No third-party illustration licence |
| Storefront comparison | inline SVG | Original for this project | Same vector in both layers; before layer filtered |
| Logo mark | inline SVG + CSS gradient | Recreated from the owner's reference | Mark only; wordmark is live text |
| `public/og.jpg` | AI-generated raster | Generated for this project via Freebuff image tool | Abstract, no text, no people |
| `public/favicon.svg` | SVG | Original | Layered mark |
| Fonts | WOFF2 | Fontsource (Inter, Instrument Serif; OFL) | Self-hosted; latin subsets load |

## Data and state

- No persistent storage, cookies, localStorage or analytics.
- All demonstrations are component-local state and reset on reload.
- The contact composer builds a text blob in the browser only.
- `SITE_URL` (build-time env) optionally activates canonical URLs + sitemap.
