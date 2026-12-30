# Content families

Start from a decision players face. Give each piece one main job and let other pieces cover its limitations. Harvey Smith's orthogonal unit differentiation test asks whether two units serve different primary roles and whether one can compensate for a weakness that more copies of the other cannot address. The public transcript is a [third-party copy of Smith's talk slides](https://slidetodoc.com/orthogonal-unit-differentiation-harvey-smith-witchboyionstorm-com-intro/).

## Assign each piece a job

| Family | Decisions it can create | Tell to expose | Questions for the counter |
| --- | --- | --- | --- |
| Structure | Partition space, provide cover, redirect signals | Material silhouette and boundary preview | Can an alternate route or a particular action defeat it? |
| Terrain | Change traversal cost, route sound, or sustain an effect | Surface texture and a path overlay | Can the player preview the affected route or cross with a different kit? |
| Door | Control who can pass, when the route changes, or what can travel through | Open state, hinge direction, and closing cue | Can players hold it, reopen it, or take another route? |
| Trap | Delay, separate, displace, or reveal a visitor | Armed marker, footprint, or timing cue | Does the player get time and space to react? |
| Unit | Scout, hold, interrupt, assist, or relay information | Distinct silhouette and intent indicator | Can the player pursue a different objective while the unit holds its role? |
| Hazard | Change which area is safe as the encounter progresses | Forecast and spreading edge | Can the player see a retreat path before the area changes? |
| Item | Create a lure, grant access, or change an existing rule | Purposeful icon and an interaction preview | Can an opponent observe, interrupt, or bypass the effect? |
| Adventurer skill | Detect, relocate, clear, or recover | Windup cue and beneficiary highlight | Can a blocker, cooldown window, or positional change matter? |

Describe the player's sequence in plain language. For a one-way door, it could be “The hinge tells me which way I can cross. I commit to the detour now or find a route that lets me return.” If the choice is identical after replacing the door with a cheaper door, record them as variants or redesign one.

## Check combinations

| Combination | What it should enable | Risk and check |
| --- | --- | --- |
| Relay bell and a timed door | A scout signals an ally and reshapes the open route | Verify the party can cancel the signal, hold a door, or take an alternate route. |
| Redirecting pad and slowing terrain | A placement choice sends an intruder into a slower lane | Prevent self-triggering loops. Check the encounter after removing each piece. |
| Mist vent and a route beacon | Scouts trade visibility for information about a detour | Verify the beacon provides usable information before the route is needed. |
| Supply decoy and a protective unit | A visitor can spend time investigating or follow the original objective | Give the visitor an observable way to identify the decoy, and ensure ignoring it stays viable. |

Keep counters available at the same progression tier as the mechanic. Test one early build, one synergistic build, and a plausible low-resource response. When a piece consistently dominates, look at the maps and available alternatives before changing cost.

## Use stable mechanic IDs

The fixtures use one JSON object per line. Required fields are `id`, `family`, `role`, `trigger`, `targeting`, `effects`, and `blockers`. Each object can include `tell` and `counters`. `effects` is a nonempty list and `blockers` may be empty. `blockers` and `counters` have different jobs. A blocker is a rule or state that prevents the mechanic from taking effect. A counter is something a player can deliberately do to deny, bypass, or undo it.

Keep the trigger and target shape as stable primitive IDs. Effects, blockers, and counters are unordered collections of stable IDs, so changing their list order has no effect on the signature. Use a primitive name that represents sequencing if order changes behavior. Keep quantities, prices, cooldowns, and unlock tiers in separate tuning fields. The linter excludes those fields as well as labels, family, role, and tells. Adding damage tiers to effect names hides variants from that check.

The lint catches shared declared structures. Use a coverage matrix to find roles missing from a progression tier. Use runtime tests and playtests to catch mechanically equivalent pieces that have differently named primitives.
