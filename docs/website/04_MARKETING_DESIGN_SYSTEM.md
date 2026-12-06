# 04 — Marketing Design System — The Quiet Instrument

**Status:** IMPLEMENTED (visual review of hero, About, Pricing, mobile hero)
**Source:** owner-locked brand theme + `docs/Sparovia/DESIGN.md` (brand context) + master prompt §6.
**Scope:** this marketing website only. It is not the Admin Panel design system.

## 1. Direction

Light editorial surfaces, cobalt as the primary visual ink, one dark-cobalt 3D stage,
restrained magenta reserved for AI/special signals, Instrument Serif display type against
Inter for reading, hairline rules, numbered sections and generous whitespace.

Avoided: gradient mesh backgrounds, neon glow, glassmorphism on content, generic
SaaS hero blobs, decorative dashboards with invented metrics, random colour accents.

### Colour conflict resolved

`DESIGN.md` v2 names a restrained purple `#7950B8`. The owner's updated locked theme
(attached reference, "No Violet") removes violet and restricts magenta `#C206C9` to AI
and special signals. The newer owner reference wins. No `#7950B8` value exists in the
codebase.

## 2. Tokens (`src/styles/global.css`)

| Token | Value | Use |
|---|---|---|
| `--cobalt` | `#315FEA` | Primary actions, links, brand emphasis |
| `--cobalt-hover` | `#244ED6` | Primary hover |
| `--cobalt-press` | `#1C40B8` | Pressed |
| `--cobalt-tint` | `#EDF2FF` | Quiet brand wash |
| `--ai` | `#C206C9` | AI-only chips, borders, dots |
| `--ai-tint` | `#FBEEFB` | AI suggestion surface |
| `--ink` | `#172033` | Headings and primary text |
| `--ink-soft` | `#475569` | Body text |
| `--ink-faint` | `#64748B` | Notes and labels |
| `--paper` | `#FFFFFF` | Base canvas |
| `--mist` | `#F3F6FA` | Alternating section surface |
| `--line` | `#E3E7ED` | Hairline rules |
| `--line-strong` | `#CBD5E1` | Control and table borders |
| `--success` | `#15803D` | Approved/published |
| `--warning` | `#B45309` | Draft/needs review |
| `--danger` | `#B91C1C` | Validation errors |
| `--stage` | `#08152D` | Dark 3D stage |
| `--stage-ink` | `#F4F7FF` | Text on stage |
| `--stage-ink-soft` | `#A8B7D4` | Secondary stage text |

Contrast check performed by calculation for the common pairs: cobalt/white ≈ 5.7:1,
`--ink-soft`/white ≈ 7.6:1, `--ink-faint`/white ≈ 4.8:1, stage-ink/stage ≈ 16:1.

## 3. Typography

| Role | Family | Size | Notes |
|---|---|---|---|
| Display | Instrument Serif 400 / italic | `clamp(2.5rem, 1.55rem + 4.3vw, 5rem)` | line-height 0.97, tracking −0.024em |
| Section H2 | Instrument Serif | `clamp(2rem, 1.4rem + 2.6vw, 3.3rem)` | italic cobalt phrase as emphasis |
| H3 / UI headings | Inter 550–600 | 0.92–1.3rem | tight but readable |
| Body | Inter Variable | 0.95–1.06rem | line-height 1.65 |
| Lede | Inter | `clamp(1.1rem … 1.3rem)` | max 60ch |
| Eyebrow | Inter 600 | 0.72rem | tracking 0.16em, uppercase, cobalt |
| Mono label | system mono | 0.68rem | tracking 0.08em, uppercase |

Rules: two families only; no more than three weights visible in one block; italic serif
is reserved for the emphasised half of a headline; numerals in prices use the serif.

## 4. Layout and spacing

- Container `1200px`, wide variant `1440px`, gutter `clamp(1.25rem, 4vw, 3rem)`.
- Section rhythm `clamp(4.5rem, 3rem + 6vw, 8.5rem)`.
- Radii: 6 / 10 / 16 / 24px. Pills are used only for status chips, never for primary buttons.
- Borders are 1px hairlines. Shadows are low-contrast and used on floating demos only.
- Two-column product layouts collapse at 900–960px; plans collapse at 960px.

## 5. Components

| Component | Rules |
|---|---|
| Primary button | Cobalt fill, white text, 48px min height, 10px radius, 3px arrow shift on hover |
| Ghost button | Transparent, strong border, mist hover |
| Stage button | White or outlined-on-dark; never cobalt-on-navy |
| Card | White, hairline border, 16px radius; elevation only for interactive demos |
| Chip | Uppercase-free 0.72rem pill; AI variant uses magenta; success variant green |
| Numbered eyebrow | Two parts: index in faint ink, label in cobalt |
| Demo panel | Toolbar + body + actions; always carries an "illustrative" note |
| Table | Hairline rows, mist header, cobalt-tinted recommended column |
| Accordion | Native `<details>`, plus rotates to × |

## 6. Motion

- Reveal: opacity 0 → 1 and 16px rise, 700ms `cubic-bezier(0.16,1,0.3,1)`, staggered ≤ 180ms.
- Micro-interaction: 180–200ms colour/border/arrow transitions.
- Characters: 6.5s breathe, 7.2s blink, 4.6s gesture, 5.4s prop float — only where a
  character carries story meaning.
- 3D: scroll-linked interpolation, no autoplay timeline, paused offscreen.
- All motion disabled under `prefers-reduced-motion: reduce`, with visible content preserved.
- A scroll-reveal fallback guarantees content becomes visible even if an observer is
  throttled (see `13_QA_AND_DEFECT_REPORT.md`, D3).

## 7. Responsive behaviour

| Width | Behaviour |
|---|---|
| ≤ 560 | Single column, stacked CTAs, compact hero panel, cast cards become rows |
| 561–900 | Single-column sections; character decorations reduced or hidden |
| 901–1080 | Two-column hero with narrower panel and character |
| > 1080 | Full editorial grid |

No horizontal scrolling is intended at any width; `overflow-x: clip` prevents accidental
page-level scroll without creating a new scroll container.

## 8. Content design

- Section numbering (01–09) gives the homepage a narrative spine.
- Every demonstration is labelled illustrative in visible text.
- Every commercial caveat is written in the same type scale as the claim it qualifies —
  no hiding disclosures in 10px grey.
- No exclamation marks, no urgency, no invented proof.
