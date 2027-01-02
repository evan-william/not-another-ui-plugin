---
name: debugging-and-investigation
description: "Reproduce and isolate a defect when a screen, request or simulation behaves unexpectedly and the cause is uncertain."
---

# Debugging And Investigation

1. Record the environment, a valid input, the expected result, and the observed result. Find the first boundary where actual state diverges.
2. Write down a few falsifiable causes. Change one variable at a time and retain the shortest useful reproduction. Fix the underlying invariant and keep unrelated refactors separate.
3. Demonstrate the case before and after the fix using the same input. Verify the closest adjacent healthy case and note any remaining uncertainty.

For gameplay defects, capture the seed, initial state, input sequence, tick, and the decision trace. Replay the smallest failing sequence and compare the first divergence, including when the runtime builds a different state from the one shown to the player.
