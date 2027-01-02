---
name: accessibility
description: "Check keyboard access, assistive technology, reflow and contrast when controls, dialogs, focus order or announcements change."
---

# Accessibility

1. Use native controls and labels first. Identify the main task, any overlays, and asynchronous state changes.
2. Test tab order, visible focus, dialogs, relevant live announcements, and target size. Check contrast in each theme and reflow with zoom. Use automated findings as leads for manual verification.
3. Complete and recover from the main task by keyboard. Report the affected control, its user impact, how to reproduce it, and the verified behavior after repair.

## Check what the visual grouping was doing

Removing a panel can improve scanning and still break navigation. In the accessibility tree, inspect the name of the group and the relationship between its heading, fields and errors. Keep fieldsets, legends, table headers and landmarks where meaningful. Decorative lines can go while those relationships stay intact.

- **Focus, selection and status.** Focus a selected item beside an invalid one. Distinguish all three with color removed. Check a high-contrast theme and an image background. Make sure a sticky toolbar never hides the focused row.
- **Pointer alternatives.** For dragging a clip, offer a move command or a position field. For a map pin, provide a searchable list. Check that both paths update the same object and share undo.
- **Resize.** At 200% text size and a narrow window, find the main action, dismiss a dialog and recover an error. Keep essential two-dimensional content such as a map independently scrollable. Reflow its instructions and controls.
- **Announcements.** Trigger an error, retry and succeed. Listen for one understandable update per meaningful change. Prevent a busy feed or token stream from interrupting the user continuously.
- **Sensory cues.** Disable audio, reduce motion and remove color separately. Preserve direction, severity, identity and a way to act. Give timed interactions a pause or extension where the core task allows.

Test the actual assistive technology available. If only the accessibility tree was inspected, name that limitation. A visual diff cannot verify announcement order.

## Measure contrast in the rendered state

For [WCAG 2.2 AA text contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum), check at least 4.5:1 for ordinary text and 3:1 for large text (18 pt regular or 14 pt bold, roughly 24 or 18.67 CSS px). Do not round a failing value up. For [non-text contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast), required visual cues for identifying active controls, their states and meaningful graphics generally need 3:1 against adjacent colors. Check the criteria for exceptions.

Sample the composited background behind the text, including the busiest frame of any moving artwork. Test field hints, inline errors, focus and selection separately. A passing text pair cannot rescue a selected row distinguished only by hue. Record the role, foreground, background, ratio and state in the project notes.
