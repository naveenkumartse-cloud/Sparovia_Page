# 19 — Brand Identity & Logo Integration

**Status:** IMPLEMENTED — official logo integrated in header, footer, favicon, app icons and social image.
**Date:** 5 December 2026

## 1. Source asset

The owner supplied one logo attachment. It is the only logo asset in the workspace; the
earlier site did not contain it and used a hand-built SVG approximation of the mark.

| Property | Value |
|---|---|
| File | `.cloud-attachments/5f68188…5072f.webp` |
| Format | WebP, lossless-quality, ICC profile present |
| Dimensions | 1600 × 533 px (3.00 : 1) |
| Colour | RGBA, genuine transparency (corner alpha 0) |
| Size | 114,444 bytes |
| Contents | Full horizontal lockup: symbol + “SPAROVIA” + “BUSINESS EXPERIENCE PLATFORM” |
| Symbol bounds | x 64–467, full height (≈403 × 516) |
| Wordmark bounds | x 473–1572, y 17–505 |
| Background | Transparent; designed for light surfaces |

No dark/reversed variant, standalone symbol file or vector source was supplied. The
asset is a complete lockup, not a single symbol.

## 2. Integration files

| File | Purpose |
|---|---|
| `public/brand/sparovia-logo.webp` | Untouched original — the brand source of truth (114 KB) |
| `public/brand/sparovia-logo-480.webp` | Responsive display asset, 480 × 160, 23.9 KB |
| `public/brand/sparovia-logo-960.webp` | Retina display asset, 960 × 320, 60.1 KB |
| `public/brand/sparovia-symbol.png` | Symbol-only crop with clear space, used only to build icons |
| `public/favicon-32.png`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` | Browser/app icons |
| `public/og.jpg` | 1200 × 630 social image: official lockup on the site’s paper surface |
| `src/components/ui/Logo.astro` | Renders the lockup with responsive `srcset` and accessible link name |

The old `public/favicon.svg` (a recreated approximation of the mark) was removed.

## 3. Placement

| Location | Variant / size |
|---|---|
| Header (all routes) | Lockup, 38 px high (114 px wide) on white |
| Header ≤560 px | Lockup, 30 px high (90 px wide) |
| Footer (all routes) | Lockup, 40 px high on `--mist` |
| Browser tab | Symbol icon, 32/192 px PNG |
| iOS home screen | 180 px white rounded tile |
| Social sharing | Lockup centred on 1200 × 630 paper-coloured canvas |
| Contact / 404 / Product / Pricing / About | Header and footer lockup (shared components) |

The logo is **not** placed on the dark cobalt stage: no reversed variant exists, and placing
the light-surface lockup on navy would damage legibility or require recolouring.

## 4. Rules applied

1. **No distortion.** Width always follows the 1600:533 ratio; only height is set.
2. **No recolouring.** Original gradients (`#1F6BF0 → #7A2BE2 → #D400D6`-range) are preserved,
   including violet transitions. The UI palette still excludes violet; the mark is exempt
   because it is the supplied identity, not a UI accent.
3. **No redraw.** The SVG approximation was deleted rather than maintained alongside the real
   asset.
4. **Clear space.** The asset’s own transparent margin supplies breathing room; the anchor
   adds no crop.
5. **Legibility.** 38 px header height keeps the wordmark readable; the embedded tagline is
   small at that size but intact. The footer uses 40 px.
6. **No effects.** No shadows, strokes, glows, rotations or blend modes on the mark.
7. **Favicon adaptation.** The full lockup is illegible at 16–32 px, so the supplied symbol is
   cropped with 10% padding for icons. This is a size adaptation of the same artwork, not a
   new mark, and the full lockup remains the primary identity.

## 5. Brand relationship to The Quiet Instrument

The logo is saturated and gradient-led. The site keeps it as the single loud element on an
otherwise restrained paper surface. Cobalt `#315FEA` remains the UI accent, closest to the
mark’s blue; magenta `#C206C9` remains reserved for AI states. The logo’s violet transitions
are not promoted into the interface palette.

## 6. Verification

- Header image loads from the 480 w candidate (`currentSrc` verified), 114 × 38 at 1440,
  90 × 30 at 360.
- Footer lockup renders on `--mist`.
- Icons return 200 with `image/png`.
- `og.jpg` is 1200 × 630, 42.7 KB.
- Original file byte-for-byte identical to the attachment copy.
- Logo addition increased initial transfer by ~24 KB (480 w) instead of 114 KB.

## 7. Outstanding owner decisions

- A reversed/monochrome lockup would allow the logo on the dark stage and in the footer if the
  footer ever returns to navy.
- A vector (SVG) source is recommended for crisp future scaling and smaller payload.
- Favicon symbol crop should be confirmed by the owner as an approved small-size variant.
