---
name: testing-and-verification
description: "Verify a behavior change with the smallest set of checks that catches realistic failures."
---

# Testing And Verification

1. Write observable acceptance cases and note which behavior existing callers need preserved. Locate the test layer closest to the actual risk.
2. Prefer unit tests for deterministic policy, integration tests for boundaries, and a small browser smoke flow for interactions. Use stable fixtures and assertions on user-visible effects.
3. Run existing checks and the smallest relevant manual scenario. Record commands and results. Identify what a blocked browser, unavailable dependency, or skipped test leaves unverified.

For simulations, pair a targeted replay with a fixed-seed property test when broad geometry or state combinations matter. Use a separate oracle or a property such as symmetry where the rule demands it. Keep the failure seed and minimal reproduction in the output.
