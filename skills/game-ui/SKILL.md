---
name: game-ui
description: "Design and implement game interfaces on web, desktop, handheld, and mobile. Use for HUDs, maps, inventory, crafting, menus, and game companion apps."
---

# Game UI

1. Pick the screen and the decision the player needs to make. Identify whether the world keeps running, who owns input focus, and which information needs to stay visible. Use the [screen patterns](references/screen-patterns.md) for the selected surface.
2. Pick an art direction from the [theme guide](references/themes.md). Combine it with the screen's interaction model. Keep typography, icons, copy, composition, and game assets original.
3. Search the reference catalog with `python scripts/search.py hud --theme cinematic --limit 4` from this skill directory. Open two relevant images before choosing a layout. If local media is configured, use the commands returned by the search. For motion work, inspect a clip or frame evidence when available. Gallery clips demonstrate browsing references rather than an in-game transition.
4. Separate gameplay, menu, modal, and text-entry input contexts. Restore focus after closing nested screens. Use a visible selection cue across keyboard, controller, pointer, and touch where supported.
5. Verify one complete player task and its recovery path on the real surface. Include the intended viewport, longest label, reduced motion when relevant, and two input methods when the game supports them.

Record the screen, the references opened, and the concrete choice they informed. A store page can establish art direction. A HUD, inventory, or menu screenshot is stronger evidence for in-game layout.

Open the [relay locker example](examples/relay-inventory.html) for a responsive inventory with keyboard navigation, locked items, and a confirmed equip action.

## Builder and raid interfaces

- **Build.** Keep placement targets, cost, and undo close to the map. Group tools by verb. Add search and role filters when browsing becomes slow. Use recents for repeated work and a short hotbar for actions the player depends on.
- **Raid.** Preserve landmarks while giving the arena more room. Show an enemy's intent before the outcome, including target or affected area when the rules expose it. Give each cue a readable shape or label.
- **Inspect.** Keep the selected subject tied to its tile or actor. Let the explanation, current intent, and available actions outrank general stats.

Use [art-direction](../art-direction/SKILL.md) when the chrome competes with the playfield. For the behavior behind a cue, use [game-ai-and-perception](../game-ai-and-perception/SKILL.md). For invalid hits, use [combat-validation](../combat-validation/SKILL.md). For the growing tool catalog's underlying roles and combinations, use [game-content-design](../game-content-design/SKILL.md).
