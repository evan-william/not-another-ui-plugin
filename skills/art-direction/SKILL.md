---
name: art-direction
description: "Give an interface a distinct visual hierarchy and replace box-heavy, generic layouts. Use for art direction, game chrome, and redesigns."
---

# Art direction

Start from what the player or reader needs to see and do. Keep the elements that already give the interface its identity. In a dungeon builder, that might be the lit map, the illustrative tiles, or the contrast between a narrow passage and an open room.

## Audit the current screen

1. Open the working screen at its intended size. Mark the dominant content, the primary action, and the information that must stay in view.
2. Inspect two references that solve the same layout problem. Note which part of each reference informs your choice. Keep the product's own typography, icon language, artwork, and proportions.
3. Classify the visible boundaries before restyling. A border can communicate grouping, state, a target, a region that scrolls or takes input, or a placement boundary.
4. Sketch the order of attention. Choose one dominant region, then arrange controls around the next action users need to take.

## Give each mode its own hierarchy

| Mode | Keep prominent | Move to the background |
| --- | --- | --- |
| Build | Placement grid, valid targets, selected tool, cost, undo | Event history and detailed party stats |
| Raid | Arena, live objectives, imminent actions, pause | Placement controls and tool browsing |
| Inspect | Selected subject, role, state, and a useful relationship or counter | Repeated summary data |

Group tools by what the player does, such as shape, defend, or lure. Give each group a readable name and each frequent tool a recognizable silhouette. Separate destructive actions from the tools they can undo.

Use spacing and type for sections that only need rhythm. Use a surface change for a genuinely independent region. Use a boundary when it provides information that those lighter treatments cannot carry. Make keyboard focus easy to recognize and distinct from persistent selection.

## Keep the artwork useful

Let a map, character, or item illustration carry atmosphere. Keep small icons simple enough to identify against the busiest part of a scene. Use captions where silhouette alone leaves the action ambiguous.

Check the same HUD over a bright scene, a dark scene, and a visually busy scene. Reserve strong accents for urgent information, a meaningful selection, or the next action.

## Verify the change

- Preview the first screen at the normal width and at a narrower width. Check whether the main task and selected state still read at a glance.
- Step through the full mode sequence with keyboard only. Check that focus stays visible and returns to a useful place when a temporary panel closes.
- Turn on reduced motion. Preserve state cues, focus, and the outcome of actions when effects are removed.
- Record which boundaries remain and what information each one carries. If the visual overhaul leaves the old hierarchy intact, revise the layout before tuning color.

Use [containers and hierarchy](references/containers-and-hierarchy.md) to decide which boundaries to keep. Open the original [dungeon modes example](examples/dungeon-modes.html) for a shared map with separate build, raid, and inspect layouts.
