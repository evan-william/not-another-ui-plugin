# Attack validation matrix

Use the same terrain definitions and coordinate conversion in previews, AI legality checks, and the resolver. Record both commit and resolve results when the world can change between them.

| Fixture | Expected result | If it fails, inspect |
| --- | --- | --- |
| Adjacent orthogonal melee on a clear tile, then with a closed blocking edge or door | Open geometry allows the legal hit. The blocked variant resolves no hit. | Range-only checks, adjacent edge traversal, and target filter. |
| Diagonal melee through an exact corner, with one side blocked, then with both sides clear | With the strict corner rule, either side cell blocks. The clear case follows the ability's diagonal reach rule. | Tie handling and the selected melee reach metric. |
| Shallow ranged trace through one occupied cell, in both directions | A symmetric obstruction rule gives the same clear-or-blocked result in either direction. | Rounding, asymmetric traversal, or swapped axes. |
| Open door, closed door, and sight-permeable grate at the same position | Open door passes both checks. Closed door blocks both. The grate passes sight and blocks projectile travel in this fixture. | Stale door state, tile mask definitions, or reuse of movement blockers for sight. |
| Door closes after windup starts and before attack commit | An ordinary attack following the live geometry rule cannot commit through the closed door. | Validation only at windup, or a stale map revision. |
| Door closes after launch, before the projectile crosses it | Apply the current projectile collision rule at the crossing tick. A blocked projectile resolves at the door without damaging a target behind it. | A cached launch path or missing update between simulation ticks. |
| Valid XY positions on different floors, including identical XY | A same-floor-only ability rejects the target before tracing. | A selector, preview, or resolver dropping floor IDs. |
| Fast projectile lands beyond a wall within one simulation tick | The first blocking contact on the swept segment wins. | Checking only the end cell or testing target collision first. |
| Target moves behind cover after a valid windup starts | A live-target lock follows the ability's declared recheck rule. A location lock resolves at the stored position and cannot silently follow the target. | Mixing target locks and position locks, or windup-only legality. |
| Area effect with one candidate behind a wall | An occluded effect rejects each covered candidate. An explicitly unoccluded effect uses its documented area rules. | One origin-to-center check applied to every target. |
| Declared wall-piercing ability passes a wall | The allowed exception hits an otherwise legal target. Floor and team checks still apply unless the ability explicitly changes them. | A global bypass or a generic obstruction check overriding the ability. |
| Displayed wall and logical blocker disagree on adjacent cells | The authoritative hit follows the logical blocker. The displayed tile and preview should identify that same cell. | Off-by-one coordinates, map offsets, or visual transforms being used for simulation. |

## Example convention

The [grid example](../examples/grid_los.py) traces from cell center to cell center on one floor. Both endpoints are checked. A tile that touches the line at an exact corner counts as contact, so either side cell can block. The example returns all blockers at the first contact, in a stable order. The supplied tiles describe terrain. Entity occupancy, out-of-bounds checks, ability range, impact sequencing, and translation from world coordinates belong to the calling game.

The [geometry tests](../examples/test_grid_los.py) use exact segment-to-rectangle intersection as the oracle. The tests compare those results with the example's integer grid walk, including fixed-seed blocker layouts and reverse-direction checks. The full attack matrix describes integration fixtures for a game, separate from these geometry checks.

## References

- [Red Blob Games, Line drawing on a grid](https://www.redblobgames.com/grids/line-drawing/#line-of-sight) discusses corner choices, numerical rounding, and symmetry. This example chooses the stricter corner rule and tests it directly.
- [Red Blob Games, 2D Visibility](https://www.redblobgames.com/articles/visibility/) illustrates full visibility regions. A single projectile path has a different purpose and can use different blockers, even when both read the same terrain.
