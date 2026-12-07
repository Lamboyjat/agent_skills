# Llama Stack Use-Case Routing

Map user intent to the correct Llama Stack lane before implementation.

| User intent | Primary lane | Starting docs | Typical building blocks |
| --- | --- | --- | --- |
| "Stand up a local stack quickly" | Distribution setup | `getting_started/index`, `distributions/starting_llama_stack_server` | Stack distribution config, provider wiring, startup command |
| "Choose deployment for local, container, or cluster" | Distribution architecture | `distributions/list_of_distributions` | Image/runtime choice, resource profile, env config |
| "Keep existing OpenAI SDK but switch backend" | OpenAI compatibility | `next/providers/openai` | OpenAI client base URL, API key handling, endpoint compatibility checks |
| "Build agentic and RAG workflows on one platform" | Unified APIs | `getting_started/detailed_tutorial`, `references` | Agent API, RAG API, tool hooks, memory context |
| "Configure or swap backend providers" | Providers | `providers` | Inference providers, vector backends, safety/eval provider selection |
| "Automate operations and smoke tests" | CLI-driven ops | `references/llama_cli_reference`, `references/llama_stack_client_cli_reference` | CLI scripts, health checks, integration smoke tests |

## Decision rules

1. If deployment setup is blocked, solve distribution and provider choices first.
2. If migrating an existing OpenAI app, start with compatibility lane.
3. If building greenfield product flows, start with native Llama Stack APIs.
4. If reliability matters, include eval and telemetry in the first production pass.

## Output contract

For each routed solution, provide:
- One-sentence rationale for lane choice.
- Distribution/provider plan.
- First runnable implementation step.
- Validation checks for API correctness and compatibility.
