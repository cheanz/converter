from pathlib import Path
from typing import Iterable


IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def resolve_inputs(src: str | Path) -> Iterable[Path]:
    p = Path(src)
    if p.is_dir():
        for q in p.rglob("*"):
            if q.suffix.lower() in IMAGE_EXTS:
                yield q
    else:
        # treat as single file
        yield p