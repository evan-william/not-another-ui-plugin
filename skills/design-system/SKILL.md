---
name: design-system
description: "Turn an interface or visual brief into a consistent system of tokens, icons, controls, and component states."
---

# Design System

1. Extract actual values from two representative screens. Group colors by role (surface, text, action, focus, destructive) and review contrast in each supported mode.
2. Expose decisions as semantic tokens. Give each component a short state matrix covering hover, focus, disabled, busy, error, and any selection state. Keep contextual layout outside the component.
3. Change the theme and inspect a form, a dense list, and a destructive action. Verify 200% zoom and long translated labels before making defaults.

Give structural surfaces, selection, focus, and invalid states distinct roles. Prefer spacing and headings for ordinary grouping. Add a surface or boundary when it conveys a real region, target, or state. See [art-direction](../art-direction/SKILL.md) for inspecting a box-heavy screen.

## Decide what to share

Compare two instances that look alike. A filter and a navigation tab can share type and spacing but differ in focus movement, history, and selection. Share a control when its behavior and accessible role agree. Let the screen decide where it sits.

| When changing | Inspect together | Typical failure |
| --- | --- | --- |
| Palette | Action on canvas, action on selected row, focus in high contrast | Two states collapse into one color |
| Typography | Long title, translated verb, changing numeric value | The action jumps when the value changes |
| Spacing | Dense toolbar, touch controls, compact list | A small glyph also shrinks the hit area |
| Elevation | Dialog over menu, toast over keyboard, content behind pinned footer | A floating layer covers the only way to continue |
| Shape | Input, passive badge, selected tool | Every label appears clickable |

For icon design, control labels, and overlapping states, use [icons and controls](references/icons-and-controls.md). For longer flows and localization, use [UX writing](../ux-writing-and-i18n/SKILL.md).
