from PIL import Image
import numpy as np


def to_rgba(img: Image.Image) -> Image.Image:
    return img.convert("RGBA")


def pil_to_np(img: Image.Image) -> np.ndarray:
    return np.array(img)


def np_to_pil(arr: np.ndarray) -> Image.Image:
    return Image.fromarray(arr)


def alpha_mask(rgba: Image.Image) -> Image.Image:
    return rgba.split()[-1]