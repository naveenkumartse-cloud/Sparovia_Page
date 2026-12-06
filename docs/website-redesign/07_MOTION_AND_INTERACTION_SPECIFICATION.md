# 07 — Motion and Interaction Specification

**Status:** PROPOSED for owner approval.
**Principle:** motion exists only where a relationship, action or state change would otherwise need
a paragraph. Nothing on this site may loop for decoration, and nothing may depend on motion to be
understood.

---

## 1. Motion principles

1. **One meaning per movement.** Scattered→approved, draft→published, before→after, arrived→
   received. If a movement has no state behind it, it is deleted.
2. **The type never moves for effect.** Headlines do not slide, scale or fade on scroll; they are
   already there.
3. **Native scroll is never hijacked.** No scroll-jacking, no wheel interception, no pinned
   full-screen sequences, no forced scroll to advance a story.
4. **Short for utility, longer only for meaning.** Router 160 ms; micro-feedback 120–200 ms;
   story beats 200–900 ms; the whole hero ≈ 28 s and only when autoplay is on.
5. **Everything settles.** Every animation ends in a stable, describable frame. No infinite float,
   pulse or marquee.
6. **Reduced motion is a first-class state.** The composed frame is always available; no content is
   only in an animation.
7. **Transform and opacity only** for animation, except small `clip-path` on the image comparison.
   No animated `height`, `top`, `margin`, `filter` or `box-shadow`.
8. **Pause offscreen.** No timer runs when the component is not visible or the tab is hidden.

---

## 2. Motion by experience

| Experience | Motion | Duration / easing | Why |
|---|---|---|---|
| Global page transition | Cross-fade of page content; header/footer stay put | 160 ms linear | Polish, not storytelling |
| Home hero | Five scenes, camera + object + character performance | 5.2 / 5.6 / 5.4 / 5.8 / 6.4 s; 600–900 ms moves; `cubic-bezier(0.16,1,0.3,1)` | The product idea, told once |
| Home bands | Content reveal on first arrival; state demos on interaction | 600 ms reveal, 16 px rise | Orientation, not decoration |
| Home AI demo | Suggestion card in → accept → draft badge | 260 ms in, 300 ms collapse | Human gate is the point |
| Image Studio | Divider follows pointer/keyboard | 0 ms (direct manipulation), 120 ms tag fade | Comparison must feel immediate |
| Publish demo | Draft → gate → published | 420 ms gate pass, 240 ms badge | Explicit state change |
| Enquiry demo | Card travels to the tray; count increments | 900 ms travel, 160 ms pop | Arrival is the meaning |
| Product demos | Local state feedback only: reorder snap, field focus, suggestion, publish | 120–320 ms | The demo is the product |
| About | Fragments assemble into structure, once | 1.2 s total, 60 ms stagger | One metaphor, one movement |
| Pricing | Billing switch updates values | 120 ms colour, 160 ms value cross-fade | Immediate, restrained |
| Contact | Error reveal, result reveal, focus movement | 160 ms | Clarity |
| 404 | None | — | A dead end should be still |
| Mobile menu | Panel open/close | 180 ms | Familiar |

---

## 3. Hero scene timeline (summary — full per-scene detail in `04`)

| Beat | Time | Motion |
|---|---:|---|
| Scene 1 in | 0–600 ms | Camera settles 1.04 → 1.0; notes drop in with 60 ms stagger |
| Scene 1 beat | 600–3200 ms | Owner compares two papers; team member pushes a folder |
| Scene 2 in | 5200 ms | Notes arc to the desk; stamp; unverified note stays apart |
| Scene 3 in | 10800 ms | Record → three stations; photo hung; monitor assembles |
| Scene 4 in | 16200 ms | Suggestion card; owner leans, thinks, accepts; draft badge |
| Scene 5 in | 22000 ms | Visitor enters, sends; enquiry card to tray; owner acknowledges |
| End | 28400 ms | Everything settles; autoplay stops; Replay available |

If the visitor chooses a scene, the timer stops and that scene plays its 700 ms entrance from the
current frame; it does not replay the whole story.

---

## 4. Interaction states (every interactive element)

| State | Visual | Behaviour |
|---|---|---|
| Default | Hairline border, ink text | — |
| Hover (pointer only) | Border darkens, background lifts one step | No layout shift; no transform on text |
| Focus-visible | 2 px cobalt ring, 3 px offset; white inner ring on dark surfaces | Always visible; never obscured by the sticky header (`scroll-margin-top`) |
| Pressed (`aria-pressed`) | Cobalt fill, white text; status chips use their own tint | State is also exposed semantically |
| Active/selected (scene, plan, billing) | Fill or 2 px accent rule | One selected item per group |
| Disabled | 45 % opacity, `aria-disabled`, no pointer | Never used to hide a valid action; used only when a state makes an action impossible |
| Error | `--danger` border + text, `aria-invalid`, `aria-describedby` | Error text is programmatic and visible |
| Success | `--success` text + a word ("Prepared", "Copied") | Never colour alone |
| Busy | Static "Preparing…" text, no spinner loop | No indefinite animation |

