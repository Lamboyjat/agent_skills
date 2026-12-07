---
name: llamaindex
description: Design, implement, and troubleshoot LlamaIndex Python solutions across LlamaAgents, the LlamaIndex Framework, and LlamaCloud. Use when requests involve RAG pipelines, chat over data, agent orchestration, structured extraction, text-to-SQL, multimodal retrieval, or selecting the right LlamaIndex use case and architecture.
---

# LlamaIndex

## Overview

Turn product goals into practical LlamaIndex designs and runnable Python implementations.
Choose the correct LlamaIndex surface first, then implement a minimal vertical slice, then harden it.

## Workflow Decision Tree

1. Classify the request by outcome.
2. Load [references/docs-map.md](references/docs-map.md).
3. If the target pattern is unclear, load [references/use-case-routing.md](references/use-case-routing.md).
4. Propose the architecture in one short block before writing code.
5. Implement a minimal vertical slice and verify it.
6. Add production hardening only after the slice works.

Use this lane selection:
- Use `LlamaAgents` for multi-agent orchestration, handoffs, and async/distributed execution.
- Use `Framework` for ingestion, indexing, retrieval, query/chat engines, and workflows in Python.
- Use `Use Cases` when mapping a business problem to a known pattern.
- Use `Cloud` when managed parsing/extraction or hosted platform features are required.

## Delivery Standard

Always include:
- Selected lane and why.
- Runtime and package assumptions.
- Minimal runnable code.
- Validation approach (tests, eval checks, or acceptance checks).
- Next scaling step.

## Documentation Rules

Apply these rules:
- Treat official LlamaIndex docs as source of truth.
- Prefer the doc page closest to the chosen lane over generic examples.
- Call out inferred behavior when docs are ambiguous.
- Check package/doc version compatibility before finalizing code.

## Resources

- `references/docs-map.md`
- `references/use-case-routing.md`
