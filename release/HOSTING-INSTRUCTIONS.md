# Sparovia Website — Hosting Instructions

**Package:** `release/Sparovia-Website-Hosting.zip`
**Package size:** 1,246,671 bytes (≈ 1.19 MB)
**Packaged:** 6 December 2026, 02:05 (local)
**Source build:** `dist/` from the current working tree (`npm run build`, 6 pages)
**Contains 42 entries** — the contents of the production build at the ZIP root.

---

## 1. What this package is

A complete **static** website. There is no server-side code, no database, no build step
and no runtime dependency. Any static host will serve it: Cloudflare Pages, Netlify,
Vercel (static), GitHub Pages, S3 + CloudFront, nginx, Apache, or a plain file server.

This is **not** the Sparovia product application, and the package does not include the
source project, `node_modules`, documentation or source maps.

## 2. Build and preview (from the source project)

```bash
npm install
npm run check                    # astro check — types/diagnostics
npm run build                    # writes dist/
npm run preview -- --host 127.0.0.1 --port 4324
```

Requirements: Node.js ≥ 22.12.0 (this project uses Astro 6.4.8).

To package again after changes:

```bash
npm run build
python .qa/make_zip.py           # rewrites release/Sparovia-Website-Hosting.zip
```

If you change the Image Studio sample photographs, regenerate both frames together so the
comparison stays a degradation of the same source:

```bash
python .qa/prepare_image_studio.py
```

## 3. ZIP contents

```
index.html                 Home
product/index.html         Product (Business Context → workflows → boundaries)
pricing/index.html         Plans, comparison, allowances, FAQ
about/index.html           Company and product philosophy
contact/index.html         Contact composer (validates and prepares a message only)
404.html                   Branded not-found page
robots.txt                 Allow all
favicon-32.png             Browser icon
icon-192.png               Android icon
icon-512.png               Large app icon
apple-touch-icon.png       iOS home-screen icon
og.jpg                     1200×630 social image
brand/                     Official logo lockups (WebP, original untouched)
media/                     Image Studio sample pair (original + degraded copy)
_astro/                    CSS, the home-page module, the lazy Three.js chunk, fonts
```

No nested `dist/` folder: upload the **contents** of the ZIP, not the ZIP as a folder.

## 4. How to deploy

**Any static host (recommended procedure):**

1. Create a new static site / bucket.
2. Upload the ZIP, or extract it and upload the extracted contents, so that
   `index.html` sits at the web root.
3. Publish. No build command, no output directory, no environment variables are needed
   for the site to work.

**Cloudflare Pages:** direct upload of the ZIP contents; framework preset "None".
**Netlify:** drag and drop the extracted folder; no build command.
**Vercel:** import as a static project with an empty build command; output `.`.
**GitHub Pages:** push the extracted contents to the publishing branch/root. Add an
empty `.nojekyll` file at the root if your provider strips `_astro/`.
**Apache/nginx:** serve the directory; make sure `index.html` is a directory index and
that `_astro/` and `media/` are not blocked.

## 5. Routing and fallback

The site uses clean directory URLs (`/product/`, `/pricing/`…), each backed by a real
`index.html`. **No SPA rewrite is required or wanted** — a catch-all rewrite to
`index.html` would hide the branded 404 page.

Configure the 404 document if your host supports it:

- **Netlify:** `404.html` at the root is picked up automatically.
- **GitHub Pages:** `404.html` at the root is used automatically.
- **Cloudflare Pages:** `404.html` at the root is used automatically.
- **Apache:** `ErrorDocument 404 /404.html`
- **nginx:** `error_page 404 /404.html;`

## 6. Domain and canonical URLs

Canonical links, Open Graph URLs and `sitemap.xml` are generated **only when a real
domain is supplied at build time**:

```bash
SITE_URL=https://www.your-domain.example npm run build
python .qa/make_zip.py
```

Without `SITE_URL` the pages still work, but they have no `<link rel="canonical">`, no
`sitemap.xml` and no `og:url`. This is deliberate: the project must not publish a domain
that has not been approved. Provide the final domain and rebuild before launch, or set a
301 from your preferred hostname at the host level.

DNS: point the apex/`www` records at the host as its dashboard instructs, enable HTTPS,
and choose one canonical hostname (with or without `www`) and redirect the other.

## 7. Known limitations

1. **No enquiry backend.** The contact page validates input and prepares a message for
   the visitor to copy or download. It never sends or stores anything. A real address or
   endpoint is an owner decision.
2. **No payments.** Prices are content only. There is no checkout.
3. **No analytics, cookies or third-party scripts.** Nothing is collected.
4. **No legal pages** (privacy, terms) are present or linked.
5. **3D scene:** Three.js is loaded lazily on scroll, never at first paint. Without
   WebGL or with reduced motion enabled, a static SVG composition is shown. The scene is
   decorative; every stage is described in text. The WebGL scene itself could not be
   rendered in the QA environment (no WebGL context) and should be checked once on a
   GPU-capable machine before launch.
6. **Image Studio photographs** are generated samples used to illustrate quality work.
   The "before" frame is a deliberately degraded copy of the same sample; the UI says so.
7. **Proposed allowances** in the pricing table are labelled *Proposed* and are owner
   content, not enforced limits.
8. **No canonical/sitemap** in this ZIP (see §6).

## 8. Verification performed on this package

| Check | Result |
|---|---|
| ZIP exists and is non-empty | Yes — 1,246,671 bytes, 42 entries |
| ZIP integrity (`testzip`) | Pass (no bad entries) |
| Required entries present | `index.html`, `product/`, `pricing/`, `about/`, `contact/`, `404.html`, `robots.txt` |
| Production HTML and assets inside | Yes — 6 HTML pages, hashed `_astro/` CSS/JS, fonts, logo, icons, OG image, media pair |
| Served from the extracted ZIP on a plain static server | `/`, `/product/`, `/pricing/`, `/about/`, `/contact/`, `/404.html`, `robots.txt`, logo and the Image Studio photograph all return 200 |
| Development files required at runtime | None |
| Nested `dist/` folder in ZIP | None |
| Deployment performed | **No** — packaging only |
