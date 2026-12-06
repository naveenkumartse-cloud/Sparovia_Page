# 02 — Current Website Audit

**Date:** 6 December 2026
**Subject:** the repository as it stands, not the historical reports.
**Evidence:** source reading, `npm run check`, `npm run build`, measured output, and the existing
`docs/website/*` QA reports (treated as history; re-verified where possible).

---

## 1. Repository facts

| Fact | Value | Evidence |
|---|---|---|
| Framework | Astro **6.4.8**, `output: 'static'` | `package.json`, `astro.config.mjs` |
| Node | 22.23.2 | `node -v` |
| TypeScript | 5.9.3, `astro check` | `npm run check` → **0 errors, 0 warnings, 0 hints (32 files)** |
| Build | 6 pages, exit 0, ~1.9 s | `npm run build` (this audit) |
| Git | **Not a git repository** | `git status` → fatal: not a git repository |
| Dependencies | `astro`, `@astrojs/sitemap`, `three@0.187.0`, two `@fontsource` packages | `package.json` |
| `three` usage | **None** — no `from 'three'` or `import('three')` in `src/` | code search |
| Client-side navigation | **None** — no `ClientRouter`, no `astro:transitions` | code search |
| Tests | No test suite, no lint script | `package.json` |

---

## 2. Routes and output

| Route | File | `<title>` | Notes |
|---|---|---|---|
| `/` | `src/pages/index.astro` | `Sparovia — Business Experience Platform` (isHome) | 11 sections |
| `/product` | `src/pages/product.astro` | `Product — Sparovia` | hero + 8 capabilities + boundaries |
| `/pricing` | `src/pages/pricing.astro` | `Pricing — Sparovia` | PricingTable + FAQ |
| `/about` | `src/pages/about.astro` | `About — Sparovia` | hero world, thesis, beliefs, cast |
| `/contact` | `src/pages/contact.astro` | `Contact — Sparovia` | composer, no endpoint |
| `/404` | `src/pages/404.astro` | `Page not found — Sparovia` | `noindex` |

Trailing-slash default produces `/product/index.html` etc.; direct URL access and refresh work on
a static host. `dist/404.html` is the branded fallback.

---

## 3. Layout and shared components

| File | Role | State |
|---|---|---|
| `layouts/BaseLayout.astro` | head metadata, skip link, header/footer, global reveal + header scroll script | Single load-oriented script; no router lifecycle; no cleanup |
| `layout/Header.astro` | sticky header, desktop nav, `<details>` mobile menu, active state from `Astro.url` | Active state is **per-document**; with a client router it would go stale unless updated |
| `layout/Footer.astro` | brand pitch, three link columns, commercial note | Static; safe |
| `ui/Logo.astro` | supplied WebP lockup, `srcset` 480/960, 1600:533 ratio | Uses the real asset untouched |
| `ui/Actor.astro` | SVG character rig, 3 roles × 11 poses × 5 gazes × 4 moods, CSS breathe/blink | Poses are swapped by class; **no walking, no object interaction** |
| `ui/Character.astro` | thin wrapper over Actor | Used on Home sections, Product, About, Contact |
| `illustrations/Workshop.astro` | 1200×700 SVG miniature workshop, day/night, stage-driven CSS | 861 lines; **reused on Home hero, Home story, Product hero, About hero** |
| `illustrations/MiniWorld.astro` | earlier HTML/CSS miniature world | **Unused** (no imports) — dead code |
| `illustrations/FacadeScene.astro` | earlier shopfront | **Unused** — dead code |
| `product/Capability.astro` | product chapter wrapper | Used by 8 chapters |
| `pricing/PricingTable.astro` | plan cards, monthly/annual switch, comparison table, allowances | Self-contained script, query-selects globally |
| `product/SystemMap.astro` | earlier platform map | **Unused** — dead code |

Dead-code note: `MiniWorld`, `FacadeScene` and `SystemMap` are not imported anywhere. They are
not built, so they cost nothing at runtime, but they confuse maintenance and the audit trail.

---

## 4. Homepage composition

Order (VERIFIED from `index.astro`): Hero → Fragmentation → ContextDemo → Workflows →
StoryStage → AiDemo → ImageCompare → PublishGate → EnquiryScene → Principles → ClosingCta.

### 4.1 Hero

- Above the stage: a **two-column head** — 13ch serif headline left, lede + two buttons + three
  facts in a rule-topped column on the right. This is a split hero above a full-width scene.
- Stage: `Workshop` in a bordered card with a plate ("01 · The workshop"), a five-button stage
  bar (`Context, Connect, Suggest, Publish, Enquiry`), a play/pause button and a caption.
- Script: `setInterval` 4200 ms, stops at scene 5, on manual selection, when the stage leaves
  the viewport (IntersectionObserver 0.25) and when the tab is hidden. Reduced motion jumps to
  scene 5.
