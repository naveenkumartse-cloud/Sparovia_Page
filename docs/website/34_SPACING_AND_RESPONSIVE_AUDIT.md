# 34 — Spacing and Responsive Audit

**Date:** 6 December 2026
**Evidence:** measured in the running production build (`.qa/round2/*.png`, DOM
measurements recorded below).

---

## 1. Spacing system after the audit

| Token / block | Before | After |
|---|---|---|
| `--section-y` | `clamp(4.5rem, 3rem + 6vw, 8.5rem)` → up to 136px per side | `clamp(3.25rem, 2.25rem + 4vw, 5.75rem)` → up to 92px |
| `.section--tight` | `clamp(3rem, 2rem + 3.5vw, 5rem)` | `clamp(2.5rem, 1.9rem + 2.4vw, 3.75rem)` |
| `--header-h` | 72px | 66px |
| Hero block | up to 4.5rem top / 5.5rem bottom | up to 3.75rem / 3.5rem |
| Product hero | up to 5.5rem / 3rem | up to 3.5rem / 2.5rem |
| About hero | up to 5.5rem / 3.5rem | up to 3.5rem / 3rem |
| Capability chapter | up to 4.5rem per side | unchanged (4.5rem is the longest chapter; it carries a full product object) |
| Story section | 520vh | 420vh |
| Story frame | `max-height: 70vh` | `min(78vh, 660px)` |

The reductions were targeted, not uniform: the hero, the product and about heads and the
dark stage carried the most wasted space. Chapter internals (heading → lede 1.1rem,
lede → points 1.3rem, points → guardrail 1.3rem) were left alone because they were
already tight.

Effect on the homepage: removing 500vh from the story section and ~40–90px from each of
the nine light sections shortens the page by roughly one third without removing content.

## 2. Typographic spacing

- Display: `clamp(2.9rem, 1.55rem + 4.7vw, 5.4rem)` at 13ch max, `line-height .97`.
- Section `h2`: `clamp(1.7rem, 1.42rem + 1.25vw, 2.4rem)` via `--display-sm`.
- Lede: `clamp(1.1rem, 1.03rem + .34vw, 1.3rem)`, max 44–48ch in two-column chapters.
- Nothing below 0.62rem is used for read copy; mono annotations at 0.58–0.68rem are
  non-essential labels only.

## 3. Responsive matrix (measured)

| Viewport | Document width | Horizontal overflow | Hero stage | Notes |
|---:|---:|---|---|---|
| 1440 | 1425 | none | 1104 × 460, 4 zones | Characters at full scale; owner clear of the record |
| 1024 | 1009 | none | scales with column; 4 zones retained | About scene 505 × 316 |
| 768 | 753 | none | 691 × 336, two columns (record + surfaces), visitor row | Added in this pass: the single-column stack was too wide |
| 390 | 375 | none | 335 × 557 stack | Full-width buttons under 520px |
| 360 | 345 | none | 335 × 557 stack | No clipped labels; comparison tags outside the clip |

Breakpoints in use: 1280 (owner gutter, legacy), 1150 (context character), 1024/1000
(chapter padding, product map), 960/900 (two-column → one), 860 (header menu, story
static), 820 (stage compact), 640/560/520/430/360 (fine type and button rules).

## 4. Defects found and fixed during this audit

1. **Hero record card floated above the desk.** The card was positioned relative to the
   desk, so its `bottom: 30%` resolved inside a 30%-tall element. Fixed with
   `bottom: calc(100% - 2px)` and a higher `z-index` on the desk so the figure stands
   behind it.
2. **Owner overlapped the record's text.** Moved to the desk zone at 58% width, card
   inset to the right 74% of the zone.
3. **Shopfront arch too tall** (24% → 58% height), competing with the record. Reduced to
   58% height starting at the ground line.
4. **Stage label text too small** at 1104px wide (0.46–0.6rem). Raised to 0.52–0.76rem,
   and the record rows restacked as label-over-value so the values are readable.
5. **Comparison labels clipped** by the after-layer's `clip-path` at 360px. Moved into an
   overlay outside both layers.
6. **3D fallback poster tiny** (460px max inside a 592px frame, and a grid
   `place-content: center` that collapsed the SVG's percentage width). Fixed to flex,
   `max-width: 620px`, and a redrawn six-beat composition.
7. **Inline SVG connectors painted as black wedges** on the dark stage — open paths had no
   `fill="none"`. Fixed.
8. **Story inactive steps at 0.34 opacity** — unreadable. Raised to 0.52.

## 5. What was not done

- No formal vertical-rhythm scale (4/8px) was retrofitted across every component; the
  existing rem-based system was tightened instead, which keeps the change reviewable.
- 200% browser zoom was not exercised in this pass.
- No automated visual-regression baseline exists for these screenshots.
