---
name: orchestrator
description: "Route a request to the smallest set of UI, implementation, and verification skills."
---

# Orchestrator

1. Write one sentence naming the user, the task, and the observable result. Inspect the nearest working screen before making design decisions.
2. Start defects with [debugging-and-investigation](../debugging-and-investigation/SKILL.md). For design work, route by the decision the request needs:

   | Request | Start with |
   | --- | --- |
   | Game screen, mode, HUD, or companion UI | [game-ui](../game-ui/SKILL.md) |
   | Box-heavy layout or unclear visual hierarchy | [art-direction](../art-direction/SKILL.md) |
   | NPC goals, perception, targeting decisions, or party behavior | [game-ai-and-perception](../game-ai-and-perception/SKILL.md) |
   | Invalid game hits, collision, targeting rules, or attacks through walls | [combat-validation](../combat-validation/SKILL.md) |
   | New units, traps, items, structures, skills, or meaningful content variety | [game-content-design](../game-content-design/SKILL.md) |
   | LLM feature | [ai-llm-features](../ai-llm-features/SKILL.md) |
   | Other new screens | One relevant theme, [design-system](../design-system/SKILL.md), and [accessibility](../accessibility/SKILL.md) |

   Combine skills only where the request crosses scopes. Fix invalid attacks with the combat playbook even if NPC decision-making also needs work. Use [ui-reference-library](../ui-reference-library/SKILL.md) before making new layout or visual decisions.
3. Verify on the relevant surface with realistic data. Open the rendered UI for visual changes and replay a representative scenario for gameplay changes. Report what ran, and which cases remain unverified.
