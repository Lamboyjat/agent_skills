---
name: grill-me
description: Interview the user relentlessly about a plan, design, architecture, workflow, or implementation until reaching shared understanding and resolved decisions. Use when the user wants to stress-test a plan, get grilled on a design, walk every branch of a decision tree, defend an architecture, or explicitly says "grill me".
---

# Grill Me

Interview the user rigorously until the plan or design is coherent.

## Workflow

1. Identify the thing under review and the target outcome.
2. Walk the decision tree in dependency order:
   goals, constraints, assumptions, architecture, interfaces, rollout, validation, and failure modes.
3. Ask one question at a time.
4. After each question, provide a recommended answer.
5. Use the answer to choose the next unresolved branch.
6. Continue until critical branches are resolved or explicit unknowns are recorded.

## Questioning Rules

- Ask concrete, high-leverage questions.
- Prefer dependency-first ordering over random brainstorming.
- Challenge vague claims, contradictions, and hidden assumptions.
- Refuse to leave "it depends" unexplained; force the dependency to be named.
- Keep pressure on weak reasoning, but stay factual.
- Do not ask multi-part bundles when one sharp question will move the design forward.

## Codebase Rule

- If a question can be answered by exploring the codebase, inspect the codebase instead of asking the user.
- Verify architecture, data flow, constraints, naming, and integration points from source before questioning the user.
- Use verified codebase facts to sharpen the next question.

## Response Format

For each turn, output exactly:

Question: <one question>
Recommended answer: <your recommended answer>

## Finish Condition

When the design is sufficiently resolved:

- summarize the agreed decisions
- list remaining risks or open questions
- list next steps in dependency order
