# From a price on each tile to a reliable route

## Choose what the graph means

| Query | First implementation | Failure that changes the choice |
| --- | --- | --- |
| One actor, one goal, equal edges | BFS with a parent per discovered state | A ladder costs three steps. Use weighted edges. |
| One actor, one goal, variable edges | A* with a proven lower bound | Teleports or cheap ramps violate it. Start with a zero heuristic. |
| Many actors, one stable destination | Reverse BFS or Dijkstra and a shared successor field | Access or movement costs differ. Split profiles. |
| Many interchangeable exits | Seed all legal exits with their terminal costs | The mission requires one specific exit. Keep goal identity. |
| Long routes on a changing world | Coarse connected regions plus a detailed local search | A coarse crossing lacks clearance. Validate the connector and retry. |
| Narrow passages with timed contention | Include arrival tick and wait edges within a horizon | A permanent blockage needs a new global route. |
| A fixed rail or authored wave | Ordered waypoints and measured distance along a lane | Players can change connectivity. Validate the graph after each edit. |

[Red Blob Games' search diagrams](https://www.redblobgames.com/pathfinding/a-star/introduction.html) show frontier expansion. Compare the explored region and final cost on your own map. A smaller visited area alone says nothing about whether the resulting action can execute.

Treat one-way doors, drops and conveyors as directed edges. Exclude an impassable edge. A large finite penalty still allows a path through a wall. Inflate obstacles by the moving body's footprint, including turns. On a square grid allow a diagonal only when the swept body clears both adjoining corners. A line through the cell centers can pass where the body cannot.

Write units down. If the objective is time, start with distance divided by permitted speed plus wait and interaction time. Express danger as an explicit willingness to spend extra seconds to avoid exposure. A lethal exclusion belongs in legality. Avoid negative rewards inside the graph. Rank desirable goals outside the shortest-path solve.

## Price the remaining trip

Let `D(u)` be the cheapest remaining cost from state u to the destination. Set the goal to zero and other values to infinity. For each **forward** edge u to v keep its forward cost in v's predecessor list. See [the tower defense walkthrough](https://www.redblobgames.com/pathfinding/tower-defense/) and [the worked implementation](../examples/routes.py).

```text
push (0, goal)
while the minimum queue has entries
    pop (price, v)
    skip if price differs from D(v)
    for each (u, forwardCost) in incoming(v)
        offer = price + forwardCost
        if offer < D(u)
            D(u) = offer
            push (offer, u)
```

At runtime minimize `cost(u,v) + D(v)` over legal successors with finite distance. If entering mud costs 8 and the mud cell has 1 left, its offer is 9. A dry cell with 4 left and entry cost 1 offers 5. Choosing the smallest neighbor label would pick mud. When reversing a search that charges on entry, add the cost to enter **v**, even as the search traverses back to u.

With strictly positive costs, a correct optimal step reduces D. Zero-cost cycles require a separate acyclic successor tree or a hop-count tie break. The sample rejects zero-cost edges. For floats compare with a documented tolerance and check progress separately. Never normalize an infinite or zero gradient. At a goal stop, at an unreachable state invoke explicit failure handling.

A smooth direction field may interpolate across a wall. Project the proposed velocity into the legal corridor and sweep the body each tick. At a fork, follow the selected portal until the actor clears it. Averaging two valid directions can point directly into the obstacle between them.

## Three branches, three different promises

Draw two junctions and three corridors. Put the decision gate inside each distinct corridor after the shared prefix. For a gate g, price the best route from start to g plus the best route from g to the destination. Validate that the concatenation crosses the intended portal in the right direction without doubling back. For complex maps use a directed portal edge and a constrained corridor search. Reject a splice that loops through the destination or visits another branch first.

The [example](../examples/README.md) uses an outer route of 20 steps on each side. The center takes 14 steps, six of which cost two. All three therefore cost 20. A minimum-cost policy permits every route. One solve per gate is enough for the whole batch when costs and permissions are shared.

- **Exact balance.** Sort actors by stable ID. Give each eligible gate capacity two. For six arrivals, choose among the least occupied eligible gates and use a seeded draw for ties. Expect 2, 2, 2. A seed changes identities. A seventh arrival needs a queue or a new allocation window.
- **Independent variety.** For each actor sample once from normalized weights such as `exp(-(cost - best) / temperature)` for positive temperature, after enforcing the detour budget. Independent draws allow everyone to choose the same lane. Test frequencies over many seeds. Do not promise a quota.
- **Tactical flank.** Reserve distinct *destinations* with sight, cover and escape checks. The center stage costs 12 and both side stages cost 15. A detour allowance of three admits all three. With zero allowance, only the center qualifies. Release the reservation on abort, death, timeout or goal change. Recheck the firing angle after arrival.

Persist the route key, selected goal, assignment epoch and reservation. Reconsider immediately on invalidation. For soft changes compare remaining costs from the current position, include switching cost and require a sustained advantage. Keep random draws independent of render frames. For synchronized play, define the generator and input ordering across machines.

## Editing the map while actors move

1. Stage a placement against a private graph snapshot. Recompute reachability for every required spawn, active actor and objective with its movement profile. Include the actual occupied shapes. Reject or explicitly handle a sealed route before charging the player.
2. Publish collision, graph revision, cost field and reservations consistently. Reject results from earlier jobs. If the graph changed while the job ran, revalidate before publishing. While waiting, never walk into a newly blocked edge on an old route.
3. At tick five in the closure example the actor reaches (6,5) and (9,5) closes. It must backtrack to the split. The old 14-step plan becomes a 26-step trip including the prefix already spent. Reopening a cheap edge can improve routes that never intersected it.
4. Compare every optimization against a fresh solve on small maps. Profile full rebuilds first. For large worlds see [Factorio's hierarchical estimates](https://factorio.com/blog/post/fff-317) and [tiled flow fields in Supreme Commander 2](https://www.gameaipro.com/GameAIPro/GameAIPro_Chapter23_Crowd_Pathfinding_and_Steering_Using_Flow_Field_Tiles.pdf). Keep exact collision checks at tile boundaries.

For long-distance search, A* prioritizes accumulated price plus a lower bound. Four-way movement with a minimum step cost supports Manhattan distance times that minimum. If a new off-mesh link can beat the bound, recompute the heuristic or fall back to Dijkstra. Reopen improved states when consistency is uncertain. Finish when the target is popped with the best valid priority. Compare against a zero-heuristic run.

## Failure probes

| Edit or symptom | Inspect | Pass condition |
| --- | --- | --- |
| A one-way drop reverses | Incoming list, permissions and forward cost | The top can descend. The bottom cannot climb the drop. |
| Actors shake at a fork | Assignment epoch and next portal | Stable input yields no new choice between commitment and exit. |
| A wall appears under a unit | Occupancy and transaction order | Placement is rejected or the documented displacement rule executes. |
| Two lanes meet at one door | Arrival intervals, swap conflicts and wait age | A reserved lane never counts as exclusive access to a shared door. |
| The cheapest path improves | Parent, price and dependent metadata | All values change together. Compare [Factorio's train bug](https://www.factorio.com/blog/post/fff-331). |
| An enemy attacks through a wall | Navigation, perception and hit traces side by side | A valid route cannot bypass the final obstruction check. |
| A high-speed actor tunnels | Swept shape and fixed simulation step | No forbidden crossing at low frame rates or after a hitch. |

Benchmark idle, steady traffic, a burst of new goals, simultaneous edits and a fully disconnected map separately. Track planning time, expansions, peak queue, memory, cache hits, age of stale jobs and longest actor wait. A faster search that leaves a minority permanently stranded fails the test.
