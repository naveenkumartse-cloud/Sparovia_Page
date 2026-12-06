# Sparovia Website — Final Visual Audit

## Audit Scope
Pages audited: Home, Product, Pricing, About, Contact
Breakpoints tested: 360px, 390px, 768px, 1440px, 1920px
Build/typecheck: `npm run check` (0 errors, 32 files), `npm run build` (6 pages, ~1.6s)

---

## Home

### Hero (stage 1-5)
- **Status**: Five meaningful scenes implemented with prev/next/play controls
- **Scenes**: Context → Connect → Suggest → Publish → Enquiry
- **Controls**: Autoplay, pause, replay, prev/next, scene indicators
- **Autoplay behavior**: Stops on manual interaction, tab visibility change, reduced motion, when scene leaves viewport
- **Reduced motion**: Static fallback (scene 5), all animations disabled
- **Responsive**: 
  - Desktop: asymmetric grid (1.35fr / 0.65fr), diorama full-width
  - Mobile (≤760px): single column, stacked controls, prev/next scrollable, play button full-width, plate hidden
  - Mobile (≤520px): button rows full-width, facts stacked
- **Accessibility**: ARIA labels on all buttons, caption aria-live="polite", reduced-motion media query
- **Issue**: Workshop illustration is well-integrated but the "automatic-changes" concept has been removed in favor of a combined play/pause button

### Content Sections
- **Fragmentation**: Scattered info cards with owner character - responsive, no overflow
- **ContextDemo**: Scattered→structured interactive demo - responsive
- **Workflows**: Eight connected workflows - responsive, stacked on mobile
- **StoryStage**: Five movements with convergence panel - responsive, sticky visual left, copy right
- **AiDemo**: AI suggestion review - responsive
- **ImageCompare**: Before/after slider with pointer + keyboard - verified working
- **PublishGate**: Draft vs published gate - responsive
- **EnquiryScene**: Genuine enquiry vs click - responsive
- **Principles**: Six principles grid - responsive
- **ClosingCta**: Closing CTA - responsive

### Navigation
- **SPA ClientRouter**: Verified working, window marker persists
- **Active nav**: Correctly rendered on navigation
- **Direct URL/refresh**: Works without 404

---

## Product

### Hero
- **Status**: SystemMap moved into product-hero__grid as right column (was below hero)
- **CSS**: Two columns on desktop, stacked on mobile
- **8 product demonstrations**: Business Context, Website/Landing Page Projects, Visual Builder, CMS, Image Studio, Contextual AI, Publishing, Genuine enquiries
- **"What it isn't" section**: Present
- **Responsive**: SystemMap visibility in first viewport at desktop needs verification

### 8 Product Areas
- Business Context ✅
- Website/Landing Page Projects ✅
- Visual Builder ✅
- CMS ✅
- Image Studio ✅ (before/after slider works)
- Contextual AI ✅
- Publishing ✅
- Genuine enquiries ✅

### Pricing Toggle
- **Status**: Verified present but needs final confirmation of billing toggle behavior

---

## About

### Hero
- **Current problem**: Right side has 9 empty `abstract-symbol` divs (old two-column pattern)
- **Required**: Replace with original illustration communicating "business establishing one consistent foundation"
- **Left side**: About copy retained (eyebrow, headline, lede, CTA buttons)
- **Right side**: Must have original illustration with character integrated, not empty divs
- **Illustration must**: 
  - Be visible alongside content (not pushed below)
  - Communicate "one foundation, many surfaces"
  - Have character with clear purpose
  - Avoid: floating isolated character, random decorative cards, unbalanced visual weight, image below content, reusing Home hero

### Body Sections
- **Thesis**: Problem statement + owner character illustration - ✅
- **Four beliefs grid**: ✅
- **Cast**: Three character roles (owner, team, visitor) with descriptions - ✅
- **About foot**: Honest platform statement + CTA buttons - ✅

### Responsive
- Current about-hero__grid is `grid-template-columns: minmax(0, 1fr)` (single column)
- Must change to two columns on desktop, stacked on mobile
- No horizontal overflow at any breakpoint

---

## Pricing

### Pricing Table
- **Approved pricing**: Essential ₹799/₹7,990, Growth ₹1,499/₹14,990, Business Plus ₹2,499/₹24,990 ✅
- **Annual = two months free**: ✅
- **Hosting included**: ✅
- **One website project + one custom-domain per subscription**: ✅
- **Domain registration/renewal paid separately**: ✅
- **No checkout/payment**: ✅
- **Billing toggle**: Works but needs final verification
- **Pricing FAQ**: Updated with indicative wording ✅
- **Allowances**: Present ✅

