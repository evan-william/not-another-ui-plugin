---
name: performance
description: "Measure bottlenecks when a page loads slowly, input lags, frames drop, memory grows or a service stalls under load."
---

# Performance

1. Choose a metric and a representative device, dataset, or traffic profile. Capture several baseline runs with the same conditions.
2. Trace the dominant cost before changing code. Compare like-for-like measurements and check secondary costs such as transfer size or memory. Keep an automatic budget where a reliable measurement exists.
3. Retest under the baseline conditions, including a slow device and a cold run when relevant. Report median or tail behavior with sample size and scenario.
