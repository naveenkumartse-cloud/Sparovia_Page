# 04 — The Living Business: Hero Storyboard

**Status:** PROPOSED for owner approval. No scene has been implemented.
**Scope:** the homepage hero only. The five scenes are one continuous story about a small
business, told in one place, with the visitor in control.

---

## 1. Three composition concepts (evaluated, one recommended)

The locked decision is "an integrated miniature business world, not a traditional split hero".
Three genuinely different compositions were developed and scored 1–5 against the brief's criteria.

### Concept A — Integrated diorama with a typographic window *(recommended)*

The room is the hero's full width and bleeds off the right edge. The headline is set into the
wall's negative space in the upper-left, over the room's quiet area (no furniture under it). The
support line sits directly under the headline, still inside the scene's air. A single primary
action sits at the floor line's left, where the eye leaves the type and enters the room. Scene
navigation is a **timeline rail** along the bottom, drawn as five frames of the same room.

```
┌──────────────────────────────────────────────────────────────┐
│  Your business, understood once.           [ wall / window ] │
│  Used everywhere.                                            │
│  One approved record …                     [shelf] [counter] │
│  [ Watch the story → ]        [desk + owner]      [visitor]  │
│────────────────────────── floor line ────────────────────────│
│ 01 scattered │ 02 context │ 03 connected │ 04 review │ 05 ask│
└──────────────────────────────────────────────────────────────┘
```

### Concept B — Cinematic title card over a full-bleed room

The room fills the entire first screen; the headline is a title card in the lower-left with a
scrim; the controls sit under the card. The five scenes are framed like shots, with letterboxing.

### Concept C — Object-first zoom

The hero opens on one object (the business record) filling the frame, with the headline beside it;
as the story advances the camera pulls back to reveal the room and the people.

### Evaluation

| Criterion | A | B | C |
|---|:--:|:--:|:--:|
| Originality | 5 | 4 | 5 |
| Brand fit (calm, editorial, business) | 5 | 3 | 4 |
| Business relevance (work visible at first glance) | 5 | 4 | 3 |
| Readability of copy | 5 | 3 (scrim over image) | 4 |
| Visual hierarchy | 5 | 4 | 4 |
| Responsive adaptability | 5 | 2 (letterboxing wastes mobile height) | 3 (zoom needs a lot of vertical scene) |
| Animation feasibility with SVG/CSS | 5 | 5 | 3 (large camera pull needs heavy layer scaling) |
| Performance | 5 (one scene, transform-only) | 5 | 4 |
| Accessibility (text over imagery, reduced motion) | 5 | 3 | 4 |
| **Total** | **45** | **35** | **35** |

**Recommendation: Concept A.** It satisfies "integrated" without sacrificing legibility: type sits
in genuine empty architecture, not over busy artwork or a scrim. Its control rail gives the story
a film-like grammar, and the same composition degrades cleanly to a per-scene mobile framing.
Concept B was rejected because a scrim over a miniature world makes both the copy and the craft
muddy, and letterboxing wastes the one screen that matters. Concept C's opening object is
beautiful but delays the point: a visitor would see a piece of paper before seeing a business.

---

## 2. Scene grammar (shared by all five)

- **ViewBox:** `0 0 1440 780`; safe area for type: x 96–640, y 150–520.
- **Stations:** desk/owner x 170–600, record/shelf/team x 600–960, counter/screen/visitor
  x 960–1340.
- **Floor line:** y ≈ 560 at the back wall, y ≈ 700 at the front edge.
- **Light:** upper-left window; shadows to the right and slightly down.
- **Camera:** expressed as `--cam` (scale) + `--cam-x/y` (translate) on a single `<g>`; only
  transforms animate. No layout animation.
- **Palette:** `--studio` wall, `--studio-deep` floor, `--wood` furniture, cobalt for the
  approved object and the live screen, magenta for the AI suggestion only, green for published.
