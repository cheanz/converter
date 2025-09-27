from PIL import Image
import numpy as np


def _bbox_from_mask(mask: Image.Image, pad_pct: int = 10):
    m = np.array(mask) > 0
    ys, xs = np.where(m)
    if len(xs) == 0:
        return (0, 0, mask.width, mask.height)
    x0, x1 = xs.min(), xs.max()
    y0, y1 = ys.min(), ys.max()
    w, h = mask.width, mask.height
    pad_x = int((x1 - x0 + 1) * pad_pct / 100)
    pad_y = int((y1 - y0 + 1) * pad_pct / 100)
    x0 = max(0, x0 - pad_x); y0 = max(0, y0 - pad_y)
    x1 = min(w, x1 + pad_x); y1 = min(h, y1 + pad_y)
    return (x0, y0, x1, y1)


def smart_crop_and_pad(rgba: Image.Image, mask: Image.Image, target: int, pad_pct: int = 10):
    box = _bbox_from_mask(mask, pad_pct)
    rgba = rgba.crop(box)
    mask = mask.crop(box)
    # fit within square target while preserving aspect
    w, h = rgba.size
    scale = target / max(w, h)
    new_w, new_h = int(round(w * scale)), int(round(h * scale))
    rgba = rgba.resize((new_w, new_h), Image.LANCZOS)
    mask = mask.resize((new_w, new_h), Image.NEAREST)
    # pad to square with transparency
    out = Image.new("RGBA", (target, target), (0, 0, 0, 0))
    m2 = Image.new("L", (target, target), 0)
    x = (target - new_w) // 2
    y = (target - new_h) // 2
    out.paste(rgba, (x, y))
    m2.paste(mask, (x, y))
    return out, m2