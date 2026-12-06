# 00 — Repository & Environment Audit

**Status:** VERIFIED (what was inspected) / BLOCKED (owner inputs listed at the end)
**Date:** 5 December 2026
**Project folder:** `D:\Naveen\Sparovia_Page`

## 1. Starting condition

| Item | Finding |
|---|---|
| Website folder | Empty at start except `.cloud-attachments/`, `.freebuff/` and `docs/Sparovia/` |
| Existing application code | None in this folder |
| Git | Not a Git repository (`fatal: not a git repository`). No commit, branch or history operation was possible or attempted. |
| Parent folder | Contains `Sparovia_V1` (the completed product repository), other unrelated folders, and `Sparovia_Website.zip` (the website starter pack) |
| Product files modified | None. Nothing outside `D:\Naveen\Sparovia_Page` was written. |

The website is an independent project. It does not import, build, start or modify the
Sparovia product application, its .NET backend, PostgreSQL schema or Admin Panel.

## 2. Source documentation reviewed

Read from `docs/Sparovia/`:

- `PRD.md` (draft for product-owner review; product direction, V1 areas, principles, exclusions)
- `DESIGN.md` (approved platform UI design authority — brand context only for marketing)
- `SPAROVIA_MASTER_PRODUCT_BLUEPRINT.md`, `RULES.md`, `ARCHITECTURE.md`, `MEMORY.md` (available; used for scope and truth guardrails)

Read from the starter pack `Sparovia_Website.zip`, extracted for reference to
`.starter_ref/` (git-ignored, not shipped as site source):

- `README_FIRST.md`, `knowledge.md`, `DECISIONS.md`, `LOCK_STATUS.md`
- `docs/01_PRODUCT_KNOWLEDGE.md` … `docs/08_PRICING_AND_BILLING.md`
- `agents/*`, `skills/*`, `prompts/PRODUCTION_IMPLEMENTATION_MASTER_PROMPT.md`

No canonical document was replaced. The starter pack's reference copies of the seven
product documents were not modified.

## 3. Document conflicts and how they were resolved

| Conflict | Resolution |
|---|---|
| Master prompt names Astro 7.x; the environment runs Node 22.23.2 while Astro 7.4.14 declares `node >=22.23.4` | Verified compatibility before installing. Astro **6.4.8** declares `node >=22.12.0` and was installed. No Node upgrade or global change was made. |
| `DESIGN.md` v2 lists a restrained purple secondary `#7950B8`; the owner-updated locked theme (attached reference) removes violet and reserves magenta `#C206C9` for AI/special signals | Followed the newer owner reference: cobalt `#315FEA` is the primary ink, magenta appears only on AI-specific signals, and no violet is used. |
| Starter `docs/04` proposes "secondary pages only when unique content justifies them"; the master prompt requires five pages | Built all five approved pages (Home, Product, Pricing, About, Contact) without placeholder content. |
| Starter says the first run is read-only until approval; the master prompt explicitly authorises end-to-end autonomous implementation | The master prompt is the latest explicit instruction. Implementation proceeded; owner-only launch gates remain blocked (section 6). |

## 4. Environment inventory

| Tool | Version / result |
|---|---|
| OS | Windows (Git Bash terminal) |
| Node.js | v22.23.2 |
| npm | 10.9.8 |
| Astro | 6.4.8 (installed) |
| Three.js | 0.187.0 (installed, lazy-loaded) |
| TypeScript | 5.9.3 |
| `@astrojs/check` | 0.9.12 |
| `@astrojs/sitemap` | 3.7.7 (activates only when `SITE_URL` is set) |
| Fonts | `@fontsource-variable/inter` 5.3.0, `@fontsource/instrument-serif` 5.3.0 (self-hosted, OFL) |
| Browser preview | Freebuff Local browser (Chromium), 1440×1000 and 390×844 used |
| Screenshot capture | `preview_screenshot`; full-page capture succeeded on shorter pages (pricing, about) and failed on the 10,000px+ homepage |

## 5. Technology decision

**Chosen:** Astro 6.4.8 static output + TypeScript + vanilla Three.js + CSS/SVG.

**Rejected:**
- GSAP — not justified. Scroll-linked storytelling is achieved with native scroll,
  a sticky stage, CSS transitions and one small observer; this keeps initial JS at
  5.7 KB gzipped.
- React, Tailwind, a backend, a database, a CMS, analytics — no requirement, no authorization.

## 6. Launch gates that remain owner decisions (not guessed)

1. **Canonical domain** — `SITE_URL` is unset, so canonical tags and sitemap generation
   are disabled. No domain was invented.
2. **Production enquiry destination** — no email address, API route or contact endpoint
   exists. The contact page composes and copies/downloads a message and states plainly
   that nothing is sent.
3. **Legal identity and policies** — privacy, terms, refund and cancellation pages are
   not published; the footer says so rather than inventing links.
4. **Checkout / payments** — explicitly out of scope; no payment integration.
5. **Hosting/deployment** — nothing was deployed.

## 7. Boundaries preserved

- No product source file touched.
- No Git initialisation, commit, push, reset or clean.
- No package installed outside this website project.
- No external account, paid service, domain or DNS change.
- `.starter_ref/` is reference material only and is excluded from version control.
