---
name: devops-and-observability
description: "Prepare a change to be deployed, observed, and recovered safely."
---

# Devops And Observability

1. Identify dependency order, readiness signal, operational owner, and rollback constraint. Inspect existing deployment and monitoring conventions.
2. Give the operator a bounded rollout procedure, useful signals, and a stop condition. Pair error rate with traffic volume. Ensure alerts name an actionable symptom and route to the correct owner.
3. Rehearse the health check and recovery in an authorized environment. Confirm diagnostics are available and avoid logging credentials or personal data.
