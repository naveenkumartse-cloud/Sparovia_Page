# 09 — Content and Product Truth Audit

**Status:** Stage A finding. **No copy has been changed yet.**
**Authority:** Master Product Blueprint (product truth), the locked pricing table and redesign
decisions, and the repository as evidence of what is currently published.
**Method:** every public claim in `src/` was read and matched to an approved source. Phrases were
also searched to find internal language that leaked into public copy.

Labels: **LOCKED** (approved), **VERIFIED** (confirmed in the product documents / repository),
**PROPOSED** (awaiting a decision), **ILLUSTRATIVE** (a labelled demo), **UNSUPPORTED** (must be
removed or approved), **INTERNAL** (engineering/planning language that must not be public).

---

## 1. Claim inventory

### 1.1 Product identity and philosophy

| Public claim (current) | Source | Status | Action |
|---|---|---|---|
| "Business Experience Platform" | Blueprint §2 | LOCKED | Keep |
| "Business Context First"; one approved record reused across website, content, media, enquiries | Blueprint §3.1, §4.5 | LOCKED | Keep |
| "Built for small businesses" | Brief §1 audience | LOCKED | Keep |
| "AI is a capability, suggestions are reviewed, draft and publish are separate" | Blueprint §3.3, §3.5 | LOCKED | Keep |
| "Sparovia is not an unrestricted builder / not a generic AI generator / not just a CMS / not autonomous" | Blueprint §3.2, §9 | LOCKED | Keep, in customer language |
| "Improve quality, not reality"; seven approved operations | Blueprint §7 | LOCKED | Keep; do not add an eighth |

### 1.2 Capability descriptions (Product page)

| Claim | Status | Note |
|---|---|---|
| Business Context fields (identity, category, contact, service areas, services, customers, description, differentiators, approved claims) | VERIFIED in product documents | Keep as capability, not as "already live for customers" |
| Website Project and Landing Page Project | LOCKED product areas | Keep |
| "One website project and one custom-domain connection per subscription" | LOCKED commercial | Keep |
| Visual Builder + governed Component Library; no arbitrary HTML/CSS | LOCKED boundary | Keep |
| CMS exposes only supported sections; draft content not public | LOCKED | Keep, but rewrite the sentence — the current wording is engineering language |
| Image Studio preserves originals, variants separate, approval separate from publishing | LOCKED doctrine | Keep |
| Six contextual AI actions (Improve Wording, Make More Professional, Make Shorter, Make Clearer, Improve Service Description, Custom Instruction) | LOCKED in the V1 scope | Keep |
| Publishing is explicit; no automatic publish path | LOCKED | Keep |
| Website form submissions become leads; outbound WhatsApp/social clicks are not leads | LOCKED | Keep |
| Command Center shows real state and next actions | LOCKED area | Keep as product shape; do not claim live metrics |
| Inbound WhatsApp "where configured and securely verified" | LOCKED, implementation unverified | Keep the qualifier; do not imply it is available by default |
| "Eight chapters", "the platform in one place" | Marketing structure, not product fact | Fine |

**Implementation-status caution:** the blueprint says approved areas are **not proof of full
implementation**. No page may say or imply "Sparovia is live and you can use all of this today".
The current site avoids outright claims but describes some capabilities in the present tense. In
Stage B, capability descriptions are framed as what the platform does for a client, with the
demonstration explicitly an example. No "sign up", no "log in", no "start free".

### 1.3 Commercial terms

| Claim | Source | Status | Action |
|---|---:|---|---|
| Essential ₹799 / ₹7,990 | Locked table | LOCKED | Keep |
| Growth ₹1,499 / ₹14,990 | Locked table | LOCKED | Keep; Recommended |
| Business Plus ₹2,499 / ₹24,990 | Locked table | LOCKED | Keep |
| Annual = two months free | Locked | LOCKED | Keep |
| INR, GST additional where applicable | Locked | LOCKED | Keep |
| Hosting included | Locked | LOCKED | Keep |
| One website project, one custom-domain connection | Locked | LOCKED | Keep |
| Domain registration/renewal paid separately | Locked | LOCKED | Keep |
| No per-lead charge | Locked | LOCKED | Keep |
| No free plan | Locked | LOCKED | Keep |
| Storage 2/5/10 GB | Proposed allowance | **PROPOSED** | Keep only with customer-facing "indicative, confirmed when you start" wording |
| AI suggestions 10/40/100 per month | Proposed | **PROPOSED** | Same |
| Image operations 5/20/50 per month | Proposed | **PROPOSED** | Same |
| **Assisted onboarding "proposed at ₹2,999 one-time"** | Not in the locked table | **UNSUPPORTED** | **Remove** or obtain explicit owner approval |
| **"If you need more, you buy more explicitly — no silent overage charge"** | Not in any approved source | **UNSUPPORTED** | **Remove**; it invents an overage policy |
| "Unused allowances do not roll over" | Not in any approved source | **UNSUPPORTED** | **Remove** unless approved |
| "Upgrade, downgrade, cancellation and refund terms are confirmed directly" | A process statement, not a term | VERIFIED posture | Keep, but it must not imply terms that do not exist |
| "No checkout on this site" | Repository fact | VERIFIED | Keep |

### 1.4 Company claims

| Claim | Status | Action |
|---|---|---|
| "Sparovia is built by a small team" | **UNSUPPORTED** (no verified company record) | **Remove** |
| "Original illustrations created for this website" | True of the repository, but internal-facing | Recast as "Illustrations by Sparovia" or remove; no credit is required |
| "No invented company history, certifications, partnerships or customer outcomes appear on this site" | Site-internal disclaimer | **Remove** from public copy |
| Founder history, milestones, awards, customers, years, locations | Absent | Keep absent |
| Email, phone, address, social accounts, booking URL | Absent | Keep absent until supplied |

