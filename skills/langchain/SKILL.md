---
name: langchain
description: Design, implement, and troubleshoot LangChain Python applications. Use when requests involve tool-calling agents, RAG and retrieval pipelines, structured outputs, provider/model abstraction, MCP tool integration, guardrails, or multi-agent collaboration patterns.
---

# LangChain

## Overview

Turn product requirements into practical LangChain implementations.
Choose the correct LangChain lane first, implement a minimal vertical slice, then harden.

## Workflow Decision Tree

1. Classify the request by primary outcome.
2. Load [references/docs-map.md](references/docs-map.md).
3. If pattern choice is unclear, load [references/use-case-routing.md](references/use-case-routing.md).
4. Choose one primary lane before coding.
5. Build and validate one end-to-end slice.
6. Add robustness and scaling after the slice works.

Use this lane selection:
- Use `agents` for tool-calling assistants and orchestration logic.
- Use `retrieval` for RAG over documents and knowledge sources.
- Use `structured output` patterns when downstream systems need strict schemas.
- Use `MCP` when connecting external tool servers.
- Use `multi-agent` when specialist-agent coordination is required.
- Escalate to `LangGraph` when explicit durable state machines are required.

## Delivery Standard

Always include:
- Lane choice and one-sentence rationale.
- Runtime assumptions (Python version, package versions, provider/model).
- Minimal runnable implementation.
- Verification approach (tests, eval checks, or acceptance checks).
- Next hardening step (latency, costs, guardrails, observability).

## Documentation Rules

Apply these rules:
- Treat `docs.langchain.com` as source of truth.
- Prefer first-party patterns over custom abstractions.
- Call out inferred behavior when docs are ambiguous.
- If architecture requires durable explicit state control, route to LangGraph early.

## Resources

- `references/docs-map.md`
- `references/use-case-routing.md`
