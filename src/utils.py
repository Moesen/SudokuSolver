from cv2.typing import MatLike
from pathlib import Path
import matplotlib.pyplot as plt


def save(img: MatLike, fn: Path) -> None:
    h, w, *_ = img.shape
    ratio = h / w

    height = 10
    width = height / ratio

    plt.figure(figsize=(width, height))
    plt.imshow(img, cmap="gray")
    plt.axis(False)
    plt.tight_layout()
    plt.savefig(fn)
