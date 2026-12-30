---
name: accessibility
description: "Evaluate an interaction for keyboard, assistive technology, responsive layout, and contrast."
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
