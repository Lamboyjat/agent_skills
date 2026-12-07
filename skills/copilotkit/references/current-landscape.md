# CopilotKit Landscape

Use this file to anchor CopilotKit work in the current official entry points before generating code.

## Fetch These Sources First

- Docs: `https://docs.copilotkit.ai/`
- Repo and README: `https://github.com/CopilotKit/CopilotKit`
- Generative UI overview: `https://www.copilotkit.ai/generative-ui`

## Current Official Signals

As of 2026-03-17, the official CopilotKit sources present these stable facts:

- CopilotKit positions itself as a framework for agent-native apps with generative UI, shared state, and human-in-the-loop workflows.
- The README exposes two main CLI entry points:
  - `npx copilotkit@latest create -f <framework>` for new projects
  - `npx copilotkit@latest init` for existing projects
- The README states that `useAgent` is a superset of `useCoAgent` and sits directly on AG-UI.
- CopilotKit frames generative UI in three modes:
  - static
  - declarative
  - open-ended
- CopilotKit uses AG-UI as the agent-to-frontend protocol layer and treats itself as compatible with multiple UI-generation styles, including A2UI and MCP-style approaches.

## Decision Hints

- Need React app scaffolding, provider wiring, chat UI, hooks, or `useCopilotAction`: stay in `$copilotkit`.
- Need raw event semantics, middleware, transport, replay, or streaming debug: use `$ag-ui`.
- Need to choose the right generative-UI pattern before coding: use `$gen-ui`.
- Need declarative catalogs, surfaces, and component-schema design: use `$a2ui`.
- Need open-ended ChatGPT or MCP app surfaces: use `$chatgpt-apps`.
