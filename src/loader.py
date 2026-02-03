from pathlib import Path
from typing import Generator

DATA_DIR = Path(__file__).parent.parent / "data"
IMG_DIR = DATA_DIR / "imgs"
OUT_DIR = Path(__file__).parent.parent / "out"


def get_outdir() -> Path:
    if not OUT_DIR.is_dir():
        OUT_DIR.mkdir()
    return OUT_DIR


def get_image_paths() -> Generator[Path, None, None]:
    for image_fp in IMG_DIR.iterdir():
        if image_fp.suffix in [".jpeg", ".jpg"]:
            yield image_fp
