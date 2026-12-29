---
name: backend-and-api
description: "Design or maintain an authorized API with clear contracts, error semantics, and retry behavior."
---

# Backend And Api

1. Identify the callers and existing contract, including authentication, pagination, error shape, and operational limits.
2. Validate request data at the boundary and authorize actions against the specific resource. Use existing transaction and idempotency conventions. Define what concurrent writes and partial failure mean for callers.
3. Verify success, malformed input, lack of access, duplicate requests, and a transient dependency failure through the exposed entry point.
