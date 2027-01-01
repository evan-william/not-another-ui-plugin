---
name: art-direction
description: "Set visual direction and hierarchy for websites, apps, creative tools, and games. Use for redesigns, competing panels, and visual systems."
---

# Art direction

Start from what the audience needs to see and do. Keep the elements that give the product its identity. A portfolio may depend on its images and typography. A desktop editor may depend on its canvas and layers. A game may depend on its playfield, motion, and silhouettes.

## Audit the current screen

1. Open the working screen at its intended size. Mark the dominant content, the primary action, and the information that must stay in view.
2. Inspect two references that solve the same layout problem. Compare where they place the decision and what they leave visible around it. Use [worked comparisons](references/composition-studies.md) for examples of interpreting stills. Keep the product's own typography, icon language, artwork, and proportions.
3. Classify the visible boundaries before restyling. A border can communicate grouping, state, a target, a region that scrolls or takes input, or a placement boundary.
4. Sketch the order of attention. Choose one dominant region, then arrange controls around the next action users need to take.

## Set hierarchy around the task

| Task | Keep prominent | Move to the background |
| --- | --- | --- |
| Read or discover | Headline, content, and the next useful destination | Repeated navigation and secondary actions |
| Compare or investigate | Selected options, comparable values, and filters | Details outside the current selection |
| Create or edit | Canvas or content, active tool, state, and undo | Tools unrelated to the current operation |
| Monitor or play | Live surface, priority status, and time-sensitive actions | History and settings until needed |

Group controls by what the audience does, such as sort, compare, annotate, or publish. Give each group a readable name and frequent tools recognizable silhouettes. Place destructive actions with enough context to distinguish their scope.

If every section looks like the same card, change the arrangement before changing the corner radius. Try a shared baseline for values, a continuous reading column for prose, or a canvas with controls anchored to the selection. Keep a grid when position communicates something, such as a calendar date, an equipment slot, or the target of a move.

Use spacing and type for sections that only need rhythm. Use a surface change for a genuinely independent region. Use a boundary when it provides information that those lighter treatments cannot carry. Make keyboard focus easy to recognize and distinct from persistent selection.

## Keep the artwork useful

Give the original visual material room to read, whether it is a product photo, an illustration, a data visualization, or a playfield. Use captions where an icon alone leaves the action ambiguous.

Pick a visual detail that belongs to this product. A photo editor can preview a filter on the user's image. A route planner can show the shape of a transfer. A game can show how the equipped tool changes the player's silhouette. If the asset fails to load, keep its name, state, and action usable. For small artwork, follow the [icon and control checks](../design-system/references/icons-and-controls.md).

Check overlays against bright, dark, and busy content. Reserve strong accents for urgent information, a meaningful selection, or the next action.

## Verify the change

- Preview the first screen at the normal width and at a narrower width. Check whether the main task and selected state still read at a glance.
- Step through the full mode sequence with keyboard only. Check that focus stays visible and returns to a useful place when a temporary panel closes.
- Turn on reduced motion. Preserve state cues, focus, and the outcome of actions when effects are removed.
- Record which boundaries remain and what information each one carries. If the visual overhaul leaves the old hierarchy intact, revise the layout before tuning color.

Use [containers and hierarchy](references/containers-and-hierarchy.md) to decide which boundaries to keep.

## Required reference check

Before making visual or interaction choices, use the [reference library](../ui-reference-library/SKILL.md) or [game screens](../game-ui/SKILL.md). In Plus, open two relevant local stills and inspect the matching clip or sampled frames for changes over time. For pathfinding, pursuit, formations or driving, run the [navigation study](../game-navigation/SKILL.md) with `--require-media` in Plus. A file listing never substitutes for viewing the evidence. If a file is unavailable, use the linked source or a reproducible local replay and disclose the missing comparison. Report the observation, decision and verification.
