# PydanticAI Use-Case Routing

Map user intent to the right PydanticAI pattern before implementation.

| User intent | Primary lane | Starting docs | Typical building blocks |
| --- | --- | --- | --- |
| "Build a typed assistant with tools and JSON output" | Agent core | `agents`, `tools`, `output` | `Agent`, typed deps, tool functions, `output_type` |
| "Run complex stateful workflows with explicit transitions" | Pydantic Graph | `graph` | Nodes, edges, state model, deterministic transitions |
| "Orchestrate specialist agents with handoffs" | Multi-agent | `multi-agent-applications` | Router/orchestrator agent, specialist agents, handoff protocol |
| "Switch across model providers without rewriting business logic" | Models/providers | `models` | Provider adapters, model settings, retry/backoff strategy |
| "Integrate external tool servers" | MCP integration | `mcp/client`, `mcp/server` | MCP client, tool registration, schema validation |
| "Stabilize behavior and prevent regressions" | Testing + evals | `testing`, `evals` | `TestModel`, `FunctionModel`, scenario datasets, score thresholds |

## Decision rules

1. If typed output and tool orchestration are primary, start with `Agent`.
2. If explicit control flow matters most, start with `Pydantic Graph`.
3. If collaboration between multiple models/roles is central, start with `multi-agent`.
4. If reliability is a concern, include `testing` and `evals` in the first implementation pass.

## Output contract

For each routed solution, provide:
- One-sentence rationale for the selected lane.
- Minimal architecture sketch.
- First runnable implementation step.
- Verification plan with concrete pass/fail checks.
