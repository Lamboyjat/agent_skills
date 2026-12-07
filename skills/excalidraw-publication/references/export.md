# Editable vector and print export

## Files and dependencies

The native scene and companion SVG are the editable inputs. Native JSON keeps geometry, text, grouping, arrow bindings, and embedded SVG icon assets. A companion SVG can preserve carefully tuned publication typography and routing. When editing a pair, update both inputs before export; the exporter does not translate changes between them.

The reusable exporter needs Python with Playwright and PyMuPDF, a Playwright-compatible Chromium, Node, and a local renderer directory with the packages specified in [assets/renderer/package.json](../assets/renderer/package.json). Reuse an existing compatible renderer and browser where possible. If dependencies are missing, set them up in project-local scratch using its package manager and normal permission flow; keep node_modules and browser caches outside the skill package.

The renderer versions in the package manifest are a tested baseline, not a requirement to modify an application's dependencies. The figure build is separate from the application's frontend. Copy that manifest to an isolated renderer directory before installing packages if no suitable renderer exists. The Python packages can be run through the project's existing environment or an isolated uv environment.

## Command

Run from the project root. Replace the illustrative paths with the actual inputs and output location; use the current Python environment, such as `uv run --no-sync python` when it already contains the dependencies.

```powershell
python path/to/skill/scripts/export_figure.py `
  path/to/Name-v7.02.excalidraw `
  --svg-source path/to/Name-v7.02.svg `
  --renderer-dir work-archive/figure-tools/renderer `
  --output-dir docs/assets/branding `
  --work-dir work-archive/figure-exports/Name-v7.02
```

The output stem comes from the scene filename. Existing outputs require `--overwrite`; use it only when updating that named version is authorized. For a new version, copy both input files to the desired new stem first. `--width-mm`, `--height-mm`, `--text-pt`, and `--dpi` override the defaults. Height otherwise follows the SVG aspect ratio. `--browser-executable` selects an already installed compatible browser; otherwise Playwright uses its configured Chromium.

The SVG source is optional for a native-first export. The exporter uses Excalidraw's vector output in that case and validates its final physical text size. Native export can introduce rounded bounds. If sizing fails, inspect its measured bounds, establish the intended scene extents, and set the SVG viewBox to the verified design dimensions before exporting with `--svg-source`. Do not silently shrink labels to satisfy the check.

## What the exporter verifies

It serves only the local temporary renderer on loopback, imports the scene into Excalidraw's `exportToSvg`, and obtains its embedded scene metadata. It removes stale embedded scene payloads from the companion SVG and inserts exactly one current payload. `loadFromBlob` must restore the current element IDs, types, text, and embedded icon files. Excalidraw can normalize an invisible stroke's zero width to its default; this does not create a visible outline.

The source SVG retains its viewBox and gets physical mm dimensions. The script prints it to one PDF page, crops Chromium's small paper-size rounding without rescaling glyphs, checks the resulting page dimensions and all extracted text sizes, and checks embedded fonts. The default vector PDF check rejects raster images. For figures that intentionally contain photos or other raster content, use `--allow-raster` and inspect its resolution; report that it is a mixed vector/raster PDF.

The target font is 7 pt by default. Chromium in the tested environment reports 6.9975 pt in its PDF spans, so verification allows 0.01 pt rounding. The PNG is rendered from the verified PDF at 1000 dpi and carries that DPI metadata. Its pixel dimensions and nominal mm size can differ by a rounding pixel. SVG/PDF physical dimensions are the authoritative publication size.

The report and native/PDF previews go under `--work-dir`; final output files go under `--output-dir`. The report's success is an export check, not a claim that arrows, labels, or technical content have been visually or conceptually reviewed. Inspect those previews before delivery.

## When rendering manually

Use `exportToSvg({elements, appState: {...appState, exportBackground: true, exportEmbedScene: true}, files, exportPadding: 0})`. An existing icon's native `fileId` must still resolve in `files`. Keep original SVG icon data URIs, using all required licenses in distributed assets.

After a text edit, measure its rendered Arial width at the final CSS font size and update native `width`. Check both the SVG and native view for border, column, and checkmark collisions. Preserve exactly one compressed Excalidraw scene payload in the final SVG; re-embedding without removing the previous payload creates ambiguous editability.

For SVG XML, preserve comments when parsing compressed metadata. With an ASCII source convention, serialize text via XML character references and JSON via `ensure_ascii=True`. For example, JSON `\u00b0C` and SVG `&#176;C` both render the degree symbol correctly. A PDF/PNG should show the glyph rather than a literal escape sequence.
