# 11 — Owner Approval Summary

**Stage A is complete. No application code, dependency, configuration or asset has been changed.**
Everything below is a proposal awaiting explicit approval.

---

## 1. What was researched

- The repository itself: 31 source files, 6 routes, `package.json`, build output, and every page's
  current claim (not the historical reports).
- Astro's current official documentation for `ClientRouter`, its lifecycle events, prefetch and
  known script limitations — verified against the installed Astro 6.4.8 / Node 22.23.2.
- Published composition, motion and interactive-demo practice from Linear, Stripe, Apple, Framer,
  and a 17-hero survey, with an explicit "what not to copy" and a Sparovia adaptation for each.
- WCAG 2.2 AA requirements relevant to the controls this site needs (focus not obscured, target
  size, reduced motion, non-text contrast).
- The product documents: blueprint, memory, PRD/architecture context, the platform design
  authority, and the historical website specs and QA — treated as evidence, not truth.

## 2. What the audit found (headline)

| Finding | Severity |
|---|---|
| Navigation is full-page reload on every internal click (no `ClientRouter`) | High — locked requirement unmet |
| The same workshop is staged on Home, Product **and** About | High — violates the locked identity rule |
| The hero is a split head above a scene; scene 1 never shows the scattered-information problem | High — the central creative requirement |
| Characters are pose swaps, not purposeful movement | Medium — fails "alive, not static" |
| Image Studio's "before" is a degraded generated sample, not a real photograph | Medium — truth |
| Internal engineering language is published (endpoint leak, "failures reported honestly") | Medium — brand |
| Unapproved commercial terms are published (₹2,999 onboarding, overage/rollover sentences) | Medium — commercial |
| Canonical, OG URL and sitemap are absent unless `SITE_URL` is set | Medium — SEO |
| `three` is installed but imported nowhere; three illustration components are dead code | Low — hygiene |

Current baseline (measured today): `astro check` 0/0/0 (32 files), production build exit 0, six
pages, no JS chunks, homepage 28.9 KB gzip including inline SVG, total HTML/CSS 92 KB gzip.

## 3. What is proposed

1. **One integrated hero composition** ("Concept A — integrated diorama with a typographic
   window"), chosen over a cinematic full-bleed and an object-first zoom. Scored 45/50 against the
   brief's own criteria. The type lives in the room's empty architecture; the five scenes run along
   an integrated control rail.
2. **A five-scene story** with scene 1 finally showing five conflicting versions of one business,
   scene 2 the approval act, scene 3 objects moving into place, scene 4 suggestion → review →
   draft with an unlit publish key, and scene 5 a visitor, an enquiry and a composed final frame.
3. **A performance rig**, not new art: joints, gaze, props, walk cycle and a reason for every
   movement. Characters act on things.
4. **Three distinct visual identities:** room (Home), annotated plan (Product, preserving the
   existing foundation), convergence (About — no room, no characters).
5. **Astro `ClientRouter`** plus a strict init/teardown contract so hero, story, pricing, slider,
   form and menu keep working after every navigation.
6. **A single spacing/typography/colour system**, with a warm "studio" surface for the world and
   the existing paper surfaces for reading.
7. **Product demonstrations** that are interface-style and interactive where the interaction is
   honest, each labelled as an example in customer language.
8. **Content corrections**: remove internal language, remove unapproved terms, mark allowances as
   indicative, never claim a message was sent.
9. **Dependency hygiene**: no new dependencies; remove the unused `three`; delete three unused
   illustration components. No framework migration.

## 4. What stays

Astro 6.4.8, static output, the route set, the fonts, the real logo asset (pending the colour
decision), the paper/ink palette, the editorial serif + Inter pairing, the workshop SVG
foundation, native accessible controls, the honest composer, the locked prices, and every product
boundary.

## 5. What is uncertain (and must not be guessed)

1. **Logo colour conflict:** the brief locks flat `#2563EB` with no purple/gradient; the supplied
   asset is a gradient lockup and the current accent is `#315FEA`.
2. **No genuine business photograph** for Image Studio.
3. **No contact destination** (no verified email/booking URL), so the composer cannot send.
4. **No canonical domain**, so canonical/sitemap/OG URL stay absent.
5. **Pricing exceptions:** assisted onboarding ₹2,999 and the overage/rollover sentences are not in
   the locked table.
6. **Text contrast at the small sizes** used for notes (`#64748B` on white ≈ 4.8:1) — acceptable at
   ≥ 14 px, must be checked where smaller.
7. **No screen-reader, axe or Lighthouse run** has ever been done in this project; Stage B will do
   what the environment allows and report exactly what it did not.

## 6. What will change if approved

Application code (hero, About, Product, Home sections, tokens, navigation, scripts, copy), the
`package.json`/lockfile (remove `three`), three deleted components, and a new hosting ZIP. The
product scope, approved capability list, prices and brand asset are not changed.

## 7. Risks

| Risk | Mitigation |
|---|---|
| Hero becomes a diagram with people again | Scene review gate: hide captions, ask what happened; do not proceed to later phases until it reads |
| Router silently breaks interactions | Lifecycle contract + 14-case navigation test with a page marker |
| Inline SVG bloats the page | Layer budget ≤ 30 KB raw for the scene; measure LCP/CLS |
| Image Studio cannot be honest without a photo | Owner supplies one; otherwise a clearly-labelled sample and a stated limitation |
| Pricing truth drift | `09` audit gate before build; unapproved terms removed |
| Performance claims become guesses | Measure and report median + environment; say what was not measured |

## 8. What needs approval

The full Stage A set is in `docs/website-redesign/` (documents 01–11 plus
`assets/storyboard.svg`). Please review and answer:

1. **Approve Stage A** as specified, or list changes.
2. **Logo:** keep the supplied gradient asset (no recolour), or supply a flat `#2563EB` variant.
3. **Image Studio photo:** supply a licensed business photograph, or approve a clearly-labelled
   sample with the limitation stated.
4. **Contact destination:** supply an email address and/or booking URL, or approve the copy-only
   composer.
5. **Domain:** supply the canonical `SITE_URL`.
6. **Pricing:** confirm/remove ₹2,999 assisted onboarding; remove/keep the overage and rollover
   sentences; confirm the proposed allowances and the word "indicative".

On explicit approval, Stage B proceeds autonomously within this scope: baseline capture, design
foundation, navigation, hero, pages, demonstrations, motion/responsive refinement, QA and repair,
then the production build and hosting ZIP. Major design changes, new services, integrations,
framework changes or deployment will still come back for approval.

**Nothing has been implemented. The website is exactly as it was at the start of Stage A.**
