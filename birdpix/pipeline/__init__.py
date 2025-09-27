# birdpix/pipeline/__init__.py
from pathlib import Path
from PIL import Image
from . import remove_bg as remove_bg_mod
from .crop_square import smart_crop_and_pad
from .quantize import quantize_indexed
from .pixelate import pixelate
from .outline import apply_outlines
from .export import export_all

class PipelineError(Exception):
    pass

def run_pipeline(src_path: str | Path, out_dir: str, size: int = 128,
                 palette_n: int = 24, stroke_px: int = 2,
                 inner_lines: bool = False, work_grid: int = 64):
    src_path = Path(src_path)
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    img = Image.open(src_path)
    rgba, mask = remove_bg_mod.remove_bg(img)
    rgba, mask = smart_crop_and_pad(rgba, mask, size)
    qimg, palette = quantize_indexed(rgba, palette_n)
    pix = pixelate(qimg, size=size, work_grid=work_grid)
    out = apply_outlines(pix, mask, size=size, stroke_px=stroke_px, inner_lines=inner_lines)
    return export_all(src_path, out, mask, out_dir, size=size, palette=palette, stroke_px=stroke_px)
