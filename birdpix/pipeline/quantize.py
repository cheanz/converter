from PIL import Image
from io import BytesIO

def _try_liq(rgb, colors):
    # Try libimagequant; if not available, Pillow will raise ValueError
    method = getattr(Image, "LIBIMAGEQUANT", None)
    if method is None:
        raise ValueError("libimagequant not available")
    return rgb.quantize(colors=colors, method=method, dither=Image.Dither.NONE)

def quantize_indexed(img: Image.Image, colors: int = 24):
    rgba = img.convert("RGBA")

    # Force black into the palette by placing a black pixel in a corner
    px = rgba.load()
    orig_corner = px[0, 0]
    px[0, 0] = (0, 0, 0, 255)

    rgb = rgba.convert("RGB")
    try:
        q = _try_liq(rgb, colors)
    except Exception:
        # Fallback that works everywhere
        fallback = getattr(Image, "FASTOCTREE", 2)  # constant exists on all builds
        q = rgb.quantize(colors=colors, method=fallback, dither=Image.Dither.NONE)

    out = q.convert("RGBA")
    # Restore corner transparency so the forced pixel never shows
    out.putpixel((0, 0), (0, 0, 0, 0))

    palette = q.getpalette()  # list[int]
    return out, palette
