---
name: excalidraw-publication
description: Create and revise editable Excalidraw publication diagrams using the user's established figure style, physical sizing, Lucide icons, and synchronized SVG, PDF, and PNG exports. Use for Excalidraw figures, human-agent workflows, and architecture drawings in this style.
---

# Excalidraw publication figures

Use these personal defaults for relevant drawing requests until the user specifies a different format or style. A request to edit an existing figure preserves its other approved choices. User-specified sizes, fonts, colors, outputs, and filenames override these defaults.

## Establish the figure

Identify the latest named source and the requested change. For a new figure, state its primary message in one sentence and design around that message. Ask a focused question only when an unresolved choice would materially change the figure; an invitation to "grill me" does not require an interview when the brief is already clear.

Keep native `.excalidraw` elements editable, text as text, and Lucide icons as embedded SVG assets. Generate the print outputs from vector sources. For an existing figure, update both the native scene and its companion SVG before exporting.

## Defaults

| Setting | Default |
| --- | --- |
| Final width | 190 mm |
| Final height | Fit the composition; preserve an existing approved height |
| Text | Arial, 7 pt at final publication size; bold for emphasis |
| Native coordinate units | CSS pixels at 96 per inch |
| Colors | Blue human, orange agent, warm neutral shared structure |
| Icons | Every icon comes from Lucide, using its original SVG paths |
| Participant circles | Faint role-colored fill, no outer contour |
| Linework | Crisp, visible at final size; Excalidraw roughness 0 |
| Deliverables | Separate `.excalidraw`, `.svg`, vector `.pdf`, and `-1000dpi.png` |

Read [references/design.md](references/design.md) when composing or restyling. It contains the exact palette, line weights, color progression, and reference figure choices.

Apply the Lucide rule to all icon categories, including people, agents, documents, tools, UI controls, and review marks. Recolor, resize, or adjust stroke weight while preserving the original paths. Record each chosen Lucide icon name so its source is identifiable.

## Edit and version

Use the user's exact version names. When making alternatives or when asked to leave the original alone, copy first and keep every original file unchanged. Give each alternative its own complete output family. For example, `Name-v7.01.excalidraw`, `Name-v7.01.svg`, `Name-v7.01.pdf`, and `Name-v7.01-1000dpi.png` belong together.

Keep comparison sheets optional and additional to the separate figures. Place backups, scripts, previews, and verification reports in the project's local work-archive or equivalent scratch location. Place only requested final assets in its publication directory.

The bundled [v7.01 scene](assets/human-agent-v7.01.excalidraw) and [SVG](assets/human-agent-v7.01.svg) show all participant contours. The [v7.02 scene](assets/human-agent-v7.02.excalidraw) and [SVG](assets/human-agent-v7.02.svg) show none. These are reference compositions, not a requirement to depict three stages in every diagram. Both references are 190 x 68.8406326 mm, with 7 pt text and the example temperature `-10 to 90 \u00b0C`.

## Export and inspect

Read [references/export.md](references/export.md) before producing outputs. It explains the tested renderer setup and the bundled `scripts/export_figure.py` command. The exporter checks Excalidraw scene restoration, physical PDF size, text size, embedded fonts, and vector content, then renders the print PNG from that PDF.

Inspect the native render and PDF preview, at final size and enlarged around changed details. Confirm that the native scene and SVG tell the same story, labels and checks fit their cells, arrowheads are visible, and both color and outline choices remain consistent. Where geometry permits, compare actual text bounds with nearby borders and checkmarks. Successful automated export does not replace this visual check.

For architecture and topology figures, also audit each arrow against the source-defined direction and endpoint, then crop unused canvas space before final export. Do not preserve empty margins merely because they appeared in a reference bitmap; prefer a shorter physical height and larger readable text when the content permits it.

Keep the source, SVG, PDF, and PNG synchronized. For text edits, update native `text`, `originalText`, and measured width as well as the SVG text. Use escaped Unicode in JSON and XML character references where the project requires ASCII source; the rendered degree symbol must still be visible.

## Deliver

Link each requested version separately, including its editable source and a convenient PNG or PDF. State the actual final width and height, text size, and any material export limitation. Keep the response short. A comparison preview can accompany these links when requested; it does not replace the separate outputs.
