"""Export an editable Excalidraw publication figure through a local renderer."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import socket
import subprocess
import time
import urllib.request
from urllib.parse import quote
from uuid import uuid4
import xml.etree.ElementTree as ET

import fitz
from playwright.sync_api import sync_playwright

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")


def parse_svg(source):
    return ET.fromstring(source, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)))


def serialize_svg(root):
    return ET.tostring(root, encoding="unicode").encode("ascii", "xmlcharrefreplace").decode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", type=Path)
    parser.add_argument("--svg-source", type=Path)
    parser.add_argument("--renderer-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--work-dir", type=Path, required=True)
    parser.add_argument("--width-mm", type=float, default=190)
    parser.add_argument("--height-mm", type=float)
    parser.add_argument("--text-pt", type=float, default=7)
    parser.add_argument("--dpi", type=int, default=1000)
    parser.add_argument("--browser-executable", type=Path)
    parser.add_argument("--allow-raster", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    if min(args.width_mm, args.text_pt, args.dpi) <= 0 or (args.height_mm is not None and args.height_mm <= 0):
        parser.error("Physical size, text size, and DPI must be positive.")
    args.scene = args.scene.resolve()
    args.renderer_dir = args.renderer_dir.resolve()
    args.output_dir = args.output_dir.resolve()
    args.work_dir = args.work_dir.resolve()
    if args.output_dir == args.work_dir:
        parser.error("Keep final output and scratch work directories separate.")
    scene = json.loads(args.scene.read_text(encoding="utf-8"))
    if scene.get("type") != "excalidraw" or not scene.get("elements"):
        parser.error("The input must be a non-empty native Excalidraw scene.")
    # Inspect every required dependency before opening a local renderer.
    node = shutil.which("node")
    vite = args.renderer_dir / "node_modules/vite/bin/vite.js"
    excalidraw = args.renderer_dir / "node_modules/@excalidraw/excalidraw/package.json"
    if not node or not vite.is_file() or not excalidraw.is_file():
        parser.error("Renderer dependencies are missing. Prepare --renderer-dir using assets/renderer/package.json.")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.work_dir.mkdir(parents=True, exist_ok=True)
    stem = args.scene.stem
    suffixes = (".excalidraw", ".svg", ".pdf", f"-{args.dpi}dpi.png")
    outputs = [args.output_dir / (stem + suffix) for suffix in suffixes]
    if not args.overwrite and any(path.exists() for path in outputs):
        parser.error("An output already exists. Use a new version name, or --overwrite for an authorized update.")
    input_hashes = {str(path.resolve()): hashlib.sha256(path.read_bytes()).hexdigest() for path in (args.scene, args.svg_source) if path is not None}
    staged = args.work_dir / ("export-" + uuid4().hex[:10])
    staged.mkdir()
    marker = "publication-" + uuid4().hex[:10]
    assets = Path(__file__).resolve().parents[1] / "assets/renderer"
    scene_file = args.renderer_dir / (marker + "-scene.json")
    js_file = args.renderer_dir / (marker + ".js")
    html_file = args.renderer_dir / (marker + ".html")
    config_file = args.renderer_dir / (marker + ".config.mjs")
    scene_file.write_text(json.dumps(scene, ensure_ascii=True), encoding="utf-8")
    js_file.write_text((assets / "export.js").read_text(encoding="utf-8"), encoding="utf-8")
    html_file.write_text('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;background:white}svg{display:block}</style></head><body><div id="figure"></div><script type="module" src="/' + js_file.name + '"></script></body></html>', encoding="utf-8")
    config_file.write_text("export default {server:{host:'127.0.0.1',strictPort:true}};\n", encoding="utf-8")
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    log = (staged / "renderer.log").open("w", encoding="utf-8")
    process = None
    try:
        process = subprocess.Popen([node, str(vite), "--config", str(config_file), "--port", str(port)], cwd=args.renderer_dir, stdout=log, stderr=subprocess.STDOUT, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        base = f"http://127.0.0.1:{port}/"
        for attempt in range(100):
            if process.poll() is not None:
                raise RuntimeError("Local renderer exited. Inspect renderer.log in the work directory.")
            try:
                with urllib.request.urlopen(base + html_file.name, timeout=1) as response:
                    if response.status == 200:
                        break
            except OSError:
                time.sleep(0.1)
        else:
            raise RuntimeError("Local renderer did not become ready within its startup limit.")
        with sync_playwright() as playwright:
            launch = {"headless": True}
            if args.browser_executable:
                launch["executable_path"] = str(args.browser_executable.resolve())
            browser = playwright.chromium.launch(**launch)
            try:
                page = browser.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(base + html_file.name + "?scene=/" + quote(scene_file.name))
                page.wait_for_function("window.figureReady === true", timeout=60000)
                if errors:
                    raise RuntimeError("Native renderer failed: " + "; ".join(errors))
                if not page.evaluate("window.verifyScene(window.figureSvg)"):
                    raise RuntimeError("Excalidraw could not restore the scene and its icon files.")
                native_svg = page.evaluate("window.figureSvg")
                metadata = page.evaluate("() => [...document.querySelectorAll('svg metadata')].find(el=>el.innerHTML.includes('payload-type:application/vnd.excalidraw+json')).outerHTML")
                root = parse_svg(args.svg_source.read_text(encoding="utf-8") if args.svg_source else native_svg)
                for child in list(root):
                    if child.tag == ET.Comment and "svg-source:excalidraw" in (child.text or ""):
                        root.remove(child)
                    elif isinstance(child.tag, str) and child.tag.endswith("metadata") and "payload-type:application/vnd.excalidraw+json" in ET.tostring(child, encoding="unicode"):
                        root.remove(child)
                viewbox = list(map(float, root.get("viewBox", "").replace(",", " ").split()))
                if len(viewbox) != 4 or min(viewbox[2:]) <= 0:
                    raise ValueError("The SVG needs a valid viewBox.")
                height_mm = args.height_mm or args.width_mm * viewbox[3] / viewbox[2]
                width_px, height_px = args.width_mm*96/25.4, height_mm*96/25.4
                page.set_viewport_size({"width":math.ceil(width_px), "height":math.ceil(height_px)})
                page.screenshot(path=str(staged / "native-preview.png"), full_page=True)
                root.set("width", f"{args.width_mm}mm")
                root.set("height", f"{height_mm}mm")
                svg = serialize_svg(root)
                split = svg.index(">")+1
                svg = svg[:split]+"\n<!-- svg-source:excalidraw -->\n"+metadata+svg[split:]
                if svg.count("payload-type:application/vnd.excalidraw+json") != 1 or not page.evaluate("source=>window.verifyScene(source)", svg):
                    raise RuntimeError("The final SVG must restore exactly one current scene payload.")
                page.set_content('<style>body{margin:0;background:white}svg{display:block}</style>'+svg)
                page.evaluate("document.fonts.ready")
                bounds = page.locator("svg text").evaluate_all("els=>els.map(el=>{const r=el.getBoundingClientRect();return {id:el.id,text:el.textContent,x:r.x,y:r.y,w:r.width,h:r.height}})")
                outside = [box for box in bounds if box["x"] < -0.1 or box["y"] < -0.1 or box["x"]+box["w"] > width_px+0.1 or box["y"]+box["h"] > height_px+0.1]
                if outside:
                    raise ValueError("Text extends outside the publication bounds: " + repr(outside))
                external = page.locator("svg [href],svg [xlink\\:href]").evaluate_all("els=>els.filter(el=>/^https?:/i.test(el.getAttribute('href') || el.getAttribute('xlink:href') || '')).length")
                if external:
                    raise ValueError("Embed the SVG's external image and icon references before export.")
                pdf = page.pdf(width=f"{args.width_mm}mm", height=f"{height_mm}mm", print_background=True, margin={"top":"0px", "bottom":"0px", "left":"0px", "right":"0px"})
            finally:
                browser.close()
    finally:
        if process is not None:
            process.terminate()
            process.wait(timeout=15)
        log.close()
        for path in (scene_file, js_file, html_file, config_file):
            path.unlink(missing_ok=True)

    pdf_path = staged / (stem+".pdf")
    with fitz.open(stream=pdf, filetype="pdf") as document:
        if len(document) != 1:
            raise ValueError("Expected one publication page, received multiple pages.")
        page = document[0]
        width_pt, height_pt = args.width_mm*72/25.4, height_mm*72/25.4
        if page.rect.width < width_pt-0.01 or page.rect.height < height_pt-0.01:
            raise ValueError("The browser produced paper smaller than the requested figure.")
        page.set_mediabox(fitz.Rect(0, 0, width_pt, height_pt))
        document.set_metadata({"title":stem})
        pdf_path.write_bytes(document.tobytes(garbage=4, deflate=True))
    with fitz.open(pdf_path) as document:
        page = document[0]
        spans = [span for block in page.get_text("dict")["blocks"] if "lines" in block for line in block["lines"] for span in line["spans"]]
        sizes = sorted({round(span["size"], 5) for span in spans})
        if not spans or any(abs(span["size"]-args.text_pt) > 0.01 for span in spans):
            raise ValueError(f"Expected {args.text_pt} pt text, measured {sizes}. Check design size and SVG viewBox.")
        raster_count = len(page.get_images(full=True))
        if raster_count and not args.allow_raster:
            raise ValueError("Raster images were found. Use --allow-raster only for intentionally mixed figures.")
        fonts = page.get_fonts(full=True)
        if not fonts or not all(document.extract_font(font[0])[3] for font in fonts):
            raise ValueError("The PDF contains an unembedded font.")
        if abs(page.rect.width*25.4/72-args.width_mm) > 0.001 or abs(page.rect.height*25.4/72-height_mm) > 0.001:
            raise ValueError("The PDF physical dimensions do not match the requested size.")
        page.get_pixmap(dpi=192, alpha=False).save(str(staged / "pdf-preview.png"))
        raster = page.get_pixmap(dpi=args.dpi, alpha=False)
        raster.set_dpi(args.dpi, args.dpi)
        raster.save(str(staged / (stem+f"-{args.dpi}dpi.png")))
        png_pixels = [raster.width, raster.height]
    (staged/(stem+".svg")).write_text(svg, encoding="utf-8")
    scene.setdefault("publication", {}).update(width_mm=args.width_mm, height_mm=height_mm, text_pt=args.text_pt, units="CSS pixels at 96 per inch")
    (staged/(stem+".excalidraw")).write_text(json.dumps(scene, indent=2, ensure_ascii=True)+"\n", encoding="utf-8")
    report = {"width_mm":args.width_mm, "height_mm":height_mm, "specified_text_pt":args.text_pt, "measured_text_pt":sizes, "embedded_fonts":True, "vector_only":raster_count==0, "native_scene_restored":True, "svg_text_within_page":True, "png_dpi":args.dpi, "png_pixels":png_pixels, "input_sha256":input_hashes, "visual_review_required":True}
    (staged/"verification.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    # Publish the complete family only after every export check has passed.
    for suffix in suffixes:
        source = staged/(stem+suffix)
        (args.output_dir/source.name).write_bytes(source.read_bytes())
    print(json.dumps({"files":[str(path) for path in outputs], "report":str(staged/"verification.json"), **report}, indent=2))


if __name__ == "__main__":
    main()
