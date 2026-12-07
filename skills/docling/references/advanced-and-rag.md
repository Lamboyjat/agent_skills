# Advanced Options, RAG, and MCP

Use this file when the baseline converter is not enough: OCR, scanned PDFs, tables, images, enrichment, accelerator tuning, offline models, chunking, or server and tool exposure.

## PDF pipeline pattern

- Build PDF-specific options, then pass them through the PDF entry in `DocumentConverter(format_options=...)`.
- Configure only the features required by the corpus; each extra feature adds latency and failure surface.

## OCR and tables

- Set `do_ocr` for scanned PDFs or broken embedded text.
- Choose the OCR engine that matches the host:
  - `EasyOCR` for broad cross-platform support.
  - `TesseractCli` or `Tesseract` when the environment already standardizes on Tesseract.
  - `OcrMac` on macOS when native OCR is preferred.
- Use full-page OCR only when Docling's programmatic text is missing or unusable.
- Enable table structure extraction when downstream systems need cell-aware tables; use accurate mode only when the extra latency is justified.

## Enrichment

- Enable picture classification or description only when images are part of the final output.
- Enable code or formula enrichment only for technical or scientific corpora where those signals matter.
- If enrichment depends on remote APIs or larger local models, document that dependency before shipping the workflow.

## Performance and offline operation

- Configure accelerator settings when CPU vs GPU materially affects throughput.
- Docling downloads required models by default. For reproducible or offline runs, pre-download them with `docling-tools models download` and point Docling at the local artifacts directory.
- Use `artifacts_path` or `DOCLING_ARTIFACTS_PATH` when the runtime cannot reach the network.
- Constrain large runs with page-range and timeout settings before throwing more hardware at the problem.

## Chunking for RAG

- Use `HierarchicalChunker` when structure and section boundaries matter most.
- Use `HybridChunker` when token-bounded chunks are needed for embedding or retrieval.
- Keep chunk metadata such as headings, captions, page references, and other provenance fields with each chunk.
- Only flatten to plain text at the final consumer boundary if the downstream retriever truly cannot accept structured metadata.

## MCP

- Use the MCP lane when the goal is to expose Docling as a callable tool or service, not just to parse files inside one codebase.
- Read the Docling MCP example page before wiring startup commands or transport, because packaging details can vary by release.
- Validate the server with one simple conversion request before adding auth, orchestration, or downstream storage.
