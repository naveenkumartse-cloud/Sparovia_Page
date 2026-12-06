# 07 — Website Architecture

**Status:** IMPLEMENTED
**Stack:** Astro 6.4.8 static output · TypeScript 5.9.3 · Three.js 0.187.0 (lazy)
**Dependencies:** 4 runtime, 2 dev (see `package.json`)

## 1. Why this stack

- Astro ships zero framework runtime and renders semantic HTML — appropriate for a
  content-led marketing site with isolated interactivity.
- Astro 7.4.14 requires Node ≥ 22.23.4; the host has 22.23.2. Astro 6.4.8 supports
  Node ≥ 22.12.0 and was verified before installation.
- Three.js is required for the approved 3D storyboard; it is dynamically imported only
  when the stage approaches the viewport, and only if reduced motion is off and the
  viewport is wider than 860px.
- GSAP was rejected: native scroll, a sticky stage and CSS transitions cover the motion
  requirements with 5.7 KB of initial JS instead of a ~50 KB animation runtime.

## 2. Directory structure

```
/
├─ astro.config.mjs          static output, optional sitemap via SITE_URL
├─ tsconfig.json             Astro strict
├─ public/                   favicon, robots.txt, og.jpg
├─ src/
│  ├─ layouts/BaseLayout.astro
│  ├─ pages/                 index, product, pricing, about, contact, 404
│  ├─ components/
│  │  ├─ layout/             Header, Footer
│  │  ├─ ui/                 Logo, Character
│  │  ├─ home/               11 narrative sections
│  │  ├─ product/            Capability
│  │  ├─ pricing/            PricingTable
│  │  └─ illustrations/      FacadeScene
│  └─ styles/global.css      tokens, type, primitives, a11y, reveal
├─ docs/website/             this documentation set
├─ docs/Sparovia/            canonical product documents (read-only, untouched)
└─ .qa/                      captured verification screenshots
```

## 3. Rendering model

- Static generation; no server runtime, no API routes, no database.
- All interactivity is progressive enhancement: content is present in HTML, buttons and
  demos are wired by small inline/page scripts.
- Without JavaScript, all content and disclosures remain readable; demos show their
  initial explanatory state and the contact page explains the limitation via `<noscript>`.

## 4. Component boundaries

| Boundary | Rule |
|---|---|
| Layout | Owns metadata, header, footer and the only global script |
| Narrative sections | Self-contained markup, scoped CSS, optional script |
| Characters | Presentation only; positioning belongs to the parent wrapper |
| Demos | Own their state machine and `aria-live` messaging; never call a network |
| 3D | One module, one canvas, isolated import of `three`; static poster is default DOM |

## 5. Interactive state machines

### Business Context (`ContextDemo`)
`scattered` ↔ `approved` via one button; `aria-pressed` mirrors state; the structured
pane is `aria-hidden` until revealed; status text is `role="status"`.

### AI content (`AiDemo`)
`idle → suggested → accepted → published`, with `rejected → idle`.
Publishing is disabled until `accepted`; accepting never publishes. Status is announced
through `role="status"`. Reset is by reload; no data leaves the page.

### Enquiries (`EnquiryScene`)
`empty → one illustrative lead → reset`; count text, live region and empty state update.
Outbound clicks are explicitly described as not creating leads.

### Pricing (`PricingTable`)
`monthly ⇄ annual`; all three amounts, period labels and billing notes update together;
buttons expose `aria-pressed`.

### Contact composer
Client-side validation (name, email format, message length) with `aria-invalid` and
error text; on success builds a plain-text message, copy button, downloadable `.txt`
blob and an explicit "not sent" statement. No endpoint, no storage.

## 6. 3D integration

- Section is `420vh` tall on desktop; an inner `100svh` sticky panel hosts the canvas and
  copy list. Mobile and reduced motion collapse the section and show the static poster.
- Progress = section scroll offset ÷ (section height − viewport). Five stages map to
  quarters of progress; the active step and live caption update.
- Geometry is procedural: seven card planes, an icosahedron core with wireframe, five
  octahedron nodes, connector lines, a review gate ring and bar. No models downloaded.
- Renderer: `antialias: true`, `powerPreference: low-power`, DPR capped at 1.75; rendering
  pauses when the section is outside a 200px viewport margin.
- Failure is non-fatal: `catch` keeps the poster and logs a warning.
- The scene is started by proximity on scroll as well as by an observer, because observer
  delivery can be throttled in some environments.

## 7. SEO and metadata

- Unique `<title>` and description per page; OG/Twitter tags; `og.jpg`.
- One `<h1>` per page; section `h2`s; card/feature `h3`s.
- Canonical URL and sitemap are emitted only when `SITE_URL` is supplied, so no domain is
  invented. `robots.txt` is permissive and notes the pending canonical domain.

## 8. Security and privacy

- No secrets, API keys, analytics, cookies, localStorage or third-party embeds.
- No user input is transmitted; the contact message stays in the browser.
- No `innerHTML`/`set:html` with user content; all output is static markup or
  `textContent` updates.
- No cross-origin requests at runtime beyond self-hosted assets.

## 9. Performance budgets (targets)

| Metric | Target | Design decision |
|---|---|---|
| Initial JS | ≤ 60 KB gz | 5.7 KB gz measured |
| 3D chunk | ≤ 220 KB gz | 191.2 KB gz measured |
| LCP | ≤ 2.0 s | Local measurement unavailable (see `11`) |
| CLS | ≤ 0.02 | No layout-shifting ads/embeds; intrinsic SVG and aspect-ratio frames |
| INP | ≤ 200 ms | Small event handlers, local state only |

## 10. Deployment assumptions

Static `dist/` output on any static host. Required configuration for a production launch:
canonical domain (`SITE_URL`), a real enquiry destination, legal pages, and an approved
hosting/analytics decision. None were provisioned.
