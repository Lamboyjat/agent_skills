---
name: novia-presentation-design
description: Apply Novia University of Applied Sciences' 2026 visual identity consistently when creating or revising presentation slides. Use for PowerPoint, PPTX, Keynote-style, PDF slide decks, research presentations, project presentations, teaching decks, conference talks, and internal Novia presentations.
version: 1.0.0
source_checked: 2026-09-04
---

# Novia Presentation Design Skill

## Purpose

Create slide decks that are recognizably Novia, visually consistent, readable in a room, and suitable for academic, research, project, and professional presentations.

This skill has two rule levels:

1. **Official Novia rules** — derived directly from Novia's current graphic profile and must not be overridden.
2. **Presentation-system rules** — controlled extensions for typography scale, spacing, motion, layout, charts, and diagrams where the public graphic profile does not prescribe exact slide behavior.

Official source of truth:
- https://www.novia.fi/om-oss/grafisk-profil

If the official profile changes, the official profile takes precedence over this skill.

---

# 1. Non-negotiable Novia brand rules

## Logo

- Use only official Novia logo files.
- Never redraw, distort, stretch, crop, recolor, outline, shadow, rotate, combine with another symbol, or add elements to the logo.
- Preserve the logo's aspect ratio.
- Maintain a clear protection zone around the logo.
- When the logo is used, place it only in the **upper-left** or **lower-left** corner.
- The minimum distance from the slide edge must be at least **three quarters of the monogram's height**.
- Use the black logo on light backgrounds and the white logo on dark backgrounds.
- Match the official language variant to the presentation language. Do not invent a translated logo lockup.

## Typography

Novia's primary typeface is:

- **Be Vietnam Pro**

Fallback order:

1. Be Vietnam Pro
2. Arial
3. A standard sans-serif font available in the target environment

Never substitute a decorative serif, display font, handwriting font, or novelty font for normal Novia presentation content.

Adjust letter spacing and line spacing so text remains balanced and easy to read.

## Official palette

| Token | HEX | RGB | Primary role |
|---|---|---:|---|
| Novia Red | `#FF1325` | 255, 20, 35 | Primary accent, emphasis, selected data |
| Novia Dark Red | `#82000F` | 130, 0, 15 | Dark panels, strong emphasis, high-contrast backgrounds |
| Black | `#000000` | 0, 0, 0 | Primary text, diagrams, logo on light background |
| Gray | `#666666` | 105, 105, 105 | Secondary text, secondary data |
| Light Gray | `#D3D3D3` | 211, 211, 211 | Rules, dividers, quiet backgrounds, inactive data |
| White | `#FFFFFF` | 255, 255, 255 | Primary background, text on dark backgrounds |

Do not introduce unrelated brand colors unless the content requires semantic colors such as warnings, errors, or external-system identity. When additional colors are necessary, keep them subordinate and explain their semantic meaning through labels, not color alone.

## Photography

The Novia image style is:

- human-centered;
- warm;
- present and authentic;
- focused on people rather than busy surroundings;
- preferably natural, warm, soft light;
- calm background, ideally somewhat out of focus.

Do not use generic corporate stock imagery when a relevant authentic project, student, staff, laboratory, maritime, campus, or research image is available.

---

# 2. Presentation canvas and grid

## Default canvas

- Aspect ratio: **16:9 widescreen**.
- Default size for implementation: **13.333 × 7.5 in**.
- Design for projection first, laptop viewing second.

## Safe margins

Use these default content margins unless a full-bleed image is intentional:

- Left: **0.72 in**
- Right: **0.72 in**
- Top: **0.55 in**
- Bottom: **0.50 in**

The logo clear-zone requirement always overrides the generic margin.

## Grid

Use a 12-column mental grid.

- Outer margins: as above.
- Gutters: approximately **0.18–0.22 in**.
- Align titles, text boxes, charts, images, and diagrams to shared vertical edges.
- Do not place objects at arbitrary coordinates when they can align to the grid.

## Spacing scale

Use an 8-point base rhythm.

| Token | Points | Typical use |
|---|---:|---|
| XS | 4 pt | very tight inline separation only |
| S | 8 pt | label-to-value spacing |
| M | 16 pt | related element spacing |
| L | 24 pt | paragraph/block spacing |
| XL | 32 pt | section spacing |
| 2XL | 48 pt | major region spacing |
| 3XL | 64 pt | strong visual separation |

