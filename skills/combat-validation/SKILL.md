---
name: combat-validation
description: "Investigate and verify attacks, line of sight, targeting, projectiles, and collision in games. Use when hits pass through walls or targeting is wrong."
---

# Combat validation

Use this skill when the simulation and the player disagree about whether an attack can hit. Choose checks that match the rules and spatial representation. On a grid, test tile and edge crossings. In free movement, test swept geometry and contact order. In a lane-based or abstract game, test the rules that connect an ability to eligible targets.

## Capture a failing case

1. Reproduce on a small map with one attacker, one target, and one obstacle. Fix the seed and starting state, including floor and door position. Capture the preview, the resolved hit or miss, and the exact commit and impact ticks.
2. Record the intended outcome from the ability and terrain rules. Confirm whether aim is locked at commit, recalculated at impact, or travels as an entity between the two.
3. Locate the first disagreement. Check authoritative cells and floor IDs before changing a line algorithm. Use the [attack matrix](references/attack-matrix.md) to distinguish competing causes.

## Keep the four decisions separate

| Layer | Answer from the simulation |
| --- | --- |
| Perception | Can the actor see the position on this floor now? Keep last-known information separate. |
| Target validation | Is this a legal target for the ability, including floor, range, team, and current state? |
| Attack path | Which cells or obstacle edges can stop, divert, or absorb the effect? |
| Collision and resolve | Which contact wins, and what actually receives the effect once? |

Keep `blocks_movement`, `blocks_sight`, and `blocks_projectile` independent. A grate may let an actor see through it while stopping bolts. Name any ability that can ignore cover and specify which other checks still apply.

Check legality and the initial path at attack commit. At impact, evaluate the ability's documented rule with authoritative state. Sweep each projectile segment between simulation ticks, and process collisions in travel order. For area effects, specify whether cover blocks each affected target. Keep visuals and UI previews tied to the same decisions.

## Find the first invalid outcome

- Compare same-floor and cross-floor. Confirm each stage uses the same world-to-cell transformation.
- Reverse a shallow ray and move the blocker to an exact corner. Check the selected corner policy at both ends of the same trace.
- Close a door during windup, then move a target behind cover after launch. Compare commit and impact logs so a stale snapshot is easy to spot.
- Test a projectile that crosses a wall in one tick and an area effect with targets on both sides of cover.
- Repeat with a declared piercing ability to prove intentional exceptions still work.

At each decision, log seed, tick, stage, ability, floor, start and end cells, first blocker when applicable, and result. Include the map state revision if a door or tile type can change.

## Prove the rule

Run the [grid trace example](examples/grid_los.py) and its [tests](examples/test_grid_los.py). The example treats either side cell at an exact corner as blocking. Keep this rule explicit when adapting it to a game.

Make the smallest reproducer fail on the original logic and pass after the change. Verify an adjacent valid hit with the same inputs apart from the obstacle. For a symmetric grid rule, compare both directions and use a geometric oracle that does not reuse the same traversal.
