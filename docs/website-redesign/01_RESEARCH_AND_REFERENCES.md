# 01 — Research and References

**Stage:** A (research and specification only — no application code changed)
**Date:** 6 December 2026
**Scope:** Sparovia public marketing website (`D:\Naveen\Sparovia_Page`)
**Method:** Read the repository and its documentation; read current official documentation for
the technical claims; studied public product-marketing experiences through their pages and
published design write-ups. No reference was copied; each entry records what is *not* to be
copied and how the principle is adapted for Sparovia.

Evidence labels follow the project convention: **LOCKED**, **VERIFIED**, **PROPOSED**,
**CONFLICT**, **UNKNOWN**.

---

## 1. What was studied, and why

The brief asks for a premium, editorial, human, business-oriented experience that shows the
product rather than describing it, with one continuous miniature-business story in the hero.
The research therefore had four jobs:

1. Establish the **technical** facts for client-side navigation in the installed Astro version.
2. Establish **composition and storytelling** principles that keep a product page legible.
3. Establish **motion and interactive-demo** principles that survive reduced motion and low-end hardware.
4. Establish **accessibility** constraints for the controls the brief requires (scene navigation,
   before/after slider, pricing switch, form validation).

---

## 2. Technical research (authoritative documentation)

### 2.1 Astro client-side navigation

| Source | What it establishes | Consequence for Sparovia |
|---|---|---|
| https://docs.astro.build/en/guides/view-transitions | `<ClientRouter />` is imported from `astro:transitions`; navigation must be opted into; it has a `fallback` prop for browsers without the View Transitions API; reduced-motion is handled automatically. | Use `<ClientRouter />` site-wide in `BaseLayout.astro`. Do not build a custom router. |
| https://docs.astro.build/en/reference/modules/astro-transitions/ | Lifecycle events on `document`: `astro:before-preparation`, `astro:after-preparation`, `astro:before-swap`, `astro:after-swap`, `astro:page-load`. `astro:page-load` fires on first load **and** every navigation; code that ran on `DOMContentLoaded` must move there. `astro:after-swap` fires after history and scroll update. | Every page script (hero, story chapter, pricing, comparison, contact, mobile menu, reveal) must be initialised from `astro:page-load`, and torn down on `astro:before-swap`. |
| https://docs.astro.build/en/guides/prefetch | With `<ClientRouter />`, prefetch is enabled by default (`prefetchAll: true`) and can be tuned in `astro.config.mjs`. | Keep the default; it makes five static routes feel instant on hover. Add `data-astro-prefetch="false"` only if a route ever becomes expensive. |
| https://docs.astro.build/en/tutorials/add-view-transitions | Documents the exact failure Sparovia must avoid: "your menu will no longer work after the first page load" when scripts are not re-bound. | Mobile menu, billing switch, slider and form are the known-risk components; each gets an idempotent init function. |
| https://docs.astro.build/en/guides/view-transitions (Known limitations) | Module scripts execute once per session; `data-astro-rerun` exists for inline scripts that must re-run. | Prefer `astro:page-load` over `data-astro-rerun`; reserve `data-astro-rerun` for the tiny `js` class bootstrap if needed. |

**Verified locally:** Astro **6.4.8**, Node **22.23.2**, npm 10.9.8. `npm run check` →
0 errors / 0 warnings / 0 hints (32 files). `npm run build` → 6 static pages, exit 0.
`ClientRouter` is the Astro 5+ name; `ViewTransitions` was removed in Astro 6, so the current
name is the only correct import.

**Deliberate constraint:** the site stays multi-page static (`output: 'static'`). The router
adds soft navigation, not a single-page app. Each route keeps its own HTML, title, description
and canonical, which is also what the SEO requirement asks for.

### 2.2 Measurement caveat that must be stated in the performance report

