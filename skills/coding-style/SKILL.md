---
name: coding-style
description: Choose a repository layout, place behavior in a module, or review code for readability and maintainability. Use when scaffolding a project, refactoring a feature, or deciding which style conventions to apply.
---

# Coding Style

Start with the caller. What will someone run, import, or deploy? What behavior must still work after the change?

## Place the code

- **New repository.** Sketch the smallest tree that supports one working example. Give the example an entry point, a dependency manifest when needed, and a README with the commands to run and verify it. Add a directory when you can name its first file and who uses it.
- **Existing repository.** Trace one public entry point to the code that owns the behavior and to its nearest check. Read the relevant build and formatter configuration. Preserve supported imports, commands, and file formats. An old neighboring file establishes what callers may rely on. Use the current language or framework guide to settle an open design question.
- **Module boundary.** Identify a decision that could change, then ask which callers would need edits. Put that decision behind an operation named in the caller's vocabulary. Extract shared code when its callers must follow the same rule. Keep independently evolving rules with their respective owners.

For example, if checkout and invoicing must round a fee identically, let both call `calculateFee(amount, currency)`. Keep the rounding mode inside that operation. A display-only rounding rule belongs with the view. The two rules can produce the same number today and still have different owners.

For an installable package, a multi-project build, or a research pipeline, use the matching [layout guidance](references/design-notes.md#repository-layout).

## Make the implementation readable

Use the project's formatter for mechanical choices. Name values so the call site conveys meaning: `retryDelayMs` carries a unit, and `expiresAt` identifies an instant. For a complex condition, name the business rule if that makes the branches easier to read. Use comments for constraints that would otherwise disappear during a cleanup.

Keep a function's inputs, result, and effects visible. Parse external representations at the edge. Keep the domain rule callable with ordinary values. When a failure reaches the caller, preserve enough context to tell which operation failed and what input it concerned.

## Verify the result

Choose the check that would catch a plausible mistake. For the fee example, use a worked rounding-boundary case with a known expected charge. For packaging, install the built artifact in a clean environment and exercise its public entry point. For a rename, exercise an existing caller that uses the supported name.

In a layout proposal, show the paths and walk one feature through them. In a review, point to the caller affected and explain the cost or failure. After implementation, report the check you ran and its outcome. For disputed design or review choices, consult the [engineering references](references/design-notes.md#design-and-review).
