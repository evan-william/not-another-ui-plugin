---
name: architecture-and-planning
description: "Plan dependencies and acceptance criteria when a change spans screens, services or a migration with several release steps."
---

# Architecture And Planning

1. State the outcome, known limits, existing interfaces, and the decision that would be expensive to reverse. Trace data ownership and trust boundaries.
2. Compare viable designs on migration cost, failure recovery, and ownership. Pick a small vertical slice that exercises the hardest boundary. Write acceptance checks for the next slice.
3. Review the plan with the actual integration points and name dependencies whose behavior is assumed. Change the plan when runtime evidence disproves an assumption.
