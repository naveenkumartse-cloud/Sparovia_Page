# 06 — Navigation and Page Transitions

**Status:** PROPOSED for owner approval.
**Locked requirement:** internal navigation between Home, Product, Pricing, About and Contact must
not perform unnecessary full-page reloads.

---

## 1. Approach

Use Astro's supported client router, not a custom SPA.

```astro
---
// src/layouts/BaseLayout.astro
import { ClientRouter } from 'astro:transitions';
---
<head>
  …
  <ClientRouter />
</head>
```

- Astro **6.4.8** is installed; `ClientRouter` is the supported API (the Astro 5+ name; the Astro 4
  `ViewTransitions` import no longer exists).
- `output: 'static'` is unchanged. Every route remains its own HTML document, is crawlable, and
  works on a static host with direct access and refresh.
- Prefetch is enabled by default by the router (`prefetchAll: true`). Keep it: five static pages,
  all cheap, and prefetching removes perceived latency on hover/focus.
- The page transition is a **160 ms cross-fade** with no transform on the page container. The
  header and footer are persistent elements (same markup, same position) and should not flicker.
- `transition:animate="none"` on the header/footer is acceptable to prevent their re-animation.
- `data-astro-reload` is applied deliberately to: the contact `.txt` download link (a file, not a
  route) and any future external redirect. Nothing else.
- No page-specific `transition:name` morphs in this redesign: the transition is polish, not
  storytelling.

### What is explicitly not done

- No history API interception, no custom link interception, no route matching in a client script.
- No single-page application shell; `.astro` pages stay the source of truth.
- No animation longer than 200 ms on navigation; no loading overlay; no scroll restoration hacks.

---

## 2. Lifecycle contract (the critical part)

With soft navigation, the document `<head>` is not re-executed and module scripts do not
necessarily re-run. The current site assumes one load for:

- the global reveal observer and the header scroll state (`BaseLayout`);
- the hero scene timer and stage buttons (`Hero`);
- the story chapter's scroll measurement (`StoryStage`);
- the billing switch (`PricingTable`);
- the before/after slider (`ImageCompare`);
- the contact composer (`contact.astro`);
- the mobile menu close handler (`BaseLayout`).

All of them must move to an explicit, idempotent lifecycle.

### 2.1 Init contract

```
document.addEventListener('astro:page-load', () => initPage());
```

`initPage()`:

1. Removes any previous global listeners via the teardown registry (§2.2).
2. Queries elements **within the current document** (they are new nodes after a swap).
3. Initialises only modules whose root element exists (`[data-story-world]`, `[data-story-stage]`,
   `[data-pricing]`, `[data-compare]`, `[data-contact-form]`, `[data-header]`).
4. Marks each initialised root with a per-page token (e.g. `root.dataset.bound = '1'`) so a
   duplicate `astro:page-load` cannot bind twice.
5. Never stores DOM references in module scope across navigations.

### 2.2 Teardown contract

```
document.addEventListener('astro:before-swap', () => teardownPage());
```

`teardownPage()` must:

| Resource | Action |
|---|---|
| Hero interval / timeouts | `clearInterval` / `clearTimeout`; timer stored on the root, not module scope |
| IntersectionObservers (hero, reveal) | `disconnect()` |
| Scroll and resize listeners (header, story) | remove with the stored handler reference |
| `visibilitychange` listener | remove |
| Pointer listeners on the comparison frame | remove |
| Contact form listeners | remove with the form (nodes are discarded, but the handler references must not leak) |
| Reveal observer | disconnect; the new page creates its own |
| `data-reveal` fallback timers | clear |

A small shared module, e.g. `src/scripts/lifecycle.ts`, can expose `onPageLoad(fn)` and a
`registerCleanup(fn)` stack so each component does not reimplement this. It is a utility, not a
framework, and adds < 1 KB gz.

### 2.3 Script migration table

| Current location | Current assumption | New behaviour |
|---|---|---|
| `BaseLayout` inline script | runs once | reveal + header scroll + mobile-menu close inside `initPage`; observers disconnected on teardown |
| `BaseLayout` inline `<head>` `js` class + reveal safety net | runs once | keep the `js` class bootstrap as inline `is:inline` (idempotent class add); safety net becomes part of `initPage` with a cleared timeout |
| `Hero.astro` script | runs once, module-scope globals | scoped init from `initPage`, timer on root, IO disconnect, button listeners on current nodes |
| `StoryStage.astro` script | runs once, `window` scroll listener | scoped init, requestAnimationFrame-throttled measure, listener removed on teardown, DOM refs re-queried |
| `PricingTable.astro` script | `document.querySelector` at module scope | scoped to `[data-pricing]` in the current document; listener on the root's buttons only |
| `ImageCompare.astro` script | first `[data-compare]` only | scoped init per comparison root (supports more than one on a page); pointer handlers on the frame |
| `contact.astro` script | module-scope nodes | scoped init; `URLSearchParams` read at page load so `?plan=` works on soft navigation too |
| `Header.astro` active state | built at build time | update from `Astro.url` is impossible client-side without JS; on `astro:page-load`, set or remove `aria-current` from the new header markup. **Note:** the header itself is re-rendered per page by Astro, so the *server* output is already correct; a client pass is only needed if the header is shared across the transition. Verify both. |

