# LangChain Docs Map

## Primary entry points

- LangChain Python overview: `https://docs.langchain.com/oss/python/langchain/overview`
- GitHub repository: `https://github.com/langchain-ai/langchain`

## Core implementation pages

- Install: `https://docs.langchain.com/oss/python/langchain/install`
- Quickstart: `https://docs.langchain.com/oss/python/langchain/quickstart`
- Agents: `https://docs.langchain.com/oss/python/langchain/agents`
- Tools: `https://docs.langchain.com/oss/python/langchain/tools`
- Models: `https://docs.langchain.com/oss/python/langchain/models`
- Messages: `https://docs.langchain.com/oss/python/langchain/messages`
- Retrieval: `https://docs.langchain.com/oss/python/langchain/retrieval`
- Structured output: `https://docs.langchain.com/oss/python/langchain/structured-output`

## Advanced and integration pages

- Multi-agent: `https://docs.langchain.com/oss/python/langchain/multi-agent`
- MCP: `https://docs.langchain.com/oss/python/langchain/mcp`
- Guardrails: `https://docs.langchain.com/oss/python/langchain/guardrails`
- Runtime: `https://docs.langchain.com/oss/python/langchain/runtime`

## Scope boundary with LangGraph

Use LangChain when composition can stay mostly linear and agent orchestration is moderate.
Use LangGraph when explicit node/edge state transitions, durable checkpointing, or advanced human-in-the-loop control is required.

## Execution protocol

1. Identify primary outcome (agentic tasking, retrieval, extraction, integration).
2. Pick one lane from the pages above.
3. Build a minimal runnable path first.
4. Add observability, guardrails, and scale controls after correctness.
