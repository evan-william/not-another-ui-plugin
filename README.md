<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/icons/claude.svg">
    <img src="assets/icons/claude-pulse.svg" width="30" height="30" alt="Claude">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/icons/openai-dark.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/icons/openai-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/openai-dark-pulse.svg">
    <img src="assets/icons/openai-light-pulse.svg" width="30" height="30" alt="Codex">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/icons/gemini.svg">
    <img src="assets/icons/gemini-pulse.svg" width="30" height="30" alt="Gemini">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/icons/cursor-dark.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/icons/cursor-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/cursor-dark-pulse.svg">
    <img src="assets/icons/cursor-light-pulse.svg" width="30" height="30" alt="Cursor">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/icons/grok-dark.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/icons/grok-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/grok-dark-pulse.svg">
    <img src="assets/icons/grok-light-pulse.svg" width="30" height="30" alt="Grok">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/icons/windsurf-dark.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/icons/windsurf-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/windsurf-dark-pulse.svg">
    <img src="assets/icons/windsurf-light-pulse.svg" width="30" height="30" alt="Windsurf">
  </picture>
</p>

# Not Another UI Skill

Agents tend to make the same layout decisions when the brief says “make it look good.” Give them a better starting point. Pick a real product page to study, decide what your screen needs to do, then use the relevant playbook to build and check it.

## Install

### Codex plugin

Register the marketplace and install the plugin:

```sh
codex plugin marketplace add evan-william/not-another-ui-plugin --ref main
codex plugin add not-another-ui-plugin@evan-ui
```

Start a new Codex session to load the skills. To update, run `codex plugin marketplace upgrade evan-ui`, then run the install command again.

### Manual skill install

Copy the skill folders you want into your agent's skills directory and start a new session. For Codex, use `~/.agents/skills/` or put the folders under `.agents/skills/` in a single project. Copy the whole folder so any scripts and references come with it.

Start with [orchestrator](skills/orchestrator/SKILL.md), [design-system](skills/design-system/SKILL.md), and [ui-reference-library](skills/ui-reference-library/SKILL.md). The [skill index](docs/skills.md) lists all 31 playbooks.

## Game UI

Use [game-ui](skills/game-ui/SKILL.md) for interfaces in browser games, desktop games, and game companion apps. It covers HUDs, inventories, maps, settings, and input across keyboard, controller, and touch. The [game reference guide](docs/game-references.md) explains the catalog and the visual archive layout.

For a builder, start with [art-direction](skills/art-direction/SKILL.md) to give build, raid, and inspect their own hierarchy. Use the dedicated playbooks for [NPC behavior](skills/game-ai-and-perception/SKILL.md), [combat rules](skills/combat-validation/SKILL.md), and [content variety](skills/game-content-design/SKILL.md).

```sh
python skills/game-ui/scripts/search.py inventory --theme voxel-sandbox
```

## Try it

> Redesign our billing page. Study how Workspace presents plan limits and how Google Store places pricing near the primary action. Use our existing type and color tokens. Show the comparison on mobile, the current-plan state, and what happens when checkout fails.

The agent should be able to show the route, cite the references it used, and walk through the failures it tested.

## Reference library

The [reference catalog](skills/ui-reference-library/references/catalog.jsonl) covers 226 pages. The [library guide](docs/reference-library.md) explains how to search the catalog and capture desktop screenshots, mobile screenshots, and silent scroll clips.

```sh
python skills/ui-reference-library/scripts/search.py pricing google
```

## Contributing

See [Contributing](CONTRIBUTING.md) to add a case or check the pack locally.
