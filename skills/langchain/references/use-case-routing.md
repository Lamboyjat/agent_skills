# LangChain Use-Case Routing

Map intent to the right LangChain lane before coding.

| User intent | Primary lane | Starting docs | Typical building blocks |
| --- | --- | --- | --- |
| "Build a tool-calling assistant" | Agents | `agents`, `tools`, `models` | Agent loop, tool interface, model config, retries |
| "Chat over private docs" | Retrieval + agents | `retrieval`, `agents` | Loader/splitter, retriever, context injection, answer synthesis |
| "Return strict JSON records" | Structured output | `structured-output`, `messages` | Schema model, constrained output handling, validation |
| "Use external tool servers" | MCP integration | `mcp` | MCP client setup, tool registration, auth wiring |
| "Coordinate specialist assistants" | Multi-agent | `multi-agent`, `agents` | Router policy, specialist roles, shared context protocol |
| "Add policy/safety constraints" | Guardrails + runtime | `guardrails`, `runtime` | Validation middleware, policy checks, fallback behavior |

## Decision rules

1. If retrieval quality is central, begin with the retrieval lane.
2. If tool orchestration is central, begin with agents.
3. If the workflow needs deterministic state transitions, move to LangGraph.
4. If reliability requirements are strict, include guardrails and runtime controls in the first pass.

## Output contract

For each routed solution, provide:
- One-sentence rationale for lane choice.
- Minimal architecture outline.
- First runnable implementation step.
- Verification plan with concrete pass/fail checks.
