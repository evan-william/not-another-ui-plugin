---
name: database-and-data
description: "Check schema and query behavior when a migration, sort order, filter or backfill changes the records users see."
---

# Database And Data

1. Inspect real schema definitions, row cardinalities, existing indexes, and legacy records. State the invariant the change must preserve.
2. Use a compatibility window for rolling upgrades. Separate an expensive backfill from schema validation where supported. Compare representative execution plans before adding an index.
3. Test the migration on a representative dataset with old writes active. Verify recovery from an interrupted backfill and an older app version during rollout.

## Check a list at the page boundary

Seed enough rows for two pages and give the last item on page one and the first on page two the same timestamp. Sort by timestamp and a stable unique ID. Make the cursor carry both values in the same order. Traverse forward and back. With unchanged data, each ID should appear once.

Insert a newer item between requests. Verify the documented live or snapshot behavior. Change a filter and check that the old cursor is discarded. During a backfill, compare the visible rows, total count and export under the same filters and access rules. Keep unknown values distinct from zero.
