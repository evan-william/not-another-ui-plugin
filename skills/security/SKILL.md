---
name: security
description: "Review defensive checks when account switching, session expiry, role changes or sensitive actions affect access to application data."
---

# Security

1. Map trust boundaries, sensitive assets, and authorization checks in the owned code. Verify expectations against the supported library and configuration.
2. Prefer established libraries and deny by default at resource boundaries. Redact logs, make secret handling explicit, and check configuration for excessive privileges. Document fixes and defensive checks.
3. Use ordinary synthetic inputs to verify approved and denied actions. Record the impact, remediation, and coverage. Keep checks within defensive verification.

## Check access changes in an open session

Use two synthetic accounts in a controlled test. Open a restricted record as the first account, switch accounts through the normal UI, then use Back. Inspect the title, recent items, cached preview and search suggestions. No content from the first account should flash while the second account loads.

In a permission fixture, revoke edit access while a form is open. Verify the server denies the save and the UI removes any optimistic success state. Check the stored record independently. If read access was also revoked, clear protected content and give a safe route back.
