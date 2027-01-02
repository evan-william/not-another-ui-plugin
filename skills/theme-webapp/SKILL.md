---
name: theme-webapp
description: "Design the working surface of an app when people return to an inbox, switch records, edit content or configure settings."
---

# Theme Webapp

1. Map the most frequent loop from entry to completion. Identify when users need to keep context, switch objects, or recover from a mistake.
2. Use a split pane for scanning and editing in place, a dedicated page for complex objects, or a sheet for short secondary tasks. Preserve selection, scroll, and unsaved drafts when navigation permits.
3. Use only the keyboard to complete the loop and retry after a transient failure. Inspect browser back behavior, direct links, and empty workspaces.

## Pick a workspace from the cost of losing context

| Dominant task | Starting composition | Failure to test |
| --- | --- | --- |
| Triage an inbox | Compact rows with shared columns and a reading area | Archive the last visible item and return from a deep link |
| Edit a timeline | Stage with tracks anchored to one time ruler | Zoom with a range selected, undo, then reopen |
| Compare records | Stable identifiers down one edge and aligned values | Sort while editing and preserve the active record |
| Discuss a change | Conversation beside the affected object | A remote edit moves or deletes the anchor |
| Configure a service | Named sections, inline dependencies and a change summary | Permission expires between validation and save |
| Monitor incidents | An exception queue ordered by urgency and age | New events arrive while someone reads an older entry |

Sketch the working surface at realistic density before adding chrome. Remove enclosing cards and separators for one pass. Use a shared baseline for comparable values, space for groups and a change in surface only for a change in depth or interaction. Keep a boundary where it identifies an input, a drop zone, a resize handle or a selection. A dense grid can be the right tool for comparison.

On narrow screens preserve the object and the primary task. Move one secondary region behind a named control and restore its state when reopened. On desktop check minimum window width, split view, high scaling, keyboard commands and a second window editing the same object. Separate hover previews from committed selection.

For each workflow capture a short trace from entry to completion, one interruption and one recovery. Include a populated view with long real-world labels. A polished empty state says little about hour three of use.