Rules:

- Prefer multiples of 8 pt.
- Use less space within a group than between groups.
- Never solve crowding by shrinking type first. Remove, split, or restructure content before reducing font size.

---

# 3. Typography system

## Type hierarchy

Use **sentence case**, not all caps, for normal titles and headings.

| Role | Size | Weight | Guidance |
|---|---:|---|---|
| Hero / title slide | 44–54 pt | Bold / SemiBold | 1–3 short lines |
| Slide title | 32–38 pt | SemiBold / Bold | Prefer one line, max two |
| Section heading | 26–30 pt | SemiBold | Short and directional |
| Body | 18–22 pt | Regular | Default 20 pt |
| Supporting text | 16–18 pt | Regular | Use sparingly |
| Chart labels | 14–18 pt | Regular / Medium | Must remain readable when projected |
| Caption / source | 11–13 pt | Regular | Never use for essential argument |
| Footer / slide number | 10–12 pt | Regular | Low visual priority |

## Typography behavior

- Use one font family per deck.
- Use weight, scale, and spacing before introducing color for hierarchy.
- Keep body copy to approximately **45–70 characters per line** where practical.
- Body line height: approximately **1.15–1.30×** font size.
- Headline line height: approximately **1.0–1.12×** font size.
- Avoid justified paragraphs.
- Avoid more than three hierarchy levels on one slide.
- Avoid text boxes containing long prose. Convert prose to a visual argument, diagram, table, or split slide.

## Emphasis

Preferred emphasis order:

1. bold weight;
2. Novia Red accent;
3. position and whitespace;
4. dark-red callout block.

Do not underline text except for literal hyperlinks.

### Contrast guardrails

- `#FF1325` on white is suitable for large display accents but should not be used for small body text.
- Use `#82000F`, black, or `#666666` for smaller text on white.
- On dark-red, black, or dark photographic backgrounds, use white text when contrast is sufficient.

---

# 4. Color system

## Default deck balance

For normal academic / research slides:

- **70–85%** white or very light neutral space
- **10–20%** black / gray information structure
- **5–10%** red emphasis

This is a presentation-system guideline, not an official Novia percentage rule.

## Backgrounds

Preferred order:

1. White — default content slide
2. Novia Dark Red — section divider / emphasis slide
3. Black — rare, for high-impact image or closing slide
4. Light Gray — quiet comparison / appendix / secondary information area

Avoid:

- gradients;
- textured backgrounds;
- decorative patterns not present in the official identity;
- random red blocks that do not communicate hierarchy.

## Accent rules

- Use `#FF1325` as the active / highlighted accent.
- Use `#82000F` for large filled regions or serious emphasis.
- Do not use both reds at equal visual strength on the same slide unless a clear hierarchy requires it.
- Use light gray for dividers instead of heavy black borders.

---

# 5. Layout rules

## Core principle

**One slide = one primary message.**

Every slide should have a dominant reading path that can be understood in approximately 3–5 seconds before details are read.

## Title placement

Default:

- left aligned;
- top content region;
- same x-coordinate across the deck;
- use a short title that states the conclusion when appropriate.

Prefer claim-style titles for research and project decks, e.g.:

- "Retrieval latency falls after chunk pruning"
- "AOI tracking remains stable across camera motion"

Avoid generic labels such as "Results" when a stronger message is known.

## Content density

- Prefer **2–4 primary visual objects** per slide.
- Avoid more than **6 bullets** on one slide.
- Prefer fragments rather than paragraph-length bullets.
- If content requires <16 pt essential text, split the slide.

## Alignment

- Left-align text by default.
- Center alignment is reserved for title, section, metric, or closing slides.
- Keep shared baselines and edges across panels.
- Reuse the same geometry for repeated slide types.

## Borders and containers

- Avoid card-heavy dashboards unless the content is genuinely modular.
- Prefer whitespace over visible boxes.
- When a container is required, use a subtle light-gray boundary or a flat dark-red panel.
- Avoid drop shadows by default.
- Avoid excessive rounded corners. Use simple, restrained geometry.

---

# 6. Canonical slide layouts

Use these as the default layout library.

## A. Title slide

