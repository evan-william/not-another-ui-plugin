---
name: security
description: "Review and harden owned application code and configuration against security regressions."
---

# Security

1. Map trust boundaries, sensitive assets, and authorization checks in the owned code. Verify expectations against the supported library and configuration.
2. Prefer established libraries and deny by default at resource boundaries. Redact logs, make secret handling explicit, and check configuration for excessive privileges. Document fixes and defensive checks.
3. Use ordinary synthetic inputs to verify approved and denied actions. Record the impact, remediation, and coverage. Keep checks within defensive verification.
