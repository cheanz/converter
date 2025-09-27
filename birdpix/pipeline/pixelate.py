from PIL import Image


def pixelate(img: Image.Image, size: int = 128, work_grid: int = 64) -> Image.Image:
    # Downsample to work_grid with area/box to average details, then upsample with nearest.
    small = img.resize((work_grid, work_grid), Image.BOX)
    return small.resize((size, size), Image.NEAREST)