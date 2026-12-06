# 31 — Interactive Product Experience

**Date:** 6 December 2026
**Scope:** Every interactive element on the public site, its purpose, states and evidence.

All interactions are client-side. No endpoint is called, nothing is stored, and no
success state is claimed for anything that did not happen.

---

## 1. Inventory

| # | Section | Interaction | Purpose | States |
|---|---|---|---|---|
| 1 | Hero | Links to `#story` / `/pricing` | Orientation | default / hover / focus / active |
| 2 | Business Context | "Organise into Business Context" toggle | Shows scattered notes becoming one reviewed record | `scattered` → `approved` |
| 3 | 3D story | Six stage buttons | Choose a stage without hijacking scroll | index 0–5, `aria-current` |
| 4 | AI assistance | Suggest → Accept / Reject → Publish | Separates suggestion, draft and public state | `idle` → `suggested` → `accepted` → `published` |
| 5 | Image Studio | Range slider + pointer drag | Before/after comparison | continuous 0–100% |
| 6 | Publishing | (visual only) | Shows the draft/public boundary | static sample |
| 7 | Enquiry | "Send sample enquiry" / reset | Visitor submission → lead record | empty → 1 new |
| 8 | Navigation | Desktop + `<details>` mobile menu, skip link | Reach every page | open / closed, current page |
| 9 | Contact page | Validated composer | Prepares a message without sending | invalid / valid / copied |

## 2. Business Context

The five real-looking scraps (a notes app, an old website, a phone contact, a photo
folder, an enquiry email) are replaced by six structured fields in one record. The
button's label changes to "Show the disconnected version", `aria-pressed` reflects the
state, a polite status line reports what happened, and the owner character performs one
reaction (a nod) when the record is approved.

Nothing is saved; the note says so. Both states exist in the DOM, so the content is
available to assistive technology and without JavaScript (the scattered state is the
default and is complete on its own).

## 3. 3D stage selection

The six written stages are `<button>` elements inside an ordered list. Choosing one
scrolls to the matching fraction of the section's own scroll range:

```
target = sectionTop + (index + 0.5) / 6 × (sectionHeight − viewportHeight)
```

The scene already derives its state from scroll position, so the buttons introduce no
second source of truth. `aria-current="true"` marks the active stage, the visual state is
mirrored in the copy list, and a polite caption announces the stage name. On mobile and
under reduced motion the buttons are inert (`cursor: default`) because the section is
already a static list.

## 4. AI suggestion workflow

The panel walks one draft through four states:

1. **Idle** — draft shown, "Suggest an improvement" enabled, publish disabled.
2. **Suggested** — a magenta-bordered proposal appears labelled "Suggestion — not
   published"; Accept and Reject become available; publish still disabled.
3. **Accepted** — draft text is replaced, the chip returns to "Draft", the status reads
   "Draft updated. Nothing is public yet.", publish becomes enabled.
4. **Published** — chip reads "Published", status reads "Published in this
   demonstration", publish becomes "Published" and disabled.

The disclaimer states that a written example is used and no live model is called. The
suggestion is a fixed string — there is no fetch, no timeout and no fabricated latency.

## 5. Image Studio

Two layers of the same photograph, the top one clipped with
`clip-path: inset(0 0 0 var(--pos))`. The divider is driven by:

- a native `<input type="range">` (keyboard, screen readers, touch),
- pointer dragging on the frame (`pointerdown` / `pointermove` with pointer capture,
  `touch-action: pan-y` so vertical page scroll still works).

The range input and the drag stay in sync in both directions. The comparison is honest:
the "before" image is a degradation of the same source, and the caption says so.

## 6. Enquiry

"Send sample enquiry" reveals one lead row, updates the count to "1 new", hides the empty
state, disables the button and announces the change; "Start again" restores the empty
state. The copy distinguishes a form submission from an outbound click, and the site says
it stores nothing.

## 7. Keyboard and reduced motion

- Every control is a native button, link, range or disclosure — no div-with-role.
- Focus is visible everywhere (`:focus-visible`, 3px offset, white outline on dark).
- All state changes are readable in text; none relies on colour or movement.
- `prefers-reduced-motion` removes transitions, the character breathing and the scene
  animation, and shows the static composition.

## 8. Not verified in this pass

- No automated interaction test suite exists in the repository. Interactions were driven
  manually in the browser preview; see `35_FINAL_VISUAL_AND_TECHNICAL_QA.md` for what was
  exercised and what could not be.