- **People:** owner, team member and visitor at one scale, feet on the floor line.
- **Text in scene:** mono station labels only ("the record", "the site", "the tray").

A rendered storyboard of all five frames is provided at
`docs/website-redesign/assets/storyboard.svg` (open it in a browser to review).

---

## 3. The five scenes

### Scene 01 — A business with scattered information

- **Narrative purpose:** make the problem visible before it is explained. Nothing is broken; it
  is just *apart*.
- **Environment:** early daylight. The desk is cluttered. The pinboard holds six overlapping notes;
  a folder of photographs sits on the shelf; a phone shows a message; the counter's screen is
  dark and dusty; a printed service list is taped to the wall beside a different, older one.
- **Objects and positions:** six notes on the board (staggered, two overlapping), loose paper on
  the desk, a photo folder on the shelf, a dark monitor at the counter, a paper tray with nothing
  in it.
- **Characters:**
  - Owner sits/stands at the desk, holding two papers, looking between them — the "which one is
    right?" beat.
  - Team member stands at the shelf, trying to fit a folder into an over-full row, then looks
    toward the desk.
  - Visitor is outside the frame's right edge or a faint silhouette at the doorway; not yet a
    participant.
- **Animation sequence (≈5.2 s):**
  1. Camera settles from 1.04 → 1.0 over 600 ms (the room "arrives").
  2. Notes settle with a 60 ms stagger, each a 4 px drop and fade-in.
  3. Owner lifts paper A, glances at paper B, head turns 8°; a small shoulder drop on the exhale.
  4. Team member pushes the folder; it stops short; a second attempt.
  5. A phone notification glow pulses once at the desk, then fades.
- **Transition out:** the two papers in the owner's hands lift 12 px and begin to drift toward the
  centre; the camera starts a slow push.
- **Duration:** 5.2 s. **Caption:** "The same business, in five places. Every version is true, and
  none of them agree."
- **Accessibility:** static frame shows the clutter, the owner holding two papers and the team
  member mid-reach. Caption is the complete idea in words.
- **Mobile:** camera frames the desk and board only (x 120–700), owner at 80 px wide, notes at the
  top third; the team member is cropped out.

### Scene 02 — Business Context is established

- **Narrative purpose:** show the act of bringing information together and *approving* it. This is
  "Business Context First", not a settings screen.
- **Environment:** same room, brighter. The desk is cleared except for one sheet. The pinboard's
  notes are being taken down; the string between pins is removed.
- **Objects and positions:** the scattered notes travel to the centre of the desk and stack into a
  single record sheet; the record gains a cobalt header line; a green approval stamp lands on it;
  an unverified note (folded, marked with a question mark) stays in a separate tray at the desk's
  edge, clearly not part of the record.
- **Characters:**
  - Owner stands behind the desk, places the last note on the stack, presses the stamp.
  - Team member crosses from the shelf to the desk carrying the folder, sets it down, and turns to
    the record.
  - Visitor remains outside.
- **Animation sequence (≈5.6 s):**
  1. Notes lift off the board one by one (120 ms apart), arc to the desk, and collapse into the
     sheet (400 ms each, ease-out).
  2. The team member walks 3 steps from shelf to desk (contact poses at 0/160/320/480 ms), sets
     the folder down, hands open.
  3. Owner's hand reaches and presses; stamp scale-in 0.7 → 1.08 → 1.0 with a 40 ms impact hold;
     a green ring expands once and fades.
  4. The unverified note is nudged into the side tray; it dims and stays separate.
- **Transition out:** the camera pulls back; thin cobalt rules leave the record and extend toward
  the shelf and counter (they become the connection lines of scene 3).
- **Duration:** 5.6 s. **Caption:** "You review the facts once. The approved version becomes the
  one everything else can trust."
- **Accessibility:** static frame shows the record with the approval stamp and the separate
  unverified tray. No meaning depends on the walk.
- **Mobile:** desk + record fill the frame; team member enters from the left edge; the tray sits
  bottom-right.

