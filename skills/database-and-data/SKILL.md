---
name: database-and-data
description: "Plan schema changes, migrations, and data access with explicit invariants and rollback behavior."
---

# Database And Data

1. Inspect real schema definitions, row cardinalities, existing indexes, and legacy records. State the invariant the change must preserve.
2. Use a compatibility window for rolling upgrades. Separate an expensive backfill from schema validation where supported. Compare representative execution plans before adding an index.
3. Test the migration on a representative dataset with old writes active. Verify recovery from an interrupted backfill and an older app version during rollout.
