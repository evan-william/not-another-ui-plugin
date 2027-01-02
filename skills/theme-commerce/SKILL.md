---
name: theme-commerce
description: "Design shopping flows when customers browse a catalog, compare variants, update a cart or complete checkout."
---

# Theme Commerce

1. Pick the decision users struggle with: finding a suitable item, choosing a variant, or trusting the total cost. Start with sample inventory, long names, and unavailable variants.
2. Use facets for a broad catalog, curated collections for a small assortment, and a comparison table when variants differ on measurable dimensions. Keep price, delivery, exchange terms, and stock tied to the selected variant.
3. Test an unavailable variant, a changed basket total, and a failed payment. Keep chosen filters and basket state after back navigation.

## Follow one purchase through the awkward states

- For discovery by appearance, use a shared image plane and consistent crops. For a compatibility decision, align model numbers and constraints down a comparison rail. Keep price, unit and stock with the variant that owns them.
- Preserve sort, filter and scroll when returning from a product. Show active constraints and a single way to relax the one that emptied the list.
- Change the delivery region after selecting a variant. Recompute availability, tax and arrival estimates before confirmation. Show the changed amount beside its reason. Keep quantities editable.
- Test a declined payment and an unknown outcome separately. Preserve safe form fields. If a request might have succeeded, show how to check the order before enabling another charge. Verify a repeated submit produces one order.

Compare a store page with a plan comparison in the [capture studies](../ui-reference-library/references/capture-studies.md). A sticky action must leave the focused field, error and total visible with a software keyboard open.
