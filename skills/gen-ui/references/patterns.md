# Generative UI Patterns

Use this file to choose a generative-UI approach before committing to a protocol or framework.

## Fetch These Sources First

- Pattern overview: `https://www.copilotkit.ai/generative-ui`
- Landscape article: `https://www.copilotkit.ai/blog/the-developer-s-guide-to-generative-ui-in-2026`
- AG-UI docs: `https://docs.ag-ui.com/`
- A2UI docs: `https://a2ui.org/`

## Current Official Signals

As of 2026-03-17, the CopilotKit generative-UI materials frame the landscape as three practical patterns:

- static
- declarative
- open-ended

The same sources explicitly argue that no single pattern is always superior. Choose based on product constraints, not fashion.

## Selection Matrix

- Static:
  - Best for brand fidelity, predictable components, strict UX control
  - Common fit: AG-UI plus handcrafted frontend components
  - Main tradeoff: more frontend engineering work
- Declarative:
  - Best for safe native rendering and cross-platform portability
  - Common fit: A2UI or another catalog-driven UI schema
  - Main tradeoff: limited escape hatches for highly custom surfaces
- Open-ended:
  - Best for flexible task-specific app surfaces and richer composition
  - Common fit: MCP Apps, ChatGPT Apps, or other sandboxed app runtimes
  - Main tradeoff: harder styling, portability, and security governance

## Decision Hints

- Need trusted local components with streamed agent state: choose static and pair with `$ag-ui`.
- Need a declarative schema that can render natively across clients: choose declarative and pair with `$a2ui`.
- Need a richer app container or sandboxed experience: choose open-ended and pair with `$chatgpt-apps`.
- Need a framework shell that can sit above multiple patterns: pair with `$copilotkit`.