### Scene 03 — Supported experiences become connected

- **Narrative purpose:** the approved record supplies the website, content and media. Connection
  is shown by objects *moving into position*, not by an abstract line.
- **Environment:** the shelf becomes the content shelf — three labelled trays (pages, words,
  images). The counter's monitor wakes and shows a page assembling.
- **Objects and positions:** the record stays centre; a sheet slides to the shelf; a photograph
  lifts from the folder into a media frame; three page blocks stack on the monitor in reading
  order; the tray labels align.
- **Characters:**
  - Team member takes the sheet to the shelf, places it in the "pages" tray, then hangs the photo
    in the media frame.
  - Owner stays at the desk, one hand on the record, watching the monitor; nods once.
  - Visitor's silhouette at the doorway becomes slightly clearer (the site now exists to arrive at).
- **Animation sequence (≈5.4 s):**
  1. Three short cobalt rules draw from the record to the three stations (180 ms each, staggered),
     then fade to 30 % — connectors support, never carry, the story.
  2. Sheet travels desk → shelf (420 ms); photo travels folder → frame (420 ms, slight rotation
     settling to 0°).
  3. Monitor blocks assemble top-to-bottom (80 ms stagger), then the live state dot turns green.
  4. Owner nods: head down 6°, up; shoulders settle.
- **Transition out:** the monitor's page becomes the surface the next scene acts on; camera pushes
  right toward the counter. The visitor steps into frame.
- **Duration:** 5.4 s. **Caption:** "The website, the content and the images all read from that
  record — so they can't drift apart."
- **Accessibility:** static frame shows the three stations populated and the monitor live; the
  connector rules are decorative (`aria-hidden`) and the caption states the relationship.
- **Mobile:** a three-beat vertical composition inside one frame: record (top), shelf (middle),
  monitor (bottom). Camera follows the object in motion; only one station is emphasised at a time.

### Scene 04 — AI assists, a human decides

- **Narrative purpose:** the single most misunderstood part of the product. The suggestion appears
  **next to** the work, is reviewed by a person, and becomes a *draft* — never a publication.
- **Environment:** the counter, close. The monitor shows a content field. A magenta suggestion card
  floats at the team member's shoulder height, tethered to the field by a short rule.
- **Objects and positions:** suggestion card (magenta hairline, label "suggestion"), the content
  field on the monitor, a draft badge (amber), the publish key (cobalt, on the counter, unlit) and
  the live-state dot (green, currently on the *previous* published version).
- **Characters:**
  - Team member reads the suggestion, tilts head, then turns to the owner and gestures to it.
  - Owner leans in, reads, considers (brow state "thinking"), then presses **Accept into draft**.
  - The suggestion card folds into the field; the draft badge appears; the publish key stays unlit.
- **Animation sequence (≈5.8 s):**
  1. Suggestion card rises 16 px and fades in over 260 ms; the tether rule draws in 180 ms.
  2. Team member turns 12° toward the owner; one hand gesture toward the card.
  3. Owner leans in (torso 4° forward), pauses 600 ms with a visible thinking beat (two brow
     states), then reaches and presses.
  4. Card collapses into the field (300 ms); the field's text updates with a 120 ms highlight; the
     amber "draft" badge fades up; the green live dot does **not** change; the publish key does
     **not** light.
- **Transition out:** camera pulls back and slightly up; the draft badge remains visible as the
  room widens; the publish key is now the brightest object on the counter, waiting.
- **Duration:** 5.8 s. **Caption:** "A suggestion is grounded in the approved facts. Accepting it
  changes a draft. Publishing stays a separate decision."
- **Accessibility:** the static frame shows the magenta card, the amber draft badge and the unlit
  publish key; a visually hidden sentence states "the site is still showing the previously
  published version". No pulsing magenta.
- **Mobile:** counter + two characters close; the suggestion card sits above the monitor, never
  off-frame; the publish key is in the lower third.

