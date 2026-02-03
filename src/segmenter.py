import cv2
from cv2.typing import MatLike
import matplotlib.pyplot as plt

from src.loader import get_image_paths


def detect_corners(image: MatLike):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    dst = cv2.cornerHarris(gray, 2, 3, 0.04)

    dil = cv2.dilate(dst, None)
    image[dst > 0.01 * dst.max()] = [0, 0, 255]

    _, [[ax1, ax2], [ax3, ax4]] = plt.subplots(2, 2)
    ax1.imshow(gray, cmap="gray")
    ax2.imshow(dst, cmap="gray")

    cv2.imshow("dst", image)
    plt.show()


def downscale(img: MatLike, scale_percent: int = 50) -> MatLike:
    width = int(img.shape[1] * scale_percent / 100)
    height = int(img.shape[0] * scale_percent / 100)
    dim = (width, height)
    return cv2.resize(img, dim, interpolation=cv2.INTER_AREA)


if __name__ == "__main__":
    loader = get_image_paths()
    image_path = next(loader)
    image = cv2.imread(image_path)
    assert image is not None

    image = downscale(image, scale_percent=20)
    detect_corners(image)
