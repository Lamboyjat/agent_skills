---
name: langgraph
description: Design, implement, and troubleshoot stateful LangGraph Python workflows. Use when requests require explicit node-edge orchestration, durable execution, persistence, memory, interrupts/human approvals, multi-agent graphs, or production-grade agent runtime control.
---

# LangGraph

## Overview

Build durable, explicit agent workflows with clear control over state and execution.
Model the graph first, implement a minimal runnable path, then add persistence and controls.

## Workflow Decision Tree

1. Classify the request by control-flow and durability needs.
2. Load [references/docs-map.md](references/docs-map.md).
3. If architecture choice is unclear, load [references/use-case-routing.md](references/use-case-routing.md).
4. Define state schema plus node/edge plan before coding.
5. Implement one minimal graph and verify transitions.
6. Add checkpointing, memory, and human-in-the-loop controls.

Use this lane selection:
- Use `quickstart` for minimal graph scaffolding.
- Use `workflows and agents` for architectural patterns.
- Use `persistence` and `durable execution` for restart-safe long-running flows.
- Use `add memory` for short-term/long-term conversational state.
- Use `interrupts` for human approval and control points.
- Use `testing` for deterministic graph validation.

## Delivery Standard

Always include:
- State schema definition.
- Node and edge map.
- Checkpoint/persistence strategy.
- Human-in-the-loop strategy (if required).
- Minimal runnable graph code.
- Verification plan for transitions and failure recovery.

## Documentation Rules

Apply these rules:
- Treat `docs.langchain.com/oss/python/langgraph` as source of truth.
- Prioritize deterministic control flow over hidden agent side effects.
- Explicitly document fallback and retry edges.
- If requirements are simple and mostly linear, consider LangChain instead.

## Resources

- `references/docs-map.md`
- `references/use-case-routing.md`
