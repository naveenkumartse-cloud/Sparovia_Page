# Decisions Log

**Date:** 7 December 2026

---

## 1. Product decisions (unchanged, used as constraints)

| Decision | Source | Used for |
|---|---|---|
| Business Context is the single approved record of the business | Canonical product documents, existing website copy | Hero beats 2–3, movement 02–03 |
| AI proposes; a person reviews; acceptance creates a draft | Existing product copy and boundaries | Hero beat 4, movement 04 |
| Publishing is a separate human action; draft ≠ published | Existing PublishGate copy | Hero beat 5, movement 05 |
| A form enquiry becomes a lead; a click is not a lead | Existing EnquiryScene copy | Hero beat 6, movement 06 |
| Image work improves quality, never reality | Existing Image Studio copy | Left unchanged |

No capability, customer, result, award, integration or contact detail was added.

## 2. Design decisions locked in this pass

### 2.1 Hero: labelled business map instead of a room

**Chosen:** a labelled four-zone map (scattered notes → approved context → connected surfaces → customer), with suggestion and publish states appearing between them.
**Why:** the reference composition communicates the product more directly than a room of objects, and labels let the illustration explain itself without captions.
**Rejected:** keeping the miniature workshop and adding more objects (does not explain cause and effect); a cinematic full-bleed animation (adds weight and hides the meaning).

### 2.2 Hero motion: six beats, stop at the outcome

**Chosen:** auto-play 1 → 6, then stop; pause when off-screen or hidden; explicit play/pause; step buttons.
**Why:** looping past the customer outcome suggests the story never resolves; stopping leaves the final frame (enquiry → lead) on screen.
**Rejected:** continuous looping (the previous behaviour); no auto-play at all (the story would rarely be seen).

### 2.3 Six-movement scene: CSS composition, not a 3D library

**Chosen:** keep the existing CSS 3D approach and rebuild its content and states.
**Why:** no new dependency, no large chunk, and the previous audit showed no 3D library in the project.
**Rejected:** adding Three.js (weight and complexity for a diagram), removing the section (it is the product's core explanation).

### 2.4 Decorative scene, textual story

The hero and the six-movement scene are hidden from assistive technology; the caption, the step buttons and the six written movements carry the information. This removes the duplicate announcement found in the audit and avoids a live region updating every few seconds.

### 2.5 Reveal direction names

`data-reveal="left"` means **enters from the left**; `"right"` means enters from the right; `"down"` means it enters as if coming from above. This is documented in `global.css`.

### 2.6 About hero: same story, different composition

The About page shows the same philosophy as the homepage but in a vertical editorial composition (owner → approved context → surfaces → visitor), not a copy of the hero map. No stock photography.

### 2.7 Characters

Owner = decisions (context, AI review, publish). Team member = content workflow (Product AI mock). Visitor = the customer side (enquiry, contact, closing). Every placement now has one of those jobs; no decorative placements were added.

### 2.8 Section order

The six-movement story moved directly below the hero because “See how it works” should land on the explanation, and because the 3D storytelling is the core narrative. The fragmentation section keeps its content and takes the anchor `#starting-point`.

## 3. Decisions deliberately not taken

| Question | Decision | Reason |
|---|---|---|
| Recolour the logo to flat cobalt | Not changed | Owner-supplied brand asset; conflicting documentation needs an owner decision |
| Add a send endpoint or mailto | Not added | No verified destination; inventing one would be a false claim |
| Set a canonical domain | Not set | No approved domain |
| Remove unused illustration components | Not removed | Not required; deletion without approval is out of scope |
| Add Lighthouse/axe/tests | Not added | Would add dependencies and toolchain; requires approval, and results could not be presented as existing measurements |
| Rewrite the six movement copy shorter | Not changed | Copy is approved product language; shortening is an editorial decision |

## 4. Open decisions for the owner

1. Is the hero → six-movements repetition acceptable, or should the movement copy be condensed?
2. Logo asset: gradient lockup vs flat cobalt.
3. Canonical domain (`SITE_URL`) for sitemap/OG.
4. A real contact destination so the composer can offer a genuine send path.
5. Permission to run a visible-browser motion review and, if wanted, add Lighthouse/axe to the project.

## 5. Limitations of this pass (stated, not hidden)

- Motion timing and scroll-reveal playback were not observed because the automated browser tab is treated as hidden.
- No accessibility conformance claim is made.
- No performance metric beyond transfer size was measured.
- The site remains undeployed; nothing was committed or pushed.
