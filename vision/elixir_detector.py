"""Simple elixir estimation from the configured elixir bar region."""

from __future__ import annotations

from typing import Any

import cv2
import numpy as np

from capture.calibration import region_to_pixel


def estimate_elixir(frame: np.ndarray, config: dict[str, Any]) -> int | None:
    """Estimate elixir by measuring bright/purple-ish pixels in the bar."""
    height, width = frame.shape[:2]
    x1, y1, x2, y2 = region_to_pixel(config["regions"]["elixir_bar"], width, height)
    crop = frame[y1:y2, x1:x2]
    if crop.size == 0:
        return None
    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
    saturation = hsv[:, :, 1]
    value = hsv[:, :, 2]
    mask = (saturation > 40) & (value > 80)
    ratio = float(mask.mean())
    if ratio <= 0.02:
        return None
    return max(0, min(10, round(ratio * 10)))
