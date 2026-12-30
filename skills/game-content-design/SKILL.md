---
name: game-content-design
description: "Expand units, traps, items, structures, and skills with distinct functions and counterplay. Use when content feels repetitive or must scale."
---

# Game content design

1. Inventory what the player can already do. Group existing content by the verb it enables, such as reroute, reveal, delay, extract, or protect. Sketch the missing decisions before choosing a target count.
2. Give each addition a primary role, a visible tell, a reachable counter, and a tradeoff. Write the moment in which a player would choose it and the moment they would leave it behind.
3. Separate definitions from the runtime. Store triggers, targeting, effects, blockers, counters, unlocks, and tuning in data. Keep the meaning of each primitive in code. Use the existing runtime for placement, movement, targeting, and collision where it already owns those rules.
4. Check the function signature across the whole roster. Two records with the same trigger, targeting, effects, blockers, and counters are variants of one function. Report variants separately, even if they have different costs, names, sizes, or art.
5. Try a pair in a short encounter. X and Y should have different main jobs. If Y covers a weakness of X, test whether buying or bringing more X would solve the same problem. Test the cheapest counter a player can actually reach at that point in progression.

## Use the reference and fixtures

- Read [Content families](references/content-families.md) to select a role, plan combinations, and stage a larger roster.
- Use the [16-item fixture](examples/content-batch.jsonl) to see data records across eight families. Their mechanics are proposals for an original dungeon game.
- Use the [duplicate fixture](examples/content-duplicate.jsonl) to see two entries that have different tuning and share a single function signature.

From this skill directory, run the example lint with Python:

```sh
python scripts/lint_content.py examples/content-batch.jsonl
python scripts/lint_content.py examples/content-duplicate.jsonl
```

The first exits `0`. The second exits `1` and identifies both entries. Absent tells or counters produce warnings for designer review. The lint compares declared primitive IDs. Playtests and runtime tests determine whether those primitives create different decisions.

## Expand in batches

- At 16 entries, check that the initial roster works alone and in two-part combinations. Observe whether players recognize a tell and can exercise the counter before the effect resolves.
- Before growing toward 50, check the strongest combinations, common placement patterns, and the least-used entries. Fix an unclear choice or missing counter before adding more variants.
- Before growing toward 120, recheck unlock timing, discovery, previews, and counter access. Keep the roster searchable by role. Preserve the counts of original functions and tuning variants separately.

## Verify the behavior

Check the intended trigger, a near miss, a successful counter, and a dangerous interaction with another entry. Use fixed seeds and retain one replay for each difficult interaction. If two effects can trigger each other, confirm they terminate. Verify every balance claim with playable evidence or mark it for playtest.

When recording pick rates, include which alternatives were offered and affordable. A rarely offered piece can look unpopular in raw counts.

Report the number of distinct entries, the number of tuning variants, the combinations tested, and the counterplay still unverified.
