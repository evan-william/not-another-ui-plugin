---
name: ui-reference-library
description: Search first-party product pages for applicable layout, navigation, type, and interaction patterns before designing or reviewing a UI.
---

# UI reference library

1. Name the user task to study, such as comparing plans or choosing a variant. From this skill directory, run `python scripts/search.py pricing google` and scan the small result set.
2. Compare two or more relevant pages when available. For each selected web reference, run `python scripts/media.py web <id>` and open the relevant desktop or mobile image. Use the scroll clip or live page when the timing, continuity, or behavior matters. Note one design choice the evidence supports and cite the source and observation date.
3. For each pattern you adopt, say which problem it solves here. Preserve the product's own identity, content, and interaction conventions where they already work.
4. Verify the pattern on the real route at narrow and wide widths. Check long labels, absent media, and reduced motion when they affect the experience.

The screenshots show the opening viewport. Measurements describe the page as loaded. Use the scroll clip or the live site to check interaction and content farther down.

For a game or game companion app, use the [game UI skill](../game-ui/SKILL.md) to search game screens. Resolve one with `python scripts/media.py game <id>`.
