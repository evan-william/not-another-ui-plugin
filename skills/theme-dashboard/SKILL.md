---
name: theme-dashboard
description: "Design software dashboards for monitoring, investigating, and acting on data."
---

# Theme Dashboard

1. Decide whether the first task is spotting a change, triaging work, or comparing groups. Define time window, unit, and data freshness before choosing visualizations.
2. Use an exception queue for triage, a time series with baseline for changes, or a sortable table for comparison. Connect each summary to the underlying slice. Keep filters and time zone readable.
3. Run one real drill-down using a selected time window. Check zero, stale, partial, and loading data, plus a textual equivalent for the primary chart.

Open the [dispatch queue example](examples/triage.html) in a browser. It demonstrates a status filter, an announced result count, and an empty state that keeps the filter available. It uses sample data and has no dependencies.