### 2.4 Known traps to fix

1. **Duplicate handlers** — `astro:page-load` fires on first load *and* after every navigation.
   Guard with a root token.
2. **Stale closures** — never keep a queried element in module scope.
3. **Timer after navigation** — a cleared hero interval must also reset the play button label;
   otherwise the next page shows "Pause" on a stopped story.
4. **Scroll position** — the router restores scroll on back/forward. The story chapter must measure
   on `astro:page-load` *after* restoration (use a `requestAnimationFrame`), not on module import.
5. **Anchor links** — same-page `#` links (Product jump nav, hero "Watch the story") must scroll
   natively, not trigger a router fetch. The router ignores same-document fragment links; verify.
6. **Focus** — after a soft navigation, focus the `<h1>` (or `main`) with `tabindex="-1"` and
   announce the page change, so keyboard and screen-reader users are not left at the old position.
   Provide a visually hidden "Page loaded: Product" status, or move focus to `main` silently.

---

## 3. URL, history and direct access

| Behaviour | Requirement | Verification |
|---|---|---|
| URL update | Each route keeps its own path (`/product/`) | Compare `location.pathname` before/after, and the address bar |
| Back / forward | Restores the previous document and scroll position | Browser back and forward across the 5 routes and a repeated pair |
| Direct URL | Works on a static host | `GET /product/` on the built preview, hard refresh |
| Refresh | Produces the same page | Hard refresh on each route |
| 404 | Unknown path shows the branded 404 with status 404 | `GET /does-not-exist` on the preview server |
| Trailing slash | Consistent internal links; Astro's static output uses directory index | Crawl every internal `href` and assert 200 |
| External links | Normal navigation, no interception issue | Any external link (none on the site today) |
| Downloads | Contact `.txt` uses a Blob URL + `download` | Click and confirm no route change |
| Images/assets | Root-absolute paths; no relative path breakage after soft navigation | Asset 200s on each route |

---

## 4. SEO preservation

- Every route remains statically generated with its own `<title>`, `<meta description>`,
  canonical and Open Graph tags. The router swaps the whole document head correctly; verify that
  `<title>` changes after a soft navigation (Astro updates it).
- `site` must be configured from an owner-approved `SITE_URL` for canonical/OG/sitemap. Until the
  domain is approved, the build omits canonical and sitemap — that is a known limitation, not a
  success.
- `@astrojs/sitemap` remains conditional on `SITE_URL`; when enabled, each route appears once.
- `robots.txt` stays `Allow: /`; add a `Sitemap:` line only when the sitemap exists.
- No route is `noindex` except `/404`.
- Structured data: none until an accurate, owner-verified organisation record exists. A `WebSite`
  schema without a domain is not added.
- The client router does not change crawlability: crawlers receive the server HTML.

---

## 5. Fallback

- Browsers without the View Transitions API: the router's `fallback="animate"` default still swaps
  content and applies a fallback animation. Verify in a browser with the API disabled, or accept
  the documented fallback.
- JavaScript disabled: every link is a normal anchor and every page is a full document. Nothing on
  the site may depend on the router.
- Reduced motion: the router's transitions are automatically disabled by Astro; the site's own
  motion also respects the media query.
- If the router script fails: links still work as normal anchors. No link is rendered as a
  `javascript:` handler or a button.

---

## 6. Verification plan (must be executed in Stage B and reported)

1. Home → Product.
2. Product → Pricing.
3. Pricing → About.
4. About → Contact.
5. Contact → Home.
6. Browser back through the same chain.
7. Browser forward through the same chain.
8. Direct access to each of the six routes.
9. Hard refresh on each route.
10. Navigate immediately after interacting with the hero (pause, scene 4, replay).
11. Navigate after moving the Image Studio slider.
12. Navigate after switching pricing to Annual.
13. Navigate after submitting an invalid contact form, then return and submit a valid one.
14. Repeated navigation Home → Product → Home → Product × 3; assert one set of handlers and one
    timer (instrument with a counter in the init function during QA, then remove).

**How "no full reload" is proven:** in DevTools, enable "Preserve log", clear the console, and
watch for a document-level navigation. A soft navigation does not add a new document request for
the target HTML (though the router fetches it) and does not reset `performance.navigation`. A
reliable check: set `window.__marker = 1` in the console before clicking; after navigation, if
`__marker` is still `1`, the document was not destroyed. Record the result for at least three
navigations.

Also verify: `<title>` updates, focus lands in the new page, the mobile menu closes, the hero
restarts cleanly, no duplicate intervals (scene advances once per 4–6 s), and no console errors.

---

## 7. Intentional exceptions

- The contact `.txt` download is a file, not a route: `data-astro-reload` and normal download.
- No other exception is planned. If a future route needs a full reload (e.g. a payment provider
  redirect), it will be documented here before implementation.
