---
name: privacy-and-compliance
description: "Trace collection, consent, retention and deletion when an interface handles personal data, analytics, exports or privacy settings."
---

# Privacy And Compliance

1. Inventory what is collected, its purpose, storage, access, retention, and the systems it is sent to.
2. Reduce collection to the fields needed for the stated purpose. Document deletion and export behavior across caches, jobs, and backups. Keep operational facts distinct from legal determinations.
3. Run a synthetic export and deletion through normal product flows. Check logs and downstream stores for the same synthetic identifier.

## Test the promise beside the control

Use a synthetic marker in a form field. Follow it through validation failures, support diagnostics and optional analytics. Check that screen recordings and telemetry exclude fields marked private. Repeat after changing a preference in a second tab. If optional collection is disabled, inspect queued events as well as new requests.

For a deletion request, distinguish acceptance from completion. Check what the account screen says while work is pending, after an interrupted job resumes and after the record disappears from search. Describe retention exceptions only when verified against the actual policy and storage behavior.
