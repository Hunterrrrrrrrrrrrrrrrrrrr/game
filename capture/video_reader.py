"""Video frame reading utilities for offline analysis."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import cv2
import numpy as np


def read_video_frames(path: Path | str) -> Iterator[np.ndarray]:
    """Yield frames from a video file."""
    video_path = Path(path)
    if not video_path.exists():
        raise FileNotFoundError(f"Input video does not exist: {video_path}")
    capture = cv2.VideoCapture(str(video_path))
    if not capture.isOpened():
        raise ValueError(f"Unable to open video file: {video_path}")
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            yield frame
    finally:
        capture.release()
