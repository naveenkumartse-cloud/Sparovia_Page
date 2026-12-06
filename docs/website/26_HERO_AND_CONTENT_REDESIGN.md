# 26 — Hero & Content Redesign

**Date:** 5 December 2026
**Direction preserved:** The Quiet Instrument — white paper, cobalt accent, Instrument
Serif display, Inter body, magenta reserved for AI states.

## 1. What the old hero was

A large serif headline on the left; on the right a white card with a checklist, a
cropped character at the edge, a floating "Draft → Published" chip, and a caption
reading "Illustrative demonstration — not a live Sparovia account."

It was tidy, but it was a generic SaaS composition: copy plus one floating card. The
card did not show a workflow, the character was decorative, and the disclaimer took the
most valuable line on the page.

## 2. The new composition

One idea, shown once: **a single approved record feeding the surfaces of a business.**

```
┌────────────────────────────────────┐   ┌──────────────────────────────────┐
│  Your business,                    │   │ Business Context      ● Approved │
│  written once.                     │   │ ┌─────────┐      ┌────────────┐  │
│  Used everywhere.                  │   │ │ Identity│╌╌╌╌╌→ │ Website Live│ │
│                                    │   │ │ Services│╌╌╌╌╌→ │ Content     │ │
│  Sparovia keeps one approved       │   │ │ Area    │╌╌╌╌╌→ │ Media       │ │
│  record … and reuses it across     │   │ │ Claims  │╌╌╌╌╌→ │ Enquiry  New│ │
│  your website, content, images     │   │ └─────────┘      └────────────┘  │
│  and enquiries.                    │   │ DRAFT ────────── You press publish│
│  [Explore the workflow] [See plans]│   └──────────────────────────────────┘
│  One approved record · Hosting …    │        ▲ owner (presents the record)
└────────────────────────────────────┘
```

- **Type is the first impression.** The headline is set at up to 5.5rem, three lines,
  with one italic cobalt phrase. No eyebrow label above it: the logo already says
  Sparovia, and the tracked all-caps label added nothing.
- **The visual explains the product.** A single bordered plate holds four real Business
  Context fields (identity, services, service area, claims), dashed connectors, and the
  four surfaces that read them, each with a truthful state (Live, Draft, Reviewed, New).
  A footer band shows the human publish gate.
- **The character participates.** The business owner stands in the gutter presenting
  the record, gaze and pointing arm directed into the plate. He never covers content.
- **Truth in two words.** A "Sample record" chip replaces the old disclaimer.
- **One secondary action.** "See our plans" sits beside "Explore the workflow", which
  scrolls to the story.

At ≤980px the grid becomes one column and the plate moves below the copy; at ≤640px the
connectors are removed, record fields become a two-column list and the character steps
out (the hero has no decorative figure on small screens).

## 3. Content strategy across the page

| Section | Change |
|---|---|
| Hero | New plate; copy shortened by ~35%; disclaimers removed. |
| 01 Fragmentation | Removed the hypothesis note; copy tightened. |
| 02 Business Context | Demo note now "Try it. Nothing is saved."; status line rewritten. |
| 03 Workflows | Eight cards reduced from two-sentence paragraphs + guardrail to one line each; the spine label still says every workflow reads one record. Footer disclaimer replaced with the benefit. |
| 04 3D story | Six stages rewritten as an arc (fragmented → record → reads → suggestion → publish → customer). End card added. |
| 05 Contextual AI | Notes shortened; flow chips unchanged. |
| 06 Image Studio | Comparison copy describes the interaction; long operation list shortened in the lede. |
| 07 Publishing | Character moved into the copy column; caption rewritten. |
| 08 Enquiries | Plain-language framing; sample labels kept. |
| 09 Principles | Six principles to one short line each. |
| Closing CTA | Card and character separated; checkout note shortened. |
| Product | Roadmap section removed; "What it isn't" reduced to four customer-facing boundaries; mock labels shortened; mock visual set unchanged. |
| Pricing | FAQ rewritten; prices, Growth recommendation and the two-months-free comparison untouched. |
| About | Internal status notes removed; cast note rewritten. |
| Contact | Composer behaviour unchanged; every internal label rewritten. |

## 4. Files touched

`src/components/home/Hero.astro` (rebuilt), `Fragmentation.astro`,
`ContextDemo.astro`, `Workflows.astro`, `StoryStage.astro`, `AiDemo.astro`,
`ImageCompare.astro`, `PublishGate.astro`, `EnquiryScene.astro`, `Principles.astro`,
`ClosingCta.astro`, `src/components/layout/Header.astro`, `Footer.astro`,
`src/components/pricing/PricingTable.astro`, `src/pages/product.astro`,
`pricing.astro`, `about.astro`, `contact.astro`, `public/robots.txt`.

## 5. Evidence

- Before: `.qa/redesign/01-hero-1440.png` (previous build).
- After: `.qa/final/hero-final-1440.png` (1440), `.qa/final/home-1024.png`,
  `.qa/final/home-768.png`, `.qa/final/home-360-preview.png` (360/390 mobile).
