# 05 — Page Design Specification

**Status:** PROPOSED for owner approval.
**Copy in this document is direction, not final approved copy.** Any public claim still has to
pass `09_CONTENT_AND_PRODUCT_TRUTH_AUDIT.md`.

---

## 0. Shared page frame

- **Header** (sticky, 64 px): logo left; Product, Pricing, About, Contact; one primary action
  ("Start a conversation") at ≥ 1024 px, omitted below that. Active route is underlined in cobalt.
  On the home page only, the header starts transparent over the studio surface and turns to paper
  after 8 px of scroll.
- **Footer**: logo, one-sentence positioning, three link columns (Product, Plans, Company), and a
  single commercial line: "Prices in INR; GST additional where applicable." No invented contact
  details, no social icons, no legal links until those pages exist.
- **Band rhythm**: eyebrow → statement → support → object → annotation. `--section-y` around every
  band; a hairline rule separates two ideas; no band repeats the previous band's layout.
- **Reading column**: never wider than 62ch of body. Scenes may be wide; prose may not.

---

## 1. Home — The Living Business

**Purpose:** make the product philosophy understandable in one screen and one continuous story,
then prove each step compactly. It must not duplicate the Product page.

**Visual identity:** the warm daylight room; close camera; type inside the scene's air.

### Section flow

| # | Band | Purpose | Content (direction) | Visual | Interaction |
|---|---|---|---|---|---|
| 0 | **Hero — the living business** | The whole idea, seen | H1: "Your business, understood once. Used everywhere." Support: one approved record, reused across the site, content, images and enquiries. Primary: "Watch the story"; secondary: "See plans" | Integrated diorama, five scenes, per `04` | Play/pause, replay, five-scene rail, captions |
| 1 | **The cost of five versions** | Make the problem concrete | One statement + three short lines: a service description here, an older one on the site, photos nobody can source. No metrics | Three real-looking documents from the room, pinned at slightly different angles on the studio surface; one is visibly older | None (static); on hover/focus a hairline links the conflicting lines |
| 2 | **Business Context, once** | Show the core action | "Establish the facts. Approve them. Then reuse them." | A record sheet with fields and an approval stamp; one unverified note kept apart | Optional small demo: toggle "unverified" to see it excluded (local only) |
| 3 | **Connected surfaces** | Show reuse, not integration jargon | Three short labels: Website, Content, Media; one line "same source, three uses" | The record with three objects leaving it into three trays; no screenshot wall | Hover/focus a tray highlights the record's matching line |
| 4 | **AI with a human gate** | The most important control | "A suggestion is not a decision." | Suggestion card → Accept into draft → amber draft badge; publish key unlit | Accept/reject demo; the live dot must not change |
| 5 | **Image quality, honestly** | Image Studio | "Improve quality. Not reality." | Real photograph comparison with the same original on both sides | Before/after slider; operation label; original preserved |
| 6 | **Publish is a decision** | Close the loop | "Draft and published are different states." | Two columns, one gate, one explicit action | Publish demo showing draft → live, with undo |
| 7 | **A real enquiry** | Lead integrity | "A click is not a lead." | Visitor sends an enquiry; card lands in the tray; a social click does not | Small toggle: "website form" vs "social link" → lead created / no lead |
| 8 | **Plans** | Commercial exit | Three prices, Growth marked Recommended, one line about what is included | Compact three-column price strip (not the full table) | Link to /pricing and /contact |
| 9 | **Close** | One action | "Start with your business, not a template." | Quiet paper band, no illustration | Primary: contact; secondary: product |

**Removed from the current homepage:** the second full five-beat story (`StoryStage`), the
"An honest kind of homepage" self-commentary, and the cast section (characters belong in the
story, not in a catalogue).

**Responsive:** hero per `04` §7. Bands 1–3 become single-column; the objects keep their internal
proportions and scroll-snap only where a comparison needs width (band 5 keeps a visible slider
below the image at all widths).

---

## 2. Product — Show the actual system

**Purpose:** explain how Sparovia works, capability by capability, with real interface
demonstrations. The visitor should be able to point at a screen and say "that is what I would use".

**Visual identity:** the workshop as an **annotated plan** — pulled back, flatter, cool paper,
cobalt measurement annotations, no story movement. This preserves the existing illustration
foundation (approved) while making it clearly different from the Home hero.

