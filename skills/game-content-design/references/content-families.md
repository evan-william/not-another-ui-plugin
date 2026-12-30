# Content families

Start from a decision players face. Give each piece one main job and let other pieces cover its limitations. Harvey Smith's orthogonal unit differentiation test asks whether two units serve different primary roles and whether one can compensate for a weakness that more copies of the other cannot address. The public transcript is a [third-party copy of Smith's talk slides](https://slidetodoc.com/orthogonal-unit-differentiation-harvey-smith-witchboyionstorm-com-intro/).

## Assign each piece a job

| Family | Decisions it can create | Tell to expose | Questions for the counter |
| --- | --- | --- | --- |
| Structure | Partition space, provide cover, redirect signals | Material silhouette and boundary preview | Can an alternate route or a particular action defeat it? |
| Terrain | Change traversal cost, route sound, or sustain an effect | Surface texture and a path overlay | Can the player preview the affected route or cross with a different kit? |
| Route | Control crossing, timing, or access to a shortcut | Lane markings, approach indicator, or closing cue | Is the cost of staying on the ordinary route clear? |
| Unit | Scout, hold, interrupt, assist, or relay information | Distinct silhouette and intent indicator | What opportunity opens while the unit commits to its role? |
| Hazard | Temporarily change available space, information, or actions | Forecast, footprint, or timing cue | Does the player have time and space to respond? |
| Utility | Store a state, buffer work, recover, or change an existing rule | Interaction preview and clear capacity or scope | Can people reverse it or adjust upstream choices? |
| Rule or modifier | Change how two pieces, actions, or schedules interact | Preview of altered behavior or outcome | Is the change legible when combined with other modifiers? |
| Ability | Detect, relocate, hand off, interrupt, or recover | Intent cue and affected target highlight | Can timing, resource cost, or positional change alter the decision? |

Describe the player's sequence in plain language. A racing player might trade time for a safer recovery lane. A puzzle player might move a linked piece only after checking its destination. If changing the cost, timing, or appearance leaves the underlying choice intact, record a variant.

## Check combinations

| Combination | What it should enable | Risk and check |
| --- | --- | --- |
| Racing recovery lane and timing aid | Take a safer path and measure its timing cost | Keep the ordinary route viable. Report how the timing comparison handles leaving the course. |
| Puzzle mirror link and reset anchor | Preview a paired move and recover from a failed setup | Verify that a reset applies to the intended piece and preserves coherent linked state. |
| Management buffer and staggered shift | Smooth a temporary supply or staffing shortfall | Give both mechanisms a distinct purpose and check empty, full, and delayed states. |
| Co-op handoff and shared checkpoint | Transfer an active role and regroup after separation | Keep ownership visible during cancellation or reconnect. |

Keep responses available at the same progression tier as the mechanic. Test an early configuration, a complementary pair, and a plausible low-resource response. When one option consistently dominates, inspect which levels, resources, and alternatives were available before changing its cost.

## Use stable mechanic IDs

The fixtures use one JSON object per line. Required fields are `id`, `family`, `role`, `trigger`, `targeting`, `effects`, and `blockers`. Each object can include `tell` and `counters`. `effects` is a nonempty list and `blockers` may be empty. `blockers` and `counters` have different jobs. A blocker is a rule or state that prevents the mechanic from taking effect. A counter is something a player can deliberately do to deny, bypass, or undo it.

Keep the trigger and target shape as stable primitive IDs. Effects, blockers, and counters are unordered collections of stable IDs, so changing their list order has no effect on the signature. Use a primitive name that represents sequencing if order changes behavior. Keep quantities, prices, cooldowns, and unlock tiers in separate tuning fields. The linter excludes those fields as well as labels, family, role, and tells. Adding damage tiers to effect names hides variants from that check.

The lint catches shared declared structures. Use a coverage matrix to find roles missing from a progression tier. Use runtime tests and playtests to catch mechanically equivalent pieces that have differently named primitives.
