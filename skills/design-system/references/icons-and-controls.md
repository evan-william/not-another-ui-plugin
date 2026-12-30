# Icons and controls

## Start with the action

List the terms already in use. Separate a thing, an action, and a state. A document thumbnail identifies a file. A downward arrow might download it. A check might mean selected, saved, or complete. If two meanings share the same symbol on a screen, change one or supply a visible label.

| Job | Visual treatment | Test |
| --- | --- | --- |
| Familiar command | Existing platform glyph in the surrounding icon family | Can someone find it with touch, keyboard, and a screen reader? |
| Unfamiliar operation | Plain verb and object with an optional supporting mark | Can someone predict what changes before activating it? |
| Object or reward | Original silhouette with a characteristic detail | Do two adjacent items remain distinct without their color? |
| Current state | Stable position plus text, a check, or a changed shape | Does it remain recognizable when focus moves elsewhere? |
| Decoration | Artwork outside the action label and accessibility tree | Does hiding it leave the task intact? |

## Draw the family at its smallest size

1. Lay out the most confusable pair and one unusually wide or tall mark beside existing controls. Compare visual mass, stroke ends, corners, perspective, and empty space inside the shape.
2. Sketch the outer silhouettes in one tone. Make the identifying feature survive reduction. For a brush and an eyedropper, separate the bristle fan from the squeeze bulb before introducing texture.
3. Match the surrounding medium. Check vector strokes at the actual rendered size. For pixel artwork, choose a base grid and test integer scaling. For painted objects, keep the light source and perspective consistent. Use a simplified small variant if detail turns to noise.
4. Center by eye. A triangle can appear off center inside a mathematically centered box. Adjust the artwork within the target while keeping adjacent hit areas aligned and separate.
5. Remove repeated square backgrounds behind passive icons. Keep an explicit target where it matters, such as a draggable socket, a toggle, or a touch control against moving imagery. A larger invisible hit area must never intercept a neighboring action.

Use existing or licensed assets. A reference can inform spacing, silhouette contrast, or the placement of a quantity. Draw original marks for the product.

## Write the control and its consequences together

Use sentence case where the language supports it. Avoid em dashes in new interface text. Separate an action from its consequence with a short sentence or put supporting detail on its own line. Preserve supplied quotations, proper names, user content, and required legal text.

| Situation | Visible copy | Behavior to verify |
| --- | --- | --- |
| Shared collection | “Remove from album” and “The original stays in your library.” | Only membership changes |
| Filtered list | “No orders match these filters.” and “Clear filters” | Search and filters clear as promised |
| Partial upload | “3 of 8 files uploaded.” and “Retry 5 files” | Completed files stay intact |
| Pending game change | “Equip glider” and “Replaces climbing gear.” | The preview names the displaced item |
| Unknown save outcome | “Couldn’t confirm the save.” and “Check status” | The check reads the current state before another write |

Use these examples only where the product behaves that way. If an action has no recovery, say what will be lost before the final confirmation. Avoid invented guarantees, urgency, or success messages while a write is pending.

## Test state combinations

- **Selected and focused.** Move focus away. Selection should remain clear. Return with the keyboard or controller and locate both cues without color.
- **Busy and interrupted.** Start an operation, interrupt connectivity, and reconnect. Keep the target identifiable, prevent duplicate submission, and announce the outcome once.
- **Unavailable and discoverable.** Give the reason near the control when it affects progress. Hover alone cannot explain a disabled action to touch users.
- **Icon only and localized.** Give the control an accessible name. When visible text exists, include it in that name. Hide duplicate decorative glyphs from assistive technology. Mirror directional symbols only when their meaning follows reading order.
- **Enlarged and crowded.** Inspect long labels, large counts, and adjacent targets at the smallest supported width. Give text room to wrap before clipping the verb, quantity, or destination.
