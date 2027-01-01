# Route commitments on a weighted grid

Run these commands from this directory with Python 3.10 or later. No external packages are required. Write the trace to a project or scratch folder you already created.

```sh
python -B -m unittest discover -s . -v
python -B routes.py --seed 17
python -B routes.py --seed 17 --output /path/to/project/routes.json
```

The [simulation](routes.py) keeps separate answers to three questions. What does it cost to reach a tile? Which corridor should this actor commit to? Can it still use that corridor after the map changes?

## Read one field

Every key in the graph is a walkable tile. Its values are outgoing edges and positive integer effort costs. A sink still has a key with an empty neighbor map. The grid adapter charges the price of the tile *entered*, including the final tile. A blocked tile has no edges. For a one-way drop, keep the drop edge and omit the climb.

Start the destination at zero. Visit incoming edges in order of accumulated cost. When expanding a tile V, a predecessor U can reach the goal through V for `cost(U, V) + distance[V]`. Use the original forward price even if the reverse move costs more or doesn't exist. Discard stale heap entries. A missing distance means unreachable.

Consider a direct edge to the goal priced at 13 and an edge priced at 1 to a tile with 3 remaining. Following the smallest neighbor distance picks the expensive direct edge. The Bellman equality in `follow` picks the route costing 4. Positive costs force the remaining distance to decrease on every step. Coordinate order resolves ties within the chosen route.

## Replay three decisions

| Scenario | What to inspect at seed 17 | Change one constraint |
| --- | --- | --- |
| Tower defense | From (1, 5) to (15, 5), the middle route takes 14 steps. Six tiles cost 2 each. Outer routes take 20 steps. All three cost 20. Six actors commit to two slots per route. | Raise a central tile from 2 to 3. With zero detour allowance only the two outer gates qualify. Increase capacity or handle the two waiting actors. |
| Squad flank | The front stage at (13, 5) costs 12. North and south stages cost 15. Three extra effort units admit both sides. Each stage has one slot. | Reduce the allowance to 2. Two actors now wait. Reassign them deliberately instead of sending them through the occupied front stage. |
| Closure | At tick 5 the actor is at (6, 5). Tile (9, 5) closes. Preserve the first five moves, return to the fork and spend 21 more effort units on the detour. | Seal both bypasses as well. `replan` stops at the current tile. Resume on a later graph revision. If the current tile itself disappears, resolve occupancy before moving. |

The trace builder expects the illustrated wave to fit. If you alter capacity or topology, inspect the `None` assignments or unreachable field before exporting a new trace. The cost measures effort. A replay moves one tile per tick, so a route with equal effort can still arrive sooner.

## Why choice happens at the fork

Place a gate inside each distinct corridor. A candidate joins the shortest start-to-gate segment to the shortest gate-to-goal segment. A squad instead stops at the gate. Reject incomplete or looping candidates. This compact example assumes the authored gates distinguish corridors. On an open map, validate corridor overlap and entry direction. A waypoint can otherwise send a unit out and back along the same passage. Rejecting that candidate can miss a viable longer simple path through the gate.

The allocator sorts gates, enforces a detour budget from the cheapest candidate, removes full gates and samples uniformly among the least reserved gates. Keep the result for the whole route. Replaying the same seed, actor order and graph reproduces the assignment on the same runtime. Save actual choices for replays across runtime versions. Use independent streams for separate waves so a late spawn cannot perturb another encounter.

Reservations here are batch counts. They do not prevent two actors from colliding on a shared approach or swapping edges in one tick. For exclusive occupancy, reserve vertices and directed transitions by time, reject opposite transitions, support waiting and release stale claims on cancellation. In continuous movement, combine route choice with a local controller and test doorway throughput.

A staging point is only a proposed angle. Before committing to a flank, validate the agent's last known target, movement permissions, exposure, retreat route and synchronization window. Verify attack range and line of sight again on arrival. The example never grants an attack.

## Trace contract

Coordinates are zero-based `[x, y]` from the top left. Each item of `scenarios` has extent, start, goal, walls, sparse `[x, y, price]` overrides, a reverse field indexed by `[y][x]`, agents and an optional change. Unlisted traversable entries cost 1. A null field cell is blocked or unreachable. The displayed field points to the common goal even when squad members use separate staging fields.

Before an agent's delay it is off the board. At tick T draw `path[T - delay]` until the final index. Retire arrivals or hold them at their assigned stage. For the closure switch fields and apply the blocked list at the change tick. The original path is a comparison only. The exported actor path already includes the detour.

## Scope and verification

One reverse solve with a binary heap takes O((V + E) log V) time on this graph and O(V + E) space. Each unique candidate gate adds one solve. Reuse incoming adjacency and fields across actors that share the same graph revision, traversal permissions, cost profile and goal. A changed price can make a cheaper route available even if no edge on the old path closed.

The [tests](test_routes.py) compare every ordered pair on 30 seeded directed graphs with a forward relaxation oracle. They also exercise blocked paths, weighted entry, invalid inputs, stable assignments, slot capacity, closure and reopening, and the exported trace. Use a fresh seed and a map with a different topology when integrating this policy into a game.

## Replay the decisions

From a writable scratch directory, run `python -B /path/to/game-navigation/examples/replay.py 17`. Open `route-studies.html` locally. The generator uses [this template](replay.html.in) and refuses to overwrite a prior export. The selector changes studies. Play pauses and resumes. The slider moves through a trace without requiring network access.

1. Three routes. Pause before and after the split. Compare the remaining effort with the number of steps. Change the seed in a second directory and compare the order of assignments.
2. Hold the flanks. Watch each agent stop on its own ring. The center target is intentionally left free. These are staging reservations only.
3. A gate closes. Drag across tick five and inspect the values on both sides. The actor is allowed to revisit a tile after the graph changes.
4. Brake before the bend. The slider advances by distance. The displayed speed is a calculated limit profile with separate acceleration and braking bounds. This is a teaching model, not recorded vehicle telemetry.
5. Last known position. The scripted observer investigates the near side of the shutter while the player keeps moving beyond it. Use this as an expectation for a perception test. It does not implement sensing or path search.

Only the first three studies run the Python route solver. The last two illustrate separate design decisions. [How to run the studies](../SKILL.md) explains how to pair each with product evidence.
