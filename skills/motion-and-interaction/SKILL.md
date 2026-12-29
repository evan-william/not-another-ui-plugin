---
name: motion-and-interaction
description: "Use motion for feedback and continuity in an interface while honoring reduced-motion preferences."
---

# Motion And Interaction

1. Name what the movement tells the user: location, progress, hierarchy, or completion. Check the existing motion tokens and interaction timing.
2. Animate the smallest element that communicates it. Preserve focus while layout changes. Use an immediate state change or a short fade for reduced motion. Keep state transitions interruptible.
3. Try rapid input, Escape during a transition, keyboard navigation, and reduced motion. Verify the final state and announcement when no animation runs.
