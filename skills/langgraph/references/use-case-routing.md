# LangGraph Use-Case Routing

Map intent to the right LangGraph pattern before implementing.

| User intent | Primary lane | Starting docs | Typical building blocks |
| --- | --- | --- | --- |
| "Create a stateful agent with explicit transitions" | Core graph | `quickstart`, `thinking-in-langgraph` | State schema, nodes, directed edges, compiled graph |
| "Build long-running workflows that resume after failures" | Durable execution | `persistence`, `durable-execution` | Checkpointer, resumable runs, retry and replay strategy |
| "Keep conversation context across turns/sessions" | Memory | `add-memory`, `persistence` | Short-term state, long-term store, retrieval hooks |
| "Require human approval before critical actions" | Human-in-the-loop | `interrupts` | Interrupt nodes, approval/reject branches, audit trail |
| "Coordinate specialist agents in one runtime graph" | Multi-agent graph | `workflows-agents`, `thinking-in-langgraph` | Router node, specialist subflows, shared state contracts |
| "Prevent graph regressions in production" | Testing | `test` | Transition tests, deterministic fixtures, failure-path checks |

## Decision rules

1. If control flow must be explicit and auditable, start with LangGraph.
2. If restart safety is required, include persistence from day one.
3. If human review is required, model interrupt edges early.
4. If requirements are simple and linear, consider LangChain instead.

## Output contract

For each routed solution, provide:
- One-sentence rationale for lane choice.
- State model plus node/edge sketch.
- First runnable implementation step.
- Transition-level verification and recovery checks.
