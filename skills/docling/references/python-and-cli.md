# Python and CLI

Use this file when you need install steps, supported formats, minimal conversion code, or a quick CLI workflow.

## Install

- Add Docling to a project environment with `uv add docling` or `py -3 -m pip install docling`.
- Install the standalone CLI with `uv tool install docling`.
- Pin the Docling version before building production code around it if the host app is version-sensitive.

## Inputs and outputs

- Common inputs: PDF, DOCX, PPTX, XLSX, HTML, Markdown, AsciiDoc, CSV, images, and USPTO XML.
- Common exports: Markdown, JSON, HTML, plain text, and DocTags.
- Start with Markdown plus JSON during development so you can inspect both rendered text and structured metadata.

## Minimal Python conversion

```python
from pathlib import Path

from docling.document_converter import DocumentConverter

converter = DocumentConverter()
result = converter.convert("data/report.pdf")

out_dir = Path("output")
out_dir.mkdir(parents=True, exist_ok=True)

document = result.document
(out_dir / "report.md").write_text(document.export_to_markdown(), encoding="utf-8")
(out_dir / "report.json").write_text(document.model_dump_json(indent=2), encoding="utf-8")
```

## Batch conversion

```python
from docling.document_converter import DocumentConverter

converter = DocumentConverter()
sources = ["docs/a.pdf", "docs/b.docx", "docs/c.html"]

for result in converter.convert_all(sources):
    document = result.document
    # Route filenames and exports however the host application needs.
```

This lane is usually better than shelling out once the conversion must live inside app code, tests, or pipelines.

## CLI workflow

- Start with `docling <input>` for a one-off conversion.
- Use the CLI for quick inspection, shell batch jobs, and debugging outside the application runtime.
- Inspect `docling --help` in the target environment before scripting output flags or OCR options.
- Keep CLI output in a throwaway folder until the structure looks right, then move the command into code or automation if it needs to be repeatable.

## Validation

- Test one representative sample per document family before running large batches.
- Review at least one human-readable export and one structured export for each new corpus.
- Keep the original file alongside the exported artifacts until the parsing behavior is accepted.
