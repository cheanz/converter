from dataclasses import dataclass
from typing import List


@dataclass
class Config:
    sizes: List[int] = (64, 128)
    palette_colors: int = 24
    palette_method: str = "auto" # libimagequant|fastoctree|auto
    stroke_px: int = 2
    inner_lines: bool = False
    crop_padding_pct: int = 10
    work_grid: int = 64
    max_workers: int = 8
    rate_limit_per_host: int = 4
    retry_attempts: int = 3
    retry_backoff: float = 0.8