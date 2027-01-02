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

This edition includes source links, measurements and guides. Open the source pages for visual checks. Screenshots and videos are separate from the source package.

Codex has a native plugin manifest. For other agents that support skill folders, copy the contents of `skills/` together into the agent’s skill directory. Preserve sibling folders so relative links and scripts resolve. The icons above do not imply native installers for each agent.

Start with [orchestrator](skills/orchestrator/SKILL.md), [design-system](skills/design-system/SKILL.md), and [ui-reference-library](skills/ui-reference-library/SKILL.md). The [skill index](docs/skills.md) lists all 32 playbooks.

## Game UI

Use [game-ui](skills/game-ui/SKILL.md) for interfaces in browser games, desktop games, and game companion apps. It covers HUDs, inventories, maps, settings, and input across keyboard, controller, and touch. The [game reference guide](docs/game-references.md) explains the catalog and the visual archive layout.

Use the dedicated playbooks for [art direction](skills/art-direction/SKILL.md), [NPC behavior](skills/game-ai-and-perception/SKILL.md), [combat validation](skills/combat-validation/SKILL.md), and [content variety](skills/game-content-design/SKILL.md). Choose the playbooks that fit the game's mechanics and input model.

```sh
python skills/game-ui/scripts/search.py inventory --theme voxel-sandbox
```

## Game navigation

[Follow six agents through three equal-cost routes](skills/game-navigation/examples/README.md). Change the seed, close a gate mid-route or compare a direct approach with two reserved flanks. The [navigation guide](skills/game-navigation/SKILL.md) covers weighted fields, crowd movement, pursuit, racing and movement in three dimensions.

```sh
python skills/game-navigation/scripts/study.py tower-defense
python skills/game-navigation/scripts/study.py racing
```

## Try it

> Redesign our billing page. Study how Workspace presents plan limits and how Google Store places pricing near the primary action. Use our existing type and color tokens. Show the comparison on mobile, the current-plan state, and what happens when checkout fails.

The agent should be able to show the route, cite the references it used, and walk through the failures it tested.

## Reference library

Try comparing [how three pricing pages keep labels aligned](skills/ui-reference-library/references/capture-studies.md) or [when a map needs connecting lines](skills/game-ui/references/composition.md). For working software, the [workflow guide](skills/ui-reference-library/references/software-workflows.md) covers queues, editors, permissions and recovery.

The [reference catalog](skills/ui-reference-library/references/catalog.jsonl) covers 289 pages. The [game catalog](skills/game-ui/references/catalog.jsonl) includes 933 screens from 151 games. The [library guide](docs/reference-library.md) explains how to search the catalog and capture desktop screenshots, mobile screenshots, and silent scroll clips.

```sh
python skills/ui-reference-library/scripts/search.py pricing --compare
python skills/game-ui/scripts/search.py map --compare
```

## Contributing

See [Contributing](CONTRIBUTING.md) to add a case or check the pack locally.
