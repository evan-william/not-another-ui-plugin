---
name: game-navigation
description: "Plan, implement and debug NPC pathfinding, weighted tiles, A*, flow fields, tower defense lanes, flank assignments, pursuit, racing lines, crowds and dynamic obstacles across game genres."
---

# Game navigation

Begin with the decision that looks wrong. An enemy takes the same corridor every time. A driver brakes after the turn. A guard follows someone it can no longer see. Record the map revision, actor capabilities, seed, goal, observations and first bad tick.

## Required evidence before implementation

1. Run `python scripts/study.py TOPIC` from this directory. Use a row below. Read the relevant technical section and open the two linked stills. Find closer examples with the [screen search](../game-ui/SKILL.md) if the comparison misses the task. Read the sources linked in the selected guide for the actual mechanic. A map screenshot can explain a route cue. It cannot reveal the planner.
2. **In Plus, run with `--require-media`.** Open the actual local images, the technical capture and the replay video or its start, middle and end frames. For timing, watch the relevant interval or sample consecutive frames. A successful lookup, filenames or a contact sheet alone do not count. If the cache is incomplete, identify the missing files and use the live sources and generated replay. State the gap. Never report a visual check that did not happen.
3. Without the cache, open the linked pages and generate [the interactive studies](examples/README.md). Inspect the matching sequence before choosing a policy. If access is unavailable, label the design provisional and keep the failed comparison explicit.
4. Record the source, specific observation, transferable decision and a test that could disprove it. Keep project traces with the project. Do not import art or infer hidden mechanics from a commercial game.

| Topic for the command | Guide and question |
| --- | --- |
| `tower-defense`, `replan`, `transport` | [Costs and paths](references/fields.md). Does the lowest price still represent a legal route? |
| `swarm`, `rts`, `flank`, `moba`, `management`, `rpg` | [Groups and tactics](references/groups-and-tactics.md). Who owns the destination or the bottleneck? |
| `racing`, `trajectory`, `horror`, `stealth`, `platformer`, `flight` | [Pursuit and traversal](references/vehicles-and-pursuit.md). Can the actor make the move with its current knowledge and momentum? |

The study is a starting comparison. Compare Sony AI's racing study with the Technical University of Munich trajectory project. The braking replay is a separate model. Use the Alien: Isolation article as a secondary analysis of horror AI. Verify perception in the game you are building. The platformer and flight studies use the closure replay for invalidation only. Test an actual jump or flight corridor in the project.

## Build in this order

1. Choose the graph and units. Store the state needed to decide the next legal action. A runner may need a platform and velocity. A train may need an incoming segment. A pedestrian may need a clearance class. Describe exactly when an edge ceases to exist.
2. Select a goal from [perception and memory](../game-ai-and-perception/SKILL.md). Plan to a reachable interaction pose, intercept or search area. Route success grants no permission to hit. [Validate the action](../combat-validation/SKILL.md) at execution.
3. Prove one-agent movement against a small oracle. Then add route ownership, capacity, local steering and recovery. Compare runs with the same seed after each change.
4. Show the result on the real surface. Display the next useful cue in play. Put node costs, chosen gate, graph revision, last sighting and rejection reasons in an optional diagnostic view. Confirm the player can read the choice before its consequence.

## Exit criteria

Run the [reference tests](examples/test_routes.py). Then reproduce the project's failing case, an unseen map and an adversarial change. Compare arrival rates, costs, waits, switches, frame time and failure counts against the baseline. Include cases where the correct outcome is to wait, stop or abandon a goal. Separate reference test results from target-game results.
