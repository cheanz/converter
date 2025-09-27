## birdpix — AI agent instructions

These notes help an AI coding agent get immediately productive in this repository. They focus on the real, discoverable structure, dev workflows, and concrete examples you can use while editing or extending the codebase.

### Quick summary / big picture
- CLI app entrypoint: `birdpix.cli:app` (module: `birdpix/cli.py`). The CLI loops inputs from `birdpix.io.ingest.resolve_inputs` and calls `birdpix.pipeline.run_pipeline` for each file.
- Core pipeline: `birdpix.pipeline.run_pipeline` (module: `birdpix/pipeline/__init__.py`). It composes small stages: `remove_bg`, `crop_square.smart_crop_and_pad`, `quantize.quantize_indexed`, `pixelate.pixelate`, `outline.apply_outlines`, and `export.export_all`.
- Dataflow: PIL `Image` objects (RGBA) are the primary data type. `remove_bg` returns `(rgba, mask)` where `mask` is a single-channel PIL image. `export_all` writes PNGs and a JSON metadata file and returns a small Record object with `out_png_path`.

### Key files to reference
- CLI / entrypoint: `birdpix/cli.py`
- Pipeline composition: `birdpix/pipeline/__init__.py`
- I/O helpers: `birdpix/io/ingest.py` (input discovery)
- Background removal: `birdpix/pipeline/remove_bg.py` (uses `rembg` if installed, otherwise falls back to opaque mask)
- Export: `birdpix/pipeline/export.py` (writes `{stem}_{size}.png`, `{stem}_{size}_mask.png`, and `{stem}_{size}.json`)
- Config defaults: `birdpix/config.py` (dataclass `Config` with sizes, palette, stroke, work_grid, concurrency settings)
- Small helpers: `birdpix/util/img.py` (PIL↔numpy helpers)

### Concrete examples (use these when writing/validating code)
- Running the full pipeline from the CLI (example):
```
python -m birdpix.cli convert samples/ --out out/ --size 128 --palette 24 --stroke 2
```
- `remove_bg(img: Image) -> tuple[Image, Image]` returns `(rgba, mask)`; if `rembg` is missing it returns original converted RGBA and an opaque mask.
- `export_all(src_path, out_img, mask_img, out_dir, size, palette, stroke_px)` saves output and metadata. Metadata contains `source`, `size`, `stroke_px`, `palette_colors`, `out_png`, `mask_png`.

### Project-specific conventions and patterns
- Images are passed around as PIL `Image.Image`. Avoid converting to raw bytes unless needed; use `util.img` helpers for numpy conversions.
- Pipeline stages are pure-ish: they accept an Image (and sometimes a mask) and return Image(s). New stages should follow this pattern and be wired into `run_pipeline`.
- Output naming is deterministic: `{stem}_{size}.png` and `{stem}_{size}_mask.png`. Metadata filename uses the same stem/size. Tests and other code expect this naming.
- `pyproject.toml` defines dependencies (notably: `rembg`, `onnxruntime` with a platform conditional, `opencv-python-headless`, `pillow`, `scikit-image`). Some optional imports are guarded (see `remove_bg.py`).

### Dev workflows and commands (PowerShell-friendly)
- Setup virtualenv and editable install (PowerShell):
```
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -U pip; pip install -e .
```
- Run the CLI from the virtualenv (PowerShell):
```
; .\.venv\Scripts\Activate.ps1; birdpix convert samples\ --out out\ --size 128
```
- Run tests (PowerShell):
```
; .\.venv\Scripts\Activate.ps1; pytest -q
```
- Makefile targets are defined for *nix activation. On Windows use the PowerShell commands above; `Makefile` targets are: `setup`, `run`, `test`, `fmt` (they expect POSIX shells).

### Tests and CI notes
- `tests/test_smoke.py` runs the CLI module with `samples/` and will `return` (skip) if `samples/` doesn't exist. CI should ensure test assets (samples) exist if smoke tests are expected to run.
- There is no dedicated CI config in the repo; when adding CI, ensure the environment installs the same deps in `pyproject.toml` and provides sample images for the smoke test.

### External dependencies and fallbacks
- `rembg` is used for background removal but is optional: `remove_bg` falls back to returning the input converted to `RGBA` and a fully opaque mask when `rembg` isn't importable. If you change `remove_bg` behavior, update tests and downstream expectations (masks, alpha handling).
- `onnxruntime` is included in `pyproject.toml` but is platform-conditional (skip on aarch64). Be mindful when adding models that rely on it.

### How to extend the pipeline safely
1. Add a pure function in `birdpix/pipeline/` that accepts and returns `PIL.Image` (or `(Image, Image)` when masks must be returned). Keep side-effects (file writes) centralized in `export_all`.
2. Import and wire the function in `birdpix/pipeline/__init__.py` within `run_pipeline` and update any callers.
3. Update `export_all` only for metadata additions; tests and external consumers expect the existing JSON fields.

### Quick debugging tips
- If results look like no background was removed, check `rembg` availability — when missing, `remove_bg` will produce an opaque mask.
- Inspect generated `{stem}_{size}.json` next to outputs for parameters used at export time.

If any section is unclear or you want specific examples (e.g., adding a new pipeline stage or a recommended unit test for it), tell me which area to expand and I'll iterate.