- No JS: scene 1 is server-rendered; controls do nothing; caption 1 is visible.
- Weaknesses: the message sits *above* rather than *inside* the world; scene 1 is "Context",
  not "a business with scattered information", so the problem the story opens with is never
  shown; autoplay has no pause/play label change after navigation (script runs once).

### 4.2 Story chapter (`StoryStage`)

- Sticky panel beside five written movements; the panel's stage follows the last movement above
  52 % viewport height; clicking a movement also applies it.
- Adds `scroll` and `resize` listeners to `window` with no teardown.
- Uses the same room as the hero (night variant), so the story is told twice in one page.

### 4.3 Demonstrations

| Component | Interaction | Honesty |
|---|---|---|
| `Fragmentation` | static mini-scene + copy | labels it as illustration |
| `ContextDemo` | user reorganises scattered items into a record | honest local demo |
| `Workflows` | static |
| `AiDemo` | suggestion → accept/reject → draft | honest, but the "not published" state is asserted, not demonstrated end-to-end |
| `ImageCompare` | `input[type=range]` + pointer drag, clip-path divider | caption admits it is a sample; the "before" is a **deliberately degraded copy**, not a genuine pre-enhancement original |
| `PublishGate` | draft → publish interaction | honest local state |
| `EnquiryScene` | visitor → enquiry → lead | honest local state |
| `Principles`, `ClosingCta` | static |

---

## 5. Characters and illustration

- One SVG rig (`Actor.astro`), three roles (owner, team, visitor), differing by hair, shirt and
  build. 11 poses are **arm/shoulder variants**, not full-body performances; gaze and mood are
  eye/brow/mouth classes.
- Movement is CSS: breathing, blinking, a small gesture. There is no walk cycle, no reach-and-
  place, no turn, no head-lead or weight shift. Scene changes swap poses instantly with a
  transform transition on the slot, so a character can appear to slide between positions.
- The room's stage-5 visitor shift (`translate: -30px 0`) is the only positional change.
- Characters appear at three different framings (hero slot, section beside copy, cast card),
  which weakens the "they live in one world" reading.
- **The same room appears on Home (hero + story), Product and About.** This directly violates the
  locked decision that Home, Product and About must not share one staging.

---

## 6. Navigation behaviour

- Every internal link is a normal `<a href>`; each click is a **full document load**. This fails
  the locked navigation requirement.
- Mobile menu is `<details>`; the base script closes it on link click — but only the links
  present at first load.
- No prefetch, no page transitions, no view-transition names.
- Header active state is computed at build time per route and is correct today.

---

## 7. SEO configuration

| Item | State | Verdict |
|---|---|---|
| Unique titles/descriptions | Present per page | Good |
| Canonical | Only when `SITE_URL` is set | **Incomplete by default** |
| `og:url`, `og:image` absolute | Only when `SITE_URL` is set | **Incomplete by default** |
| Sitemap | Only when `SITE_URL` is set | **Absent by default** |
| `robots.txt` | `Allow: /` | Present; no sitemap reference |
| Heading hierarchy | One `h1` per page, ordered `h2`/`h3` | Good (spot-checked) |
| Structured data | None | Acceptable — nothing accurate to mark up yet |
| 404 | Branded, `noindex` | Good |
| Content in static HTML | All copy server-rendered | Good |

---

## 8. Performance evidence (measured this audit)

Production build, gzip level 9, no `SITE_URL`:

| Asset | Raw | Gzip |
|---|---:|---:|
| `dist/index.html` (all markup + inline SVG + inline CSS + inline scripts) | 195,043 B | **28,930 B** |
| `dist/about/index.html` | 89,962 B | 13,181 B |
| `dist/product/index.html` | 84,262 B | 14,717 B |
| `dist/_astro/index.*.css` | 38,487 B | 6,584 B |
| `dist/pricing/index.html` | 27,031 B | 5,250 B |
| `dist/contact/index.html` | 24,072 B | 6,533 B |
| **All HTML/CSS/JS in `dist/`** | 530,969 B | **92,005 B** |

There are **no external JS chunks** in `dist/_astro`: all scripts are small enough for Astro to
inline. There is **no Three.js chunk**. Fonts (Inter variable + Instrument Serif, latin/ext/
cyrillic/greek subsets) and two ~110 KB sample photographs make up the rest of the transfer.

**Historical vs current:** `docs/website/11` and `35` reported a 753 KB Three.js chunk at
191 KB gz and 13–14 KB initial weight. That chunk no longer exists. The current homepage is
heavier in HTML (28.9 KB gz) because the entire workshop SVG, its CSS and three scripts are
inlined.

