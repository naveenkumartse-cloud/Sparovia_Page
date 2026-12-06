# 09 — 3D Experience Specification

> **Update — 5 Dec, redesign pass.** The scene now has **six** stages, adding explicit
> publishing and genuine enquiry after the AI review gate. All six stages were rendered and
> captured. See `21_3D_STORYBOARD_AND_DESIGN.md` for the current specification; the table
> below describes the earlier five-stage version and is retained as history.

**Status:** IMPLEMENTED — scene boots, canvas renders, stages advance; visual frame not
captured at desktop due to the preview capture limitation.
**Source:** approved 3D storyboard (`docs/05_3D_STORYBOARD.md`) and master prompt §9.
**File:** `src/components/home/StoryStage.astro`

## 1. Concept

"From scattered business information to one connected experience." The scene explains the
product thesis; it is not decoration and contains no product UI screenshots, charts or
invented metrics.

## 2. Stage mapping

| Stage | Scroll progress | Geometry | Meaning |
|---|---|---|---|
| 01 Fragmented information | 0–20% | Seven translucent card planes drift at scattered positions | Identity, services, content, media and enquiries separated |
| 02 Structured Business Context | 20–40% | Cards gather into a ring; a cobalt icosahedron core and wireframe appear | Reviewed information becomes one approved core |
| 03 Connected workflows | 40–60% | Five octahedron nodes fade in around the core; connector lines draw | Supported workflows read from the same context |
| 04 Human review and control | 60–80% | A torus ring and vertical bar form a gate; core rotates behind it | Suggestion waits at a human-controlled gate |
| 05 Composed experience | 80–100% | Cards settle into a shallow grid, core shrinks, gate recedes, camera pulls back | Coherent website content and a genuine enquiry path |

The DOM step list (five `<li>` items) uses the same copy. The canvas is `aria-hidden`;
no meaning exists only in WebGL.

## 3. Engine and geometry

- `three` 0.187.0, imported dynamically (`await import('three')`) only when needed.
- Procedural only: `BoxGeometry`, `IcosahedronGeometry`, `OctahedronGeometry`,
  `TorusGeometry`, `EdgesGeometry`, `WireframeGeometry`. No model downloads, no textures.
- Lighting: ambient `#8EA6FF`, directional white, one magenta point light (restrained).
- Materials: standard with low metalness; wireframes and lines for structure; all
  transparent elements fade rather than pop.
- Camera: perspective 42°, start `(0, 1.1, 9.2)`, dolly toward the core in stage 2 and back
  out in stage 5; slight orbital yaw follows scroll progress, not the pointer.

## 4. Scroll behaviour

- Native document scroll. The section is 420vh tall on desktop; the inner stage is sticky
  at `top: 0` with `height: 100svh`.
- Progress is computed from the section's bounding rect; an eased value prevents jitter.
- The active step and a live caption update at five thresholds.
- No wheel interception, no scroll snapping, no horizontal translation.

## 5. Loading and performance

| Concern | Implementation |
|---|---|
| Initial payload | No Three.js in the initial JS; chunk is separate |
| Trigger | Proximity (`< 600px` from viewport) on scroll, plus IntersectionObserver if available |
| Chunk size | 753,251 B raw / **191,189 B gzip** (target ≤ 220 KB gzip) |
| Device pixel ratio | `min(devicePixelRatio, 1.75)` |
| Offscreen rendering | Render loop checks the section rect every frame and stops drawing outside a 200px margin |
| Mobile | Canvas and scroll animation disabled ≤ 860px; static poster shown |
| Reduced motion | Boot skipped; loop stopped if the preference changes |
| WebGL failure | `catch` keeps the static poster and logs a warning; page function is unaffected |
| Resize | `ResizeObserver` on the frame; renderer and camera aspect updated |

## 6. Fallback composition

`story-poster` is an inline SVG: six cards connected to a rotated core with a cobalt→magenta
gradient, on the dark stage. It is visible until the renderer reports ready and remains for
mobile, reduced motion and WebGL failure. A visible note states that the scene is decorative
and that the story is written out in text.

## 7. Accessibility

- Canvas `aria-hidden="true"`; no focusable 3D controls.
- Semantic list carries stage titles and descriptions.
- Auto-updating caption uses `aria-live="polite"`; it is not the only copy.
- Contrast of stage text: `#F4F7FF` on `#08152D` ≈ 16:1; secondary `#A8B7D4` ≈ 9:1.
- Scroll never traps the user; the page can be read top-to-bottom with the section ignored.

## 8. Verification performed

| Check | Result |
|---|---|
| Three.js chunk requested only after proximity | VERIFIED (resource entry appears after scroll) |
| Canvas sized to frame (567×567 at 1440) | VERIFIED |
| `is-ready` class applied | VERIFIED |
| Stage counter advances 01 → 02 → 04 → 05 while scrolling | VERIFIED |
| Stage headline contrast fixed (was ink on navy) | VERIFIED via computed colour `rgb(244,247,255)` |
| Static fallback DOM present | VERIFIED |
| Reduced-motion boot skip | VERIFIED by code path; not exercised with an OS profile |
| Visual appearance of rendered 3D | NOT VERIFIED — desktop capture unavailable in this environment |
| Frame rate / INP of the scene | NOT MEASURED |

## 9. Known risks

- On low-end GPUs, the transparent layered planes may cost more fill rate than the budget
  assumes. Mitigation: DPR cap, one scene, no post-processing, no shadows.
- The scroll-linked section is 420vh; on very short laptop viewports the sticky copy column
  could feel dense. The copy column is capped by `100svh` and the step list is compact.
- No fallback image for the canvas is needed because the poster is always in the DOM.