- Novia logo: upper-left or lower-left only.
- Large presentation title.
- Subtitle / project / event beneath title.
- Presenter and date at lower visual priority.
- White background by default, or strong relevant full-bleed image with controlled text contrast.
- Red is an accent, not a giant decorative slab unless the design is intentionally a section-style cover.

## B. Section divider

- Dark-red background (`#82000F`) or white with oversized red section marker.
- 1 short heading.
- Optional one-line framing statement.
- White logo on dark background, positioned according to logo rules.

## C. Text + visual

Recommended proportions:

- 40% text / 60% visual, or
- 50% / 50% when the text is genuinely necessary.

Visual may be a photo, chart, architecture diagram, code excerpt, screenshot, or research figure.

## D. Full visual + takeaway

- Visual uses 70–85% of slide area.
- One concise takeaway is placed above or beside it.
- Source/caption remains readable but unobtrusive.

## E. Comparison

- Two or three aligned columns maximum.
- Same structure, baseline, and scale across alternatives.
- Highlight the preferred / changed state with Novia Red.
- Avoid multiple competing accent colors.

## F. Metrics / KPI

- 1–4 metrics maximum.
- Large numeric value: 30–46 pt.
- Short label beneath or above.
- Provide unit and comparison baseline.
- Do not show a number without context when interpretation depends on a baseline.

## G. Research result

Structure:

1. claim title;
2. chart / table / result visual;
3. 1–2 concise interpretation statements;
4. source, dataset, n, or test details when required.

Do not confuse correlation with causation in slide language.

## H. Architecture / workflow

- Flow direction should be left-to-right or top-to-bottom.
- Use 3–7 major stages on one slide.
- Use black / gray for structure.
- Use Novia Red for active, novel, selected, or owned components.
- Use light gray for external / inactive / supporting components.
- Label connectors when semantics are not obvious.
- Avoid crossing connectors.

## I. Closing slide

- One closing statement or call to action.
- Presenter/contact details if appropriate.
- Novia logo according to official placement rule.
- Avoid filling the slide with a second summary unless the presentation requires it.

---

## Detailed guidance

- For charts, tables, figures, motion, or diagrams, read [visual-content.md](references/visual-content.md).
- When writing slide content or generating a deck, read [slide-implementation.md](references/slide-implementation.md).
- For compact layout recipes, read [layout-recipes.md](references/layout-recipes.md).
- For machine-readable theme values, load [brand-tokens.json](references/brand-tokens.json).

---

# 16. Quality gate

Before finalizing a Novia deck, verify every item below.

## Brand

- [ ] Official Novia logo used without modification.
- [ ] Logo is in upper-left or lower-left when present.
- [ ] Logo clear zone is respected.
- [ ] Only official Novia palette is used for primary branding.
- [ ] Be Vietnam Pro is used, or Arial fallback if unavailable.

## Typography

- [ ] Slide titles are at least 32 pt unless a justified exception exists.
- [ ] Essential body text is normally at least 18 pt.
- [ ] No dense prose blocks.
- [ ] Text does not overflow or clip.

## Layout

- [ ] One primary message per slide.
- [ ] Objects align to a consistent grid.
- [ ] Whitespace separates groups clearly.
- [ ] No accidental overlap.
- [ ] Visual hierarchy is obvious without animation.

## Data / research

- [ ] Axes, units, n, and uncertainty are shown when relevant.
- [ ] Highlight color corresponds to the point being discussed.
- [ ] Color is not the only encoding for critical distinctions.
- [ ] Claims match the evidence shown.

## Motion

- [ ] Animation is restrained and explanatory.
- [ ] Static PDF remains understandable.

## Accessibility

- [ ] Small text has sufficient contrast.
- [ ] Red is not used as the only state indicator.
- [ ] Images and diagrams are not overloaded with tiny labels.

---

# 17. Default decision rules

If no specific design direction is given:

- use a white background;
- use black slide titles;
- use Novia Red for one focal accent;
- use gray for secondary information;
- use a left-aligned title and content grid;
- use the Novia logo in the lower-left where appropriate;
- prefer one large meaningful visual over several decorative elements;
- use Fade/Appear only if animation is needed;
- avoid gradients, heavy shadows, decorative borders, and clutter.

For research, technical, or RDI presentations, prioritize clarity and evidence density over marketing-style decoration.
