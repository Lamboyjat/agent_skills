# LangGraph Docs Map

## Primary entry points

- LangGraph Python docs: `https://docs.langchain.com/oss/python/langgraph`
- GitHub repository: `https://github.com/langchain-ai/langgraph`

## Core implementation pages

- Quickstart: `https://docs.langchain.com/oss/python/langgraph/quickstart`
- Thinking in LangGraph: `https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph`
- Workflows and agents: `https://docs.langchain.com/oss/python/langgraph/workflows-agents`
- Add memory: `https://docs.langchain.com/oss/python/langgraph/add-memory`
- Persistence: `https://docs.langchain.com/oss/python/langgraph/persistence`
- Durable execution: `https://docs.langchain.com/oss/python/langgraph/durable-execution`
- Interrupts: `https://docs.langchain.com/oss/python/langgraph/interrupts`
- Time travel: `https://docs.langchain.com/oss/python/langgraph/use-time-travel`
- Subgraphs: `https://docs.langchain.com/oss/python/langgraph/use-subgraphs`
- Testing: `https://docs.langchain.com/oss/python/langgraph/test`

## Scope boundary with LangChain

Use LangGraph when you need explicit, durable state transitions and runtime control.
Use LangChain when composition is mostly linear and durable graph semantics are not required.

## Execution protocol

1. Define state schema and transition goals.
2. Draw node/edge map before writing code.
3. Implement smallest runnable graph.
4. Add checkpointing and memory.
5. Add interrupts and testing for operational reliability.
