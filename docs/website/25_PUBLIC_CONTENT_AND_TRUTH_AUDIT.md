# 25 — Public Content & Truth Audit

**Date:** 5 December 2026
**Scope:** Every customer-facing string in `src/` that reaches a page, plus metadata,
labels, tooltips, status text and illustration captions. Canonical documents in
`docs/Sparovia/` were not modified.

## 1. What was wrong

The previous build was accurate but written like an internal handover. It told visitors
what the team had not yet verified, what was "proposed", "pending approval" or "not a
product screenshot". That reads as unfinished software, and it buries the product idea.

A visitor should learn three things quickly: what Sparovia is, who it is for, and why
Business Context First matters. Nothing else belongs on the page.

## 2. Removed or rewritten copy

| Location | Before | After | Why |
|---|---|---|---|
| Hero caption | "Illustrative demonstration — not a live Sparovia account." | Removed. The plate carries a small **Sample record** chip. | Internal disclaimer in the most valuable space. The chip keeps the same truth in two words. |
| Hero visual | "Approved by you" on a generic record card | Product plate: record → Website / Content / Media / Enquiry, with a publish gate | Explains the product instead of decorating the page. |
| Fragmentation note | "This is Sparovia's product hypothesis, illustrated — not a measured customer result." | Removed | Explicitly named by the owner; development language. |
| About thesis note | "This problem statement is a product hypothesis, not a measured market result. No customer counts, testimonials, awards or performance improvements are claimed…" | Removed | Same phrase family; the page no longer needs a legal-style disclaimer to be honest. |
| About hero | "Approved product direction · this is the official marketing website." | Removed | Internal status label. |
| About footer | "What this site is — and isn't … The product application, admin panel and backend are separate… demonstration writes to one." | "An honest kind of homepage" — a short statement of conviction | Kept the honesty, removed the implementation tour. |
| About cast note | "…not customers, testimonials, employees or proof of adoption." | "Original illustrations created for this website. They are storytelling devices, not photographs of customers or staff." | Same meaning, plain language. |
| About quote | "Sparovia product direction" | "Sparovia" | Internal vocabulary. |
| Context demo | "Illustrative demonstration. Nothing here is saved to an account." | "Try it. Nothing is saved." | Invites the interaction, stays truthful. |
| Context demo status | "Illustrative only: five fragments became one reviewed record." | "Five pieces of information, one reviewed record." | Sounded like a caveat; now it is a result of the action the visitor took. |
| AI demo note | "Illustrative interaction. No AI service is connected to this website and no content is sent anywhere." | "A written example — no live model is called. Nothing is sent anywhere." | Still prevents a false AI claim, without internal phrasing. |
| AI demo disclaimer | "Demonstration only. Nothing is saved, sent or published, and no customer result is implied." | "A sample interaction. Nothing is saved or published." | Shorter; keeps the guarantee. |
| Image comparison | "After · illustrative", "illustrative quality comparison, not a captured product output" | "After · enhanced", "Same photograph, same subject — only quality and web readiness change." | Describes the interaction, not the build. |
| Publishing caption | "Illustrative interface — not a screenshot of the product." | "A sample of the publishing step." | Removed screenshot-pedantry. |
| Enquiry note | "This website has no working enquiry backend… labelled, local and stores nothing." | "Send the sample enquiry below to see the whole path. This page stores nothing." | Explains the demo as a demo, in the product's voice. |
| Enquiry button | "Submit example enquiry" | "Send sample enquiry" | Natural action label. |
| Enquiry reset | "Reset demonstration" | "Start again" | Interface language, not workshop language. |
| Workflows footer | "These are approved V1 product areas… not a claim that every capability is implemented…" | "One change to the record reaches every workflow that reads it. That is the whole idea." | Replaces a disclaimer with the product benefit. |
| Workflows cards | 2 long sentences + a guardrail each | One short line per card | Reduced reading; the diagram carries the structure. |
| Product hero lede | Long list of supported areas | One sentence: one record, connected to what uses it | Same information, half the words. |
| Product meta description | "Explore Sparovia's approved V1 areas…" | "Sparovia in one place: Business Context, websites and landing pages, a governed component library, CMS, media, contextual AI, publishing and leads." | "Approved V1" is internal. |
| Product mocks | "Illustrative record · not a product screenshot", "Illustrative website composition", "Illustrative component structure", "Illustrative lead states" | "Sample record", "Sample page", "Sample components", "Sample lead states" | Same truth, two words. |
| Product "What it isn't" | Six items including "Not an autonomous agent platform in V1", "No customer-facing Theme System" | Four customer-facing boundaries | Removed roadmap/version talk. |
| Product roadmap section (V2–V5, "Sparovia Brain… not a separate V1 database") | Present | Removed; replaced by a short "see plans / talk to us" band | Unapproved roadmap promises and version labels are not public content. |
| Product status note | "Status note… does not assert that every capability is implemented, available on every plan, or production-ready." | "See what this looks like with your own business, or compare the plans." | Internal release note. |
| Pricing hero note | "Prices are locked website content. Billing infrastructure and usage enforcement are not represented as live. No checkout exists on this site." | "Prices in INR, plus GST where applicable. Annual billing is two months free. No checkout on this site." | Plain commercial facts. |
| Pricing FAQ (all 8 answers) | "approved commercial commitment", "not verified for publication", "metering and enforcement are not claimed as live", "not currently a live purchase option" | Direct answers: what is included, what is not, what is confirmed before purchase | Same truth, readable. Proposed allowances keep the **Proposed** label. |
| Pricing table notes | "not as a claim that metering or enforcement is live" | "Storage, AI-suggestion and image-operation allowances are proposed monthly limits." | Removes implementation caveats. |
| Contact page | "No production endpoint is configured on this website yet", "Local only", "Not sent", "Why there is no send button", "pending owner approval" | "How it works", "Prepared on this page", "Ready to send", "What happens next" | The composer still never sends anything, but the page now reads like a working contact route. |
| Footer | "Policy pages and a production enquiry route are pending owner approval. This site does not process payments." | "No payments are taken on this website. Plans are discussed directly." | Removes unfinished-status copy from every page. |
| Footer pitch | "…should do more than sit in a settings screen." | "One approved record… reused across your website, content, images and enquiries." | Product statement rather than a jab. |
| Story section | "Scroll through the story… it never takes over your scroll"; "Decorative three-dimensional scene. No essential information exists only in the canvas…" | "Follow one business from disconnected notes to a live website and a real enquiry. Scroll to change the scene; every stage is written here too." + "The scene is an illustration of the product's idea, not a screen recording." | Interview language; now an invitation and an honest description. |
| robots.txt | "# Canonical domain and sitemap URL are pending owner approval." | Removed | Public file, internal note. |
| Header | "How it works" (pointed at a missing `/product#how-it-works` anchor) | Removed. Navigation is Product · Pricing · About · Contact. | Duplicate destination and a broken anchor. |

## 3. Wording rules now applied

1. **Describe the interaction, not the build.** "A sample record" is enough; a visitor
   does not need to be told which screenshot was captured.
2. **Never imply a live account, live AI call or live customer.** Samples are labelled
   *sample*, and the contact and enquiry forms say plainly that nothing is sent.
3. **No invented proof.** There are still no customer names, counts, testimonials,
   certifications, partnerships or performance results anywhere.
4. **No roadmap promises.** Version labels and future capability statements are gone
   from the public site.
5. **Proposed pricing allowances stay labelled Proposed**, as the owner required. This
   is a commercial qualifier the owner approved, not implementation language.

## 4. Verification

`grep` over `dist/` for `hypothesis`, `Next Level`, `illustrative demonstration`,
`not a live Sparovia`, `not a measured customer`, `V1 capability`, `pending owner
approval`, `product screenshot`, `not claimed as live`, `no send endpoint` and
`endpoint is configured` returns **no matches** in any generated HTML.
