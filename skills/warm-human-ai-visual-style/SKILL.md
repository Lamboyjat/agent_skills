---
name: warm-human-ai-visual-style
description: Apply a warm neutral, blue-human, orange-AI visual system to diagrams, SVGs, figures, slides, and UI mockups. Use for human-AI workflows and technical visuals.
---

# Warm Human-AI Visual Style

Use this skill when creating or restyling:
- technical diagrams and system architecture figures
- SDLC/process/workflow diagrams
- human-in-the-loop or human-AI collaboration visuals
- SVG figures for papers, Figma, presentations, and documentation
- lightweight UI mockups or explanatory panels

The goal is a calm, technical, publication-friendly aesthetic with clear semantic encoding:
**blue = human responsibility**, **orange = AI/automation**, and **warm neutrals = structure/context**.

## 1. Core visual language

Use the palette semantically, not decoratively.

### Foundation
- Canvas background: `#F7F5F2`
- Primary surface: `#FFFFFF`
- Warm secondary surface: `#FFF8F1`
- Primary text: `#1E1E1E`
- Secondary text: `#5A554F`
- Muted text: `#6D665F`
- Divider / neutral border: `#D8D2CB`
- Neutral connector: `#8A837C`

### Human
- Human surface: `#EEF5FA`
- Human border: `#83A9C4`
- Human emphasis/text: `#2E5B7C`
- Human icon fill: `#6C98B6`

Use blue only for actions, decisions, checkpoints, or objects primarily owned by a person/team.

### AI / automation
- AI surface: `#FFF2E5`
- AI secondary surface: `#FFF8F1`
- AI border: `#D88C4A`
- AI emphasis/text: `#A85E22`
- AI active connector: `#C86D2A`
- AI icon fill: `#F2B47D`
- AI icon dark detail: `#8D4A18`

Use orange for AI execution, automated loops, agent/tool activity, generated artifacts, and accelerated paths.

### Evidence / annotations
- Evidence surface: `#F4EFE9`
- Evidence border: `#D7CCC1`
- Dark summary/footer: `#282522`
- Footer primary text: `#FFFFFF`
- Footer secondary text: `#E8E3DE`
- Footer muted text: `#BEB7B0`

## 2. Semantic rules

1. Do not use blue and orange merely for alternating boxes.
2. Blue means human ownership, judgment, intent, review, or accountability.
3. Orange means AI/agent execution, automation, iteration, tool use, or acceleration.
4. Neutral colors mean shared context, infrastructure, evidence, or non-agentic process.
5. When a step is shared:
   - use an AI or human surface according to the primary actor;
   - add a short role line such as `AI drafts • HUMAN checks`.
6. Human approval gates should remain visually explicit even when AI performs most intermediate execution.
7. Use orange connectors only for accelerated or agentic paths. Use neutral connectors for ordinary sequence or dependencies.
8. Never imply full autonomy when the workflow actually contains human review or accountability.

## 3. Layout rules

Prefer:
- warm off-white canvas rather than pure white
- generous whitespace
- rounded panels (`24–28px` radius for major containers)
- rounded cards (`14–18px` radius)
- 1.5–2px borders
- clear left-to-right or top-to-bottom information flow
- one dominant message per figure
- short stage labels followed by a one-line explanation and optional ownership line

For before/after comparisons:
- keep both sides structurally comparable
- use neutral/human-heavy styling on the "before" side
- make AI acceleration visible through orange cards, orange arrows, and tighter feedback loops
- show what remains human-controlled rather than portraying AI as a complete replacement

For process loops:
- solid arrows = primary flow
- dashed neutral arrows = optional/parallel/dependency flow
- orange arrows = agentic execution or rapid feedback loop

## 4. Typography

Preferred:
- `Inter`, `Source Sans 3`, or another clean sans-serif already available locally
- SVG/web fallback: `Inter, "Source Sans 3", Arial, sans-serif`

Suggested hierarchy for a large SVG figure:
- title: 40–46px / 700
- subtitle: 20–24px / 400
- section heading: 26–30px / 700
- stage heading: 17–19px / 700
- body: 14–16px / 400
- annotation: 12–14px / 400

Keep line lengths short inside cards.

## 5. Diagram construction

When generating SVG:
- use a real `viewBox`
- group related elements with `<g>`
- define reusable styles and arrow markers in `<defs>`
- preserve text as text whenever Figma/editability matters
- avoid rasterizing labels
- use semantic class names such as `.human`, `.ai`, `.neutral`, `.evidence`
- ensure arrowheads inherit or match line color
- avoid excessive shadows; borders and surface contrast should carry the hierarchy

When generating HTML/CSS:
- load the tokens from `assets/tokens.css` or reproduce them as CSS custom properties
- maintain WCAG-conscious contrast for body text
- reserve orange/blue saturated colors for emphasis rather than large text-heavy surfaces

## 6. Human and AI illustrations

Use simple geometric icons rather than decorative clip art.

Human:
- circle/head + torso or minimal person silhouette
- blue outline/fill
- pair with labels such as `Human`, `Developer`, `Reviewer`, or `Domain expert`

AI:
- rounded-square robot/agent glyph
- warm orange fill and dark orange details
- pair with labels such as `AI agent`, `Coding agent`, `Automation`, or `Tool-using agent`

Do not use humanoid robots when a simple agent glyph is sufficient.

## 7. Output quality checklist

Before finalizing:
- Is every blue/orange use semantically meaningful?
- Can a reader identify human responsibility without reading every sentence?
- Can a reader identify where AI accelerates the process?
- Is human oversight still visible where it exists?
- Are labels editable if the target is Figma/SVG?
- Is the figure readable at presentation size and when scaled down?
- Are borders, connectors, and text contrast consistent?
- Are claims/metrics visually separated from conceptual workflow content?
- If a metric comes from a case study, is it identified as a case-study result rather than a universal claim?

## 8. Reuse

For exact token values and copy/paste CSS, read:
- `references/style-guide.md`
- `assets/tokens.css`

For an editable starter composition, use:
- `assets/template.svg`
