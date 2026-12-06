# 10 — Acceptance and Traceability

**Status:** Stage A baseline. Every acceptance criterion must be **tested and evidenced** in Stage B;
"pending" is an honest status, "pass" requires a result.

---

## 1. Locked decisions → implementation → criterion → test → evidence

| # | Locked decision | Design implementation | Acceptance criterion | Test / method | Evidence (Stage B) |
|---|---|---|---|---|---|
| L1 | Hero = The Living Business, integrated miniature world, not a split hero | `05` §1, `04` §1 Concept A; type set in the scene's air; control rail integrated | No separate right-hand paragraph column above a detached illustration; type overlaps only empty architecture; one composition at 1440 | Visual inspection at 1440/1024; DOM check that the H1 is inside the hero scene region, not a sibling column | Screenshot + DOM note |
| L2 | Five meaningful scenes, autoplay, pause, replay, scene navigation | `04` §3–5; `07` §2–3 | Scene 1 shows scattered information; scene 4 shows suggest→review→draft without publishing; scene 5 ends on a composed frame; all five reachable | Drive each control; read captions; confirm no publish in scene 4 | Interaction log + screenshots |
| L3 | New homepage character staging; no universal reuse on Home/Product/About | `03` §6.2; Home room, Product plan, About convergence | About contains no room and no characters; Product does not replay the Home story | Source check (no `Workshop` import in About); visual check | Grep + screenshots |
| L4 | Product keeps its illustration foundation; strengthen real product demos | `05` §2; annotated plan + 8 demonstrations | Every capability has an interface-style demonstration; no paragraph-only chapter | Section audit; interact with each demo | Screenshots + interaction log |
| L5 | About uses a distinct abstract/editorial story | `05` §4; convergence composition | No people; no workshop; the idea is legible from the composition and 4 principles | Visual review; content audit | Screenshot |
| L6 | Image Studio: genuine business photograph, honest before/after | `05` §2; `03` §8 | Same original on both sides; slider operable by pointer and keyboard; honest label; operation named | Operate slider with mouse and arrows; inspect both `src` values | Screenshot + DOM |
| L7 | Visual-first, concise, one message per section, tighter spacing | `03` §4; `05` §0 | Every band has one headline + ≤ 2 sentences of support; `--section-y` used everywhere | Content scan; CSS check for stray paddings | Copy inventory |
| L8 | Client-side internal navigation, no unnecessary reloads | `06` | Home→Product→Pricing→About→Contact with no document reload; URL/title update; back/forward work | 14-case navigation test (`06` §6) | DevTools log + marker test |
| L9 | Retain Astro unless a material limitation is demonstrated | `08` §3 | Astro 6.4.8 still used; no framework migration | `package.json`; no React/Vue/Svelte | Diff |
| L10 | No customer-facing Theme System, no Contact Activity, no autonomous publish | Copy + demos | No Theme System in copy; no tracking; no demo publishes automatically | Content grep; demo review | Grep |
| L11 | Image Studio: improve quality, not reality; originals preserved | Demos + copy | Original labelled; variant separate; no generative replacement claim | Content + demo | Screenshot |
| L12 | Lead integrity: website enquiry = lead, outbound click ≠ lead | Home band 7, Product chapter 8 | The demo distinguishes the two; no fake lead counts | Interact with both paths | Interaction log |
| L13 | Human control: suggestion → review → draft; publish separate | Hero scene 4, AI demo, Publish demo | Accepting a suggestion never changes the published state | Interact; observe live/draft indicators | Interaction log |
| L14 | Logo: use the approved asset; locked colour rule | `03` §3.3 | Asset untouched; no recolour; correct variant on light surfaces | Inspect files; confirm no CSS filter | File hashes |
| L15 | No invented facts, customers, results, integrations | `09` | Every claim maps to a locked/verified source; unapproved terms removed | Claim audit against `09` | Audit table |

---

## 2. Brief acceptance criteria (§19) → tests

### Visual quality

| Criterion | Test | Pass condition |
|---|---|---|
| Hero no longer resembles a generic AI website | Blind read of the hero screenshot at 1440 and 390 | A viewer can name the business situation without reading the caption |
| The business story is understandable | Hide captions and ask "what happened?" | The five scenes read as one progression |
| Characters have purposeful, natural actions | Scene-by-scene review | Every action has a prop/target; no clipping; feet on the floor line |
| No visual collisions or misalignment | Screenshot review at 7 widths | No overlap of text and figures; no cut-off labels |
| Product and About have distinct identities | Compare screenshots | No shared staging; different visual metaphors |
| Product demonstrations are meaningful | Interact with each | Each demonstrates a real capability with an honest label |
| Content is concise | Copy scan | One message per band; no internal language |
| Spacing is consistent | Measure gaps | Token values only; no band > 5.5 rem padding |
| All pages coherent | Whole-site review | One palette, one type pairing, one rule language |

