# Slide implementation guidance

## Contents

- Footer and metadata
- Content-writing rules for slides
- Implementation rules for slide-generation agents
- Required theme tokens

# 12. Footer and metadata

Use a footer only when useful.

Recommended footer content:

- project / presentation short name;
- source or confidentiality mark when required;
- slide number.

Style:

- 10–12 pt;
- gray `#666666`;
- aligned to the content grid;
- low visual priority.

Do not place footer elements inside the logo protection zone.

---

# 13. Content-writing rules for slides

- Prefer declarative, specific titles.
- Use concise phrases instead of prose-heavy bullets.
- Keep terminology consistent across the deck.
- Expand an acronym on first use unless the audience certainly knows it.
- Use proper mathematical notation for formulas.
- Distinguish evidence, inference, and recommendation.
- Never claim causality from correlational evidence without a valid causal design.

---

# 14. Implementation rules for slide-generation agents

When generating slides programmatically:

1. Set the deck to 16:9.
2. Define theme tokens before creating any slide.
3. Resolve font availability:
   - use Be Vietnam Pro if installed;
   - otherwise use Arial;
   - do not package or redistribute font files as part of the generated deck workflow.
4. Use the official logo asset; never generate a logo approximation.
5. Use fixed theme constants for all official colors.
6. Use reusable layout functions/components rather than positioning each slide independently.
7. Keep a shared title x-position and baseline.
8. Validate that objects remain inside the slide safe area.
9. Validate text overflow and clipping.
10. Validate logo position and clear zone.
11. Validate minimum essential text size.
12. Validate contrast for body text.
13. Export and visually inspect representative slides before final delivery.

---

# 15. Required theme tokens

```text
FONT_PRIMARY = "Be Vietnam Pro"
FONT_FALLBACK = "Arial"

COLOR_RED = "FF1325"
COLOR_DARK_RED = "82000F"
COLOR_BLACK = "000000"
COLOR_GRAY = "666666"
COLOR_LIGHT_GRAY = "D3D3D3"
COLOR_WHITE = "FFFFFF"

SLIDE_RATIO = "16:9"
SLIDE_WIDTH_IN = 13.333
SLIDE_HEIGHT_IN = 7.5

MARGIN_LEFT_IN = 0.72
MARGIN_RIGHT_IN = 0.72
MARGIN_TOP_IN = 0.55
MARGIN_BOTTOM_IN = 0.50
```

Machine-readable tokens are also available in `references/brand-tokens.json`.

---
