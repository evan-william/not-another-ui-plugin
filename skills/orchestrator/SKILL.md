---
name: orchestrator
description: "Choose the relevant playbooks when a UI brief spans design, implementation and verification or the starting point is unclear."
---

# Orchestrator

1. Write one sentence naming the user, the task, and the observable result. Inspect the nearest working screen before making design decisions.
2. Start defects with [debugging-and-investigation](../debugging-and-investigation/SKILL.md). For design work, route by the decision the request needs:

   | Request | Start with |
   | --- | --- |
   | Game screen, mode, HUD, or companion UI | [game-ui](../game-ui/SKILL.md) |
   | Repeated boxes, weak hierarchy, generic artwork, or competing overlays | [art-direction](../art-direction/SKILL.md) |
   | Icon families, component states, or theme consistency | [design-system](../design-system/SKILL.md) |
   | Labels, errors, instructions, or translation | [ux-writing-and-i18n](../ux-writing-and-i18n/SKILL.md) |
   | Pathfinding, pursuit, driving lines, crowds, flanking, waypoints or blocked routes | [game-navigation](../game-navigation/SKILL.md) |
   | NPC goals, perception, targeting decisions, or party behavior | [game-ai-and-perception](../game-ai-and-perception/SKILL.md) |
   | Invalid game hits, collision, targeting rules, or attacks through walls | [combat-validation](../combat-validation/SKILL.md) |
   | New mechanics, abilities, upgrades, interactables, or roster variety | [game-content-design](../game-content-design/SKILL.md) |
   | LLM feature | [ai-llm-features](../ai-llm-features/SKILL.md) |
   | Other new screens | One relevant theme, [design-system](../design-system/SKILL.md), and [accessibility](../accessibility/SKILL.md) |

   Combine skills only where the request crosses scopes. Fix invalid attacks with the combat playbook even if NPC decision-making also needs work.
3. For navigation decisions, run the [navigation study](../game-navigation/SKILL.md) before implementation. For a visual decision, search by task in [web references](../ui-reference-library/SKILL.md) or [game screens](../game-ui/SKILL.md). Open two relevant stills when available. For motion, inspect the actual interaction or frames that show it. State what each example changed in the design and where the comparison breaks down. If media is missing, use the source page or disclose the gap.
4. Before shipping, check the rendered screen with realistic content. Give the main task priority over decoration. Remove repeated frames that carry no information. Keep focus, placement, and selection cues. Use concrete interface text and skip em dashes in new copy. Replay a representative scenario for gameplay changes. Report what ran and what remains unverified.

## Required reference check

Before making visual or interaction choices, use the [reference library](../ui-reference-library/SKILL.md) or [game screens](../game-ui/SKILL.md). In Plus, open two relevant local stills and inspect the matching clip or sampled frames for changes over time. For pathfinding, pursuit, formations or driving, run the [navigation study](../game-navigation/SKILL.md) with `--require-media` in Plus. A file listing never substitutes for viewing the evidence. If a file is unavailable, use the linked source or a reproducible local replay and disclose the missing comparison. Report the observation, decision and verification.
