# Compose around the player’s decision

Below, each pair names two stills in the game catalog. Resolve a still from the game skill directory with `python ../ui-reference-library/scripts/media.py game <id>`. The observations describe a single frame. The design exercises are proposals for your own game.

## Track a moving target

- `rocket-league-shot-on-goal-2` puts the clock between scores high above the ball. A separate boost gauge occupies the lower right. The ball and vehicle remain visible along the central approach.
- `starfield-ship-hud-2` wraps small marks around an open aiming circle. The cockpit provides a lower edge for denser instruments.

Draw the likely path of the ball, vehicle, reticle, landing zone, or approaching notes over a busy frame. Reserve that space first. Place stable totals outside it. Bring a cue inward only when it changes the next movement, such as a braking point or an incoming strike. If the target moves off screen, test whether a direction cue at the edge helps without disclosing hidden opponents.

Try a close finish with a reward and a warning arriving together. Defer the reward if it hides the next turn. Players should still be able to recover the result after the turn.

## Decide when slots deserve outlines

- `stardew-valley-inventory` shows vacant spaces alongside occupied ones. The grid communicates capacity. A nearby tooltip explains one tool.
- `cyberpunk-2077-inventory` uses a large character between weapon and clothing groups. Empty equipment positions carry silhouettes that suggest what fits.

Ask what an empty cell means. Keep it when the player can count, fill, exchange, or target it. For unlimited collections, try a list with an aligned quantity column and one shared preview. For a vehicle, place attachment points near the relevant parts in the inspection view. Offer an ordered parts list when the vehicle rotates or becomes too small.

Test a full collection with one compatible replacement. Can the player identify the outgoing item, the incoming item, and the cost before confirming? Preserve those facts when hover is unavailable.

## Locate a person or a valid destination

- `animal-crossing-new-horizons-map` places resident portraits beside an island with a name over a location. The player can relate identity to geography.
- `frostpunk-construction` uses a tutorial illustration with valid and invalid placement examples. It shows how to teach a distinction. The frame alone cannot tell us how the live construction cursor works.

For a map, keep the selected destination and a recognizable landmark visible together. For construction or tactics, preview the affected footprint directly on the terrain. Show the blocked edge or occupied cell and give the shortest useful reason, such as “Needs road access.” Explain a complex rule separately.

Pan to a corner, zoom out, and select two overlapping markers. Keep a way to cycle candidates. Move the label before moving the camera. If a legend takes more space than the useful map, expose only the active layer and keep the full key one action away.

## Explain a cost or compare a reward

- `slay-the-spire-not-enough-energy` attaches a short refusal to the character. The hand and energy counter stay visible.
- `hades-boons-of-aphrodite` aligns alternatives beside a large portrait. Distinct symbols, shared text positions, and colored values make individual effects comparable.

During play, put the missing resource near the attempted action. “Need 2 more fuel” gives the player a next step. During a deliberate choice, align the effect, duration, cost, and tradeoff across options. Keep the current build accessible. An offer that replaces an ability needs to name the lost ability.

Use a distinct silhouette for each operation. Try a split path for branching and a closed loop for repeat. Remove color and frames at actual display size. If both collapse into the same mark, simplify the internal detail or add a verb. Reserve matching outer shapes for a shared family or interaction.

## Interrupt play without losing the scene

- `celeste-dialogue` places a portrait and dialogue in a single upper band, leaving the characters below visible.
- `mini-metro-week-2-overlay` softens the map behind one resource symbol, its quantity, and a short explanation. The rest of the network remains recognizable.

Decide whether the player still needs to read the scene. If they do, choose a band outside the action and reserve room for subtitles. Keep a speaker change legible with names or portraits. If play stops for a reward, one focal illustration and the consequence can carry the whole moment.

Try the longest localized line, a speaker change, and a skip input on the same beat. Keep the last line readable in the backlog when available. A held skip must release before it can select a consequential answer.

