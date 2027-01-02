---
name: design-system
description: "Define tokens, icons and control states when components drift across screens or a new interface needs reusable visual rules."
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

## Calibrate a screen without established tokens

Use these CSS pixel pairs as a first specimen. Keep the existing product scale when available. Convert text sizes to relative units and check the actual font at 200% zoom.

| Role | Size / line height | Starting weight |
| --- | --- | --- |
| Metadata | 13 / 18 | 400 |
| Dense control | 14 / 20 | 500 |
| Reading text | 16 / 24 | 400 |
| Section title | 20 / 28 | 600 |
| Page title | 32 / 40 | 600 |
| Editorial display | 48 / 52 | 600 |

Try 4 px between a label and hint, 8 between a glyph and text, 16 between fields, 24 between groups and 40 between sections. Use fewer levels for a compact tool. Start with a 16 px mobile gutter and increase it when neighboring columns need separation. A 40 px display line height may clip accented letters at large sizes. Test Vietnamese diacritics, two-line labels, narrow panes and fallback fonts.

Inspect `python ../ui-reference-library/scripts/search.py pricing --metrics --compare --limit 2`. A captured hero size serves a different purpose from a form heading. Compare the measured role with the screenshot before adopting a value. Check [contrast and zoom](../accessibility/SKILL.md) after applying the tokens.