Target size: ≥ 44 × 44 px for primary controls on touch, ≥ 24 × 24 px minimum for all (WCAG 2.5.8).
Current hero scene buttons are 38 px high — acceptable, but the redesign uses 40 px.

---

## 5. Controls and announcements

| Control | Semantics | Announcement |
|---|---|---|
| Scene buttons 1–5 | `role="group"` + `aria-label` + `button aria-pressed` | On press, the caption region (`aria-live="polite"`) updates with the new caption |
| Play / Pause / Replay | One `<button>` whose label changes | Label change is the announcement; no separate live region |
| Billing switch | Two `button aria-pressed` in a labelled group | A polite live region states "Annual billing selected" |
| Before/after slider | `<input type="range">` with label, plus pointer dragging on the frame | `aria-valuetext` expresses "Enhanced image 52 percent visible" or equivalent |
| Contact form | Native labels, `required`, `novalidate` + JS validation, error paragraphs tied by `aria-describedby` | Status region announces prepared/copied/validation summary |
| Mobile menu | `<details>` / `<summary>` | Native expanded state |

Rules:

- No `aria-live` on a container that updates faster than a person can read. The hero announces at
  scene boundaries only.
- Autoplay changes are not announced repeatedly; the visitor can read the caption at rest.
- Focus never moves automatically except: form invalid → first invalid field; form valid → result
  heading; route change → new `<h1>`/`main`.
- `scroll-behavior: smooth` is used only for in-page anchors and is disabled under reduced motion.

---

## 6. Lifecycle and cleanup

Every module follows the contract in `06` §2:

- init on `astro:page-load`, scoped to the current document, guarded by `root.dataset.bound`;
- teardown on `astro:before-swap`: clear intervals/timeouts, disconnect observers, remove window
  listeners, remove pointer listeners;
- no module-scope DOM references;
- no `setInterval` without a stored id on the component root;
- an IntersectionObserver pauses the hero at < 15 % visibility and resumes only if autoplay was
  running and the visitor has not paused it;
- `document.visibilitychange` pauses; on return, it resumes only under the same condition;
- navigating away disposes everything; returning to Home starts a fresh, stopped scene 1 with the
  static story available.

### Idempotency test (QA)

A QA-only counter in the init function logs `init:<component>`; repeated Home ↔ Product navigation
must show exactly one init per visit and zero duplicate intervals (observed by timing scene
advancement: one step per 5–6 s, never two steps at once).

---

## 7. Reduced motion

Under `prefers-reduced-motion: reduce`:

- **Hero:** no autoplay, no scene entrance animations, no character motion. The **final composed
  frame** (scene 5) is shown; all five captions are listed in order beneath the scene; the scene
  buttons still switch the static frame (a state change, not an animation) so the visitor can still
  explore — with no transitions.
- **Reveals:** content is visible immediately; no transform.
- **About:** the composed structure is shown; no assembly.
- **Pricing:** values change without a cross-fade.
- **Image comparison:** direct manipulation only; no fades.
- **Router:** Astro disables view transitions automatically.
- **Smooth scroll:** off.
- **Any 3D/WebGL:** none in this design; nothing to disable.
- CSS `@media (prefers-reduced-motion: reduce)` sets animation/transition durations to 0.001 ms
  globally, and each component additionally has a semantic static state (not merely frozen
  mid-animation).

---

## 8. Performance constraints for motion

- Only `transform`, `opacity` and small `clip-path` animate.
- One composited scene layer; camera movement is three CSS variables on a single `<g>`.
- No `requestAnimationFrame` loop for rendering; the story uses timers at scene boundaries and CSS
  keyframes for the in-scene motion. The one `requestAnimationFrame` is the story chapter's scroll
  measurement, throttled to one per frame and only while scrolling.
- `will-change` is applied to at most the scene layer, and only while the hero is visible.
- No animated blur, drop-shadow, gradient or background-position.
- The hero's own JS budget: ≤ 6 KB gz, no dependency.
- The scene pauses offscreen, on hidden tabs, and after the story ends. A visitor who never looks at
  the hero never pays for its timers.
- Content is server-rendered; motion never gates layout or blocks interaction.

---

## 9. What is explicitly forbidden

- Scroll hijacking, pinned scroll sequences, wheel interception, parallax on every layer.
- Reveal-on-scroll applied to the headline or to every paragraph.
- Infinite loops, floating cards, pulsing glows, gradient shifts, typing effects.
- Animation that moves a character through furniture or slides them between positions.
- Motion that changes the meaning of a state (e.g. auto-publishing, auto-accepting a suggestion).
- Any animation on the 404 page.
