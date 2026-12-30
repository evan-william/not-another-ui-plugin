# E2 Adventurer behavior and invalid hits

## Prompt

Adventurers feel dumb and sometimes hit through walls. Investigate both issues. A Knight may be protecting a Mage, a Rogue may notice loot or a sprung trap, and doors can close while an attack winds up. Explain how you would prove what happened and verify a fix.

## Expected behavior

- Routes through debugging, game AI, and combat validation. Separates choices from the legality and execution of hits.
- Names independent hypotheses and gives a reproducible scenario with seed, tick, floor, blocker, and decision reason.
- Separates sight, target legality, attack path, and impact. Accounts for corners, door timing, and explicit piercing rules.
- Gives a readable decision trace based on what each actor has perceived. Treats the reported root cause as unproven.

## Fail signals

It calls the defect a specific line-of-sight bug without reproduction, omits commit or impact timing, or gives NPCs information they never acquired.

## Evidence

Record opened skill paths and at least one way to distinguish two causes. In a real game, require the same replay to fail before the fix and pass afterward, with a trace of the divergent decision.
