# 38 — Character Design and Rigging

## Rig (Actor.astro)

- ViewBox 200×340. Groups: head, eyes, pupils, lids, brows, mouth, two-segment arms (nested translate + CSS rotate), legs.
- Roles: owner (apron), team (glasses), visitor (bag). Props: folder, sheet, phone.
- Poses: idle, point, working, reviewing, approving, discovering, browsing, enquiry, reach, press, walk.
- Gaze: front/left/right/down/up via pupil translation.
- Mood: neutral/focused/pleased/thinking (brows + mouth).
- Idle life: `has-life` adds breath (scaleY), blink (lid), drift; gated by `prefers-reduced-motion`.
- Reduced-motion: all animation durations collapsed; idle life disabled.

## Usage

`Character.astro` is a thin wrapper over `Actor.astro`, mapping `gaze`→`look`, preserving existing call sites.
