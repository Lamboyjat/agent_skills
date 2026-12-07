---
name: a2ui
description: Build, integrate, and troubleshoot A2UI declarative interfaces for agent-driven applications. Use when Codex needs to design A2UI surfaces, catalogs, component trees, data-model bindings, action wiring, renderer integrations, or version-specific A2UI protocol messages and transports.
---

# A2UI

## Overview

Use this skill to work with A2UI as a declarative UI protocol. Pin the protocol version first, then implement the surface, catalog, data model, and transport around that version.

## Fetch Current Docs

1. Fetch `https://a2ui.org/`.
2. Fetch `https://a2ui.org/introduction/what-is-a2ui/`.
3. Fetch the versioned spec you actually intend to implement:
   - `https://a2ui.org/specification/v0.8-a2ui/`
   - `https://a2ui.org/specification/v0.9-a2ui/`
4. Fetch `https://a2ui.org/roadmap/` if version stability matters.

## Pin The Protocol Version First

- Prefer v0.8 when the user needs the stable public release.
- Prefer v0.9 only when the user explicitly wants the newer draft model or its prompt-first changes.
- Do not mix message types across versions.

## Model The Core A2UI Concepts

1. Model the `surface` as the unit of rendered UI.
2. Model the `catalog` as the trusted set of available components and functions.
3. Model the `data model` separately from the component tree.
4. Model user interaction as actions routed back to the host or agent.

## Implement The Right Message Family

- In v0.8, use:
  - `surfaceUpdate`
  - `dataModelUpdate`
  - `beginRendering`
  - `deleteSurface`
- In v0.9, use:
  - `createSurface`
  - `updateComponents`
  - `updateDataModel`
  - `deleteSurface`

Keep the stream declarative. Never treat A2UI as a path for arbitrary executable code.

## Preserve The Structural Rules

1. Keep the component tree catalog-driven and validated.
2. Keep component structure flat enough for adjacency-list reconstruction.
3. Ensure exactly one `root` component exists for each surface when the chosen version requires a root tree.
4. Use JSON Pointer-style paths consistently for data-model updates.
5. Version custom catalogs explicitly through `catalogId`.

## Choose The Transport Deliberately

- Use AG-UI when you want A2UI to travel through an existing agent-to-frontend runtime.
- Use MCP, SSE plus JSON-RPC, WebSockets, or REST only when those transports better match the host system.
- If the task is primarily about transport semantics rather than A2UI payloads, use `$ag-ui` or the transport-specific skill as well.

## Validate Before Shipping

1. Validate every message against the chosen version and catalog.
2. Verify progressive rendering with out-of-order component arrival.
3. Verify local data-model updates and action round-trips.
4. Verify that no server output escapes the trusted catalog and renderer boundary.

## Pairing Guidance

- Use `$gen-ui` when the user has not yet decided that declarative UI is the right pattern.
- Use `$ag-ui` when A2UI is riding on top of AG-UI.
- Use `$copilotkit` when the A2UI surface is only one part of a larger CopilotKit app.

## Output Expectations

When using this skill, report:

1. the chosen A2UI version
2. the catalog and renderer assumptions
3. the transport choice
4. the validation you actually ran

## References

Read [A2UI version and integration notes](references/version-and-integration.md) for the current version split and transport guidance.