### Section flow

| # | Band | Demonstration (interface-style) | Truth label |
|---|---|---|---|
| 0 | Hero + plan | Headline: "A platform built around your business — not around a page." The plan view with five pinned stations: Context, Projects, Builder, Content, Publish | Static; pins are links to chapters |
| 1 | Business Context | Editable record: identity, category, services, service areas, approved claims, one missing claim shown as missing | "Example workspace" |
| 2 | Website and Landing Page Projects | Two project rows with status (draft/published), page list, domain connection state | "Example workspace" |
| 3 | Visual Builder + Component Library | A block canvas with governed components; a drag reorder demo that snaps to allowed positions and refuses an invalid one | "Interactive example — nothing is saved" |
| 4 | CMS | A real field editor for a supported section; draft vs published indicator; validation state | "Example content" |
| 5 | Media + Image Studio | Real photograph, seven operation names, original preserved, variant labelled | "Sample image — illustrative comparison" |
| 6 | Contextual AI | A content field with six approved actions; clicking one shows a suggestion card grounded in the example context; Accept → draft; no publish | "Example suggestion" |
| 7 | Publishing | Draft vs published diff, an explicit publish button, a confirmation state, an undo | "Example workspace" |
| 8 | Leads + Command Center | A lead list with one website-form lead and one inbound WhatsApp lead (configured); a social click shown as "not a lead"; real-state cards only | "Example data" |
| 9 | Boundaries | "What Sparovia is not": not a blank-page builder, not a generic AI generator, not just a CMS, not autonomous | Static |
| 10 | Close | Compare plans / talk to us | Static |

**Rules:**

- Every demonstration is interactive **only** where the interaction is honest and local. No
  control claims a server action.
- No invented metrics, no fake customer names, no fake activity.
- Interface surfaces use Sparovia's real vocabulary; they are not screenshots of an unverified
  product build, so they are described as examples, not as "the app".
- Chapter order is fixed; each chapter has one statement, three short points, one demonstration,
  and one guardrail sentence in customer language.

**Responsive:** the plan view becomes a stacked annotated list below 960 px; each demonstration
is a single column with its toolbar above and its note below; no horizontally scrolling fake UI
except the comparison table (not present here).

---

## 3. Pricing — Clear plans, honest limits

**Purpose:** let a small business decide which conversation to have, without pretending a checkout
exists.

**Visual identity:** paper, plan columns, no illustration. The only colour is the recommended
column's cobalt hairline and the price set in serif.

### Content

1. **Head:** "Clear plans. Honest limits." Support: one website project, one domain connection and
   hosting in every plan; the difference is monthly room.
2. **Billing switch:** Monthly / Annual (two months free). Immediate, restrained update; no
   layout shift; `aria-pressed`.
3. **Plans:** Essential ₹799 / ₹7,990; Growth ₹1,499 / ₹14,990 (**Recommended**); Business Plus
   ₹2,499 / ₹24,990. Each: one-line summary, price, period, one CTA ("Discuss Growth"), 6–7
   included items, one fine-print line about domain registration.
4. **Allowance note:** storage, AI suggestions and image operations are **indicative monthly
   limits confirmed when you start**. (See `09` for wording; the current "proposed" label is an
   internal term.)
5. **Comparison table:** entitlement rows, Growth column tinted. Scrollable region with a caption,
   `tabindex="0"`, sticky first column on mobile.
6. **What is not included:** no free plan, no business email hosting, no per-lead charge,
   domain registration/renewal paid separately.
7. **How to start:** "There is no checkout here. Availability and terms are confirmed directly."
   CTA → contact.
8. **FAQ:** six to eight short, factual answers; no refund, renewal or uptime promises.

**Removed:** assisted-onboarding ₹2,999 (not in the locked pricing table), the "you buy more
explicitly — no silent overage charge" sentence (invented overage policy), any implied discount
beyond two months free.

**Interaction:** switching billing updates amounts, period, per-plan note and the global note in
one pass; focus stays on the pressed control; a polite live region announces "Annual billing
selected. Prices shown per year." No animation beyond a 120 ms colour transition and a 160 ms
number cross-fade, disabled under reduced motion.

**Responsive:** three columns ≥ 1024; stacked cards at 960 with Growth first only if the order is
also visually explained (otherwise keep Essential → Growth → Plus); table scrolls horizontally
with a visible shadow edge; prices never wrap.

