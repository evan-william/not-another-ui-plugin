---
name: code-review
description: "Review a proposed diff when checking regressions, compatibility, missing failure cases or user-visible risks before merge."
---

# Code Review

1. Identify the intended behavior change and read relevant callers, schema definitions, tests, and defaults around the diff.
2. Follow real input through the normal entry point. Prioritize repeatable bugs, data integrity, compatibility, and user-visible impact. Give each finding a location and a concrete condition that triggers it.
3. Distinguish findings reproduced locally from plausible risks. Identify missing coverage only when a consequential behavior would otherwise remain untested.

## Review a change across two states

Pick the first interaction affected by the diff. Repeat it with a different selection, permission or request order. For a list rewrite, select row A, change the sort, then open the selected record. Verify the command still targets A. For an asynchronous editor, switch from A to B and deliver A's response last. Verify B keeps its own draft.

Report a finding at the line that changes behavior. Include the initial state, action, observed result and expected result. If the check was static, identify the missing runtime evidence. Suggest the smallest regression test that would have caught the issue.
