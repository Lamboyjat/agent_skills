---
name: pydantic-ai
description: Design, implement, and troubleshoot typed Python AI agents with PydanticAI. Use when requests involve tool-calling agents, structured outputs, model/provider abstraction, multi-agent workflows, Pydantic Graph orchestration, MCP integration, or adding testing and evals to AI applications.
---

# PydanticAI

## Overview

Turn requirements into runnable, type-safe PydanticAI systems.
Choose the right PydanticAI surface first, build a minimal vertical slice, then harden with tests and evals.

## Workflow Decision Tree

1. Classify the request by outcome and system complexity.
2. Load [references/docs-map.md](references/docs-map.md), and use the `llms-full.txt` reference for broad context first.
3. If design choices are unclear, load [references/use-case-routing.md](references/use-case-routing.md).
4. Select one primary lane before coding.
5. Implement a minimal typed slice with explicit input/output contracts.
6. Add testing, evals, and observability after the slice works.

Use this lane selection:
- Use `Agent` + `tools` + `output_type` for single-agent systems with structured outputs.
- Use `Pydantic Graph` for deterministic, multi-step workflows with explicit state transitions.
- Use `multi-agent applications` for specialist-agent collaboration and handoffs.
- Use `models/providers` docs for portability across OpenAI, Anthropic, Gemini, and others.
- Use `MCP` docs when external tools or tool servers are part of the architecture.

## Delivery Standard

Always include:
- Lane choice and one-sentence rationale.
- Runtime assumptions (Python version, package versions, model provider).
- Minimal runnable implementation.
- Test strategy (`TestModel`/`FunctionModel` where relevant).
- Eval strategy (offline checks and regression criteria).
- Next scaling step.

## Documentation Rules

Apply these rules:
- Treat `ai.pydantic.dev` as source of truth.
- Start broad discovery with `https://ai.pydantic.dev/llms-full.txt`, then confirm details on page-specific docs.
- Prefer docs-native patterns over ad hoc abstractions.
- If guidance differs by version, state the exact version assumptions.
- Check [references/docs-map.md](references/docs-map.md) version-policy notes before migration advice.

## Resources

- `references/docs-map.md`
- `references/use-case-routing.md`
