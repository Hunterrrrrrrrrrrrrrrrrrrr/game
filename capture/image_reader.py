"""Image loading utilities for the capture layer."""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np


Frame = np.ndarray


def load_image(path: Path | str) -> Frame:
    """Load an image as a BGR OpenCV frame."""
    image_path = Path(path)
    if not image_path.exists():
        raise FileNotFoundError(f"Input image does not exist: {image_path}")
    frame = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
    if frame is None:
        raise ValueError(f"Unable to read image file: {image_path}")
    return frame
