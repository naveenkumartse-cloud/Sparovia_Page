# 08 — Interactive Storyboard

**Status:** IMPLEMENTED. Visual review covered hero, fragmentation, context demo, workflows,
About cast and Pricing; later scenes were verified functionally and by code structure.

## Principle

Every scene answers one visitor question and hands the next scene a reason to exist:
fragmentation → context → connected workflows → human-reviewed assistance → media truth →
publishing → enquiries → principles → invitation.

## Scene sheet

### Hero — the connected business
- **Question:** What is this?
- **Copy:** "Your business, understood once. Used everywhere." + Business Experience Platform.
- **Visual:** illustrative Business Context panel, approved badge, a draft→published chip;
  owner character presenting the record.
- **Truth:** panel is labelled illustrative; no account is implied.
- **Interaction:** anchor to the story; link to pricing.

### 01 — Fragmentation
- **Question:** Why does this matter?
- **Copy:** "Your business isn't fragmented. Your tools are."
- **Visual:** six disconnected cards (identity, services, contact, content, media, enquiries)
  with dashed links and the owner among them.
- **Truth:** product hypothesis, labelled as illustration, not a measured result.

### 02 — Business Context (interactive)
- **Question:** What is the foundation?
- **Control:** "Organise into Business Context" → structured approved record.
- **State:** `scattered` → `approved`; `aria-pressed`; status region; reset by toggling back.
- **Visual:** five scraps (notes app, old site, phone contact, photo folder, enquiry email)
  become one record with six fields and a "Reviewed by you" chip.
- **Truth:** illustrative; nothing is saved.

### 03 — Connected workflows
- **Question:** What does the context actually power?
- **Content:** eight approved areas with a guardrail line each (controlled structure, same
  source of truth, no unrestricted builder, supported sections only, improve quality not
  reality, suggestions never facts, draft ≠ published, outbound clicks ≠ leads).
- **Visual:** a "Business Context" spine that reads into every workflow.
- **Truth:** a status note clarifies that areas are approved direction, not a claim of
  complete availability.

### 3D interlude — five movements
- **Question:** Can I see the whole idea at once?
- **Visual:** scroll-driven fragmented planes → context core → connected nodes → review
  gate → composed surface.
- **Access:** the same five stages are written as a numbered list; canvas is decorative.
- **Fallback:** static SVG composition on mobile, reduced motion or WebGL failure.

### 04 — Contextual AI (interactive)
- **Question:** How does AI stay under my control?
- **Flow chips:** Original → AI suggestion → Human review → Accept into draft → Explicit publish.
- **Interaction:** Suggest → review suggestion (magenta AI chip) → Accept or Reject →
  draft updates (amber "Draft changed — not published") → Publish is enabled only now.
- **Truth:** no AI service connected; nothing is sent; publish is a demo state.

### 05 — Image Studio
- **Question:** What happens to my photos?
- **Control:** range slider revealing an illustrative "after" over a softer "before".
- **Operations:** all seven approved names listed.
- **Truth:** original preserved, variants separate, no subject altered, labelled illustrative.

### 06 — Publishing
- **Question:** When does content go live?
- **Visual:** draft panel with three reviewed changes, a "Human gate", and a public panel.
- **Copy:** review the actual change, gate closed by default, publish once deliberately.

### 07 — Enquiries (interactive)
- **Question:** What counts as a lead?
- **Control:** "Submit example enquiry" → one illustrative lead appears; reset available.
- **Copy:** form submissions can create leads; outbound WhatsApp/social clicks do not.
- **Truth:** no counts, no customer data, no backend.

### 08 — Principles
- Six constraints: Business Context First · No source, no fact · Human control ·
  Controlled experiences · Deliberate publishing · Genuine enquiries.

### 09 — Closing CTA
- "Start with an accurate picture of your business." Two approved routes: contact, pricing.
- Explicit: subscriptions are not sold here; no checkout; no payment collected.

## Interaction accessibility

| Control | Element | Keyboard | Feedback |
|---|---|---|---|
| Context toggle | `<button>` | Enter/Space | `aria-pressed`, live status |
| AI suggest/accept/reject/publish | `<button>` with `disabled` | Tab, Enter/Space | live status, disabled semantics |
| Image compare | `<input type="range">` | Arrow keys | CSS variable updates live |
| Enquiry submit/reset | `<button>` | Enter/Space | live status, lead count text |
| Billing toggle | `<button>` | Enter/Space | `aria-pressed`, visible prices |
| Mobile navigation | `<details>/<summary>` | Enter/Space | native disclosure |
| FAQ | `<details>/<summary>` | Enter/Space | native disclosure |

## Deliberate limitations

- The AI and context demonstrations do not persist state.
- No drag interaction is offered for the image comparison beyond the native range; this is
  the accessible control and the visible handle follows it.
- No animation is required to understand any scene.