**Not measured this audit:** Lighthouse/Core Web Vitals, real-device timing, font transfer on a
cold cache. These are Stage B obligations; no performance claim is made here.

---

## 9. Defects found (with severity)

| # | Defect | Severity | Root cause |
|---|---|---|---|
| D1 | Internal navigation causes full reloads | High (locked requirement) | No `ClientRouter` |
| D2 | Same workshop staged on Home, Product and About | High (locked requirement) | One illustration component reused as page identity |
| D3 | Hero is a split head above a scene, not an integrated composition | High (locked requirement) | Layout inherited from the previous pass |
| D4 | Scene 1 does not show "scattered information"; the problem is asserted, not seen | High (story requirement) | Five stages were derived from product states, not the storyboard |
| D5 | Characters are static pose swaps, not purposeful movement | Medium | Rig has no locomotion or object interaction |
| D6 | Image Studio "before" is a degraded copy of a generated sample, not a genuine photograph | Medium (truth) | No licensed photograph in the repository |
| D7 | Internal engineering language is public: "Draft content must never leak through a public endpoint", "Failures are reported honestly", "not a measured customer result"-style captions | Medium (brand/truth) | Product documentation reused as page copy |
| D8 | Unapproved commercial terms published: assisted onboarding ₹2,999, "you buy more explicitly — no silent overage charge" | Medium (commercial/legal) | Terms added outside the locked pricing table |
| D9 | Unverified company fact: "built by a small team" | Low–Medium | Copy drift |
| D10 | Canonical/sitemap/OG absolute URLs absent by default | Medium (SEO) | `SITE_URL` never set |
| D11 | Scripts assume a single document load (hero, story, pricing, compare, contact, header) | High once D1 is fixed | No lifecycle binding or cleanup |
| D12 | Unused `three` dependency (≈35 MB installed, no imports) | Low | Left over from the retired 3D scene |
| D13 | Dead components (`MiniWorld`, `FacadeScene`, `SystemMap`) | Low | Superseded without removal |
| D14 | `StoryStage` adds `window` listeners with no teardown | Low today, High with router | No cleanup |
| D15 | Logo asset is gradient/violet while the locked rule says flat `#2563EB` | High (brand, needs decision) | Owner-supplied asset predates the rule |
| D16 | Contact cannot reach anyone (no verified channel) | High (business) | No endpoint or address supplied |
| D17 | Section padding and per-section custom spacing still vary beyond the token | Low | Local paddings in every component |

---

## 10. What to preserve

- The **product truth and voice**: Business Context First, human review, explicit publish,
  "improve quality, not reality", click ≠ lead. The copy is unusually honest; keep that posture.
- The **editorial type pairing**: Instrument Serif display + Inter reading, italic cobalt
  emphasis, hairline rules, numbered eyebrows.
- The **paper-and-ink palette** including the warm workshop material language (wall/floor wood
  tones) — it is the most distinctive asset the site has.
- The **workshop SVG foundation** for Home and the Product map; the actor rig as the basis of the
  character family.
- The **real logo asset** (pending the §D15 decision), favicons, OG image.
- Native, accessible controls: `<button aria-pressed>`, `<input type=range>`, `<details>`,
  form validation with `aria-describedby` and a polite status region.
- The contact composer's honesty and the pricing table's encodings, once the copy is corrected.
- The existing 404, robots, per-page metadata structure.

## 11. What to redesign

- Hero composition and story (Home) — new integrated world, five scenes per the brief.
- About — new abstract/editorial identity with no characters or room.
- Product — keep the workshop map foundation, but replace paragraph-led chapters with real
  interface-style demonstrations, and remove the homepage story from it.
- Navigation — add the Astro router, lifecycle-safe scripts, and a lightweight transition.
- Image Studio — a genuine photograph, honest comparison labelling.
- Content — remove internal language, remove unapproved terms, tighten to one message per band.
- Spacing — one token-driven rhythm, remove per-section ad-hoc padding.

## 12. What to remove

- `three` dependency (no imports).
- Dead components `MiniWorld.astro`, `FacadeScene.astro`, `SystemMap.astro`.
- Public internal-engineering statements and the unapproved onboarding/overage terms (or get
  owner approval to keep them).
- The second full telling of the five-beat story on the homepage if it duplicates the hero
  (the hero becomes the story; a shorter "what changes" band replaces it).
- "Built by a small team" and similar unverifiable company facts.

## 13. Audit limitations

- No browser was driven during Stage A; visual judgements rely on source geometry and the
  screenshots already in `.qa/`, not a fresh capture.
- No Lighthouse, axe or screen-reader run was performed. No accessibility conformance is claimed.
- Historical documents `docs/website/29` and `36` reference a "reset in docs 37–41" that does not
  exist in the repository; those references are stale and must not be treated as instructions.
