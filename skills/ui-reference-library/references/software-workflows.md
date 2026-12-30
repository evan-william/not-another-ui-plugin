# Software workflows

Use the section closest to the user's next decision. These are design and test suggestions. The [capture studies](capture-studies.md) provide visual comparisons, including limits on what those images establish about working software.

## Inbox, tasks and issue queues

Keep the scan path stable. Align sender or owner, subject, and time. Give the subject room to distinguish two similar items. Show unread state through weight and an accessible label. Reserve an icon for an exception that changes what to do next.

Open details alongside the list when the user regularly checks neighboring items. On a narrow screen, give the item its own route. Restore filters, position and keyboard focus on return. When archiving removes a row, focus the next available item and offer undo if the operation supports it.

**Try it.** Read the fifth item, receive three new items, then return. Check that the original item stays identifiable and focus lands on the intended record. Repeat with the last item in a filtered queue.

## Operations tables and bulk actions

Choose the columns someone needs to compare before choosing a chart or summary. Keep units in the header when consistent and in the cell when mixed. Align numbers by place value. Keep the record identifier visible while inspecting distant columns. A row of separate cards makes these comparisons expensive.

Distinguish selecting the visible page from selecting every match. Replace ambiguous “Apply” with an action and scope such as “Archive 18 invoices”. If the filter changes, clear the old selection or explain which items it still includes. After a partial success, show the affected records and restrict retry to eligible failures.

**Try it.** Select across two pages, lose permission on one record and submit in a test environment. Confirm that successful rows do not get processed twice. Check the same workflow using only the keyboard.

## Analytics and monitoring

Start from a question with a consequence. For “Which service caused the spike?” align time ranges across the overview and the breakdown. Put scope, time zone, freshness and units near the plot. Mark missing observations as gaps. Use zero only when the quantity was actually measured. Carry the selected interval into the underlying records.

Give the plot enough width to show the anomaly before adding another summary tile. Use direct labels when they fit. Allow inspection without hover through focus, tap or a data table. Pair severity color with a word or symbol. Reserve persistent interruption for incidents requiring immediate action.

**Try it.** Compare two series that cross. Introduce a reporting outage, then a genuine zero. Verify both can be recognized on a phone and without color. Pause live updates while inspecting an earlier interval.

## Creative editors, IDEs and timelines

Protect the work area. Place persistent tools near the edge, properties beside the current selection, and spatial handles on the object. Let users hide secondary panes and restore useful sizes. Collapse a pane before shrinking the canvas until editing becomes guesswork. Keep hover handles visually light while giving them adequate hit areas.

Treat tool, selection and viewport as separate state. A zoom change should preserve the object being edited. Define what Escape cancels first during a drag. Group one continuous drag into one undo step. Give precise changes an alternative such as a numeric field or arrow keys. Scope shortcuts so typing in a layer name does not invoke a tool.

**Try it.** Resize during a drag, cancel, then edit and undo. Zoom in and switch objects with a properties sheet open. Check that the visible values correspond to the active object and unsaved work survives a failed export.

## Documents and collaborative chat

Keep reading width independent of window width. Let threads or comments take spare space. Group consecutive messages when authorship remains clear. Show names after a long break or change of author. Use a visible anchor for replies that refer to content far above the current view.

Keep a draft per destination. When a message arrives while someone is reading history, preserve their reading position and offer a way to jump forward. Distinguish pending, failed and confirmed sends. Keep the original text available for retry. For concurrent document edits, show which revision changed and preserve a recoverable copy of local work.

**Try it.** Enter a draft, switch channels, reconnect and return. Simulate a lost acknowledgement after a successful send. Check whether retry risks duplication before offering it. Make sure screen readers hear the relevant update without rereading the history.

## Forms, onboarding and checkout

Group questions by what the user knows at that moment. Ask for a choice before exposing fields that depend on it. Use persistent labels and put format examples by the field. Reserve steps for real changes of context. A short form can often stay on one surface with headings and spacing.

Before a consequential action, show the recipient, amount or resource and when the change takes effect. Write a concrete label such as “Schedule payment”. For a rejected value, identify the field and remedy. For an unknown transaction outcome, offer a way to check status before encouraging another submission. Preserve appropriate non-sensitive input.

**Try it.** Go back one step, change the country, then continue. Check that obsolete fields cannot block completion or silently change the order. Submit with a keyboard visible and a server error above the fold. Make the error reachable and return focus to the relevant field.

## Settings, access and enterprise administration

Show the target organization, workspace or device near the setting. Use a simple row for one independent choice. Explain inherited controls at the point of use. When an override is possible, show the inherited value and how to restore it. Make it obvious whether the change saves immediately or awaits review.

For roles, show the practical effect on access before confirmation. Identify exceptions separately from defaults. Keep a read-only view comprehensible when editing is unavailable. Enforce permissions on the service as well as the screen.

**Try it.** Switch workspaces with an unsaved change, open a deep link as a viewer, then revoke edit permission while a test form is open. Verify that an old response cannot overwrite the newly selected workspace.

## Mobile field work and desktop utilities

For repeated capture, keep the subject, last result and next action close. Treat offline work as a queue with a readable count and per-item status. Distinguish “Saved on this device” from “Uploaded”. When camera or location access fails, provide a practical alternative if the workflow permits it.

For desktop transfers or conversions, show filenames, destination, progress and failures in one list. Separate canceling the current operation from clearing completed entries. Support keyboard file selection alongside drag and drop. Prefer a short completion message with a working “Show in folder” action over a celebratory overlay.

**Try it.** Interrupt a batch halfway, background the app and reopen it. Compare the status report with actual files or records. Test duplicate filenames, a moved destination and a narrow window with long paths.

## Final pass

Read the screen with decorative borders and shadows hidden. If hierarchy disappears, fix the reading order, alignment or spacing first. Restore boundaries that identify an editable region, selection, separate object or scrolling pane. Check focus indicators independently.

Read each action aloud with its object. Replace “Unlock your potential” with the actual first task. Replace “Something went wrong” with a verified outcome and next step, for example “Upload paused. Reconnect to resume.” Only promise recovery that exists. Avoid em dashes in new interface copy. Use a short sentence or a separate label when the consequence matters.
