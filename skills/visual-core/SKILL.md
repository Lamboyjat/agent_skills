---
name: visual-core
description: Create HTML presentations, technical diagrams, charts, and publication figures with Novia visual-core. Use for browser slide decks, diagrams editable in code rather than Excalidraw, or a figure reused across slides, the web, and print.
---

# Visual Core

Choose the editable source first. Use Visual Core for an HTML deck or a figure authored in code and exported as SVG, PDF, or PNG. Keep an existing deck in its format unless asked to convert it. For PowerPoint or Keynote deliverables use the presentation workflow; for an editable Excalidraw canvas use `excalidraw-publication`. For Novia-branded slides also consult `novia-presentation-design`.

## Find the toolkit

- **Existing visual project:** use its own `core/` and read `core/AGENTS.md`. Its version wins. Make deliverables beside it under `decks/`, `figures/`, or `visuals/`, not in the shared toolkit checkout.
- **New visual project:** agree on the output folder and audience. Read `skills/new-project/SKILL.md` in the toolkit. The local source on this installation is `~/Documents/PROJECTS/visual-core` (use the corresponding mounted path from WSL). To add it offline to a clean project repo with an initial commit, run this from the target repo, substituting the actual checkout path:

  ```sh
  git subtree add --prefix=core "<local-visual-core-checkout>" 0087ceb7f81ac65db06819e49037b3d6226ba6f6 --squash
  ```

  On another machine without a checkout, the [upstream repository](https://github.com/NoviaIntSysGroup/visual-core) can supply that same revision. If `core/` already holds something else, leave it alone and choose a separate visual project.

Keep setup local. Adding the toolkit does not authorize publishing, pushing, installing plugins, enabling session logging, or overwriting agent settings. Before applying the upstream Claude project configuration, explain its hooks and ask; its sandbox requires WSL2 on Windows. Do not disable sandboxing as a workaround. Codex uses the project instructions, not Claude's settings.

## Pick the guide

Read `core/skills/style/SKILL.md` for slide copy and visual design, then the guide for the requested artifact:

| Deliverable | Guide under `core/skills/` |
|---|---|
| Browser presentation or edits to slides | `slide-decks/SKILL.md` |
| Architecture diagram, flowchart, or chart | `diagrams/SKILL.md`; for a chart also read `diagrams/charts.md` |
| Standalone or print-ready figure | `figures/SKILL.md`; use the diagram guide when constructing the drawing |
| Illustration prompt matching the project's visual style | `illustrations/SKILL.md` |
| Render checks or requested exports | `page-check/SKILL.md` and, for figures, `figures/export.md` |

When a diagram belongs in a deck and a paper, author one module in `figures/<name>/`, import it into the deck, and export from the figure's own page. Deliver the editable source alongside the requested output. Static decks can be opened locally; the live editor and headless checks have separate prerequisites documented in `core/README.md`.
