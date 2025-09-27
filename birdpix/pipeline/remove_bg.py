# birdpix/pipeline/remove_bg.py
from PIL import Image
from io import BytesIO

try:
    from rembg import remove as _rembg_remove  # optional
except Exception:
    _rembg_remove = None


def remove_bg(img: Image.Image) -> tuple[Image.Image, Image.Image]:
    """
    Return (RGBA, mask). Uses rembg when available; otherwise
    returns a naive full-opaque mask so the pipeline still runs.
    """
    rgb = img.convert("RGB")

    if _rembg_remove is None:
        rgba = rgb.convert("RGBA")
        w, h = rgba.size
        mask = Image.new("L", (w, h), 255)
        return rgba, mask

    out = _rembg_remove(rgb)  # rembg may return bytes, PIL Image, or path-like
    if isinstance(out, (bytes, bytearray)):
        rgba = Image.open(BytesIO(out)).convert("RGBA")
    elif isinstance(out, Image.Image):
        rgba = out.convert("RGBA")
    else:
        rgba = Image.open(out).convert("RGBA")
    mask = rgba.split()[-1]
    return rgba, mask
