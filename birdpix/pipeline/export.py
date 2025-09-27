from pathlib import Path
from PIL import Image
import json




def export_all(src_path, out_img: Image.Image, mask_img: Image.Image, out_dir: Path, size: int, palette, stroke_px: int):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(src_path).stem
    out_png = out_dir / f"{stem}_{size}.png"
    mask_png = out_dir / f"{stem}_{size}_mask.png"
    out_img.save(out_png, format="PNG")
    mask_img.save(mask_png, format="PNG")
    meta = {
    "source": str(src_path),
    "size": size,
    "stroke_px": stroke_px,
    "palette_colors": int(len(palette)/3) if palette else None,
    "out_png": str(out_png),
    "mask_png": str(mask_png),
    }
    (out_dir / f"{stem}_{size}.json").write_text(json.dumps(meta, indent=2))
    return type("Record", (), {"out_png_path": str(out_png)})