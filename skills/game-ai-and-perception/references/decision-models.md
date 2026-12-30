# Decision models for readable NPCs

Keep four kinds of state distinct. World state belongs to the simulation. Beliefs belong to an actor or an explicitly shared party channel. A selected goal and target represent intent. The body state controls execution and interruption. That separation lets an actor get a clue wrong while the simulation still enforces a wall or cooldown.

| Model | Choose it when | Check for |
| --- | --- | --- |
| Finite-state machine | Execution is a short set of states with clear transition rules. | Interrupted actions release reservations and transition out of windup. |
| Utility selection | Several eligible goals or targets compete on different factors. | Stable tie-breaking, a switch margin, and a reason for each score contribution. |
| Behaviour tree | Designers need an inspectable sequence that can pause, fail, or be interrupted. | A failed child has a visible fallback, and a higher-priority interrupt releases resources. |
| Planning | Goals regularly require new chains of actions as the world changes. | Preconditions, effects, and a cost budget can be tested independently. |

## Carry facts as evidence

Attach subject, observation tick, source, and confidence to perceived facts. Update a persistent location only from a new observation or explicit report; search toward the last-known location when the origin is uncertain. Give facts a lifetime appropriate to their volatility. A door state can expire sooner than a landmark. A damage direction can point toward a safe route or an investigation area without revealing the source.

Filter visible candidates through the shared action validator before scoring a target. Choosing a target and authorizing an effect are separate decisions. Revalidate at the phase where the rules commit damage or apply an effect. A remembered target may justify a search while an intervening wall prevents the attack.

Use the same eligibility semantics for movement and for goals that depend on a route. Apply hazard costs only from the deciding actor's known facts. If two NPCs need one slot, reserve it with holder, purpose, and expiry. A failed route, interrupted action, or expired reservation returns the slot to the pool.

## Tune change of intent

Define the expected game decision for a fixture before choosing weights. Emit the final scores alongside factors and rejection reasons. Keep the current choice if it remains eligible and another does not exceed it by the switch margin. Compare the same ordered action-and-target pair so the margin covers both goal changes and switching between targets. Define exact tie behaviour and intentional interrupts. A high score never restores an ineligible candidate.

Link a strong choice to a visible or audible tell and a plausible counter. The tell should arrive early enough to influence a decision. Readability is part of the encounter and should be checked by observing it in play. Debug traces explain logic to a developer. They cannot show whether a player understood the telegraph.

## Five scenario fixtures

The runnable example receives the character's allowed attack targets from the simulation. Observations and recent reports are separate inputs. It applies small explicit scores, expiry, and a stable switch margin. It does not execute actions, simulate movement, or derive sight from geometry.

| Context | Expected decision | What the player can read |
| --- | --- | --- |
| Low-health knight guarding a mage | Keep the guard goal eligible and hold it over withdrawal. | A guard stance centered on the nearby mage. |
| Low-health rogue sees reachable loot | Take the loot and leave instead of holding for combat. | A loot marker followed by a route to the exit. |
| Mage is hit by an unseen archer | Seek cover from the damage direction without locking onto a hidden enemy. | A direction cue with a movement tell. |
| Rogue saw a trap fire | The witnessed trigger makes checking the mechanism eligible. | A mechanism marker and an inspection tell. |
| Knight never saw the trap fire and received no report | Keep moving without reacting to the trap. | A route marker with no warning at that tile. |

## Sources consulted

- Damian Isla's [Halo 2 AI write-up](https://www.gamedeveloper.com/programming/gdc-2005-proceeding-handling-complexity-in-the-i-halo-2-i-ai), especially the per-object memory section. Its distinction between sensed target information and world truth motivates separate belief input in the example.
- Jeff Orkin's [Three States and a Plan](https://www.gamedevs.org/uploads/three-states-plan-ai-of-fear.pdf), introduction and description of execution states. The paper separates a small execution machine from action planning. This guide uses that separation and limits its demo to utility selection.
- Justin Ma's [Into the Breach interview](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-), especially the introduction on predictable enemy moves and collateral consequences. A tell matters because it gives the player a choice about what to protect.
