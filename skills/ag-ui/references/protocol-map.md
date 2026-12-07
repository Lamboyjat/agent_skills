# AG-UI Protocol Map

Use this file to anchor AG-UI work in the current protocol docs before implementing.

## Fetch These Sources First

- Overview: `https://docs.ag-ui.com/`
- Architecture: `https://docs.ag-ui.com/concepts/architecture`
- Events: `https://docs.ag-ui.com/concepts/events`
- Serialization: `https://docs.ag-ui.com/concepts/serialization`
- Middleware concept: `https://docs.ag-ui.com/concepts/middleware`
- Quickstart introduction: `https://docs.ag-ui.com/quickstart/introduction`

## Current Official Signals

As of 2026-03-17, the official docs present these stable facts:

- AG-UI is an event-based protocol that bridges agentic backends and frontends over web-native transports.
- The official implementation choices are:
  - direct server implementation
  - middleware adapter
  - client implementation
- The core event families cover run lifecycle, text streaming, tool calls, state management, and custom or raw payloads.
- The JS and Python SDK docs also expose newer activity and reasoning-related events. Treat them as feature-specific, not baseline requirements.
- `HttpAgent` is documented with HTTP SSE and an HTTP binary transport.
- Serialization supports restore, compaction, and branch lineage with `parentRunId`.

## Non-Obvious Notes

- Preserve ordering. Frontends should be able to reconstruct the entire run from the event stream alone.
- Keep IDs stable. Most AG-UI bugs are really identifier or ordering bugs.
- Treat `STATE_DELTA` as replayable JSON Patch, not arbitrary mutation instructions.
- In the middleware docs, `agent.use(...)` applies when `runAgent()` executes. `connectAgent()` calls `connect()` directly and does not pass through middleware.

## Decision Hints

- Building a new backend from scratch: choose the server quickstart.
- Adapting an existing API, model stream, or framework: choose middleware.
- Building a custom test client or CLI to inspect protocol behavior: choose client quickstart.
- Delivering a polished product frontend: pair AG-UI with `$copilotkit` unless the user explicitly wants a lower-level client.
