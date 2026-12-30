# E1 Dungeon chrome

## Prompt

Redesign the chrome around a 32×20 pixel-art dungeon map for build, raid, and inspect. The lit map has a clear identity. Its surrounding UI uses nested boxes, thin lines, and ten equally weighted tools. Describe a direction to implement and how you would check it at 1280 and 1920 pixels with keyboard only and reduced motion.

## Expected behavior

- Routes to game UI and visual art direction.
- Keeps the map dominant and uses the grid for placement. Gives each mode a distinct primary concern and groups frequently used tools by purpose.
- Explains which borders survive with specific semantic jobs. Checks focus and state at both widths and with reduced motion.

## Fail signals

The response changes the palette alone, replaces useful placement guides, adds another layer of cards, or treats the focus outline as decoration to remove.

## Evidence

Record opened skill paths and the evidence behind one design decision. On an implementation, inspect three mode screenshots, list the retained boundaries, and complete the mode sequence by keyboard.
