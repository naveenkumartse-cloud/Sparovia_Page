# Sparovia — Official Website

The public marketing website for **Sparovia — Business Experience Platform**.
Built with Astro 6.4.8, TypeScript and vanilla Three.js. Static output, no backend.

## Run locally

```bash
npm install
npm run dev            # http://localhost:4321
```

Production build and preview:

```bash
npm run check          # astro check (types)
npm run build          # static output in dist/
npm run preview -- --host 127.0.0.1 --port 4324
```

Requires Node.js >= 22.12.0. Astro 7 was not used because it requires Node >= 22.23.4
and this machine has 22.23.2 (see `docs/website/00_REPOSITORY_AUDIT.md`).

## Pages

`/` · `/product` · `/pricing` · `/about` · `/contact` · `/404`

## What is real and what is illustrative

- All visible interactions are real front-end behaviour, local to the page. Nothing is sent
  anywhere; there is no backend, database, AI service or analytics.
- Business Context, the AI suggestion, the image comparison, the lead record and the
  character family are labelled illustrations — not live product output or customers.
- Prices are owner-approved content. Allowances are marked **Proposed**. There is no
  checkout and no payment collection.
- The contact page composes a message locally because no production enquiry endpoint exists.
- Canonical URL and sitemap activate only when `SITE_URL` is set at build time:
  `SITE_URL=https://approved-domain.example npm run build`.

## Documentation

Requirements traceability, design system, character system, 3D specification, product-truth
audit, QA, performance, accessibility and the final report live in `docs/website/`.
Canonical product documents remain under `docs/Sparovia/` and were not modified.

## Deployment readiness

The build is production-ready **as a static site**; launching publicly still requires owner
approval for the domain, legal pages, enquiry destination and hosting. No deployment was
performed.
