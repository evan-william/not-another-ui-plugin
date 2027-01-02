---
name: motion-and-interaction
description: "Design feedback and transitions when a gesture, overlay or state change needs continuity, interruption handling or reduced motion."
---

# Motion And Interaction

1. Name what the movement tells the user: location, progress, hierarchy, or completion. Check the existing motion tokens and interaction timing.
2. Animate the smallest element that communicates it. Preserve focus while layout changes. Use an immediate state change or a short fade for reduced motion. Keep state transitions interruptible.
3. Try rapid input, Escape during a transition, keyboard navigation, and reduced motion. Verify the final state and announcement when no animation runs.

## Read a clip as evidence

Open the matching still first. Sample the clip at rest, during a change and after settling. Track one landmark in viewport coordinates. If everything travels at the scroll rate, the result may need no animation. Compare a pinned element to the document and watch its release point. A recording of a gallery scroll proves nothing about the depicted game's timing. Use a live interaction or an instrumented prototype for focus, easing, latency or controller behavior.

## Specify the interruption before the effect

| Situation | Preserve | Stress test |
| --- | --- | --- |
| Sheet opened from a row | Trigger, scroll anchor and draft | Delete the row while open. Close to the closest sensible target. |
| Tab switch with a fetch | Latest intent, stable tab widths | Resolve the first request last. Its results must stay hidden. |
| Reordering | Selected object's identity | Cancel after autoscroll. Restore the order and announce the position. |
| Zoom or pan | Point under the pointer or cursor | Resize mid-gesture. Provide buttons for people who cannot drag. |
| In-world warning | Direction, severity and time left | Disable shake and sound. Retain a readable static cue and the same reaction window. |

Give input immediate feedback separately from server confirmation. Keep the underlying state correct with a duration of zero. Never depend exclusively on an animation-end event for cleanup. Under reduced motion remove travel, zoom, parallax and looping decoration. Retain causal order and visible completion.

Record a slow run and a rapid reversal. Check the first frame for a jump, the midpoint for obstructed actions and the last frame for stale overlays or focus behind the surface. Profile the actual target device before adding blur or full-screen compositing.

## Required reference check

Before making visual or interaction choices, use the [reference library](../ui-reference-library/SKILL.md) or [game screens](../game-ui/SKILL.md). In Plus, open two relevant local stills and inspect the matching clip or sampled frames for changes over time. For pathfinding, pursuit, formations or driving, run the [navigation study](../game-navigation/SKILL.md) with `--require-media` in Plus. A file listing never substitutes for viewing the evidence. If a file is unavailable, use the linked source or a reproducible local replay and disclose the missing comparison. Report the observation, decision and verification.
