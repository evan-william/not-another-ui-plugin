---
name: testing-and-verification
description: "Choose and run acceptance checks when a behavior change needs regression coverage, failure testing or proof on the target surface."
---

# Testing And Verification

1. Write observable acceptance cases and note which behavior existing callers need preserved. Locate the test layer closest to the actual risk.
2. Prefer unit tests for deterministic policy, integration tests for boundaries, and a small browser smoke flow for interactions. Use stable fixtures and assertions on user-visible effects.
3. Run existing checks and the smallest relevant manual scenario. Record commands and results. Identify what a blocked browser, unavailable dependency, or skipped test leaves unverified.

For simulations, pair a targeted replay with a fixed-seed property test when broad geometry or state combinations matter. Use a separate oracle or a property such as symmetry where the rule demands it. Keep the failure seed and minimal reproduction in the output.

## Visual changes need a behavioral oracle

For a new layout, name the task, the risky state and the intended comparison before taking screenshots. Keep the samples local to the project. Record the viewport, scale, locale, input, data fixture and relevant feature flags so a second run is comparable.

| Risk | Setup | Observable result |
| --- | --- | --- |
| Information hierarchy | Populated screen, then hide decorative media | The object, next action and consequence remain identifiable |
| Reflow | Resize across the first collision with a long label | No lost control or accidental page-level horizontal scroll |
| State confusion | Focus one row and select another | The action operates on the intended set and reports its count |
| Late response | Switch objects before a request resolves | Old content never replaces the new selection |
| Lost work | Lose connectivity after editing, then reconnect | The draft survives or the user gets an explicit recovery path |
| Animation lock | Reverse an action, then enable reduced motion | Input works, focus is reachable and the final state is correct |

Pair a screenshot with a functional assertion. A toast proves the toast appeared. Reopen the object to check persistence. When a diff is noisy, freeze the clock or seed the data before masking the smallest unavoidable region. Never mask the control under review.
