# Game screen patterns

## Scope the screen

| Surface | Layout decision | Verify |
| --- | --- | --- |
| HUD and status | Separate constant player state from event feedback and context-only prompts. | Read over bright and dark scenes. Avoid covering the target, avatar, or important map detail. |
| Inventory, equipment, and crafting | Keep source, destination, quantity, and the effect of a change visible. Offer selection-based movement alongside drag. | Empty, full, locked, insufficient materials, unavailable item, split stack, and cancel. |
| Map and waypoints | Give landmarks and player orientation visual priority. Keep map filters, zoom, and selected waypoint in sync. | Controller pan, touch zoom, returning from details, and cleared or unreachable markers. |
| Pause, settings, and accessibility | Use a predictable menu stack. Preview changes with a clear commit or undo state when needed. | Restore focus on back. Verify text size, rebind conflicts, video rollback, and reduced motion. |
| Dialogue and narrative | Give speaker, text, and available choices stable positions. Preserve backlogs where the game supports them. | Long localization, repeated input, subtitle contrast, read speed, and choice confirmation. |
| Lobby, results, and progression | Show which player or run a state belongs to. Make readiness, expiry, and rewards distinguishable. | Leave, reconnect, host departure, partial award, and retry without duplicate effects. |
| Save, load, and failure | Explain the affected slot, time, and consequences before replacing progress. | Confirm cancellation, partial saves, recovery, and slot selection by controller. |

## Choose an input model

- **Desktop and console.** Track the active input family without discarding selection on a casual pointer move. Give a controller an explicit navigation order for irregular grids. Show Back and Confirm prompts that match the configured controls.
- **Web game.** Preserve native focus in menus. Keep gameplay keys scoped to the active game surface and let text fields and dialogs own input when open. Use DOM UI for menus where it gives reliable text, controls, and accessibility. A canvas or engine overlay is appropriate when UI follows world-space entities.
- **Companion web app.** Keep browser navigation, link behavior, and scrolling natural. Bring the game's vocabulary and art direction into the app while using web controls for forms, tables, and accounts.
- **Touch and handheld.** Test landscape and constrained aspect ratios. Account for device insets, large text, and the reach of the player's hands. Supply an explicit action when a pointer-only hover or drag would be ambiguous.

## Keep state transitions inspectable

Track the active surface, focused item, selected item, and pending operation separately when they can differ. Work through the transition from gameplay to pause, inventory, a confirmation, cancellation, and back to gameplay. Decide whether saving, simulation, or multiplayer continues behind each surface. Keep focus and input context valid after any item disappears.

When visual references conflict, prefer the one with the same player decision and input model. Verify the result with representative game state, long labels, and a real change in selection. Visual examples establish layout. Interactive behavior needs its own evidence.
