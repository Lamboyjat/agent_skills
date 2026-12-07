# Llama Stack Docs Map

## Primary entry points

- Documentation home: `https://llamastack.github.io/docs`
- GitHub repository: `https://github.com/llamastack/llama-stack`

## Core implementation pages

- Getting started: `https://llamastack.github.io/docs/getting_started/index`
- Detailed tutorial: `https://llamastack.github.io/docs/getting_started/detailed_tutorial`
- Start server: `https://llamastack.github.io/docs/distributions/starting_llama_stack_server`
- Distribution catalog: `https://llamastack.github.io/docs/distributions/list_of_distributions`
- Providers: `https://llamastack.github.io/docs/providers`

## Operational references

- Server-side CLI reference: `https://llamastack.github.io/docs/references/llama_cli_reference`
- Client-side CLI reference: `https://llamastack.github.io/docs/references/llama_stack_client_cli_reference`
- References index: `https://llamastack.github.io/docs/references`

## Compatibility and version notes

- OpenAI compatibility (next docs): `https://llamastack.github.io/docs/next/providers/openai`
- Llama Stack docs include versioned paths (`next`, `v0.x`, `latest`) with API differences.
- Endpoint compatibility changed across versions:
  - Some older docs show OpenAI-compatible path as `/v1/openai/v1`.
  - Newer docs show OpenAI-compatible path as `/v1`.

Always state the exact docs/version assumptions when generating integration code.

## API surface snapshot

Llama Stack exposes unified APIs including:
- Inference
- RAG
- Agents
- Tools
- Safety
- Evals
- Telemetry

## Execution protocol

1. Pick distribution and deployment mode first.
2. Choose provider mix for inference/vector/safety/tools.
3. Implement one API path end to end.
4. Validate with CLI or SDK smoke checks.
5. Add eval and telemetry before scale-out.
