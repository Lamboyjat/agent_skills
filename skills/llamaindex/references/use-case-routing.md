# LlamaIndex Use-Case Routing

Use this matrix to map user intent to the right LlamaIndex lane before writing code.

| User intent | Primary lane | Starting docs | Typical building blocks |
| --- | --- | --- | --- |
| "Build a multi-agent system with specialists and handoffs" | LlamaAgents | `.../framework/understanding/agent/` | Agent roles, orchestration loop, tool contracts, async transport |
| "Chat over internal documents" | Framework + Use Cases | `.../framework/` and `.../framework/use_cases/` | Loaders/connectors, index, retriever, chat engine |
| "Extract structured fields from PDFs or forms" | Cloud + Use Cases | `.../cloud/` and `.../framework/use_cases/` | Managed parsing/extraction, schema mapping, post-processing |
| "Answer analytics questions from SQL sources" | Use Cases (text-to-SQL) + Framework | `.../framework/use_cases/` | SQL schema context, query engine, guardrails, evaluation |
| "Build graph-aware question answering" | Use Cases (knowledge graph/graph RAG) + Framework | `.../framework/use_cases/` | Graph extraction/indexing, graph retriever, synthesis layer |
| "Retrieve insights from images and text" | Use Cases (multimodal/image-to-text) + Framework | `.../framework/use_cases/` | Multimodal parser, embeddings, hybrid retriever |

## Decision rules

1. If orchestration across multiple agents is central, start with LlamaAgents.
2. If the main challenge is data ingestion and retrieval quality, start with Framework.
3. If the user asks "what architecture should I use," start with Use Cases.
4. If managed services are required, include Cloud from the start.

## Output contract

For every routed solution, produce:
- One-sentence rationale for lane choice.
- Minimal architecture outline.
- First runnable implementation step.
- Validation plan with concrete checks.
