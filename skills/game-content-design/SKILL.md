---
name: game-content-design
description: "Expand game rosters, abilities, upgrades, modifiers, and interactables with distinct functions. Use when new content must create meaningful choices across a progression."
---

# Game content design

1. Inventory what the player can already do. Group existing content by the verb it enables, such as reroute, reveal, delay, extract, or protect. Sketch the missing decisions before choosing a target count.
2. Give each addition a primary role, a readable cue, and a tradeoff. For mechanics that affect another player or unit, give them a reachable response. Write when a player would choose the option and when they would leave it behind.
3. Separate definitions from the runtime. Store triggers, targeting, effects, blockers, counters, unlocks, and tuning in data. Keep the meaning of each primitive in code. Use the existing runtime for placement, movement, targeting, and collision where it already owns those rules.
4. Check the function signature across the whole roster. Two records with the same trigger, targeting, effects, blockers, and counters are variants of one function. Report variants separately, even if they have different costs, names, sizes, or art.
5. Try a pair in a short encounter. X and Y should have different main jobs. If Y covers a weakness of X, test whether buying or bringing more X would solve the same problem. Test the cheapest counter a player can actually reach at that point in progression.

## Use the reference and fixtures

- Read [Content families](references/content-families.md) to select a role, plan combinations, and stage a larger roster.
- Use the [16-item fixture](examples/content-batch.jsonl) to compare mechanical roles across racing, puzzle, tactics, management, rhythm, and cooperative play.
- Use the [duplicate fixture](examples/content-duplicate.jsonl) to see two entries that have different tuning and share a single function signature.

From this skill directory, run the example lint with Python:

```sh
python scripts/lint_content.py examples/content-batch.jsonl
python scripts/lint_content.py examples/content-duplicate.jsonl
```

The first exits `0`. The second exits `1` and identifies both entries. Absent tells or counters produce warnings for designer review. The lint compares declared primitive IDs. Playtests and runtime tests determine whether those primitives create different decisions.

## Expand in batches

- In the first playable batch, check mechanics both alone and in combination. Observe whether players recognize the cue and can respond in time.
- Before expanding, check dominant combinations and common choices. Check low pick rates against which alternatives were offered and affordable.
- As the catalog grows, recheck unlock timing, discovery, previews, and access to responses. Keep it searchable by role and report distinct functions separately from tuning variants.

## Verify the behavior

Check the intended trigger, a near miss, a successful counter, and a dangerous interaction with another entry. Use fixed seeds and retain one replay for each difficult interaction. If two effects can trigger each other, confirm they terminate. Verify every balance claim with playable evidence or mark it for playtest.

When recording pick rates, include which alternatives were offered and affordable. A rarely offered piece can look unpopular in raw counts.

Report the number of distinct entries, the number of tuning variants, the combinations tested, and the counterplay still unverified.
