---
name: game-ai-and-perception
description: "Design readable game agents for opponents, allies, crowds, and simulations through perception, memory, goals, and action selection."
---

# Game AI and perception

## Start from the player's observation

1. Reproduce one confusing decision with the map, seed, tick, actor, and expected outcome. Compare what the actor knows with what the player sees. Open the game's current logic before proposing a new architecture.
2. Describe the actor's goal, the cue players can perceive, and how a player can respond. A rival driver signals an overtake when a gap opens. A worker switches routes after receiving a closure report. Give each role a distinct decision under the same conditions.
3. Trace observation, memory, goal, target, permitted action, execution, and feedback. Find the first stage where the observed behaviour diverges. A pathfinding fix cannot correct information the actor should never have received.

## Separate decision layers

- Use a finite-state machine for body state, such as moving, winding up, committed, recovering, and stunned. Define what can interrupt each state. Keep goal choice separate from animation callbacks.
- Use utility scores when goals or targets compete on several dimensions. Gate ineligible candidates before scoring. Keep an eligible current choice when the lead is small. Re-evaluate immediately when its prerequisites disappear.
- Use a behaviour tree when designers need to inspect longer, ordered, interruptible sequences. Introduce planning only when a goal routinely requires new chains of actions with explicit preconditions and effects.
- Generate observations from declared senses. Store last-known position, source, age, and confidence with each remembered fact. Shared party memory only receives facts actors communicated. A sound or damage cue can justify investigation without revealing a target's identity.
- Route through space the actor knows to be reachable. Price known hazards and coordinate shared lanes or slots with reservations that expire or release on failure. Replan when a route or reservation changes.
- Use the simulation's action validator for final eligibility. Revalidate when committing or resolving an action if the world can change between phases. See [combat validation](../combat-validation/SKILL.md) for combat-specific sight, targeting, and collision checks.

## Diagnose the first bad transition

| Symptom | Evidence to compare |
| --- | --- |
| The actor reacts to a hidden event | Direct observation, remembered facts, and communicated reports. Mark where the fact entered actor state. |
| The actor changes its mind every tick | Current and winning action-and-target pair, eligibility changes, score delta, and switch margin. |
| The party gets stuck or repeats work | Each route, the reservation holder and expiry, and the first failed or blocked action. |
| The player cannot explain a useful enemy action | What was shown before the action, how long the cue lasted, and which responses were possible. |

## Verify behaviour and readability

For each scenario, log the seed or fixture, tick, actor, active facts and provenance, eligible actions and scores, rejection reasons, chosen goal and target, and the resulting execution state. Map the decision to a cue a player can see or hear, and a response they can take. Reserve internal scores for debug output.

Change one fact at a time. Compare an actor who observed a hazard with one who did not. Check that a small score change preserves an eligible choice, an invalid target drops immediately, and an expired memory stops affecting the decision. Use the same fixture before and after a change.

Consult [decision models](references/decision-models.md) to choose a model and inspect the five example scenarios. Run the [decision trace](examples/decision_trace.py) and [scenario tests](examples/test_decision_trace.py) before adapting the policy. Verify the tell and counter in the actual game before claiming the experience is improved.

From this skill directory, reproduce the sample decisions and checks:

```sh
python examples/decision_trace.py
python -m unittest discover -s examples -v
```

Use the trace to compare eligible actions and the chosen pair. Test the roles across several maps, routes, or game states before tuning weights around any single encounter.

## Required reference check

Before making visual or interaction choices, use the [reference library](../ui-reference-library/SKILL.md) or [game screens](../game-ui/SKILL.md). In Plus, open two relevant local stills and inspect the matching clip or sampled frames for changes over time. For pathfinding, pursuit, formations or driving, run the [navigation study](../game-navigation/SKILL.md) with `--require-media` in Plus. A file listing never substitutes for viewing the evidence. If a file is unavailable, use the linked source or a reproducible local replay and disclose the missing comparison. Report the observation, decision and verification.
