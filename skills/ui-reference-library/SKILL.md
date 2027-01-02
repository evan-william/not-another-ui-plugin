---
name: ui-reference-library
description: Search product captures and compare desktop, mobile, and scroll evidence when designing or reviewing websites, apps, and software workflows.
---

# UI reference library

Start with a decision the user has to make. “Which orders can I refund together?” suggests comparing rows, seeing exceptions and checking the affected count. Searching for “modern dashboard” misses all three.

## Find evidence

1. Inspect the current route and nearby screens. Identify the object, the action, and what must stay visible while the user acts. Search from this skill directory. Try a neighboring task if the exact product is missing.

   ```sh
   python scripts/search.py pricing google
   python scripts/search.py support
   python scripts/media.py web workspace-google-com-pricing-html
   ```

2. Open two relevant examples when available. Pick one with similar constraints and one that solves the task differently. Use `python scripts/media.py web <id>` for each. Compare desktop and mobile stills for reflow. Inspect the scroll clip or its frames for continuity. When the cache is missing, open the returned source URL and use the live observation date. Say when access fails.
3. Separate observation from inference. Check whether locale, selected plan, signed-in state or consent overlays differ. A promotional image can suggest pane proportions. Verify keyboard behavior, permissions, loading and recovery in working software. A scroll recording cannot establish how a menu opens.

## Apply one useful difference

- For product pages, pricing, directories, editorial sites and support, choose a comparison in [Capture studies](references/capture-studies.md). Each study names the IDs to inspect and a way the pattern can fail.
- For an inbox, data tool, editor, mobile task, chat, settings, onboarding or other app workflow, use the matching section of [Software workflows](references/software-workflows.md). Use the product's working conventions for interaction details.
- For a game or companion app, search the [game UI catalog](../game-ui/SKILL.md) and run `python scripts/media.py game <id>`.

Use the product's own typography, controls and assets. Before introducing panels, try the screen with just content, alignment and spacing. Keep a boundary when removing it makes ownership, selection or an independent scroll area ambiguous.

Exercise the real route at wide and narrow widths, then at the width where content first collides. Try a failure and recovery. Include a short note with the source URL, observation date, what changed because of it, and what you verified. Keep private paths and cached media out of public deliverables.

For a broader comparison, run `python scripts/search.py pricing --compare --limit 4` here. This returns one result per brand. Drop `--compare` to follow neighboring screens from the same source. Search by a full ID to reopen a cited example.

## Required reference check

Before making visual or interaction choices, use the [reference library](../ui-reference-library/SKILL.md) or [game screens](../game-ui/SKILL.md). In Plus, open two relevant local stills and inspect the matching clip or sampled frames for changes over time. For pathfinding, pursuit, formations or driving, run the [navigation study](../game-navigation/SKILL.md) with `--require-media` in Plus. A file listing never substitutes for viewing the evidence. If a file is unavailable, use the linked source or a reproducible local replay and disclose the missing comparison. Report the observation, decision and verification.

## Inspect a workflow or measurement

Run `python scripts/search.py inbox --compare` for a workflow and related captures. The [task index](references/tasks.json) also covers dashboard, onboarding, settings, error and empty states. Related examples explain one transferable decision. Verify the missing state in the actual app. Use `--metrics` on search for the responsive type and spacing summary or on `python scripts/media.py web github-com-pricing --metrics` for the raw observations. Check the measured element in the image. The first detected button can belong to consent or navigation.