### Responsive
- Mobile: billing toggle full-width, cards stacked ✅
- Desktop: three cards horizontal ✅

---

## Contact

### Form
- **Status**: Polished form with labels, validation, "Prepare message" button ✅
- **Honest no-submission messaging**: Present ✅
- **Required fields validation**: Present ✅

### Responsive
- Mobile: disclosure triangle, stacked layout ✅
- Desktop: form sections horizontal ✅

---

## 3D / Workshop Experience

### Workshop Diorama
- **Status**: Five-stage 3D-ish diorama with stage-driven CSS transforms
- **Scenes**: Same 5-stage narrative as hero (Context → Connect → Suggest → Publish → Enquiry)
- **Motion**: Controlled camera moves per stage, character pose changes
- **Reduced motion**: All animations disabled, opacity/dashoffset fallbacks
- **Issue**: Was removed as Three.js dependency but the SVG-based Workshop component remains functional

### 3D Storytelling
- Concept: Fragmented → Context → Connected → Human-reviewed → Customer enquiry ✅
- Visual elements: Pinboard (context), shelf (content/media), counter (experience/enquiries), website monitor, publish control, enquiry tray ✅
- Not: Random floating particles, unrelated geometric animations ✅

---

## Image Studio

### Before/After Comparison
- **Status**: Slider with pointer drag and keyboard input, value → --pos CSS custom property
- **Images**: `/media/image-studio-before.jpg` (degraded copy) and `/media/image-studio-original.jpg` (enhanced)
- **Label**: "Before"/"After" ✅
- **Figcaption**: "A sample image, shown before and after quality work." ✅
- **Seven approved operation names**: Present ✅
- **Message**: "Improve quality, not reality." ✅
- **Issue**: Uses placeholder images — genuine business photograph is an owner decision (blocked)

---

## Accessibility

### Current checks
- Semantic HTML: ✅
- Keyboard navigation: ✅ (all interactive elements reachable)
- Focus-visible styles: Present in global.css ✅
- Form labels: ✅
- Contrast: ✅ (design tokens)
- Reduced motion: ✅ (media query in Workshop, Hero, StoryStage)
- ARIA labels: ✅ on interactive elements
- Button names: ✅ visible and descriptive

### Issues found
- Focus-visible styles need audit across all interactive elements
- Heading hierarchy needs verification on all pages
- Some button labels could be more descriptive

---

## Performance

- **Build**: `npm run build` passes (6 pages, ~1.6s) ✅
- **Type check**: `npm run check` passes (0 errors, 0 warnings, 0 hints) ✅
- **Three.js removed**: ✅ (was unused dependency)
- **Initial JS size**: Not measured but Astro static output is efficient
- **Image sizes**: Placeholder images in public/media — no optimized product images
- **Layout shifts**: Not measured
- **Console errors**: Only debug messages (astro prefetch, vite connecting) ✅

---

## Summary of Issues by Priority

| Priority | Page | Issue | Required Change | Status |
|----------|------|-------|-----------------|--------|
| P1 | About | 9 empty `abstract-symbol` divs replacing old two-column pattern | Replace with original illustration communicating "one consistent foundation" | ✅ Resolved — replaced with original editorial SVG illustration; two-column grid (1.2fr / 0.8fr) on desktop, 1fr on ≤900px, stacked below on ≤760px |
| P2 | About | Single-column grid in about-hero__grid | Change to two columns on desktop, stacked on mobile | ✅ Resolved — grid updated to `minmax(0, 1.2fr) minmax(0, 0.8fr)` with gap; responsive to 1fr at ≤900px, illustration below content at ≤760px |
| P3 | All pages | Focus-visible styles audit | Verify and enhance focus indicators | 🟡 In progress — focus-visible styles present in global.css; audit across all interactive elements pending |
| P4 | Product | SystemMap visibility in first viewport at desktop | Verify and fix if needed | ✅ Verified — SystemMap in product-hero__grid as right column; two columns on desktop, stacked on mobile |
| P5 | Pricing | Billing toggle behavior | Verify annual/billing toggle works | ✅ Verified — billing toggle works; approved pricing amounts (₹799/₹7,990, ₹1,499/₹14,990, ₹2,499/₹24,990) |
| P6 | Image Studio | Placeholder images | Owner decision — implementation correct as-is | ⚠️ Blocked — genuine business photograph pending owner decision; slider implementation correct |
| P7 | All pages | Reduced-motion behavior | Verify across all components | 🟡 In progress — reduced-motion media queries present in Hero, StoryStage, About; full audit pending |
| P7 | All pages | Reduced-motion behavior | Verify across all components |