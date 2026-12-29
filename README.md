<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner.png">
  <img alt="Not Another UI Skill. Design references and engineering playbooks for Claude, Codex, Gemini, Cursor, Grok and Windsurf." src="assets/banner.gif" width="980">
</picture>

# Not Another UI Skill

Agents tend to make the same layout decisions when the brief says “make it look good.” Give them a better starting point. Pick a real product page to study, decide what your screen needs to do, then use the relevant playbook to build and check it.

## Install

Copy the skill folders you want into your agent's skills directory and start a new session. For Codex, use `~/.agents/skills/` or put the folders under `.agents/skills/` in a single project. Copy the whole folder so any scripts and references come with it.

Start with [orchestrator](skills/orchestrator/SKILL.md), [design-system](skills/design-system/SKILL.md), and [ui-reference-library](skills/ui-reference-library/SKILL.md). The [skill index](docs/skills.md) lists all 26 playbooks.

## Try it

> Redesign our billing page. Study how Workspace presents plan limits and how Google Store places pricing near the primary action. Use our existing type and color tokens. Show the comparison on mobile, the current-plan state, and what happens when checkout fails.

The agent should be able to show the route, cite the references it used, and walk through the failures it tested.

## Reference library

The [library guide](docs/reference-library.md) explains how the pages were captured, how to search them, and where to keep your own local recordings.

```sh
python skills/ui-reference-library/scripts/search.py pricing google
```

## Contributing

The [original briefs](<iniital prompts/BACA-DULU.md>) describe the first pass at the project. The active instructions live under [skills/](skills/). See [Contributing](CONTRIBUTING.md) to add a case or check the pack locally.
