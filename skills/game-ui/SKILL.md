---
name: game-ui
description: "Design, implement, or review game interfaces on web, desktop, console, handheld, and mobile. Use for HUDs, maps, build tools, inventory, dialogue, menus, lobbies, and companion apps."
---

# Game UI

Start in a playable scene. Name the decision, the time available to make it, what the player must see, and what keeps running behind the UI. Inspect the project's existing art, type scale, control bindings, and accessibility settings.

## Choose evidence before drawing

Search by screen first. Add a theme only if the first results miss the intended pace or medium. Run these commands from this skill directory, substituting a returned ID for the example.

```sh
python scripts/search.py inventory --limit 4
python scripts/search.py hud --theme cinematic --limit 4
python ../ui-reference-library/scripts/media.py game stardew-valley-inventory
```

Open two relevant stills when available. Match one to the player's decision and use another to challenge a layout assumption. If local files are missing, open the source URL. For motion, inspect available clips or frames and check what they actually show. Gallery scrolls reveal how references are presented. Only gameplay footage or a running build can establish in-game timing.

## Open the guide that fits the decision

| Decision | Guide |
| --- | --- |
| What stays visible, what can wait, and what can go wrong? | [Screen patterns](references/screen-patterns.md) |
| Where should attention land? Which borders, slots, and icons earn space? | [Six comparisons from twelve screens](references/composition.md) |
| How should the world's art and pace shape this surface? | [Theme guide](references/themes.md) |
| What happens on interrupted actions, device changes, or reduced motion? | [Input and motion tests](references/interaction-tests.md) |

Keep assets and compositions original. Carry over a relationship you can explain, such as anchoring a warning beside its cause. Fit it to the project's existing visual language.

Open the [relay locker example](examples/relay-inventory.html) for a responsive inventory with keyboard navigation, locked items, and a confirmed equip action.

## Match the UI to the game loop

- **Time-sensitive play.** Give the playfield room and show the next actionable cue. In a racer this may be an upcoming turn or a timing delta. In tactics it may be the target or area of an announced action.
- **Planning and editing.** Keep the affected area, outcome preview, cost, and recovery close to the action. Group large tool collections by task and add search, filters, or recents as needed.
- **Inspection and review.** Tie the details to the selected object, unit, track, or run. Put the next useful action or comparison ahead of general stats.

Use [art-direction](../art-direction/SKILL.md) when the chrome competes with the playfield. For the behavior behind a cue, use [game-ai-and-perception](../game-ai-and-perception/SKILL.md). For invalid hits, use [combat-validation](../combat-validation/SKILL.md). For the growing tool catalog's underlying roles and combinations, use [game-content-design](../game-content-design/SKILL.md).

Verify a complete task and a recovery path on the real surface. Record viewport, input, source IDs or URLs, the specific observation that changed the implementation, and what remains untested. Keep project captures with the project.

For a broader comparison, run `python scripts/search.py inventory --compare --limit 4` here. This returns one result per game. Drop `--compare` to follow neighboring screens from the same source. Search by a full ID to reopen a cited example.

## Required reference check

Before making visual or interaction choices, use the [reference library](../ui-reference-library/SKILL.md) or [game screens](../game-ui/SKILL.md). In Plus, open two relevant local stills and inspect the matching clip or sampled frames for changes over time. For pathfinding, pursuit, formations or driving, run the [navigation study](../game-navigation/SKILL.md) with `--require-media` in Plus. A file listing never substitutes for viewing the evidence. If a file is unavailable, use the linked source or a reproducible local replay and disclose the missing comparison. Report the observation, decision and verification.

For annotated comparisons run `python scripts/search.py inventory --reviewed --compare`. The [individual notes](references/screen-notes.json) describe visible relationships. Screen tags come from the gallery. A theme describes the game and may tell you little about a specific screen. Remove `--reviewed` to explore the full catalog.
