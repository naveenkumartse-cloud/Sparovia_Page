# 22 — Character Design & Animation

**Status:** IMPLEMENTED — seven poses, gaze, reactions; cast and scene placements inspected.

## Family construction

One shared construction for all three roles: 240 × 376 viewBox, head 76 × 86 at the same
baseline, equal torso and limb proportions, 2.4 px facial line weight, round-capped 15 px arms,
identical eye and brow geometry, one skin/shade pair per role, flat fills with a single shadow
ellipse. Hair, clothing and props distinguish the roles without changing the drawing system.

| Role | Identity | Palette | Props |
|---|---|---|---|
| Owner | Small-business owner | Cobalt jacket, white collar | Record, approval card, phone |
| Team member | Content/operations | Navy top, magenta lanyard detail | Laptop, tablet |
| Visitor | Customer | Pale shirt, cobalt bag/phone | Phone, bag |

## Poses

`idle`, `point`, `working`, `reviewing`, `approving`, `discovering`, `browsing`, `enquiry`.

- **Reviewing** holds a tablet at chest height, head tilted down, gaze down, neutral mouth.
- **Approving** holds a signed card with a green check, wider smile.
- **Discovering** raises a hand to the brow, torso tilted, gaze to the side.
- **Browsing** holds a phone, head down.
- Pointing, working and enquiry retain their earlier construction.

## Gaze and expression

- Pupils shift via `--gaze-x/--gaze-y` (left, right, down) with a 0.5 s ease.
- Head tilt is per-pose (`--head-tilt`), 3.5° down when reviewing, −2° when discovering.
- Mouth path changes for approving, reviewing and default states.
- Blink (7.2 s loop), breathing (6.5 s) and prop float (5.4 s) are opt-in per instance.

## Event-driven reactions

No continuous waving or bouncing. Reactions fire from the interface:

| Trigger | Character | Reaction |
|---|---|---|
| “Organise into Business Context” | Owner (context demo) | Nods and lifts the approval card; appears beside the record |
| “Accept into draft” / “Publish draft” | Team member (AI section) | Nods; prop lifts |
| “Submit example enquiry” | Visitor (enquiry scene) | Nods toward the phone |
| Page load | All instances with `motion` | Breathing and blinking only |

Reaction helper removes and re-adds `is-reacting` for 900 ms, so repeated clicks retrigger
cleanly. CSS keyframes: head nod 0.75 s, prop lift 0.75 s, smile scale 0.75 s.

## Placement and composition

- Hero: owner points toward the approved record, gaze left; mirrored at ≤920 px so the gesture
  still points at the panel.
- Fragmentation: owner stands among disconnected cards, idle.
- Context: owner appears only when the record is approved, standing beside it with the card.
- AI: team member reviews a tablet beside the explanation column.
- Publishing: team member points at the human gate.
- Enquiry: visitor submits from a phone inside the site card.
- About: three-role cast, each with a distinct prop.
- Contact: visitor with phone.

Characters are decorative illustrations with descriptive labels; none is presented as a
customer, testimonial or employee.

## Verification

- Cast rendered at 1440 (`about-cast-1440.png`): three consistent figures, tablet and phone
  props visible.
- Context approval: `opacity: 1`, `is-reacting` applied, only “Approved” chip current
  (`context-approved-1440.png`).
- AI accept: state `accepted`, publish enabled, `is-reacting` on the reviewing character
  (`ai-accepted-1440.png`).
- Enquiry reaction wired to the submit button (same helper).
- Reduced motion collapses all animation via the global rule.

## Limitations

- Motion smoothness was not captured on video; still images show poses only.
- The small 118–150 px renderings lose some prop detail; full detail is visible on About at
  150 px and in the hero at 216 px.
