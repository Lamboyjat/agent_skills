---
name: docling
description: Build, troubleshoot, and integrate Docling-based document pipelines in Python or CLI. Use when Codex needs to parse, OCR, convert, enrich, or chunk PDFs and other office or web formats; export Markdown, HTML, JSON, or DocTags; tune tables, images, or accelerators; or wire Docling into RAG and MCP workflows.
---

# Docling

## Overview

Turn document-ingestion requests into a minimal Docling pipeline first, then add OCR, enrichment, chunking, or performance tuning only when the input set requires it.

## Workflow

1. Choose the surface first.
   - Use Python for application code, tests, repeatable pipelines, and structured exports.
   - Use CLI for one-off conversions, quick local inspection, or shell-first batch work.
   - Use MCP when the goal is to expose Docling as a tool or service to another client.
2. Load [references/python-and-cli.md](references/python-and-cli.md) for installation, supported formats, and minimal conversion patterns.
3. Load [references/advanced-and-rag.md](references/advanced-and-rag.md) when the task involves OCR engines, table extraction, enrichment, accelerator or offline settings, chunking, or MCP.
4. Load [references/docs-map.md](references/docs-map.md) when you need to jump back to the exact Docling doc page for the current task.
5. Implement the smallest working conversion on one representative document before scaling out.
6. Add only the features the corpus actually needs.
   - Enable OCR for scanned or image-heavy inputs.
   - Enable table structure extraction when downstream consumers need real table semantics.
   - Enable picture, code, or formula enrichment only when those outputs are part of the requirement.
7. Export both a human-readable artifact and a structured artifact while debugging.
   - Prefer Markdown or HTML for quick review.
   - Prefer JSON when the downstream system needs structured provenance.

## Delivery Standard

Always state:
- chosen Docling surface
- target input formats and required outputs
- OCR and enrichment assumptions
- accelerator or offline-model assumptions when relevant
- validation plan on real sample documents

## Guardrails

- Treat the official Docling docs as the source of truth for the installed version.
- Prefer Docling pipeline options over ad hoc regex or PDF post-processing.
- Preserve Docling metadata when building RAG chunks; do not flatten everything to raw text unless the user explicitly wants that tradeoff.
- Confirm CLI flags against `docling --help` before scripting them, because releases can change option names.

## Resources

- [references/python-and-cli.md](references/python-and-cli.md)
- [references/advanced-and-rag.md](references/advanced-and-rag.md)
- [references/docs-map.md](references/docs-map.md)
