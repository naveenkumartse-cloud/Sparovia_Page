# 02 — Requirements Traceability

Status keys: **V** = verified by command or browser check; **I** = implemented, not
independently verified; **P** = partial; **B** = blocked (owner input); **N/S** = not in scope.

| # | Requirement (source) | Implementation | Acceptance | Status |
|---|---|---|---|---|
| R1 | Official Sparovia identity, Business Experience Platform (§3) | All pages; `Logo.astro`, hero, footer | Exact identity and "Business Context First" language | V (source + DOM) |
| R2 | Small-business audience (§5) | Hero facts, pricing intro, copy throughout | No enterprise jargon; audience explicit | I |
| R3 | No invented customers, logos, testimonials, metrics (§4) | No such content exists anywhere | Search for evidence claims | V (grep for "testimonial/case study/customers" shows only disclaimers) |
| R4 | Correct AI workflow: suggestion → review → accept → draft → explicit publish (§4.1) | `AiDemo.astro` | Accept cannot publish; publish disabled until draft changed | V (interaction test) |
| R5 | Image Studio: seven operations; improve quality, not reality (§4.2) | `ImageCompare.astro`, product §5 | All seven named; original/derived distinction; no subject alteration | V |
| R6 | Genuine enquiries; outbound clicks are not leads (§4.3) | `EnquiryScene.astro` | Copy distinction and empty state before submission | V |
| R7 | Locked prices and annual = 2 months free (§5.1) | `PricingTable.astro` | 799/1499/2499 monthly; 7990/14990/24990 annual | V (toggle test read values) |
| R8 | Growth recommended; comparison; hosting/domain/GST/onboarding explanations (§5.3) | Pricing page, cards, table, FAQ | All present, allowances marked proposed | V |
| R9 | No payment/checkout invented (§5.3) | Pricing "How to start", footer, contact | Explicit no-checkout statements | V |
| R10 | The Quiet Instrument visual direction (§6) | `global.css`, all sections | Light editorial canvas, cobalt ink, restrained accents, dark stage | I (visual review of hero, pricing, about, mobile) |
| R11 | Three original characters, consistent design (§7) | `Character.astro`, About cast | Shared proportions/palette/line work; reusable poses | V (rendered cast) |
| R12 | Characters participate in storytelling (§7.5) | Hero, fragmentation, AI, publishing, enquiries, closing, About | Each placement has narrative role and text alternative | I |
| R13 | Purposeful, reduced-motion-safe character animation (§7.4) | `Character.astro` CSS + `prefers-reduced-motion` | Blink/breathe/gesture only; disabled under reduced motion | I (CSS review; reduced-motion browser profile not run) |
| R14 | Nine-scene homepage narrative (§8.1) | `src/pages/index.astro` | Hero, fragmentation, context, workflows, AI, image, publishing, enquiries, principles, CTA | V (section inventory) |
| R15 | Interactive Business Context demonstration (§8.2) | `ContextDemo.astro` | Toggles disconnected → structured; labelled illustrative | V (state/aria test) |
| R16 | Interactive AI demonstration (§8.3) | `AiDemo.astro` | Real frontend state machine, no backend | V |
| R17 | Interactive image comparison (§8.4) | `ImageCompare.astro` | Range control updates reveal; labelled illustrative | V (`--pos` 80%) |
| R18 | Working navigation and pricing controls; keyboard accessible (§8.5) | Header details/summary, buttons, range, table | Native elements, focus styles | P (native semantics + keyboard-checked markup; no full keyboard traversal) |
| R19 | Native scroll storytelling; no hijacking (§8.6) | Sticky stage, 420vh section | Normal document scroll | V (scroll position changes, no scroll lock in code) |
| R20 | Five-stage 3D story with fallback (§9) | `StoryStage.astro` | Fragmented → context → workflows → review → composed; lazy; DPR cap; static poster; DOM text | V (chunk loaded, canvas sized, steps 02/04/05 advance) / P (visual frame not captured) |
| R21 | Five pages (§10) | `/`, `/product`, `/pricing`, `/about`, `/contact` + 404 | Each returns 200 and has unique metadata | V |
| R22 | Shared header/footer/components (§10) | `layout/`, `ui/` | Reused across pages | V |
| R23 | Technology: Astro + TS + Three.js; verify compatibility (§11) | `package.json`, `astro.config.mjs` | Astro 6.4.8 due to Node 22.23.2; documented | V |
| R24 | No unnecessary dependencies (§11) | 4 runtime deps + 2 dev deps | Each justified (framework, 3D, fonts, sitemap, check) | V |
| R25 | Reusable architecture, tokens, isolated animation/3D (§11.1) | `src/` structure | No duplicated implementation | I |
| R26 | Production build/type check (§21 F) | `npm run build`, `npm run check` | Both exit 0 | V |
| R27 | Responsive 320–1920 (§12) | Fluid CSS, breakpoints 560/760/860/900/920/960/1080 | No horizontal overflow; content reflows | P — 390 and 1440 rendered; other widths reviewed in CSS, not all rendered |
| R28 | WCAG 2.2 AA target (§16) | Semantic landmarks, labels, alt text, focus, contrast, reduced motion | No compliance claim | P — see `12_ACCESSIBILITY_REPORT.md` |
| R29 | SEO: titles, descriptions, OG, favicon, headings, sitemap/robots (§17) | `BaseLayout`, `public/robots.txt`, optional sitemap | Unique meta; no invented canonical URL | V / B (sitemap needs domain) |
| R30 | Security/privacy: no secrets, no tracking, no data collection | Static site; localStorage-free demos; contact composer is local | No network submission, no third-party scripts | V |
| R31 | Legal/footer honesty (§10, §17) | Footer, contact | Policy/route gaps stated, not hidden | V |
| R32 | Docs deliverables (§20) | This `docs/website/` set | All 15 documents present | I |
| R33 | No Git/deploy/paid actions (§18–19) | n/a | No repository/deploy operations performed | V |
| R34 | Future direction clearly labelled (§3, §6) | Product page roadmap | V2–V5 marked future; no current claim | V |

## Verification evidence index

- Build/type check logs: `13_QA_AND_DEFECT_REPORT.md`.
- Interaction results: context toggle, AI state machine, publish gating, image range,
  enquiry lead/reset, pricing toggle, contact validation/composer.
- Screenshots: `.qa/home-chunk1b.png`, `.qa/pricing-full.png`, `.qa/about-full.png`,
  `.qa/mobile-390-hero.png`, `.qa/stage-3d-step5.png`, plus earlier composition frames.
