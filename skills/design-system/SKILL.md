---
name: design-system
description: "Turn an existing interface or visual brief into a consistent token and component system."
---

# Design System

1. Extract actual values from two representative screens. Group colors by role (surface, text, action, focus, destructive) and review contrast in each supported mode.
2. Expose decisions as semantic tokens. Give each component a short state matrix covering hover, focus, disabled, busy, error, and any selection state. Keep contextual layout outside the component.
3. Change the theme and inspect a form, a dense list, and a destructive action. Verify 200% zoom and long translated labels before making defaults.

Give structural surfaces, selection, focus, and invalid states distinct roles. Prefer spacing and headings for ordinary grouping. Add a surface or boundary when it conveys a real region, target, or state. See [art-direction](../art-direction/SKILL.md) for inspecting a box-heavy screen.
