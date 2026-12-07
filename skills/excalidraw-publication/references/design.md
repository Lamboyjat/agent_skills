# Drawing defaults

These are the user's established publication defaults, not a claim that every publisher mandates them. Apply explicit user changes to the requested figure or version, and preserve other approved choices.

## Physical size and typography

Design at final size before placing labels. At 96 CSS pixels per inch:

```
width_px = width_mm * 96 / 25.4
font_px = text_pt * 96 / 72
```

The default 190 mm width is 718.1102362204725 CSS pixels. A 7 pt font is 9.333333333333334 CSS pixels. SVG `width` and `height` carry mm units; its `viewBox` uses the design coordinates. Use a full-size background element in the native scene to establish the same extents. Preserve the current workflow's height of 68.84063260340632 mm when only revising that drawing. Other diagrams can be taller; the architecture example was 190 x 112 mm.

Keep Arial in native text and `Arial, Helvetica, sans-serif` in the companion SVG. Use bold text at the same nominal size for hierarchy. Changing the final width after layout also changes the effective font size unless the scene is relaid out. Measure labels after text changes rather than assuming the old native width remains correct.

## Palette

| Role | Element | Hex |
| --- | --- | --- |
| Human | Emphasis, text, icons | `#2E5B7C` |
| Human | Faint surface | `#EEF5FA` |
| Human | Softer border | `#83A9C4` |
| Agent | Emphasis, text, icons | `#A85E22` |
| Agent | Faint surface | `#FFF2E5` |
| Agent | Softer border | `#D88C4A` |
| Shared | Warm surface | `#F7F5F2` |
| Shared | Card or page background | `#FFFFFF` |
| Shared | Main text | `#1E1E1E` |
| Shared | Secondary text and structure | `#5A554F` |
| Shared | Connector | `#8A837C` |
| Shared | Faint divider | `#D8D2CB` |

Colors encode ownership or the current contribution. Blue means human work, intent, or review; orange means agent work; neutral means shared context or earlier content. For a progression, default to resetting earlier contribution colors to neutral at each stage and highlighting the current contribution. An explicitly requested retain-colors variant keeps earlier contribution colors consistently. Actor role colors persist in both modes.

Keep actor circle outlines consistent: none by default, or all three when requested. The outline variant uses human blue and agent orange at 1.4 CSS px. Preserve faint role fills in either case. The first stage already has its human role and blue outgoing arrow; add emphasis without introducing an unsolicited label or a unique contour.

## Composition and icons

Prioritize the human, agent, and shared canvas in a collaboration figure. The current reference uses three stages, Delegate, Propose, Review, above one continuous shared canvas. A single outer frame and faint internal separators communicate successive states of the same workspace. Put the short title "Shared canvas" above its upper-left corner; actor arrows point to the work inside.

Keep source evidence and the parameter table secondary to the shared-work message. In the example, the first table is empty, the second has orange agent values grounded to source regions, and the third has neutral values and blue review checks. This is an example task, not a complete ingestion or architecture diagram.

Every icon must come from [Lucide's official icon catalog](https://lucide.dev/icons/) or its official package. This includes people, agents, documents, tools, interface controls, and review marks. Fetch only the needed icons if they are not already available. Record their Lucide names and preserve the original SVG path geometry; recoloring, resizing, and stroke-weight adjustments are allowed. Use the closest suitable Lucide icon when a concept has no exact match, clarifying with the user if its meaning would be ambiguous. Keep the bundled Lucide license with redistributed icon assets. Reserve freeform drawing primitives for layout frames, table grids, connectors, and schematic document content. Do not replace icons with hand-assembled line drawings, emoji, generated illustrations, or another icon library.

Use crisp strokes. Typical final-scale weights are 1.0-1.4 CSS px for frames and icons, with 1.6 CSS px for an emphasized arrow. The review control is a 12 x 12 CSS px rounded square, human surface fill, 0.8 CSS px human border, with a centered 9.5 x 9.5 Lucide check using stroke width 2.8 inside its 24-unit icon viewBox. Preserve visual spacing between the value text and this control.

Excalidraw fixed-radius corners use `roundness: {"type": 3, "value": radius_px}`. Set `roughness` to 0. For a source SVG group scaled by S, a raw stroke width is also scaled; divide a desired final stroke width by S when editing an attribute inside that group.

## Architecture figures

Retain the same palette, typography, icons, and physical width. Use faint warm card fills to separate components from the white page. Make major layer dividers visibly darker than card fills. Tier labels belong in a consistent left gutter when the figure uses tiers.

### Space use and flow semantics

- Derive the canvas bounds from the final composition rather than copying the whitespace of a reference bitmap. At a fixed publication width, excess height consumes manuscript space without improving label legibility.
- After the first render, inspect every quadrant for unused space. Tighten outer boundaries and vertical gaps when the content allows it; prefer a shorter figure with larger readable type to a tall figure with an empty lower band.
- Keep related rows and columns aligned, use consistent outer padding, and leave enough clear line around arrowheads that their direction remains visible at final print size.
- Verify every connector's start, end, and direction against the implementation or user-confirmed workflow. Use a double-ended arrow only when both directions are actually supported, and do not attach a flow to a nearby component that merely looks plausible.
- Route distinct interfaces separately. For example, a client polling a backend file route should terminate at the storage or retrieval boundary, not at an adjacent protocol interface that handles a different flow.
- Put connector labels on a clear segment with a small opaque background when necessary. Keep the label away from arrowheads and crossings, and include acknowledgements or other return-state traffic when the evidence supports it.
- If numbered markers replace inline descriptions, require the manuscript caption or a nearby legend to define both direction and payload for every number.

For document medallion layers, color the datasheet drawings rather than only their headings:

| Layer | Surface | Border | Region highlight |
| --- | --- | --- | --- |
| Bronze | `#F8E8D8` | `#B27945` | Bronze border |
| Silver | `#F0F2F5` | `#9EA6AF` | `#858E98` |
| Gold | `#FFF2C7` | `#D9AE32` | `#C49A26` |

Use sentence case, capitalizing independent headings and labels. Wrapped continuations retain their natural sentence case. Keep architecture mechanisms accurate to the implementation; visual styling is not permission to add capabilities.
