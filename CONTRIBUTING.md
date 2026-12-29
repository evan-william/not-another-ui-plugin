# Contributing

Contributions are welcome, from real-world UI before/after comparisons and tighter verification checks to bug reports when a skill triggers poorly.

## Ways to contribute

- **UI & skill evaluations.** Share real runs: which skill you used, which agent/model ran it, what failed, or before/after screenshots showing where the skill helped (or didn't).
- **Tightening rules.** Propose concrete, checkable rules and state the specific failure mode each rule prevents. Avoid vague styling advice like "make it look clean" or "use modern spacing."
- **Bug fixes & scripts.** Fix broken references, trigger collisions between skills, or deterministic verification scripts.

## Skill conventions

Every skill under `skills/<skill-name>/` follows progressive disclosure so agents do not burn context unnecessarily:

```text
skills/<skill-name>/
├── SKILL.md       # Short router (target <= 150 lines): triggers, routing table, hard rules
├── references/    # Deep domain knowledge, loaded on demand
├── playbooks/     # Step-by-step workflows per task type
├── checklists/    # Verifiable QA gates
├── templates/     # Ready-to-use scaffolds
├── scripts/       # Deterministic local checks (no network calls or secret access)
└── evals/         # Trigger tests and with-vs-without task comparisons
```

When adding or editing a skill:

- **Frontmatter.** Include `name` (matching the folder name) and `description` (around 1-2 sentences, leading with trigger keywords and stating both when to use and when *not* to use the skill).
- **Single owner per rule.** Do not duplicate rules across multiple skills; cross-reference the owning skill instead.
- **No copied brand assets.** Extract layout, hierarchy, and interaction principles from real-world references without copying proprietary code, logos, fonts, or illustrations.
- **Safe scripts.** Scripts must stay offline/local unless explicitly scoped, never read credentials or environment secrets, and never run destructive commands.

## Commit and PR style

- Keep each PR focused on one concern (don't mix a behavior change with an unrelated refactor).
- Explain *what* changed and *why*. The diff already shows *how*.
- Report only checks and comparisons you actually ran, naming the exact scope and any limitations.

## Reporting bugs

Open a [GitHub issue](https://github.com/evan-william/not-another-ui-skill/issues) and include:

1. The skill name and agent harness (Codex, Claude Code, Cursor, Gemini CLI, Windsurf, Grok, etc.).
2. A minimal prompt or reproduction steps.
3. What you expected vs. what the agent actually produced.

Strip any credentials, API keys, private repository URLs, or sensitive logs before posting.

## Security

Do **not** open a public issue for security vulnerabilities. See [SECURITY.md](SECURITY.md) for private reporting instructions.
