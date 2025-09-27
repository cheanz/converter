import typer
from pathlib import Path
from birdpix.pipeline import run_pipeline
from birdpix.io.ingest import resolve_inputs


app = typer.Typer(add_completion=False)


@app.command()
def convert(src: str, out: str = "out", size: int = 128, palette: int = 24,
stroke: int = 2, inner_lines: bool = False, work_grid: int = 64):
    """Convert images under SRC to pixel avatars with transparent BG."""
    out_dir = Path(out)
    out_dir.mkdir(parents=True, exist_ok=True)
    for path in resolve_inputs(src):
        rec = run_pipeline(path, out_dir=out_dir, size=size, palette_n=palette,
                            stroke_px=stroke, inner_lines=inner_lines,
                            work_grid=work_grid)
    typer.echo(rec.out_png_path)


if __name__ == "__main__":
    app()