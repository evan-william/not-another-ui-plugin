# Pursuit, racing and traversal

Pick the section that matches the movement constraint. A legal next step depends on what the actor knows, the space its body occupies and the speed or ability it brings into the step.

**Evidence first.** Open the named stills before choosing cues. From this skill directory, run `python ../ui-reference-library/scripts/media.py game need-for-speed-heat-map` and open the returned screen. Repeat with the comparison ID. For timing, inspect a recorded simulation or the running game. The gallery recording only shows browsing. Keep the observed behavior, the proposed rule and the test result separate in your notes.

The linked talks, articles and studies describe their own systems. All recipes, numbers and tests below are proposed designs for an original game.

## Street racing and team pursuit

Compare [Heat](https://interfaceingame.com/screenshots/need-for-speed-heat-map/) (`need-for-speed-heat-map`) with [No Limits](https://interfaceingame.com/screenshots/need-for-speed-no-limits-map/) (`need-for-speed-no-limits-map`). Heat keeps a dense road network visible behind a single garage preview and offers a route command. No Limits puts large destinations over the city. Decide whether the player is reading intersections or choosing a mode. Avoid covering a fork with a destination preview during a chase.

[EA's Unbound Volume 8 description](https://www.ea.com/games/need-for-speed/need-for-speed-unbound/news/vol8-cops-vs-racers-update) documents a four-on-four chase with role changes, AI support and pursuit equipment. That establishes team objectives. It leaves the underlying route selection unspecified.

### Three exits from one junction

1. Represent a state as an incoming lane, junction and next required checkpoint. Store legal outgoing movements, direction, clearance, turn radius and closures. Two crossing road centerlines at different heights have separate junction IDs. Require a ramp to change levels.
2. Predict a few future road segments from the last observed heading, speed and legal turns. Track a probability and an arrival interval for each branch. Expire that prediction when the observation goes stale. A visible turn can immediately eliminate alternatives.
3. Estimate travel seconds along each reachable approach, including braking, turn delay and setup. An interceptor arriving after the racer cannot take that job. Check that the unit can leave the junction again.
4. Reserve one follower, then assign distinct approaches to the remaining units. Give each job a time window and release it when the unit gets stuck, the road closes or the prediction expires. Keep a fallback patrol for units without useful assignments.

Suppose a racer could reach west, center and east in 6, 8 and 10 seconds respectively. A supporting car needs 7, 5 and 6 seconds plus one second of setup. West is already too late. If center is covered, east is viable. If the player turns west, let them gain ground. A fair escape is a valid simulation result.

~~~text
for unit in available_units:
    for branch in predicted_branches:
        approach = legal_route(unit.state, branch.staging_lane)
        if approach.missing: continue
        ready = approach.seconds + unit.setup_seconds
        if ready > branch.earliest_arrival: continue
        bid = branch.probability * coverage_value - time_weight * ready
        offer(unit, branch, bid)
assign_best_disjoint_jobs(include_idle=True)
~~~

For three jobs, enumerate feasible assignments and compare total bid including the idle option. For larger fleets use a matching solver with capacity slots. Resolve equal bids using a stable seeded order at assignment time. Keep a role until infeasible or until the replacement repays its switching cost. Randomly changing lanes each tick produces swerving.

**Replay.** Hide the turning car behind a truck, remove one ramp and delay one teammate's radio update. Log the observation timestamp, approach ETA, rejected turns, job owner and release reason. Verify that a stale message cannot revive a closed route.

### Make the chosen route drivable

[Technical University of Munich's trajectory project](https://github.com/TUMFTM/global_racetrajectory_optimization) distinguishes minimizing curvature from minimizing time. [Sony AI's GT Sophy account](https://ai.sony/archive/How-to-Train-Your-Race-Car) describes reinforcement learning across traffic situations. Start testing conventional controllers in similarly varied conditions, including a crowded start and a side-by-side corner.

- Sample a reference curve by distance, with signed curvature in inverse meters. Offset passing lines inside track limits after subtracting half vehicle width and a safety margin. Reject self-intersections and routes that miss a checkpoint.
- Bound speed at each sample with `min(top_speed, sqrt(lateral_accel_limit / abs(curvature)))`. Use top speed on straight segments. For a 25 m radius and an 8 m/s² lateral limit the corner cap is about 14.1 m/s.
- Sweep backward from each restriction. With positive available deceleration `b` and spacing `ds`, cap the previous speed at `sqrt(next_speed² + 2*b*ds)`. Sweep forward using available drive acceleration. Repeat around the lap seam until the caps settle. Respect the current speed even when the target is unattainable. Log late braking and begin recovery.
- For a simple car model, follow [Coulter's pure pursuit geometry](https://publications.ri.cmu.edu/storage/publications/pub_files/pub3/coulter_r_craig_1992_1/coulter_r_craig_1992_1.pdf). Choose a forward point along the active lane. With the rear axle as origin, forward axis x and left axis y, request curvature `2*y/(x²+y²)` and steering `atan(wheelbase * curvature)`. Skip coincident targets. Clamp steering angle and rate. Extend lookahead at speed but shorten it before sharp turns.
- These caps assume simplified grip. Reduce available braking while cornering, sample the vehicle footprint through the maneuver and test on the actual handling model. Reject passes whose predicted swept bodies overlap. Leave room for a vehicle already alongside. If the pass closes, fall in behind.

Compare `f-zero-finish-first` with `dirt-3-race-win`. One retains a small course outline and speed display while the other gives the result center stage. Reserve the racing line for decisions while the player still controls the vehicle. Verify the transition in a playable lap.

## Horror, stealth and search

[Creative Assembly's design talk](https://www.gdcvault.com/play/1021852/contactUs) discusses the creature's senses in Alien: Isolation. [Tommy Thompson's analysis](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation) describes how the director tracks pressure. [Ubisoft's Blacklist talk](https://www.gdcvault.com/play/1020195/Modeling-AI-Perception-and-Awareness) discusses context and consistent player feedback.

Separate three inputs. The pacing system may schedule a quieter interval. The perception system supplies an observation with a source, position, uncertainty and timestamp. The planner receives a search area derived from those observations. Keep hidden player coordinates out of route scoring.

1. **Last contact.** Save the last visible location and velocity. After contact breaks, grow a possible region by elapsed time times plausible speed along traversable paths. Account for one-way exits and doors. Use the actor's known map. Sound can travel through a vent the actor cannot enter.
2. **Investigate.** Model rooms as nodes and openings as portals. Propagate a sound event with distance and door attenuation, then choose a reachable listening point. Avoid treating a muffled event as an exact sighting. Merge repeated evidence from the same source.
3. **Search.** Rank candidate viewpoints by likely unseen area revealed per second of travel and inspection. Give one guard the doorway while another checks a blind corner. Mark only the area actually observed. A locked cupboard stays uncertain.
4. **Disengage.** Decay stale beliefs and release searches when the budget expires. Telegraph an inspection before opening cover. A quieter interval can reduce search frequency without erasing an active sighting.

~~~text
prior = spread(previous_belief, elapsed, known_portals)
posterior = prior * likelihood_of_observation
for cell in actually_checked:
    posterior[cell] *= 1 - detection_probability[cell]
if sum(posterior) <= epsilon: end_search_or_request_new_evidence()
else: normalize_and_assign_viewpoints(posterior)
~~~

**Replay.** Run identical guard inputs twice while moving the hidden player to different unseen rooms. For a fixed seed, guard choices should match until new evidence arrives. Then trigger a decoy on one side. Check that only actors within hearing range or informed over a valid communication channel respond. See [perception and memory](../../game-ai-and-perception/SKILL.md).

**Read the cue.** Compare the crouch instruction in `hitman-2-vegetation` with the explicit floor selector in `hitman-2-miami-map`. The first can teach a local rule without exposing the search graph. Compare the schematic rooms in `resident-evil-2-map` with the handheld map in `metro-exodus-check-map`. Check whether an urgent route remains readable when the character's hands obscure the world. A still cannot establish whether opening a map pauses time.

## Platformers, climbing and companions

[DIE SOFT's Little Nemo devlog](https://diesoft.games/2024/08/18/devlog-pathfinding.html) describes follower abilities, one-way platforms and jump edges carrying the launch velocity that passed collision tests.

- Compress continuous walkable surfaces into intervals. Add candidates at edges, landing zones, climb anchors and intermediate takeoff points for low ceilings. Keep directed actions for drop, jump, wall cling, vault and ride. A drop rarely implies a reverse jump.
- Search states include the interval, entry speed range and relevant ability state. A dash spent reaching the ledge cannot be reused before its reset. A shorter route arriving too slowly for the next jump may be a dead end.
- Generate a candidate jump with an estimated flight time. For positive upward y and constant downward acceleration of magnitude g, try `vx = dx/t`, `vy = (dy + g*t²/2)/t`. Reject impossible initial speeds. For fixed jump impulses sample allowed inputs instead. Replay the actual controller at the game's fixed step, sweeping the full character shape. Check headroom, one-way rules, apex, landing speed, support width and room to stop.
- Store the tested input sequence, takeoff tolerance, landing interval and geometry revision. Include arrival phase and a wait edge for moving platforms. Revalidate before launch. Once airborne, apply legal correction controls and replan from the actual landing.
- Give a follower its own reachable rendezvous near the player. If left behind, choose an explicit catch-up rule allowed by the game. Test a changing destination while airborne and a platform that disappears after takeoff.

`hollow-knight-map` summarizes rooms and vertical connections. `sekiro-shadows-die-twice-wall-cling` places an action cue near a traversal situation. Keep an overview readable and reveal the exact input only when the character satisfies the movement preconditions.

## Flight, swimming and zero gravity

[Warframe's Archwing presentation](https://gdcvault.com/play/1022017/Getting-off-the-NavMesh-Navigating) spans open asteroid fields and tight wreckage. [The accompanying technical chapter](https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter21_3D_Flight_Navigation_Using_Sparse_Voxel_Octrees.pdf) explains sparse voxel octrees for flight.

1. Use a uniform 3D grid for a small bounded arena. For a large sparse level subdivide cells near obstacles. Connect adjacent free volumes across their shared openings, including unequal cell sizes. Weight links by distance or estimated time to avoid penalizing densely subdivided space.
2. Validate the swept hull through every opening. Reject diagonal contact through corners. Keep portal waypoints for narrow passages and smooth only segments whose entire sweep remains clear.
3. A hovering drone may stop and rotate. A fast craft needs heading and speed states or prevalidated turn arcs. Check `turn_radius = speed² / available_lateral_acceleration` before accepting a bend. Route swimmers using velocity relative to the current. Reject upstream links when no permitted control achieves positive progress.
4. Reserve entry windows for narrow tunnels and provide holding space outside. If a hatch shuts, brake or divert before the last safe point. Keep a fallback approach for craft unable to hover.
5. Test two passages with matching horizontal coordinates at different heights. Fly the smallest and largest hull through a bend, then reverse traffic. Measure minimum clearance and failed turns independently of path length.

`starfield-ship-hud-2` leaves a central aiming circle open with instruments low in the cockpit. For a waypoint above or behind the craft, test a directional cue and distance under roll. Verify it distinguishes a target behind a bulkhead from the next reachable opening.