### 1.5 Illustrations and demonstrations

| Element | What it claims | Status | Required labelling |
|---|---|---|---|
| Hero five-scene story | Depicts product behaviour | ILLUSTRATIVE | Not a live account; the story is a demonstration. Say it once, naturally |
| Business Context record ("Joinery studio", "3 approved services", "Only supported statements") | Example content | ILLUSTRATIVE | "Example business" or "Example record" |
| Website / CMS / builder / AI / publish mocks | Example interface | ILLUSTRATIVE | "Example" once per demonstration, in customer language |
| AI suggestion text ("Fitted wardrobes, designed around the room…") | Example copy | ILLUSTRATIVE | Label the suggestion as an example, not a customer result |
| Lead rows | Example leads | ILLUSTRATIVE | "Example enquiry"; never a named person or real company |
| Image Studio comparison | Claims an enhancement difference | **Current pair is a generated sample with a deliberately degraded "before"** | Must become a real photograph used on both sides, disclosed honestly; if the owner supplies none, keep a clear "sample" label and state the limitation |
| Character cast | Storytelling devices | VERIFIED as illustration | Must not be presented as staff or customers |

### 1.6 Pricing/FAQ claims currently live but not supported

- "One AI suggestion is one wording request. One image operation is one enhancement of one
  photograph." — a reasonable definition, **PROPOSED**; needs owner confirmation because it defines
  metering.
- "Assisted onboarding… ₹2,999" appears twice (FAQ and allowances).
- "If you need more, you buy more explicitly" appears in the allowances section.
- "No plan includes a free tier, business email hosting or unlimited usage" — the first and second
  are locked; "unlimited usage" is a negative claim that is fine only if plans are indeed capped
  (they are, per the proposed allowances).

---

## 2. Internal language found in public copy (must be removed)

These are engineering, planning or QA statements written for the project, not for a customer.
Line references are to the current source.

| File:line | Current text | Why it must go | Replacement direction |
|---|---|---|---|
| `product.astro:173` | "Draft content must never leak through a public endpoint. Publishing is a separate state change." | Security/engineering requirement, not customer copy | "Draft changes stay private until you publish." |
| `product.astro` (publishing points) | "Failures are reported honestly rather than presented as success." | Internal quality posture | Remove |
| `product.astro` (leads guardrail) | "No invented activity, fake metrics or empty dashboard widgets presented as insight." | Internal design rule | Remove |
| `product.astro` (context guardrail) | "Sparovia does not verify facts automatically. Missing claims are left missing, not invented." | Implementation detail | "Only facts you can support appear in your business record." |
| `product.astro` (builder guardrail) | "Supported structure is a product boundary, not a temporary limitation to work around." | Internal framing | "Structure is governed, so a page stays coherent after every change." |
| `StoryStage.astro` | "The scene changes as you read; nothing here is a live customer event." | QA disclaimer | Remove with the component; the hero's example label covers it |
| `ImageCompare.astro:69` | "Illustrative comparison on a sample photograph — not a customer project and not a live processing result." | Internal phrasing | "A sample image, shown before and after quality work." |
| `PricingTable.astro:114,161` | "proposed monthly limits" | Planning language | "Indicative monthly limits, confirmed when you start." |
| `about.astro:163` | "built by a small team" | Unverified company fact | Remove |
| `about.astro` | "No invented company history, certifications, partnerships or customer outcomes appear on this site." | Site-internal disclaimer | Remove |
| `MiniWorld.astro:135` | "Nothing here is a live account." | Dead component; internal phrasing | Delete component |

Acceptable honesty that should be **kept** (rewritten naturally): "No checkout on this site",
"Nothing is submitted or stored by this page", "Example" labels, "Domain registration and renewal
are paid separately".

---

## 3. Required owner input

| # | Input | Blocks |
|---|---|---|
| 1 | Logo decision: keep the supplied gradient asset, or supply a flat `#2563EB` variant | Phase 2 brand integration |
| 2 | A genuine, licensed business photograph for Image Studio (and permission to use it) | Home and Product Image Studio |
| 3 | A contact destination (email address and/or booking URL) that may be published | Contact page completion |
| 4 | Canonical domain for `SITE_URL` (and confirmation it may be published) | Canonical, OG URL, sitemap |
| 5 | Confirm or remove assisted onboarding ₹2,999; confirm or remove the overage/rollover sentences | Pricing truth |
| 6 | Confirm the proposed allowances (storage / AI / image) and whether "indicative" wording is acceptable | Pricing |
| 7 | Any verified company facts to publish (legal entity, city, support email) — or confirm none | About / Footer / Contact |

Until these are answered, the site must not invent them. Stage B can proceed on everything else.

---

## 4. Content standard for the rewrite

1. One idea per band; one headline; at most two sentences of support.
2. Use the customer's nouns: business record, approved facts, website, content, images, enquiry,
   draft, publish. Avoid API/engineering nouns: endpoint, tenant, schema, runtime, payload.
3. Name the demonstration once, in plain words: "example", "sample", "demo". Never "hypothesis",
   "proposed implementation", "internal", "not a measured result".
4. Do not apologise for the product in public copy. State boundaries once, clearly, as product
   design ("Sparovia doesn't let AI publish").
5. Do not use urgency, exclamation marks, invented proof, or "unlock/supercharge/revolutionise".
6. Keep the commercial caveats at the same type size as the claim they qualify — no 10 px grey
   disclaimers.
7. Every number must be in the locked table or explicitly labelled indicative.
8. Every page ends with one action that exists.