## Organize people around ownership or rank

- `overcooked-controller-side` pairs numbered players with colored controller diagrams and arrows. Position and numbering reinforce ownership.
- `f1-2019-driver-standings` aligns many competitors in rows with stable rank, team, and points columns over a subdued scene.

For joining, preserve seats when a device drops. Show who owns each seat and which input will reclaim it. For standings, let players compare the same value across rows. Align numerals, name the unit, mark the local player, and distinguish a tie from a pending result. Repeated portraits and boxed totals can hide the one gap players care about.

Test a late score correction while someone inspects another player. Keep inspection attached to that identity as the rank changes.

## Run a border removal pass

Hide panel fills, dividers, shadows, and icon backplates in a temporary build. Keep focus and essential contrast intact. Look at the scene at the smallest supported size.

1. If the eye lands on labels before the action, reduce repetitive headings and give the world or selected object more space.
2. Group related values with alignment, spacing, and one shared baseline. Restore a boundary only where it explains ownership, capacity, interaction, or legibility.
3. Check the result against a bright sky, dark interior, and dense effects. A localized backing behind text can solve a contrast failure without enclosing the entire HUD.
4. Repeat with focus visible and a long translation. Verify that a selected, unavailable, equipped, or dangerous action remains identifiable without color.

## When a line earns its place

Open `bad-north-map` beside `fez-world-map`. The former distributes small island marks and names across pale water. Paths pass through the marks. The latter uses bright connections against black, a large selected cube and a small key. Remove a connection from either image and ask which route becomes ambiguous. That is a reason to keep a line. Try the same test on a decorative outline around the entire map.

For an overview with many possible destinations, show the current location, reachable neighbors and the cost of the next step at normal scale. Collapse distant labels before shrinking them. At the highest zoom, retain a way back to the current location. With color removed, can the player distinguish an unexplored node from an unreachable one?

## Swap the framing when the task changes

In `bad-north-select-your-squads`, a raised island occupies the middle and portraits give way to a short row of commands below. Compare the same game's overview above. Carry over the selected place and party, then trade route density for local detail. Verify that cancel returns to the original island at the previous zoom.

In `anno-1800-trade-routes`, a paper column holds ships, stops and confirmation beside a diamond-shaped map. A route has a durable ordered sequence. Editing it needs a list. In `planet-coaster-edit-terrain`, the ground and the circular tool mark carry the spatial decision. A compact edge tool strip leaves the terrain visible. For brush work, show extent and validity on the surface. For ordered work, keep the sequence visible through reordering. Test both at the screen edge and with invalid placement.

## Decide how much explanation fits the moment

- `gris-hold-x` centers nested rings along the axis of a red structure. The mark shares the scene's geometry. At small sizes the subtle prompt may disappear. Test against a bright background and provide a stronger cue when needed.
- `pikuniku-controls` uses a white plate and leader lines to map labels onto a controller. A bounded diagram earns its space when the player pauses to study several bindings. When play resumes, show only the active binding. Test remapping and a mid-session device change.
- `unrailed-select-upgrade` places candidate wagons on a blue drawing grid beside the existing train. The drawing surface connects the choice to its destination. Keep the consequence legible without relying on rotated text. Provide a way to inspect the change before committing.

## Choose a silhouette for the inventory

`a-short-hike-inventory` sets a count and a brief description above one horizontal strip. An arrow under the selected item and a light tile reinforce each other. `deep-rock-galactic-gunner-inventory` reserves the center for the equipped character and uses both sides for gear slots. The strip makes a short collection easy to scan. The two-sided arrangement lets equipment frame its owner.

Prototype with one item, a full collection and a missing asset. If a change affects several slots, preview all affected slots and retain the original selection after cancellation. If the model is purely decorative, spend that space on the comparison instead. Grid cells still make sense when position, footprint or adjacency is a rule of play.
