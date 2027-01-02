---
name: backend-and-api
description: "Define API contracts and recovery when a screen submits data, paginates results, retries a request or handles partial success."
---

# Backend And Api

1. Identify the callers and existing contract, including authentication, pagination, error shape, and operational limits.
2. Validate request data at the boundary and authorize actions against the specific resource. Use existing transaction and idempotency conventions. Define what concurrent writes and partial failure mean for callers.
3. Verify success, malformed input, lack of access, duplicate requests, and a transient dependency failure through the exposed entry point.

## Follow a save across the network

In a test environment, let the server commit a save and drop the response. Reopen the record before retrying. Check that the UI distinguishes an unknown outcome from a rejected edit. If the operation supports idempotency keys, reuse the key for the same intent and verify that only one record exists. A changed submission needs its own identity.

For a batch action, return stable item IDs with outcomes. Make one item fail validation and another lose permission. Retry just the eligible failures. Confirm that the success count, selection and error summary agree after refresh.
