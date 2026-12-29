# Game interface references

The [game catalog](../skills/game-ui/references/catalog.jsonl) indexes individual screens from [Interface In Game](https://interfaceingame.com/screenshots/). Each row links to its source and carries the game's name, screen label, screen tags, art direction, and date added to the index.

```sh
python skills/game-ui/scripts/search.py inventory --theme cozy-pixel
python skills/game-ui/scripts/search.py map --theme cinematic
python skills/game-ui/scripts/search.py settings --theme life-sim
python skills/ui-reference-library/scripts/media.py game stardew-valley-inventory
```

Choose a screen by the player's decision first. For instance, compare inventory and crafting across [Stardew Valley](https://interfaceingame.com/games/stardew-valley/) and [Dragon Quest Builders 2](https://interfaceingame.com/games/dragon-quest-builders-2/), then decide what needs a slot, a preview, or an explicit action in your own game. Compare [Hades](https://interfaceingame.com/games/hades/) and [Red Dead Redemption 2](https://interfaceingame.com/games/red-dead-redemption-2/) for how much UI stays on screen during play.

For a modern city setting or a block-building world, the official [Grand Theft Auto V](https://www.rockstargames.com/gta-v) and [Minecraft](https://www.minecraft.net/en-us/about-minecraft) pages provide art-direction context. Look at the indexed game screens when you need evidence about map navigation, hotbars, or crafting.

## What to look for

| Screen | Decision to try in your own interface |
| --- | --- |
| [Stardew Valley inventory](https://interfaceingame.com/screenshots/stardew-valley-inventory/) | A compact grid keeps the scene visible around the panel. Pair it with a clear active slot when the player must resume interaction quickly. |
| [Dragon Quest Builders 2 crafting](https://interfaceingame.com/screenshots/dragon-quest-builders-2-craft/) | Recipe choices and requirements sit side by side. Keep ingredient counts visible while moving between recipes. |
| [Red Dead Redemption 2 map](https://interfaceingame.com/screenshots/red-dead-redemption-2-map/) | The map is held in the world, with controls placed beside it. Give a diegetic surface a consistent place for commands when the artwork can vary. |
| [Cities: Skylines map picker](https://interfaceingame.com/screenshots/cities-skylines-choose-map/) | A list keeps the choice navigable while the selected map has space for terrain and stats. Bind the preview and stats to the same selection. |
| [Slay the Spire card choice](https://interfaceingame.com/screenshots/slay-the-spire-choose-a-card/) | Selected options stand out while the grid remains comparable. Keep cost and effect positions consistent between candidates. |
| [Rocket League playlist](https://interfaceingame.com/screenshots/rocket-league-casual-play/) | Choices read as one row with selection and action feedback below. Keep the prompt aligned to the currently selected item. |
| [Celeste chapter select](https://interfaceingame.com/screenshots/celeste-chapter-level/) | The selected stage has a separate panel for progress and the start action. Keep the player's place visible while changing chapters. |

## Visual media

The public catalog carries source links. With a local archive installed, the media helper resolves the matching still and any gallery walkthrough for the same title.

```text
game/
  stills/<reference-id>/screen.jpg
  stills/<reference-id>/source.json
  walkthroughs/<game-id>/scroll.webm
  walkthroughs/<game-id>/desktop.jpg
  walkthroughs/<game-id>/midpoint.jpg
```

A gallery walkthrough records how the published reference gallery is arranged. Use the individual still for HUD details and verify any proposed in-game animation in the game you are making.

To refresh the catalog, install Beautiful Soup and Pillow with Python and run `python tools/collect-game-references.py` with curl available. Add `--media PATH` to also cache source stills, subject to the source's access rules.
