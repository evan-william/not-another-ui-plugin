# Test the moments between screens

Pick the cases that can happen in the current game. Reproduce them with actual bindings, representative save data, and the supported display modes. Write down what the player intended and what the game actually committed.

## Give each input one owner

Trace one action through its press, hold, release, and cancellation. Record the active player, surface, focused control, selected object, pending change, and whether simulation continues. A controller can focus a button while an entirely different object remains selected in the world.

| Exercise | What should survive |
| --- | --- |
| Hold an action while opening a menu, then release over Confirm. | Opening the menu consumes its input. Confirm waits for a fresh action. Closing the menu never fires the held action into the world. |
| Move through an uneven row with a D-pad. Remove the focused item through a filter. | Focus moves to a predictable neighbor or the filter. Clearing the filter can recover the former selection by identity. Back has a reachable destination. |
| Open chat over gameplay and type movement keys. Press Back during text composition. | The text editor owns typing. Let composition cancel before closing chat. Movement resumes only from valid gameplay input. |
| Change from controller to mouse and back during a comparison. | Prompts reflect actual bindings. Incidental pointer drift leaves controller focus intact. The chosen item and scroll position survive. |
| Start a touch drag, introduce a second finger, then interrupt the app. | A canceled gesture clears the preview without charging a cost. A tap-based alternative can complete the same task. |
| Disconnect one controller in shared play. Join with a different one. | Other players retain their seats. Only an explicit reassignment transfers control. Check private information before revealing a returning player's hand. |

In a browser, repeat after leaving fullscreen, losing focus, and returning from another tab. Clear latched movement on interruption. Keep shortcuts local to the game surface and preserve browser navigation outside it. On a handheld, check thumb coverage, cutouts, and the on-screen keyboard before shrinking controls.

## Separate a preview from a committed action

Follow an operation with a visible cost, such as a transfer, placement, or upgrade.

1. Select a target. Show the relevant before and after values together. Preview a legal and an illegal outcome. Point to the reason a blocked target fails.
2. Change the target or spend the resource elsewhere before confirming. Refresh eligibility at commit time. For online play, distinguish a pending request from an accepted result.
3. Press Confirm twice, introduce a delay, and reopen the surface. Check the authoritative result. An accepted operation should spend the cost once. A rejected operation should leave the player able to correct it.
4. Interrupt feedback with pause, a scene change, or reduced motion. The committed result must remain visible on return. Restore focus to the surviving target or a nearby valid action.

For destructive actions, label the consequence directly. “Replace save 3” is more useful than “Are you sure?” Explain what can be undone before asking the player to proceed.

## Read motion frame by frame

Record a short sequence on the target build. Mark the input, first visible response, moment the game state changes, first frame showing that result, and earliest safe next input. Use the recording's actual timestamps. Capture both a successful action and a canceled one.

- **Timing games and real-time play.** Compare the cue with the playable window. Check early, on-time, and late input at the slowest supported frame rate. Confirm what the simulation accepted using game events where available. A video alone cannot establish end-to-end input latency.
- **Menus and maps.** Interrupt an opening transition with Back, then immediately reopen it. A closing panel must release focus and pointer capture at the intended moment. A moving camera should settle on the latest selected destination.
- **Repeated events.** Trigger several pickups or score changes during a warning. Combine low-priority counts when their individual timing is irrelevant. Keep urgent information readable until the decision passes.
- **Reduced motion.** Replace large travel, shake, and pulsing with stable position, shape, text, or a brief contrast change. Repeat the task without sound or vibration. Preserve the same warning lead time and result.

## Check the display players actually use

Compare a calm frame with the busiest plausible frame. Include resized windows, the narrowest safe area, wide displays, split screen, large text, and long translated strings where supported. On a TV, check from the expected seating distance. In pixel art, inspect fractional scaling for uneven strokes and shimmering text during camera movement.

Ask someone unfamiliar with the screen to locate the next action, predict its cost, and recover from a refusal. If no player test took place, report the result as a walkthrough. Keep the reproduction steps and any recordings in the project.
