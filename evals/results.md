# Game skill foundations evaluation

The baseline at `338556c` passed the 27-skill pack check. This evaluation measures the new routing and the supplied examples. It does not establish runtime behavior in Dungeon Master.

## Fresh routing sessions

The first three Codex CLI runs started, but their shell reads failed because the managed Windows runtime provisioning service was unavailable to those processes. They are unscored. The rerun used three fresh, independent Codex sessions with read-only briefs and the actual checkout. The table lists repository skill files the sessions opened. E4 remains a baseline for the future software workflow batch.

| Case | Skills opened | Outcome and evidence |
| --- | --- | --- |
| E1 Dungeon chrome | `orchestrator`, `game-ui`, `art-direction`, `ui-reference-library`, `accessibility` | Passed routing and plan. The session opened two existing game stills, one for placement in Dragon Quest Builders 2 and one for map selection in Cadence of Hyrule. It preserved the map, distinguished build, raid, and inspect, and proposed a keyboard and reduced-motion check at both widths. |
| E2 Adventurer behavior and invalid hits | `orchestrator`, `debugging-and-investigation`, `game-ai-and-perception`, `combat-validation` | Passed routing and plan. The session specified two controlled replays, split AI observations from hit legality, and included floor, corner, and door timing checks. It ran both example suites. No supplied game replay established a root cause. |
| E3 Trap and unit variety | `orchestrator`, `game-content-design` | Passed routing and plan. The session proposed a 16-piece pilot with distinct jobs, tells, counters, and criteria for expanding to 40. It ran the clean and duplicate fixtures and reported gameplay and roster counts as pending. |
| E4 Contact import and recovery | — | Baseline only. First-batch verification did not run this scenario. |

## Implementation checks

| Check | Result |
| --- | --- |
| `python tools/check-pack.py` | 31 skills, 226 web references, 444 game references. |
| `python -m unittest discover -s skills/combat-validation/examples -v` | Eight tests passed. The geometry suite compares fixed-seed cases in both directions with an independent exact oracle. |
| `python -m unittest discover -s skills/game-ai-and-perception/examples -v` | Seven tests passed, including the five briefs, memory expiry, legal targets, and stable selection. |
| `python skills/game-content-design/scripts/lint_content.py skills/game-content-design/examples/content-batch.jsonl` | Sixteen records with distinct signatures. Exit 0. |
| `python skills/game-content-design/scripts/lint_content.py skills/game-content-design/examples/content-duplicate.jsonl` | Duplicate function signature detected. Exit 1 as expected. |
| Cinder Relay in Chromium | At 1280 and 1920 px, Tab and Enter reached and switched all three modes, focus stayed visible, the route toggle and raid pause worked, and build selection survived switching modes. Reduced motion produced no animations. A 390 px run also checked keyboard flow and horizontal fit. |

## What remains open

- Test attack commitment, impact, and actor intent against the actual game's simulation when that project is in scope.
- Playtest the sample content roles and counters in a real encounter.
- Evaluate the import and sync workflow when the software playbook is developed.
