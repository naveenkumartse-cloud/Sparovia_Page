# 10 — Product Truth Audit

**Rule applied:** No source, no fact. Approved product direction is not implementation
evidence. Nothing below is upgraded beyond what the sources and this website can support.

## 1. Identity and positioning

| Claim on the site | Source | Status |
|---|---|---|
| "Sparovia — Business Experience Platform" | LOCK_STATUS, knowledge, PRD §2.1 | LOCKED / VERIFIED as identity |
| "Business Context First" | PRD §4.1, knowledge | LOCKED |
| Audience: small businesses | LOCK_STATUS, prompt §5 | LOCKED |
| Business Context is the factual basis for supported workflows | PRD §2.3, §4.1 | APPROVED PRODUCT DIRECTION |
| Not a Webflow/WordPress clone, unrestricted builder, generic AI generator, CRM-only, autonomous agent V1 | PRD §9, knowledge | LOCKED EXCLUSIONS |
| Contact Activity / Theme System excluded | PRD §5, §9 | LOCKED EXCLUSIONS |

## 2. Product areas presented

Workspace, Projects, Website Project, Landing Page Project, Business Experience Engine,
Visual Builder, Component Library, CMS, Publishing, Command Center are approved V1 areas.
The website describes the areas it relies on and adds a status note:

> "The areas above describe approved product direction; this page does not assert that every
> capability is implemented, available on every plan, or production-ready."

No page claims a live product application, a customer instance or production availability.

## 3. AI workflow

| Claim | Implementation | Status |
|---|---|---|
| Suggestions use approved Business Context | Copy + demo framing | APPROVED DIRECTION (not a live integration) |
| Suggestion → human review → accept → draft | `AiDemo` state machine | VERIFIED in the frontend demo |
| Accepting never publishes | Publish button disabled until accepted | VERIFIED |
| Publishing is separate and explicit | Copy + separate publish action in demo | VERIFIED |
| Six content actions named | Product page (Improve Wording, Professional, Shorter, Clearer, Service Description, Custom Instruction) | SOURCE-SUPPORTED |
| No AI service connected to this website | Visible note | VERIFIED (no network calls) |

## 4. Image Studio

- Seven operations named exactly: Improve Clarity, Improve Sharpness, Reduce Noise, Upscale,
  Classic Look, Modern Look, Web Optimize. — SOURCE-SUPPORTED.
- "Improve quality, not reality", original preserved, derived variants separate — APPROVED PRINCIPLE.
- The comparison is explicitly "illustrative… not a captured product output"; no subject is
  altered (the same vector artwork is filtered for the "before" layer).
- No claim that processing is live on this website.

## 5. Publishing

Draft and public states are presented as distinct, with a human gate and explicit action.
No automatic publishing path is described. No claim is made about the product's runtime
implementation beyond approved direction.

## 6. Leads

- A supported website form submission can create a website lead. — SOURCE-SUPPORTED.
- Inbound WhatsApp only where configured and securely verified; outbound WhatsApp/social
  clicks are not leads. — SOURCE-SUPPORTED.
- No lead counts, conversion rates, customer names or outcomes exist on the site.
- The demonstration creates one labelled illustrative record locally.

## 7. Pricing and commercial presentation

| Item | Value shown | Status |
|---|---|---|
| Essential | ₹799/month · ₹7,990/year | LOCKED |
| Growth (recommended) | ₹1,499/month · ₹14,990/year | LOCKED |
| Business Plus | ₹2,499/month · ₹24,990/year | LOCKED |
| Annual = two months free | Stated | LOCKED |
| INR, GST additional | Stated | LOCKED |
| Hosting included | Stated as commercial commitment; no uptime/SLA guarantee | LOCKED with caveat |
| One website project, one custom-domain connection | Stated | LOCKED |
| Domain registration/renewal paid separately | Stated | LOCKED |
| Media storage 2/5/10 GB | Marked **Proposed** | PROPOSED |
| AI suggestions 10/40/100 per month | Marked **Proposed** | PROPOSED |
| Image operations 5/20/50 per month | Marked **Proposed** | PROPOSED |
| No free plan initially | Stated in FAQ | LOCKED |
| Self-service onboarding included | Stated | LOCKED |
| Assisted onboarding ₹2,999 one-time | Marked "proposed, not a live purchase option" | PROPOSED |
| No business email hosting | Stated | LOCKED |
| No per-lead charges | Stated | LOCKED |
| No checkout/payment on site | Stated in pricing, FAQ, footer, contact | VERIFIED (no integration exists) |
| Refund/cancellation/upgrade terms | Explicitly "not yet published" | BLOCKED / owner input |
| Uptime, traffic, domain-fee, trial, SLA | Not stated | NOT INVENTED |

The historical ₹19,999 setup + ₹999/month offer does not appear anywhere.

## 8. Proof and evidence

| Category | Present? |
|---|---|
| Customer logos / counts | No |
| Testimonials / case studies | No |
| Revenue, conversion or usage metrics | No |
| Awards, certifications, partnerships | No |
| Years in business / company history | No |
| Integrations list | No |
| Fake urgency, scarcity or countdowns | No |
| Invented contact email/phone/address | No |

The only "evidence-like" material is explicitly labelled illustrative: the context panel,
the AI suggestion, the image comparison, the lead record and the characters.

## 9. Roadmap

V2 Business Intelligence, V3 Workflow Automation, V4 AI Copilot, V5 Agentic Business OS and
"Sparovia Brain" appear only on the Product page under "Future direction — clearly labelled",
with a statement that they are not current V1 capability. No roadmap item is presented as
available or purchasable.

## 10. Residual truth risks

1. "Hosting included" is a commercial commitment; capacity/SLA remain unverified. The site
   avoids turning it into a guarantee.
2. Allowance values are proposed and marked as such; enforcement is not claimed.
3. The contact page cannot deliver a message — this is stated prominently, not hidden.
4. Legal identity and policy pages are missing; the footer discloses this rather than
   inventing them.