### Functional quality

| Criterion | Test |
|---|---|
| Every internal link works | Crawl all `href`s on the built preview; 200 for each |
| Client-side navigation avoids reloads | Marker test on 3 navigations |
| Back/forward work | Chain test + repeated pair |
| Direct URLs work | `GET` each route; hard refresh |
| Interactions work after repeated navigation | 14-case test (`06` §6) |
| Hero controls work | Play, pause, replay, each scene, keyboard |
| Pricing switch works | Monthly/annual, focus retention, live region |
| Image slider works | Pointer + keyboard + value text |
| Contact validation works | Empty, invalid email, short message, valid |
| No fake success states | Read every status string; contact says "prepared", never "sent" |
| No broken controls | Every button/link does something |
| No console errors | Console clean on each page and after navigation |

### SEO and accessibility

| Criterion | Test |
|---|---|
| Unique metadata per route | Inspect `<title>`/description/canonical in built HTML |
| Direct route access | Preview requests |
| Static output preserved | `dist/**/index.html` exists per route |
| Keyboard navigation | Tab through every page; no trap; skip link |
| Reduced motion | Emulate; hero static, no timers |
| Responsive layouts | 360, 390, 768, 1024, 1280, 1440, 1920 |
| Accessibility defects documented and repaired | Keyboard, focus, contrast, names/roles, zoom; report honestly |

### Performance

| Target | Measurement | Reporting |
|---|---|---|
| LCP ≤ 2.0 s | Lighthouse mobile ×3, median | Environment + runs stated |
| CLS ≤ 0.02 | Lighthouse + observed | State if not met |
| INP ≤ 200 ms | Lighthouse lab proxy | Field data unavailable — say so |
| Initial JS ≤ 60 KB gz | Build measurement | Per-page initial script bytes |
| 3D chunk ≤ 220 KB gz | N/A | "No 3D shipped" is the evidence |

---

## 3. Content acceptance

1. No phrase from `09` §2 remains in `dist/**/*.html` (grep list).
2. No unapproved commercial term from `09` §1.3 remains.
3. Every demonstration carries an "example"/"sample" label in customer language.
4. No invented customer, metric, award, certification, partner, address or email.
5. Every price equals the locked table.
6. Allowances are labelled indicative, or owner-approved as final.
7. Contact never claims a message was sent.

---

## 4. Traceability of the required Stage A deliverables

| Deliverable | File | Present |
|---|---|---|
| Research | `01_RESEARCH_AND_REFERENCES.md` | Yes |
| Current audit | `02_CURRENT_WEBSITE_AUDIT.md` | Yes |
| Visual direction | `03_VISUAL_DIRECTION.md` | Yes |
| Hero storyboard | `04_LIVING_BUSINESS_STORYBOARD.md` + `assets/storyboard.svg` | Yes |
| Page specifications | `05_PAGE_DESIGN_SPECIFICATION.md` | Yes |
| Navigation | `06_NAVIGATION_AND_TRANSITIONS.md` | Yes |
| Motion | `07_MOTION_AND_INTERACTION_SPECIFICATION.md` | Yes |
| Technical/performance | `08_TECHNICAL_AND_PERFORMANCE_PLAN.md` | Yes |
| Content truth | `09_CONTENT_AND_PRODUCT_TRUTH_AUDIT.md` | Yes |
| Acceptance/traceability | `10_ACCEPTANCE_AND_TRACEABILITY.md` | This file |
| Owner summary | `11_OWNER_APPROVAL_SUMMARY.md` | Yes |

---

## 5. Production package acceptance (Stage B, after implementation)

- `npm run check` → 0 errors.
- `npm run build` → exit 0, 6 pages.
- Preview serves every route and asset with 200 (404 for unknown).
- Canonical/sitemap present **only** with an approved `SITE_URL`, and then verified.
- Hosting ZIP contains `dist/` output + deployment README; no `node_modules`, `.git`, `.qa`,
  caches, source maps or secrets.
- ZIP tested on a plain static server (routes + assets + 404).
- No deployment is claimed; no push is performed.
