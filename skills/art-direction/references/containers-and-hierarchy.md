# Containers and hierarchy

Two objects inside the same boundary tend to appear related. In a dense screen, a box is a strong grouping cue. Repeated boxes give unrelated regions similar visual weight and can make primary content compete with supporting controls. [Nielsen Norman Group on common region](https://www.nngroup.com/articles/common-region/)

| A boundary communicates | Example | Check |
| --- | --- | --- |
| Group membership | A temporary dialog contains its own action and explanation | Can a heading and whitespace distinguish the same group? |
| State | A selected tool, invalid field, or rejected placement has a clear perimeter | Can users distinguish selection, focus, and error without relying on color alone? |
| Target | A drop zone has an exact hit area | Can a user tell where the drop will land? |
| Independent region | An inspector can scroll while an editor's canvas stays put | Do users know whether this region scrolls or takes input? |
| Position | A canvas overlay shows alignment guides | At which steps does the user need the guides? |

Replace repetitive borders with a small vocabulary of space, type, surface, shape, and icon silhouette. Give active state a steady marker and keyboard focus a separate visible outline. A dramatic glow can be decorative. Focus must remain easy to find with effects or motion turned off. [Xbox Accessibility Guideline 113](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113)

## Apply the same principle across interfaces

- **Editorial site.** Establish hierarchy with type, imagery, and whitespace. A common region is useful when several controls act on the same article or collection.
- **Product comparison.** Align the values or choices that users compare. Keep the state indicator with the selected plan, record, or variant when the layout changes.
- **Interactive surface.** Give an editor canvas or game playfield room to breathe. Reveal controls when the current action needs them. Keep time-sensitive status visible while moving history behind a control.

Apply a removal test to each boundary. Open the same state with the line hidden. If people can still recognize the group, active item, and target, keep the simpler treatment. Repeat at a second viewport and with keyboard focus before calling the line decorative.