### Scene 05 — A customer reaches the business

- **Narrative purpose:** the outcome is a person, not a metric. The site is real, the enquiry is
  genuine, the lead arrives.
- **Environment:** the room at its most composed: desk clear, trays aligned, monitor live, counter
  lit, a warm lamp on. The doorway is open.
- **Objects and positions:** the visitor at the counter with a phone; the enquiry form on the
  monitor; an enquiry card travels from the visitor's phone to the tray; the tray counter changes
  from 0 to 1; the owner turns from the desk; the live dot stays green.
- **Characters:**
  - Visitor walks two steps in, looks at the monitor, types with a thumb, hesitates, sends, then
    looks up at the owner.
  - Owner turns from the desk toward the counter, nods, and lifts a hand in acknowledgement.
  - Team member looks up from the shelf, then returns to work.
- **Animation sequence (≈6.4 s):**
  1. Camera pulls to the widest framing of the sequence (1.0), the visitor entering from the right
     edge (steps at 0/180/360 ms).
  2. Visitor's thumb taps twice; a small "sent" tick appears on the phone (240 ms).
  3. Enquiry card travels phone → tray along a slight arc (900 ms, ease-in-out); tray number flips
     0 → 1 with a 160 ms scale pop; the card settles.
  4. Owner turns (200 ms), nods (300 ms), lifts a hand; the visitor mirrors the nod.
  5. All motion settles into the final composed frame; two lamps warm slightly; nothing else moves.
- **Transition out:** none — this is the end. Autoplay stops here; the replay control becomes
  available.
- **Duration:** 6.4 s. **Caption:** "A visitor understands the offer and sends a real enquiry. It
  arrives as a lead — not a click."
- **Accessibility:** the final frame is the canonical static poster for the whole hero. Under
  reduced motion or no JS, this frame is shown with all five captions available in text.
- **Mobile:** the counter and the visitor fill the frame; the tray is visible at the bottom-right;
  the owner is a half-figure at the left edge, turning.

---

## 4. Timeline, easing and autoplay

| Segment | Duration | Easing |
|---|---:|---|
| Scene settle | 600 ms | `cubic-bezier(0.16, 1, 0.3, 1)` |
| Object travel | 420–900 ms | ease-in-out for carries; ease-out for arrivals |
| State change (stamp, badge, tick) | 200–400 ms | ease-out with a 40 ms hold at peak |
| Scene cross-fade | 700 ms | linear cross-fade of camera + caption |
| Caption change | 240 ms fade | ease |
| **Autoplay total** | **≈28 s** | one pass, then stop |

- Autoplay starts only when the hero is ≥ 40 % visible and the tab is visible, and only if
  `prefers-reduced-motion` is not set and the visitor has not interacted with the controls.
- Any control interaction pauses autoplay permanently for the session (the play button resumes).
- Offscreen (IntersectionObserver < 0.15) or hidden tab: pause the timer; do not fast-forward.
- Reduced motion: no autoplay; scene 5 shown; all captions readable in an ordered list.
- No scroll hijacking, no scroll-linked scene changes, no auto-advance after the final scene.

---

## 5. Controls

| Control | Behaviour | Accessibility |
|---|---|---|
| Play / Pause | Starts or pauses autoplay from the current scene; label changes ("Play the story", "Pause", "Replay the story") | `<button>` with visible text + `aria-pressed` on pause state; 40 px min height |
| Replay | At the end, restarts from scene 1 | Same button, label changes; focus stays on it |
| Scene 1–5 | Jumps to that scene and pauses autoplay | `<button aria-pressed>` inside `role="group" aria-label="The five scenes"`; roving arrow-key support within the group |
| Caption | Describes the current scene | `aria-live="polite"` on one region; the caption is not announced on every autoplay tick at a high rate — it updates at scene boundaries only |
| Progress | Five-segment indicator with the current segment filled | `aria-hidden`; the pressed state of the buttons carries the information |

