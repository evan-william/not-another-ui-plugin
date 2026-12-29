---
name: code-review
description: "Review a diff for correctness, regressions, failure modes, and maintainability."
---

# Code Review

1. Identify the intended behavior change and read relevant callers, schema definitions, tests, and defaults around the diff.
2. Follow real input through the normal entry point. Prioritize repeatable bugs, data integrity, compatibility, and user-visible impact. Give each finding a location and a concrete condition that triggers it.
3. Distinguish findings reproduced locally from plausible risks. Identify missing coverage only when a consequential behavior would otherwise remain untested.
