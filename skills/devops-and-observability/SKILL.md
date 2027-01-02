---
name: devops-and-observability
description: "Plan rollout, monitoring and recovery when releasing UI changes, switching feature flags or coordinating client and server versions."
---

# Devops And Observability

1. Identify dependency order, readiness signal, operational owner, and rollback constraint. Inspect existing deployment and monitoring conventions.
2. Give the operator a bounded rollout procedure, useful signals, and a stop condition. Pair error rate with traffic volume. Ensure alerts name an actionable symptom and route to the correct owner.
3. Rehearse the health check and recovery in an authorized environment. Confirm diagnostics are available and avoid logging credentials or personal data.

## Rehearse a release with a tab left open

Keep an old client running with an unsaved draft. Deploy the candidate in staging, then navigate to a lazy-loaded route in that tab. Check that its versioned assets still resolve or that recovery preserves the draft. Try the reverse pairing after rollback. A reload loop or a lost draft should stop the rollout.

Track route loads, asset failures, attempted saves and confirmed saves by build and rollout group. Compare completion per attempt with the previous build at comparable traffic. Record who can pause the rollout and which signal warrants doing so. Keep user input out of telemetry.