---

## 4. About — The convergence

**Purpose:** explain the belief behind Business Context First, and why control, review and
explicit publishing matter. No company history, no invented facts.

**Visual identity:** **no workshop, no characters.** An abstract editorial composition: scattered
fragments (a paper slip, a service list, a photo rectangle, a contact line, a rule) drift on a warm
studio field and assemble, in one slow movement, into a single vertical structure with a cobalt
spine. It is a still image with one meaningful transition, not a scene with people.

### Section flow

1. **Hero:** "A business shouldn't have to explain itself to every tool it uses." Support: one
   approved foundation, reused with care. The convergence composition to the right at ≥ 1024,
   below the copy at smaller widths.
2. **The distance between tools:** two short paragraphs (why information fragments; what it costs
   in rework and inconsistency). No invented statistics.
3. **What we hold to:** four principles — the business is the source; assistance needs restraint;
   publishing is a promise; enquiries are people. Each one sentence, no icons.
4. **How the product reflects it:** three links to Product chapters (Context, Review, Publish) as
   a compact index, not a repeat of the product page.
5. **Close:** one line of positioning + contact CTA.

**Removed:** the character cast section, the rotated quote card, "built by a small team", "No
invented company history…" (a site-internal disclaimer, not a customer message).

**Interaction:** on first view the fragments assemble over 1.2 s (transform/opacity only); under
reduced motion the composed state is shown immediately; the composition is `role="img"` with a
description of the idea, not of the animation.

**Responsive:** composition becomes a 4:5 still below the copy; fragments reduce from seven to
four so they remain legible at 360 px.

---

## 5. Contact — Start with the problem

**Purpose:** a clear, low-friction way to start a conversation, without faking delivery.

**Visual identity:** quiet paper, no illustration, one warm studio strip behind the composer's
header. No character.

### Content

1. **Head:** "Tell us what you're trying to fix." Support: a fragmented site, inconsistent
   content, images nobody revisits, enquiries that disappear. One sentence each at most.
2. **Composer:** name*, business, email*, interest (general / Essential / Growth / Business Plus /
   not sure), message*. Inline validation with `aria-describedby`, error text, focus to the first
   invalid field, and a summary status region.
3. **Result state:** "Your message is ready." It is explicitly prepared **on this page**, with
   Copy and Download .txt. Never "sent".
4. **Next step:** the owner-approved destination (email address or booking link) once supplied.
   Until then the copy states plainly: "Send it to the address we confirm with you" — no invented
   address.
5. **Aside:** what helps (four prompts), what we won't do (three lines), and what happens next.
6. **No** phone, address, social accounts, map, or business hours unless the owner supplies them.

**Interaction:** on submit, validate; if valid, build the message, reveal the result, move focus to
the result heading, announce "Message prepared"; do not scroll-jump aggressively (use
`scrollIntoView({block:'nearest'})`); keep the form values so the visitor can edit; "Start over"
resets and focuses the name. `?plan=` preselects the interest but never submits.

**Responsive:** composer and aside stack at 900 px; result actions full-width at 520 px; the
read-only output uses the mono font at ≥ 16 px on mobile to avoid iOS zoom.

---

## 6. 404 — Not part of the business

**Purpose:** recover the visit in one screen.

- **Head:** "This page isn't part of the website." One sentence. Three routes: Home, Product,
  Pricing. One line: "If you followed a link from elsewhere, it may be out of date."
- **Visual:** a single fragment from the convergence composition, off to the side, deliberately
  not assembled. No character, no room.
- **Technical:** `noindex`, status 404, same header/footer, no redirect, no search box (there is
  nothing to search).
- **Responsive:** single column; the fragment is hidden below 560 px.

---

## 7. Cross-page rules

- **No page repeats another page's primary visual.** Home = room; Product = plan; About =
  convergence; Pricing/Contact/404 = typography and objects only.
- **No page repeats another page's headline idea.** Home sells the outcome; Product explains the
  system; About explains the belief; Pricing states the terms; Contact opens the conversation.
- **Every page ends with one primary action.** No page ends with a dead end.
- **Every demonstration is labelled in customer language.** No "product hypothesis", "internal",
  "not a measured customer result", "proposed implementation", "illustrative demonstration — not
  a live Sparovia account".
- **Every page is complete without animation.**