A soft navigation is not a new document load, so standard field tooling reports LCP/CLS for the
first document only (see the independent write-up at
https://ssg-production.com/performance-optimization-core-web-vitals-for-ssgs/resource-hints-and-navigation-speed/view-transitions-in-astro-without-hurting-vitals/).
The Stage B report must therefore say whether a number describes the initial load or a soft
navigation, and must not present a soft navigation as a fresh LCP.

---

## 3. Composition and product-storytelling references

### 3.1 Linear — statement over the product, one workflow in place

- **URL:** https://linear.app/now/behind-the-latest-design-refresh and
  https://simplexdigital.agency/blog/website-animation-examples (observation of the homepage)
- **Observed:** one headline and support line, with a rendered workspace underneath; the hero
  shows a single request moving through states (thinking → worked → draft pull request) inside
  the *same* workspace. The design refresh is explicitly about not competing for attention that
  has not been earned: task-critical parts stay in focus, orientation recedes.
- **Why it works:** the visitor watches one meaningful progression instead of reading a feature
  list. State change carries the story, so the layout can stay quiet.
- **Principle for Sparovia:** one scene, one progression, one place. Business objects should
  change state inside a single environment (scattered → approved → connected → reviewed →
  published → enquiry), never jump between unrelated cards.
- **Must not be copied:** the dark, dense developer-tool UI, the issue/PR vocabulary, the
  near-black palette, or a screenshot of somebody else's product.
- **Sparovia adaptation:** a daylight miniature workshop drawn for Sparovia; five states of the
  *same* room; the interface mocks on the Product page use Sparovia's own vocabulary
  (Business Context, draft, publish, lead), not Linear's.

### 3.2 Stripe — stable message, moving surface; one idea per screen-band

- **URL:** https://stripe.com/blog/connect-front-end-experience and
  https://pages.charlimarie.com/posts/what-we-can-learn-from-this-new-stripe-landing-page
- **Observed:** the core message stays fixed while a separate layer carries motion; below the
  hero, dense material is divided into full-width bands, each making one point. Animation is
  built in code with the Web Animations API, not shipped as video.
- **Why it works:** reading and motion never compete. Density is survivable because each band
  has exactly one job.
- **Principle for Sparovia:** typography is the stable layer; the miniature world is the moving
  layer. Section rhythm is one message per band, with more air around the message than inside it.
- **Must not be copied:** the animated gradient ribbon, the customer-logo wall, the
  multi-product card grid, or Stripe's colour system.
- **Sparovia adaptation:** cobalt ink on warm paper, hairline rules, and a single scene that
  advances per band. No gradient mesh, no logo wall (no customers may be implied).

### 3.3 Apple — purpose, simplicity, craft, meaningful delight

- **URL:** https://developer.apple.com/design/human-interface-guidelines/design-principles
- **Observed:** the published principles emphasise clarity and directness, deference to content,
  craft in every detail, and delight that comes from the experience rather than added ornament.
- **Why it works:** restraint is legible; the product is the hero.
- **Principle for Sparovia:** every animated element must explain a relationship or a state
  change. If removing the motion loses no meaning, the motion is decoration and is removed.
- **Must not be copied:** the oversized centred product photography, the launch-page scroll
  choreography, or Apple's type and spacing metrics.
- **Sparovia adaptation:** the "Living Business" story must be comprehensible at scene 1 and at
  the final frame without watching the movement in between.

### 3.4 Framer — page transitions and interactive sites

- **URL:** https://www.framer.com/blog/website-animation-examples/ and
  https://www.framer.com/academy/lessons/framer-animations-page-transition-effects
- **Observed:** transitions are treated as polish for a routine action; the guidance is to keep
  them short enough that the next page feels responsive, and to test back/forward, direct loads,
  reduced motion and differing page heights before applying one site-wide.
- **Why it works:** a transition that outlasts the click becomes the wait.
- **Principle for Sparovia:** a 140–180 ms cross-fade with no transform on the page container;
  no branded loading screen, no route-level choreography.
- **Must not be copied:** the "cinematic" long intros, cursor-follow effects, 3D scroll scenes.
- **Sparovia adaptation:** the site-wide router fade plus one persistent header/footer; scene
  motion inside the hero only.

### 3.5 Hero composition survey

- **URL:** https://www.gleamstudio.design/blog-post/hero-section-design
- **Observed:** across 17 reviewed heroes, the durable pattern is headline naming the outcome +
  one support line + one dominant action + one visual showing the product; layouts are
  "centred statement over product", "split copy/visual", "product as hero", "input capture", and
  "brand statement with imagery". The split layout is the most common and the most generic.
- **Why it works:** the pattern is legible because it is familiar — which is exactly why it
  cannot make Sparovia distinctive on its own.
- **Principle for Sparovia:** keep the *information* (outcome, support, one primary action) but
  change the *composition*: integrate the message into the world instead of stacking it above it.
- **Must not be copied:** the split hero, the centred headline over a screenshot, the floating
  dashboard card.
- **Sparovia adaptation:** see `04_LIVING_BUSINESS_STORYBOARD.md` §1 — the recommended
  "integrated diorama with typographic window".

### 3.6 Isometric / miniature illustration systems

- **Basis:** direct inspection of the existing `Workshop` scene plus the general principle of a
  shared ground line, one light direction and one figure scale (documented in
  `docs/website/29_FINAL_CREATIVE_DIRECTION_AND_DESIGN_LOCK.md` §5).
- **Observed:** the current scene has architecture, a floor plane and consistent shadows, which
  is why it reads as a *place*. It is reused verbatim on Home, Product and About, which is why
  those pages do not have distinct identities.
- **Principle for Sparovia:** a miniature world is a *system*: architecture + stations + props +
  people at one scale. A distinct page identity comes from a different **camera and material**,
  or from a different **visual metaphor**, not a new drawing style.
- **Must not be copied:** "isometric startup illustration" packs (uniform purple blobs, floating
  screens, generic plants).
- **Sparovia adaptation:** Home keeps the workshop as a living room; Product keeps the workshop
  as an annotated system map (existing foundation, approved); About abandons the room for an
  abstract editorial convergence built from the same palette and paper.

---

## 4. Motion and interactive-demonstration findings

| Finding | Source / basis | Application |
|---|---|---|
| Motion tied to state is understood; motion tied to decoration is ignored | synthesis of Linear/Stripe/Apple observations above | Only scattered→approved, draft→published, before→after, enquiry→lead animate as meaning |
| A finite story with a clear last frame is more satisfying than a loop | brief §8.2; current hero already stops at scene 5 | Autoplay runs 1→5 once, stops, and offers replay; no infinite loop |
| Scroll-linked storytelling must not hijack the scroll | brief §8.4; current `StoryStage` uses native scroll position only | Keep native scroll; scene changes are read from position, never forced |
| Interactive demos are trusted when they admit what they are | brief §9.2; current Image Studio caption | Label the *demonstration*, not the company: "Example workspace", "Sample image comparison", never "product hypothesis" |
| Long transitions become the wait | Framer guidance above | Router fade ≤ 180 ms; scene transitions 600–900 ms because they carry meaning |
| Soft navigation breaks scripts that assume one load | Astro docs above | Idempotent init + cleanup registry, verified by repeated navigation |

---

## 5. Accessibility research

| Source | Requirement | Consequence |
|---|---|---|
| https://www.w3.org/WAI/WCAG22/quickref/ (WCAG 2.2 AA) | 2.4.11 Focus Not Obscured (Minimum), 2.5.8 Target Size (Minimum) 24×24 CSS px, 1.4.11 Non-text Contrast 3:1, 2.3.3 Animation from Interactions, 1.4.13 Content on Hover or Focus | Sticky header must not cover a focused control; hero scene buttons ≥ 32 px tall (current 38 px passes); scene outline/focus rings must be visible on the dark stage; motion must be disableable |
| https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion | The media query is the supported way to respect the OS setting | The hero must render the **final composed frame** under reduced motion, not an empty box |
| Native HTML semantics | `<button aria-pressed>`, `<input type=range>`, `<details>`, `<form novalidate>` with `aria-describedby` | Retain the current native-control approach; do not replace with divs |

**Note:** the existing site has never had a screen-reader session, automated axe run or 200 %
zoom pass (`docs/website/35` §3). Those remain **unverified** and must be run in Stage B and
reported honestly.

---

## 6. Rendering and performance research

| Option | Evidence | Decision |
|---|---|---|
| Keep SVG + CSS scene (current) | `Workshop.astro` is a single inline SVG with CSS custom properties per stage; renders identically everywhere, no GPU context needed | **Recommended.** Verifiable, inspectable, ~9 KB CSS gz per scene, no WebGL failure mode |
| Add/restore Three.js 3D | `three@0.187.0` is installed but **no source file imports it** (VERIFIED by search); the historical 3D scene no longer exists; prior QA could not create a WebGL context in the test browser | **Do not use for this redesign.** It would add ~190 KB gz for depth that the story does not need, and it cannot be reviewed here |
| Lottie / video for the hero | Not installed; adds a dependency and a binary asset; cannot be reduced-motion-composed | Rejected |
| Remove the unused `three` dependency | No imports; no chunk in the current build (VERIFIED: `dist/_astro` contains no three chunk) | **Proposed** for Stage B as a dependency-hygiene change, after approval |

---

## 7. Competitive observations (bounded, non-claiming)

These are observations of public marketing sites, not validated claims about competitors or the
market. Nothing here may be turned into a public claim about Sparovia's superiority.

- Business-website platforms lead with templates, drag-and-drop canvases and marketing breadth.
  Sparovia deliberately does the opposite: governed structure and approved facts.
- Generic AI website generators lead with "describe your business and get a site". Sparovia's
  story has to make the *opposite* visible and desirable: suggestion → review → draft → publish.
- Editorial, restrained product sites (Linear, Stripe) are legible because their demos are
  actual product surfaces. Sparovia has no publicly reachable product account, so every demo
  must be an honest, clearly-scoped illustration rather than fake UI pretending to be live.

---

## 8. Unresolved questions carried into Stage B

1. **Logo conflict (CONFLICT):** the brief locks a `#2563EB` icon/wordmark with no purple or
   gradient; the supplied logo asset is gradient/two-tone (blue → violet → magenta) and
   `docs/website/19` records preserving it. Owner must decide.
2. **Image Studio photograph:** no genuine, licensed business photograph exists in the
   repository. The current pair is a generated sample plus a deliberately degraded copy
   (`docs/website/33`). The approved direction requires a genuine photograph.
3. **Contact destination:** no verified email address or endpoint may be invented, so the
   composer cannot send. Owner must supply a channel.
4. **Canonical domain:** `SITE_URL` is not set, so canonical, OG URL and sitemap are absent
   from the default build.
5. **Pricing exceptions:** the live site shows an assisted-onboarding price (₹2,999) and an
   overage sentence that are not in the locked pricing table. Owner must confirm or remove.
6. **Company claims on About:** "built by a small team" is an unverified company fact.
7. **WebGL:** not required by the new direction; if the owner still wants real 3D, it needs a
   separate documented justification, performance budget and a verifiable test environment.

---

## 9. Source hierarchy used for this work

1. The current owner-approved redesign decisions in the prompt (LOCKED).
2. `docs/Sparovia/SPAROVIA_MASTER_PRODUCT_BLUEPRINT.md` (product truth) and `MEMORY.md`.
3. `docs/Sparovia/RULES.md` (governance) — read but not re-quoted here.
4. `docs/Sparovia/PRD.md` and `ARCHITECTURE.md` as product/technical context.
5. `docs/Sparovia/DESIGN.md` for the platform visual authority (not the marketing spec).
6. `docs/website/*` historical specifications and QA as **evidence**, never as current truth.
7. The repository, `package.json`, build output and executed checks as implementation evidence.
