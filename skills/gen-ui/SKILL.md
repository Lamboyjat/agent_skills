---
name: gen-ui
description: Design, compare, and implement generative UI patterns for agentic applications. Use when Codex needs to choose between static, declarative, and open-ended generative UI, map requirements to AG-UI, A2UI, MCP Apps, or similar UI protocols, or define runtime safety, state ownership, and renderer boundaries for agent-driven interfaces.
---

# Gen UI

## Overview

Use this skill when the hard part is choosing or structuring the UI-generation pattern, not when a single protocol has already been chosen. Classify the pattern first, then hand off to the protocol- or framework-specific skill.

## Fetch Current Sources

1. Fetch `https://www.copilotkit.ai/generative-ui`.
2. Fetch `https://www.copilotkit.ai/blog/the-developer-s-guide-to-generative-ui-in-2026`.
3. Fetch the protocol-specific docs you are likely to use next:
   - AG-UI docs for static event-driven UI
   - A2UI docs for declarative UI
   - `$chatgpt-apps` or another runtime skill for open-ended app surfaces

## Classify The Pattern First

Choose one primary pattern:

- `static`: the app owns the components; the agent drives state, messages, and actions
- `declarative`: the agent emits schema or component descriptions against a trusted catalog
- `open-ended`: the agent can choose or author richer app surfaces, templates, or app modules

Do not mix patterns casually. Start with one primary pattern and add others only if the product really needs them.

## Use This Selection Heuristic

- Choose `static` when brand control, reliability, and known surfaces matter most.
- Choose `declarative` when portability, safe rendering, and catalog-driven reuse matter most.
- Choose `open-ended` when flexibility and richer app composition matter most, and you can enforce sandboxing and security boundaries.

## Design The Contract Before The UI

1. Define what the agent is allowed to control:
   - content only
   - component choice
   - layout
   - actions
   - full app surface
2. Define the trust boundary:
   - trusted local components
   - declarative schema validated against a catalog
   - sandboxed remote or generated app surface
3. Define the state owner:
   - host app
   - agent runtime
   - shared state layer
4. Define the failure mode:
   - plain text fallback
   - skeleton or placeholder UI
   - last-known-good surface

## Hand Off To The Right Runtime Skill

- Use `$ag-ui` for static event-driven UIs and shared runtime state.
- Use `$a2ui` for declarative component catalogs, surfaces, and native renderers.
- Use `$chatgpt-apps` for open-ended ChatGPT or MCP app surfaces.
- Use `$copilotkit` when the target app already uses CopilotKit as the framework shell.

## Output Expectations

When using this skill, report:

1. the chosen pattern and why
2. the trust boundary and renderer ownership
3. the state and action contract
4. the follow-on runtime skill, if one is needed

## References

Read [Generative UI patterns](references/patterns.md) for the current landscape and a compact selection matrix.
