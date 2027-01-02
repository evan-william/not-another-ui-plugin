---
name: theme-dashboard
description: "Design dashboards when people monitor metrics, investigate anomalies or act on a live operational queue."
---

# Theme Dashboard

1. Decide whether the first task is spotting a change, triaging work, or comparing groups. Define time window, unit, and data freshness before choosing visualizations.
2. Use an exception queue for triage, a time series with baseline for changes, or a sortable table for comparison. Connect each summary to the underlying slice. Keep filters and time zone readable.
3. Run one real drill-down using a selected time window. Check zero, stale, partial, and loading data, plus a textual equivalent for the primary chart.

Open the [dispatch queue example](examples/triage.html) in a browser. It demonstrates a status filter, an announced result count, and an empty state that keeps the filter available. It uses sample data and has no dependencies.

## Build around a decision window

Write down the threshold that changes someone's next action, who can act and the time left. If none of those changes with a metric, move it to detail. Start with an aligned list for exceptions, a plot for change over time or a spatial view for location. Avoid giving every number a separate tile.

1. Place the time range, timezone, source freshness and applied filters where their scope is clear. Keep units on the axis or column. Label comparisons with the baseline period.
2. Inspect the same data as a new operator and as a frequent one. Keep stable row identities while live events arrive. Offer an explicit way to jump to new arrivals without stealing focus.
3. Select an outlier, inspect its contributing records and return. Preserve range, filter, sort, row and scroll. Confirm the detail count reconciles with the aggregate after rounding.
4. Simulate zero, missing, delayed, partial and permission-limited data. Give each a distinct reading. Pair color with text or shape and provide a table or summary for chart-only information.

Use [software workflows](../ui-reference-library/references/software-workflows.md) for queue and recovery patterns.
