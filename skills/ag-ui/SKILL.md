---
name: ag-ui
description: Implement, adapt, and troubleshoot the AG-UI protocol between agentic backends and user-facing clients. Use when Codex needs to design or debug AG-UI event streams, choose server versus middleware integrations, wire AG-UI SDKs or transports, handle tool-call or state events, or persist, replay, and branch AG-UI sessions.
---

# AG-UI

## Overview

Use this skill to work at the protocol layer between agents and frontends. Focus on event flow, transport, state synchronization, and replay semantics instead of framework-specific UI polish.

## Fetch Current Docs

1. Fetch `https://docs.ag-ui.com/`.
2. Fetch `https://docs.ag-ui.com/concepts/architecture`.
3. Fetch `https://docs.ag-ui.com/concepts/events`.
4. Fetch one implementation path:
   - `https://docs.ag-ui.com/quickstart/server` for a new backend
   - `https://docs.ag-ui.com/quickstart/middleware` for protocol adapters
   - `https://docs.ag-ui.com/quickstart/clients` only when building a client from scratch
5. Fetch `https://docs.ag-ui.com/concepts/serialization` when persistence, branching, restore, or replay matters.

## Choose The Implementation Mode

- Use a server implementation when you own the backend and can emit AG-UI directly.
- Use middleware when you need to translate an existing protocol or agent framework into AG-UI.
- Use a client implementation mainly to learn or prototype the protocol. For production frontend delivery, prefer a mature client such as CopilotKit.

## Implement The Event Contract

1. Emit clear run boundaries:
   - start with `RUN_STARTED`
   - end with either `RUN_FINISHED` or `RUN_ERROR`
2. Stream text in order:
   - `TEXT_MESSAGE_START`
   - one or more `TEXT_MESSAGE_CONTENT`
   - `TEXT_MESSAGE_END`
3. Stream tool calls in order:
   - `TOOL_CALL_START`
   - one or more `TOOL_CALL_ARGS`
   - `TOOL_CALL_END`
   - `TOOL_CALL_RESULT` when the runtime exposes it
4. Synchronize state with `STATE_SNAPSHOT`, `STATE_DELTA`, and `MESSAGES_SNAPSHOT`.
5. Add activity, reasoning, raw, or custom events only when the chosen SDK or product path actually supports them.

## Handle Transport And State Carefully

1. Preserve ordering and stable identifiers across reconnects.
2. Treat `STATE_DELTA` payloads as JSON Patch operations and keep them replay-safe.
3. Keep `messageId`, `toolCallId`, run identifiers, and parent lineage stable and explicit.
4. Use serialization and compaction when sessions must survive reloads or support time travel.

## Validate Before Shipping

1. Verify event order against the chosen flow.
2. Verify the frontend can rebuild the full transcript and state from the streamed events alone.
3. Verify reconnect, replay, and compaction behavior if persistence matters.
4. Verify middleware placement. In the current docs, `agent.use(...)` applies in `runAgent()`, while `connectAgent()` calls `connect()` directly and skips middleware.

## Pairing Guidance

- Use `$copilotkit` when the protocol work sits inside a CopilotKit app.
- Use `$gen-ui` when the harder question is which UI-generation pattern to use.
- Use `$a2ui` when the payload should be a declarative UI schema instead of a raw event-driven UI flow.

## Output Expectations

When using this skill, report:

1. the chosen AG-UI implementation mode
2. the exact event families and IDs involved
3. the transport and persistence decisions
4. the validation you actually ran

## References

Read [AG-UI protocol map](references/protocol-map.md) for the current doc map and the non-obvious implementation notes.
