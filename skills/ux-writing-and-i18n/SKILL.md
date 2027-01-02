---
name: ux-writing-and-i18n
description: "Write and localize interface copy when labels, empty states, confirmations or errors need to guide the next action."
---

# Ux Writing And I18n

1. Read the surrounding screen aloud. Identify the user's next action and the information they already have.
2. Label buttons with a concrete action. Put error messages beside the problem and say how to recover. Keep user-visible strings in existing translation resources. Format dates, numbers, and plurals with locale APIs.
3. Read empty, busy, success, and failure states as one sequence. Try expanded strings, a right-to-left locale where supported, and a screen-reader label.

## Edit in context

Start with the verb people use for this task. Match the object's name in navigation, the action, the confirmation, and the history entry. Read the copy without the illustration. Then hide the supporting sentence. If the primary action becomes ambiguous, fix the label.

Avoid em dashes in authored interface copy. Break a long aside into a sentence, move a qualification beside the affected value, or remove the aside. Preserve quoted material, user content, proper names and locale conventions. Do not replace every dash with a different separator. A missing value needs a meaningful state such as "Not measured" or "No access".

| Moment | What the reader needs | Candidate wording |
| --- | --- | --- |
| First visit | A useful first move | Import a file |
| Filter returned nothing | Scope and a reversible exit | No trips in May. Clear dates |
| Disconnected editor | Where the work lives | Saved on this device. Sync resumes when you reconnect. |
| Partial failure | Which objects changed | 8 of 10 files uploaded. Retry 2 files |
| Permanent action | Exact consequence before consent | Delete 3 recordings permanently |
| Waiting for a server | What remains possible | Export in progress. You can close this tab. |

Each line makes a promise. Check the implementation before using it. Never claim that drafts persist, retries skip successes, or work continues in the background without testing. If payment status is uncertain, offer a status check before another charge.

## Review the sequence

- Use headings to name content. Avoid a heading, eyebrow, subtitle and tooltip that all name the same object. Remove filler like "seamlessly" and unearned praise from routine confirmations.
- Keep the differentiating word visible when space is tight. For two similarly named files preserve the extension and the differing suffix. Expose the full name on focus and touch.
- Give translators whole messages with named parameters and context. Test zero, one, two, many, large currency amounts and ambiguous dates. Isolate mixed-direction identifiers. Keep product codes copyable.
- Announce the result once. Avoid announcing every progress tick. Tie a field error to the input, preserve valid values and move focus deliberately on failed submission.
- In games, distinguish a remappable input glyph from the localized action name. Read the prompt while moving and when input changes mid-action. Subtitles must survive a speaker label, two lines of dialogue and the active HUD.
