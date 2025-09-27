from PIL import Image
import numpy as np
import cv2
from skimage import color, feature, morphology




def apply_outlines(pix_rgba: Image.Image, mask: Image.Image, size: int, stroke_px: int = 2, inner_lines: bool = False) -> Image.Image:
    rgba = pix_rgba.convert("RGBA")
    arr = np.array(rgba)
    m = np.array(mask.resize((size, size), Image.NEAREST)) > 0


    # Outer stroke via morphological gradient on mask
    kernel = np.ones((3, 3), np.uint8)
    sil = (m.astype(np.uint8) * 255)
    er = cv2.erode(sil, kernel, iterations=1)
    edge = (sil > 0) & (er == 0)
    if stroke_px > 1:
        edge = cv2.dilate(edge.astype(np.uint8), np.ones((stroke_px, stroke_px), np.uint8), iterations=1) > 0
    arr[edge] = [0, 0, 0, 255]


    if inner_lines:
        # Palette boundaries + Canny on luminance
        rgb = arr[..., :3]
        lab_l = color.rgb2gray(rgb)
        can = feature.canny(lab_l, sigma=1.0)
        # 4-neighborhood differences
        left = np.zeros_like(rgb[..., 0], dtype=bool)
        up = np.zeros_like(rgb[..., 0], dtype=bool)
        left[:, 1:] = np.any(rgb[:, 1:] != rgb[:, :-1], axis=-1)
        up[1:, :] = np.any(rgb[1:, :] != rgb[:-1, :], axis=-1)
        boundaries = (left | up) & m
        inner = (boundaries | can) & m
        thin = morphology.thin(inner)
        if stroke_px > 1:
            thin = cv2.dilate(thin.astype(np.uint8), np.ones((max(1, stroke_px-1), max(1, stroke_px-1)), np.uint8), iterations=1) > 0
        arr[thin] = [0, 0, 0, 230]


    return Image.fromarray(arr)