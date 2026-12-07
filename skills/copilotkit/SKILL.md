---
name: copilotkit
description: Build, scaffold, refactor, and troubleshoot CopilotKit applications and integrations. Use when Codex needs to work with CopilotKit React or Next.js apps, CopilotKit providers and chat UI, `useAgent` or `useCoAgent`, `useCopilotAction`, AG-UI-backed agent connections, shared state, human-in-the-loop flows, or CopilotKit starter examples.
---

# CopilotKit

## Overview

Use this skill to build or debug full-stack CopilotKit applications with a docs-first workflow. Keep the skill focused on the CopilotKit framework layer; if the task is primarily about AG-UI protocol internals or raw A2UI schemas, use `$ag-ui` or `$a2ui` alongside this skill.

## Fetch Current Docs

1. Fetch the current framework docs from `https://docs.copilotkit.ai/`.
2. Fetch the upstream README at `https://github.com/CopilotKit/CopilotKit`.
3. Fetch `https://www.copilotkit.ai/generative-ui` if the task touches generative UI choices.
4. Switch to `$ag-ui` for raw event-protocol problems, `$a2ui` for declarative schema work, and `$gen-ui` for cross-pattern selection.

## Classify The Task

Classify the request before touching code:

- `scaffold`: new project or starter migration
- `ui wiring`: provider placement, chat UI, textarea, custom components
- `agent connection`: AG-UI endpoint, thread identity, shared state, runtime integration
- `actions and tools`: `useCopilotAction`, backend tool rendering, approval flows
- `agentic UX`: generative UI, shared state, human-in-the-loop
- `debug`: stale state, duplicated tools, broken hook usage, version drift

## Build Workflow

1. Prefer official entry points for greenfield work:
   - `npx copilotkit@latest create -f <framework>`
   - `npx copilotkit@latest init`
2. Place the `CopilotKit` provider above every CopilotKit hook and UI component.
3. Choose the simplest surface that satisfies the request:
   - stock chat UI for fast delivery
   - custom UI plus hooks for existing design systems
   - backend tool rendering or generative UI when the agent must drive richer surfaces
4. Treat `useAgent` as the default for new AG-UI-backed work. Reach for `useCoAgent` mainly when matching an existing codebase or example.
5. Define shared state explicitly before coding: names, shape, source of truth, update path, and lifetime.
6. Keep frontend actions narrow and deterministic. Prefer JSON-serializable arguments and outputs.

## Debug Workflow

1. Verify provider placement first.
2. Verify version alignment across `@copilotkit/*` packages and the backend adapter.
3. Verify thread or session identity and message persistence behavior.
4. Inspect the AG-UI event flow before changing UI code.
5. Inspect repeated `useCopilotAction` registration and stale hook mounts when tools appear duplicated.
6. Reduce the bug to the closest official starter or example, then patch forward.

## Pairing Guidance

- Use `$ag-ui` for raw event streams, middleware, serialization, or transport issues.
- Use `$gen-ui` to choose between static, declarative, and open-ended UI first.
- Use `$a2ui` when the agent should emit declarative component schemas.
- Use `$chatgpt-apps` for open-ended ChatGPT or MCP app surfaces.

## Output Expectations

When using this skill, report:

1. the chosen CopilotKit integration pattern
2. the provider and hook placement
3. the backend contract: endpoint, thread identity, actions, shared state
4. the local validation you actually ran

## References

Read [CopilotKit landscape](references/current-landscape.md) for the current official entry points and decision hints.
