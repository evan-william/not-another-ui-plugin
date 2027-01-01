# Moving a group through shared space

A crowd can know the shortest way to a door and still fail to get through it. Start with a replay at the first point where progress stops. Inspect the destination, selected route, claim on the next resource, desired velocity and actual displacement separately. A blocked doorway, a full destination and two actors repeatedly yielding to each other need different fixes.

## Choose a comparison before implementing

Read the source closest to the failure. Open the embedded comparison when studying movement. Record which phase it demonstrates, one design choice it supports and a case it leaves unresolved. The techniques below are implementation proposals unless attributed to a specific source.

| Decision | Evidence to open | Question to answer |
| --- | --- | --- |
| Share work across moving targets | [Riot's Swarm engineering report](https://www.riotgames.com/en/news/the-tech-behind-swarm), cost and flow animation, then the goal index visualization | When one target moves, which cells still have a valid cheapest goal? |
| Distribute attackers at close range | [Fatshark's Vermintide 2 slot comparisons and Darktide avoidance clips](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452/1) | Does the problem begin on approach or only once everyone reaches the player? |
| Respond to a new obstacle | [Red Blob Games' interactive tower defense diagrams](https://www.redblobgames.com/pathfinding/tower-defense/index.html) | Move a wall. Which costs change far from the edit? Which seeds become unreachable? |
| Keep an ally on the correct side of a doorway | [Ellie’s follow region, figure 35.1](https://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter35_Ellie_Buddy_AI_in_The_Last_of_Us.pdf#page=4) | Does the candidate still have room to move forward with the leader? |

For the command surface, resolve stills from the game navigation skill folder with `python ../ui-reference-library/scripts/media.py game <id>`. Inspect the returned screen. In a Plus installation, use the local image first. If a referenced source cannot be opened, record that limitation and test the behavior in a local replay.

- [Bad North](https://interfaceingame.com/screenshots/bad-north-select-your-squads/) (`bad-north-select-your-squads`) shows two clusters under different banners, a location pin and a selected move command. Try a single destination marker per ordered group. Inspect individual slot assignments in a diagnostic overlay.
- [Company of Heroes 2](https://interfaceingame.com/screenshots/company-of-heroes-2-attack/) (`company-of-heroes-2-attack`) places small group markers and blue territorial outlines over open ground. Check that a route remains distinguishable from a territory boundary at the widest zoom.
- [Northgard](https://interfaceingame.com/screenshots/northgard-build/) (`northgard-build`) keeps a building palette at the edge while the settlement and rocky divide remain visible. Preview the usable entrance on the ground and flag disconnected work sites before placement.

Those stills show what players can see. A gallery recording cannot establish formation speed, aggro rules or which solver a studio used.

## Tower defense and swarm targets

A scripted lane needs an ordered route and a progress coordinate. A maze the player can edit needs a connectivity check. For each movement profile, seed the permitted exits with zero. Expand through incoming edges, charging the original forward traversal cost. For a move from u to v, compare `cost(u,v) + distance[v]`. Choosing by neighbor distance alone can send a unit across an expensive bridge.

Preview a build against a temporary graph. Check every required spawn and affected active ground unit, including large footprints. Also check for occupied or reserved swept space. If the rules forbid sealing the last route, reject before spending currency. If siege play is intended, model an explicit breach action with permission, duration and a valid target. Never walk through a wall because a high cost happened to win.

Riot describes a multi-goal field for Swarm with a bit set for each champion contributing to a cell's minimum. For a smaller implementation, keep a list of tied goal IDs. Match each candidate successor to the selected goal when identity matters. If the actor must pursue one specific target even when another is cheaper, request a separate field for that target. A union of nearest goals loses the cost to a more distant locked target.

### Three branches without jitter

Decide whether the design promises optimal routes, a bounded detour or a fixed spread. All three can use the same route candidates. Identify a branch by its first distinct portal beyond the shared approach. Three paths with different first steps that merge before the same bridge count as one branch.

1. Compute a complete feasible route via each branch. Reject routes that revisit the fork, miss a mandatory waypoint or cannot clear the narrowest passage. Check that the route actually traverses the selected portal.
2. Suppose total travel times are 12, 13 and 18 seconds. A strict shortest-path policy admits only 12. A 15% detour budget admits 12 and 13. If all three must see traffic, supply competitive geometry or make the longer route part of an explicit tactical order.
3. Among eligible branches, estimate waiting time from the queue ahead divided by measured throughput. Freeze estimates for the assignment batch. Add newly assigned bodies to the provisional load in stable order. Keep seconds and danger weights in documented units.
4. For variation, draw once from the stable list using the match seed, wave ID, group ID and fork ID. Weight each option by exp(-extraSeconds / temperatureSeconds) with a positive temperature. Subtract the cheapest eligible total time to get extraSeconds. At a temperature of one second, 12 and 13 seconds yield roughly 73% and 27%. For a guaranteed split of twelve independent units at three equal gates, allocate four per gate and shuffle those twelve assignments with the seed. Independent random draws give no such guarantee. Treat a squad that must stick together as one assignment.
5. Keep the branch until the group passes its portal. Release the claim on cancellation, death or a confirmed closure. Switch for a saving only when it exceeds the cost of turning around plus a margin for noisy estimates. A hard closure overrides that margin.

Test mass spawning, a last-second closure and reopening. Count completed crossings at each gate. A nice distribution at spawn can conceal an immediate merge or a late reversal.

## RTS formations and flanking

[Supreme Commander 2's flow-field tiles](https://www.gameaipro.com/GameAIPro/GameAIPro_Chapter23_Crowd_Pathfinding_and_Steering_Using_Flow_Field_Tiles.pdf) describe sharing guidance across units on large maps. For a formation, find a corridor for the group anchor and give each actor a reachable final slot. Project positions onto the correct connected component, reject overlaps and preserve left-to-right ordering where possible. Compare arrival times and slot changes when the order rotates.

Before a narrow segment, compare usable width with the formation's lateral footprint including clearance. Compress into files before entry. Reserve the exit landing area. Rebuild ranks after the last member clears the exit, with separate thresholds for entering and leaving file mode. A column cannot safely re-form halfway across a bridge.

[Guerrilla's Killzone tactics](https://www.guerrilla-games.com/read/killzones-ai-dynamic-procedural-tactics) combine map information with current circumstances to evaluate positions. Adapt that idea to a flank by choosing a destination that changes the angle of approach. A random side road may return to the same front.

```text
contact = squad.last_shared_observation
if contact.expired or anchor_cannot_hold:
    return regroup_or_search

for slot in reachable_staging_slots_near(contact.position):
    reject occupied slots, bad clearance and forbidden regions
    approach = plan(unit, slot, known_hazards)
    reject missing routes, exposed crossings beyond budget and late arrivals
    reject slots whose intended next action has no legal execution position
    angle = separation_about(contact.position, anchor.position, slot)
    rank by useful angle, cover, travel time, exposure and overlap with other routes

claim an available slot and its approach portal together, or stay in support
on arrival refresh perception and validate the action against current geometry
```

Measure angle between vectors from the observed contact to the anchor and to the staging slot. A zero-length vector gives no useful angle. A protected staging slot may deliberately lack sight. Check a reachable peek position for the intended action. Give the player a readable cue such as movement through a visible crossing or a directional call. If sight is lost, update only from new evidence. See [perception](../../game-ai-and-perception/SKILL.md) and [hit validation](../../combat-validation/SKILL.md).

## Cooperative passages and deadlocks

[David Silver's Cooperative Pathfinding](https://ocs.aaai.org/Papers/AIIDE/2005/AIIDE05-020.pdf) describes searching space and time with reservations and bounding work with a rolling window. First decide which conflicts the simulation forbids. The following policy assumes synchronous moves on a grid with exclusive occupancy. A despawning actor releases its goal. A parked actor continues to occupy it.

```text
for actor in stable_priority_order_with_wait_age:
    search states (cell, tick) including a wait action
    for each transition u at t to v at t + duration:
        require a legal move for this footprint and traversal mode
        reject another owner's occupancy at arrival
        reject overlapping reverse edges and crossing swept footprints
        reject a portal whose capacity is exhausted during traversal
    require a safe stopping point at the end of the committed prefix
    atomically replace this actor's old future claims with the validated prefix
    if replacement fails, preserve existing safe claims and resolve the conflict
```

Start with actual occupants protected until a departure is confirmed. Read other actors' committed reservations while ignoring the replanning actor's replaceable suffix. Recheck versions before committing. Protect a waiting actor for the full wait. Time is traversal duration, even when a route's score includes a danger penalty. For continuous movement, extend occupancy until the body physically clears the crossing. A late mover must hold incoming traffic before future claims become unsafe.

A short window can strand a unit halfway down a corridor. Grant entry only with a protected exit or a passing bay. Where the corridor exceeds the horizon, reserve its direction and exit for a bounded batch. Let the opposing queue age. With two equal queues and repeated arrivals, assert that both directions eventually cross under the chosen scheduling policy.

- **Deadlock.** Build edges from waiting actors to the owners blocking them. For a persistent cycle, select a yielding actor with a reachable refuge, reserve its retreat, then release displaced future claims and replan affected actors. With no refuge, stop upstream admissions and report the unsatisfied constraint. Two bodies cannot swap in a fully occupied two-cell corridor.
- **Livelock.** Track repeated decisions and lack of progress along the corridor. Two units can both be moving yet continually mirror each other. Keep passing side and right of way stable for the encounter.
- **Local avoidance.** [ORCA](https://gamma-web.iacs.umd.edu/ORCA/) shares collision-avoidance responsibility between cooperating agents. Feed it preferred velocities along the planned corridor. Check the final swept move against geometry and acceleration limits. A human-controlled actor may never reciprocate. Leave extra stopping room and use a unilateral response. Do not infer guaranteed arrival from collision avoidance.

## Different jobs need different destinations

**MOBA lanes.** [Riot patch 26.10 notes](https://www.leagueoflegends.com/en-us/news/game-updates/league-of-legends-patch-26-10-notes/) describe removing a minion aggro trigger that could make target changes look arbitrary. Log the event that authorized each target change. Keep the lane assignment, checkpoint index and engagement target separate. A temporary chase may leave a lane within a leash. Rejoin the next legal point on the assigned lane when the target becomes invalid. Use progress along connected lane segments so a nearby hairpin cannot skip a checkpoint. Replay mirrored waves without player input and compare first contact, time spent blocked and survivors. Swarm's multi-target example above describes a distinct mode. Use it for field mechanics only.

**Colony and logistics.** [Factorio's smarter robots](https://www.factorio.com/blog/post/fff-374) compares task assignment using an estimate of where and when busy robots will finish. For a hauling job, compare available time, approach, pickup service, loaded travel and unloading. Check the loaded footprint on the return leg. Reserve stock, an interaction position at the pickup and capacity at the destination as one transaction. If a job is canceled in transit, keep the carried goods accounted for and schedule a valid drop. Test two workers competing for the final item and a warehouse removed after pickup.

**RPG companions.** Prefer a band around the leader to a single trailing point. Generate candidates on the walkable surface, test connectivity, forward clearance and separation from the player's next step. Prefer the current side while it remains acceptable. Follow the player's recent traversable breadcrumbs through a doorway, then release the doorway. Test a sudden reversal, a narrow staircase, an elevator departing early and a conversation that freezes the leader.

**Interactive links.** A ladder, ferry or locked gate has an entry, exit, required capability, occupancy limit, duration and cancellation behavior. Check permissions when planning and again at entry. Reserve the exit before starting an irreversible traversal. When an interruption arrives mid-link, resolve it to a legal endpoint under the action's rules. Release the claim after physical clearance.

## Measure the failure at scale

Compare individual searches, a shared field and a hybrid on the same replay. Vary agents, distinct goals, map edits and corridor width independently. A shared field can lose its advantage when every agent has a unique destination. [Factorio's path cache discussion](https://www.factorio.com/blog/post/fff-121) illustrates reusing portions of existing paths. Revalidate the connectors and changed segments before reuse.

Key shared data by movement profile, objective set, terrain and relevant cost revisions. Invalidate affected regions and their upstream dependents. Compare incremental results against a fresh solve after both increases and decreases. Publish a complete version atomically. While a rebuild is pending, validate the next movement against live collision and stop before an invalid edge.

Record median and tail planning time, peak expansions per tick, route switches per fork, maximum wait per actor, contacts per crossing and completed arrivals per second. Replay the same input with reversed storage order. If a deterministic simulation changes, inspect iteration order, tie handling, seeds and parallel commits. Budget optional replans separately from immediate safety checks.
