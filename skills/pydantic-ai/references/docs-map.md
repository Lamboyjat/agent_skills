# PydanticAI Docs Map

## Primary entry points

- PydanticAI docs home: `https://ai.pydantic.dev/`
- Full docs text dump (LLM-oriented): `https://ai.pydantic.dev/llms-full.txt`
- GitHub repository: `https://github.com/pydantic/pydantic-ai`

## Core implementation pages

- Installation: `https://ai.pydantic.dev/install/`
- Agents: `https://ai.pydantic.dev/agents/`
- Tools: `https://ai.pydantic.dev/tools/`
- Toolsets: `https://ai.pydantic.dev/toolsets/`
- Dependencies (DI): `https://ai.pydantic.dev/dependencies/`
- Output: `https://ai.pydantic.dev/output/`
- Models: `https://ai.pydantic.dev/models/`
- Messages and history: `https://ai.pydantic.dev/message-history/`

## Advanced orchestration pages

- Multi-agent applications: `https://ai.pydantic.dev/multi-agent-applications/`
- Pydantic Graph: `https://ai.pydantic.dev/graph/`
- Durable agents: `https://ai.pydantic.dev/durable-execution/`

## Integration and quality pages

- MCP client: `https://ai.pydantic.dev/mcp/client/`
- MCP server: `https://ai.pydantic.dev/mcp/server/`
- Testing: `https://ai.pydantic.dev/testing/`
- Evals: `https://ai.pydantic.dev/evals/`

## Version-policy note

As of March 5, 2026, the version-policy page states:
- PydanticAI 1.x is actively developed.
- PydanticAI 2 is expected in April 2026.
- Breaking changes are not expected in 1.x except for substantial reasons.

Source: `https://ai.pydantic.dev/version-policy/`

## Execution protocol

1. Identify target behavior and reliability requirements.
2. Read `llms-full.txt` for fast global context discovery.
3. Select one primary lane (single-agent, graph, or multi-agent).
4. Pull only the lane-relevant docs pages to confirm details.
5. Implement the minimal typed slice first.
6. Add tests and eval loops before broader refactors.
