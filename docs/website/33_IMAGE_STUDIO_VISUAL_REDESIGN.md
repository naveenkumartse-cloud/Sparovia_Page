# 33 — Image Studio Visual Redesign

**Date:** 6 December 2026
**Files:** `src/components/home/ImageCompare.astro`, `public/media/*.jpg`,
`.qa/prepare_image_studio.py`
**Evidence:** `.qa/round2/image-studio-1440d.png`, `.qa/round2/image-360.png`

---

## 1. The problem with the old visual

The previous comparison used `FacadeScene.astro` — an illustrated shop facade — with CSS
filters (`blur(2.2px) saturate(.72) contrast(.9)`) on the "before" layer. Three issues:

1. **It was not about image quality.** A drawing has no grain, no resolution and no
   sharpness to recover, so the comparison demonstrated nothing.
2. **It duplicated the illustration language** used elsewhere, adding another unrelated
   picture instead of showing the product's actual subject: a photograph.
3. **The filter pair was a claim without a subject.** "After" was simply the same vector
   with no filter, which reads as decoration.

## 2. What is there now

A single **sample photograph**: a joinery workshop interior in daylight — workbench, hand
tools, oak cabinets, shavings. Chosen because a small-business audience recognises it
immediately, wood grain and tool edges make sharpness legible, and it is not a stock
"team meeting" cliché.

| File | Purpose | Size | Dimensions |
|---|---|---:|---|
| `public/media/image-studio-original.jpg` | Enhanced / web-ready frame | 117,192 B | 1200 × 675, quality 88, progressive |
| `public/media/image-studio-before.jpg` | Deliberately degraded copy | 103,099 B | 1200 × 675, quality 62 |

Both are loaded with `loading="lazy" decoding="async"` and explicit `width`/`height`, so
they never shift layout and never delay first paint.

## 3. How the "before" frame is made

`.qa/prepare_image_studio.py` (reproducible):

1. Normalise the source to 1200 × 675.
2. Resize to 380 × 214 and back up (destroys fine detail).
3. Gaussian blur, radius 2.1.
4. Contrast 0.76, colour 0.72, brightness 1.05.
5. Add ±17 luminance grain, seeded, per pixel.
6. Save at JPEG quality 62.

The result is unmistakably softer, noisier and flatter at a glance, while the subject,
framing and identity are identical. Nothing is added, removed, replaced or "restored".

## 4. Honesty controls

- Visible caption: "Illustrative comparison on a sample photograph — not a customer
  project and not a live processing result."
- Copy says "the left side is a deliberately degraded copy used to show what
  image-quality work changes" — it does not claim a processing run.
- The seven approved operations appear as chips; no eighth operation is implied.
- No progress bar, spinner or "processing complete" state exists.
- Alt text describes what each frame is, including that the left one is degraded.

## 5. Interaction

- Two stacked layers; the enhanced layer is clipped with
  `clip-path: inset(0 0 0 var(--pos))`.
- A native range input (0–100, step 1) drives `--pos`; it is labelled and keyboard usable.
- Pointer dragging on the frame updates the same value with pointer capture;
  `touch-action: pan-y` keeps vertical scrolling available on mobile.
- The divider and grip are `aria-hidden`; the range input carries the accessible name.
- Labels ("Original · noisier", "Enhanced · web ready") were moved **outside** the clipped
  layers in this pass — inside them, the right-hand label was cut in half at 360px.

## 6. Verified

- 1440: the pair renders at 672 × 378, divider at 52%, both labels fully visible.
- 360: the pair renders at 335 × 188, labels intact, slider full width, no overflow
  (document 345px).

## 7. Not verified

- No measured sharpness metric (e.g. MTF) was computed. The claim is deliberately
  qualitative and the visual is labelled illustrative, so no numeric improvement is
  asserted.
