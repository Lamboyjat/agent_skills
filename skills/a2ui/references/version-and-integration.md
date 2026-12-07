# A2UI Version And Integration Notes

Use this file to pin the protocol version and integration model before implementing.

## Fetch These Sources First

- Home: `https://a2ui.org/`
- Intro: `https://a2ui.org/introduction/what-is-a2ui/`
- Stable spec: `https://a2ui.org/specification/v0.8-a2ui/`
- Draft spec: `https://a2ui.org/specification/v0.9-a2ui/`
- Roadmap: `https://a2ui.org/roadmap/`

## Current Official Signals

As of 2026-03-17, the official A2UI site presents these stable facts:

- A2UI is a declarative UI protocol for agent-driven interfaces that render natively across clients without executing arbitrary code.
- v0.8 is marked stable.
- v0.9 is marked draft or in progress.
- The protocol separates component structure, data model, and client-side rendering.
- The component model uses a catalog plus adjacency-list-style reconstruction instead of server-supplied executable UI code.

## Version Split

- v0.8:
  - Core messages: `surfaceUpdate`, `dataModelUpdate`, `beginRendering`, `deleteSurface`
  - Optimized around the initial public release and JSONL streaming
- v0.9:
  - Core messages: `createSurface`, `updateComponents`, `updateDataModel`, `deleteSurface`
  - Adds a required `version` field and a flatter, prompt-first component model
  - Expands catalog and metadata handling

## Transport Hints

The v0.9 specification explicitly discusses multiple transport paths:

- AG-UI
- MCP
- SSE plus JSON-RPC
- WebSockets
- REST

Choose the transport that already exists in the host product. Do not invent a new transport if one of these already fits.

## Non-Obvious Notes

- Validate against both the protocol envelope and the chosen catalog.
- Keep `catalogId` stable and versioned, especially for custom design systems.
- Handle progressive rendering and out-of-order component arrival gracefully.
- If `sendDataModel` is enabled in v0.9, treat the returned client data model as part of the action context, not as an implicit global truth.