Keyboard order: headline → primary action → secondary action → scene group → play/pause. The scene
group supports Left/Right/Home/End. Focus rings are 2 px cobalt on the warm studio surface with a
1 px white inner ring where the surface is dark.

---

## 6. Static and no-JS fallback

- Server-rendered HTML contains the **final composed frame** of scene 5 as a complete SVG, the
  headline, support line, both actions and **all five captions** in an ordered list styled as a
  compact screen-reader-and-reader-visible story.
- Without JavaScript the controls are either removed from the tab order or rendered as the static
  story; no dead controls.
- Under reduced motion the same final frame is shown, with the caption list visible and no timer.
- If the scene module fails to load, a 700 ms safety timer reveals the static story (the current
  site already uses this pattern for reveals; keep it).

---

## 7. Mobile storyboard (390 px)

The scene does not shrink. Each scene has its own crop and cast:

| Scene | 390 px framing | Cast visible | Caption placement |
|---|---|---|---|
| 01 | Desk + pinboard, tight; notes at the top, owner centre | Owner | Below scene |
| 02 | Desk + record + tray; team member enters from the left edge | Owner, team | Below scene |
| 03 | Vertical three-beat: record, shelf, monitor | Team + owner's hand | Below scene |
| 04 | Counter, monitor, both faces in profile | Owner, team | Below scene |
| 05 | Counter + visitor + tray; owner half-figure left | Visitor, owner | Below scene |

- Scene window 4:5, minimum 320 × 400 px; figure ≥ 72 px at the shoulder.
- Controls: five numbered buttons on one horizontally scrollable rail with snap; play/pause below
  it, full width. No hover-only affordances.
- The caption is always visible (not overlaid), so the story survives a paused frame.

---

## 8. Character performance sheet (scene by scene)

| Scene | Owner | Team member | Visitor |
|---|---|---|---|
| 01 | Holds two papers, looks between them, exhales | Reaches to fit a folder, looks to desk | Absent / faint silhouette |
| 02 | Places last note, presses stamp, stands back | Walks shelf → desk, sets folder down, turns | Absent |
| 03 | Hand on record, watches monitor, nods | Carries sheet, hangs photo, aligns tray | Silhouette at door |
| 04 | Leans in, thinking beat, presses Accept | Reads card, turns to owner, gestures | Absent |
| 05 | Turns, nods, lifts hand | Glances up, returns to work | Enters, types, sends, looks up, nods |

Every action above has a prop or a target. No character moves without one.

---

## 9. Final state (the poster frame)

The room is composed: clear desk with the approved record centred and stamped; three aligned trays
on the shelf; a lit monitor showing the published page with a green live dot; the publish key
resting dark; one enquiry card in the tray with the count at 1; the visitor at the counter with a
phone lowered; the owner turned toward them, hand half-raised; the team member working. Two lamps
warm the scene. Nothing moves.

This frame must be able to stand alone as the site's hero image in an Open Graph card, a
screenshot, a reduced-motion view and a no-JS view.

---

## 10. Implementation feasibility notes (for Stage B)

- One SVG component with layers: architecture, stations, props, three rigs, effects. Scene state
  is `data-scene` on the root; all motion is CSS keyframes + transforms gated by that attribute.
- No layout-affecting animation; only `transform`, `opacity` and `clip-path` on small elements.
- Camera is three CSS custom properties on one `<g>`; total transform work is one layer.
- Rig state is a small set of data attributes (`data-pose`, `data-gaze`, `data-mood`, `data-prop`),
  with CSS transitions of 200–400 ms; walking uses a 4-keyframe cycle on the slot `translate`.
- Idempotent init on `astro:page-load`; teardown on `astro:before-swap`; scene timer stored on the
  component root, never on `window`.
- Budget: ≤ 18 KB gz additional CSS/JS for the hero; the SVG is inlined HTML but must not exceed
  ~30 KB raw for the five frames (shared architecture, per-scene prop groups).
