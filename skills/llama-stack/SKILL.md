---
name: llama-stack
description: Design, implement, and troubleshoot applications built on Llama Stack. Use when requests involve choosing a Llama Stack distribution, configuring providers, running the stack server, integrating SDK or OpenAI-compatible clients, or building solutions with Inference, RAG, Agents, Tools, Safety, Evals, and Telemetry APIs.
---

# Llama Stack

## Overview

Translate product requirements into deployable Llama Stack architectures.
Pick the right distribution and provider strategy first, implement one vertical slice, then harden.

## Workflow Decision Tree

1. Classify the request by deployment and API needs.
2. Load [references/docs-map.md](references/docs-map.md).
3. If architecture choices are unclear, load [references/use-case-routing.md](references/use-case-routing.md).
4. Choose one primary lane before writing code.
5. Implement a minimal end-to-end slice.
6. Add safety, evals, and telemetry after the slice works.

Use this lane selection:
- Use `distributions` docs for server startup mode (library, container, or Kubernetes).
- Use `providers` docs for model/vector/safety/tool runtime backends.
- Use `api` docs for native Llama Stack API design (agents, memory/RAG, evals, telemetry).
- Use `OpenAI compatibility` docs when existing OpenAI clients must be reused.
- Use `CLI reference` for repeatable operational commands.

## Delivery Standard

Always include:
- Distribution and provider choices with rationale.
- Version assumptions (docs version and package/server version).
- Minimal runnable implementation.
- Deployment notes (local vs container vs cluster).
- Validation plan (functional checks plus safety/eval/telemetry checks).

## Documentation Rules

Apply these rules:
- Treat `llamastack.github.io/docs` and `llamastack/llama-stack` as source of truth.
- Confirm docs version selector (`next`, `v0.x`) before copying code or endpoints.
- Explicitly call out OpenAI compatibility path differences across versions.
- Prefer one deployment mode first; add portability after functional correctness.

## Resources

- `references/docs-map.md`
- `references/use-case-routing.md`
