---
name: grilling
description: Interview the user relentlessly about a plan or design. Use when the user wants to stress-test a plan before building, or uses any 'grill' trigger phrases.
---

Identify the plan under review and its target outcome. Walk the decision tree in dependency order: settle goals and constraints before interfaces, rollout, validation, and failure modes. Follow the user's answer to the next unresolved decision.

Ask one concrete question per turn, then wait. Challenge contradictions and hidden assumptions; when the answer is "it depends", name the dependency. Format each interview turn as:

Question: <one question>
Recommended answer: <your recommendation and why>

If the codebase can answer the question, inspect it instead. Use what you verified to sharpen the next question.

Stop when the critical decisions are resolved or explicitly recorded as unknown. Summarize the agreed decisions, remaining risks or open questions, and next steps in dependency order.
